#!/usr/bin/env python3
"""Validate a locked scene JSON and render a professional video prompt.

Usage:
  python3 prompt_builder.py scene.json --model kling --output prompt.txt
"""
import argparse
import json
import sys
from pathlib import Path

REQUIRED_CHARACTER_FIELDS = [
    "name", "start_position", "frame_width_percent", "frame_height_percent",
    "height_order", "age", "body_build", "hair", "face_visibility",
    "head_angle_degrees", "body_angle_degrees", "shoulder_direction",
    "hip_direction", "feet_direction", "gaze", "arms_hands", "posture",
    "clothing", "backpack", "shoes", "walking_path", "steps",
    "starting_foot", "step_length", "walking_speed", "turns", "pauses",
    "bag_removal_hand", "strap_order", "bag_movement_path",
    "bag_placement_hand", "bag_end_place", "sitting_movement",
    "final_position", "final_gaze", "final_action", "forbidden_changes",
]

REQUIRED_ELEMENT_FIELDS = [
    "name", "count", "x_min", "y_min", "x_max", "y_max",
    "frame_width_percent", "frame_height_percent", "centre_x_percent",
    "centre_y_percent", "estimated_real_size", "place", "colour_material",
    "must_not_change",
]

DEFAULT_FORBIDDEN = [
    "extra person", "duplicate person", "missing person",
    "extra hand", "extra arm", "extra leg", "extra foot", "extra finger",
    "missing hand", "missing arm", "missing leg", "missing foot",
    "suddenly appearing object", "suddenly disappearing object",
    "morphing", "teleporting", "passing through furniture",
    "climbing over furniture", "floating body", "sliding feet",
    "backpack teleporting", "door resizing", "window resizing",
    "bench resizing", "cabinet resizing", "board resizing",
    "clock changing shape or time", "text", "UI", "watermark",
    "generated speech", "music",
]


def fail(errors):
    print("PROMPT VALIDATION FAILED", file=sys.stderr)
    for error in errors:
        print(f"- {error}", file=sys.stderr)
    raise SystemExit(2)


def validate(data):
    errors = []
    for section in ["frames", "count_lock", "characters", "elements", "camera", "style", "audio", "forbidden_actions"]:
        if section not in data:
            errors.append(f"missing section: {section}")
    if errors:
        fail(errors)

    frames = data["frames"]
    for field in ["first_frame", "last_frame", "first_aspect_ratio", "last_aspect_ratio", "output_aspect_ratio", "duration_seconds"]:
        if frames.get(field) in (None, ""):
            errors.append(f"frames.{field} is required")
    if frames.get("first_aspect_ratio") != frames.get("last_aspect_ratio"):
        errors.append("first and last frame aspect ratios differ; prepare matching canvases first")
    if frames.get("output_aspect_ratio") != frames.get("first_aspect_ratio"):
        errors.append("output aspect ratio differs from input frames")

    count = data["count_lock"]
    for field in ["total_first", "main_characters", "background_people", "total_last"]:
        if count.get(field) is None:
            errors.append(f"count_lock.{field} is required")
    if not errors and count["total_first"] != count["main_characters"] + count["background_people"]:
        errors.append("count equation failed: total_first must equal main_characters + background_people")

    characters = data["characters"]
    if len(characters) != count.get("main_characters"):
        errors.append("characters list length must equal count_lock.main_characters")
    centres = []
    for i, character in enumerate(characters):
        for field in REQUIRED_CHARACTER_FIELDS:
            if character.get(field) in (None, "", []):
                errors.append(f"characters[{i}].{field} is required")
        pos = character.get("start_position") or {}
        if "centre_x_percent" not in pos:
            errors.append(f"characters[{i}].start_position.centre_x_percent is required")
        else:
            centres.append(pos["centre_x_percent"])
    if centres != sorted(centres, reverse=True):
        errors.append("characters must be named and ordered right to left by centre_x_percent")

    if not data["elements"]:
        errors.append("elements inventory is empty")
    for i, element in enumerate(data["elements"]):
        for field in REQUIRED_ELEMENT_FIELDS:
            if element.get(field) in (None, ""):
                errors.append(f"elements[{i}].{field} is required")
        if element.get("x_max", 0) <= element.get("x_min", 0):
            errors.append(f"elements[{i}] x_max must be greater than x_min")
        if element.get("y_max", 0) <= element.get("y_min", 0):
            errors.append(f"elements[{i}] y_max must be greater than y_min")

    for field in ["shot_size", "start_position", "movement", "direction", "speed", "end_framing", "focus_start", "focus_end", "lens", "depth_of_field"]:
        if data["camera"].get(field) in (None, ""):
            errors.append(f"camera.{field} is required")
    for field in ["visual_style", "lighting", "colour", "atmosphere", "physics"]:
        if data["style"].get(field) in (None, ""):
            errors.append(f"style.{field} is required")
    if not data["forbidden_actions"]:
        errors.append("forbidden_actions must not be empty")
    if errors:
        fail(errors)


def character_line(c):
    pos = c["start_position"]
    return (
        f"{c['name']}: start centre x {pos['centre_x_percent']}%, y {pos['centre_y_percent']}%; "
        f"apparent size {c['frame_width_percent']}% wide x {c['frame_height_percent']}% high; "
        f"height order {c['height_order']}; age {c['age']}; body {c['body_build']}; hair {c['hair']}; "
        f"face {c['face_visibility']}; head angle {c['head_angle_degrees']} degrees; "
        f"body angle {c['body_angle_degrees']} degrees; shoulders {c['shoulder_direction']}; "
        f"hips {c['hip_direction']}; feet {c['feet_direction']}; gaze {c['gaze']}; "
        f"arms and hands {c['arms_hands']}; posture {c['posture']}; clothing {c['clothing']}; "
        f"backpack {c['backpack']}; shoes {c['shoes']}."
    )


def motion_line(c):
    return (
        f"{c['name']} movement: {c['walking_path']} Take exactly {c['steps']} steps, "
        f"starting with the {c['starting_foot']} foot, step length {c['step_length']}, "
        f"speed {c['walking_speed']}. Turns: {c['turns']}. Pauses: {c['pauses']}. "
        f"Remove the backpack with the {c['bag_removal_hand']} hand; strap order: {c['strap_order']}. "
        f"Backpack movement path: {c['bag_movement_path']}. Place it with the "
        f"{c['bag_placement_hand']} hand at {c['bag_end_place']}. Sitting movement: "
        f"{c['sitting_movement']}. Final position: {c['final_position']}. "
        f"Final gaze: {c['final_gaze']}. Final action: {c['final_action']}."
    )


def element_line(e):
    return (
        f"{e['name']} x{e['count']}: x {e['x_min']}-{e['x_max']}, y {e['y_min']}-{e['y_max']}, "
        f"frame size {e['frame_width_percent']}% x {e['frame_height_percent']}%, "
        f"centre {e['centre_x_percent']}%, {e['centre_y_percent']}%; "
        f"estimated real size {e['estimated_real_size']}; place {e['place']}; "
        f"colour/material {e['colour_material']}; lock: {e['must_not_change']}."
    )


def render(data, model):
    frames, count, camera, style, audio = (
        data["frames"], data["count_lock"], data["camera"], data["style"], data["audio"]
    )
    forbidden = list(dict.fromkeys(DEFAULT_FORBIDDEN + data["forbidden_actions"]))
    lines = [
        f"FORMAT: {frames['duration_seconds']} seconds, {frames['output_aspect_ratio']}, one continuous shot, no cut.",
        f"FRAME ROLES: @Image1 is the exact first frame. @Image2 is the exact last frame. Generate only the physical process between them.",
        (
            f"CAMERA: {camera['shot_size']}. Start {camera['start_position']}. "
            f"{camera['movement']} {camera['direction']} at {camera['speed']} speed. "
            f"End framing: {camera['end_framing']}. Focus starts on {camera['focus_start']} "
            f"and ends on {camera['focus_end']}. Lens: {camera['lens']}. Depth of field: {camera['depth_of_field']}."
        ),
        (
            f"COUNT LOCK: {count['total_first']} people in the first frame = "
            f"{count['main_characters']} main characters + {count['background_people']} background people. "
            f"{count['total_last']} people visible in the last frame. No person is created or removed; visibility changes only when the camera reveals people already present."
        ),
        "CHARACTERS, RIGHT TO LEFT:",
        *[character_line(c) for c in data["characters"]],
        "ACTION TIMELINE, ONE MOVEMENT PER SENTENCE:",
        *[motion_line(c) for c in data["characters"]],
        "ELEMENT SIZE AND POSITION LOCK:",
        *[element_line(e) for e in data["elements"]],
        (
            f"STYLE AND PHYSICS: {style['visual_style']}. Lighting: {style['lighting']}. "
            f"Colour: {style['colour']}. Atmosphere: {style['atmosphere']}. Physics: {style['physics']}."
        ),
        f"AUDIO: {audio.get('instruction', 'Environment sound only. No generated speech. No music.')}",
    ]
    if model == "runway":
        lines.append(
            "STABILITY: Every person and object stays present, keeps the same count, size, colour and place, "
            "moves only along the described physical path, and ends exactly in the last frame."
        )
        lines.append("FORBIDDEN ACTIONS FOR QA, DO NOT PASTE AS NEGATIVE PHRASING INTO RUNWAY: " + ", ".join(forbidden) + ".")
    else:
        lines.append("FORBIDDEN ACTIONS: " + ", ".join(forbidden) + ".")
        lines.append("NEGATIVE PROMPT: " + ", ".join(forbidden) + ".")
    return "\n\n".join(lines) + "\n"


def render_compact(data, model):
    frames, count, camera, style, audio = data["frames"], data["count_lock"], data["camera"], data["style"], data["audio"]
    forbidden = list(dict.fromkeys(DEFAULT_FORBIDDEN + data["forbidden_actions"]))
    chars = " ".join(character_line(c) for c in data["characters"])
    motions = " ".join(motion_line(c) for c in data["characters"])
    key_elements = "; ".join(f"{e['name']} stays at centre {e['centre_x_percent']}%, {e['centre_y_percent']}% with frame size {e['frame_width_percent']}% x {e['frame_height_percent']}%" for e in data["elements"])
    lines = [
        f"@Image1 is the exact first frame. @Image2 is the exact last frame. {frames['duration_seconds']} seconds, {frames['output_aspect_ratio']}, one continuous shot.",
        f"Camera: {camera['shot_size']}, {camera['movement']} {camera['direction']}, {camera['speed']}. Focus from {camera['focus_start']} to {camera['focus_end']}. {camera['lens']}, {camera['depth_of_field']}.",
        f"Count lock: {count['main_characters']} main characters plus {count['background_people']} background people already present. No person is created or removed.",
        "Characters right to left: " + chars,
        "Action: " + motions,
        "Environment lock: " + key_elements + ".",
        f"Style: {style['visual_style']}. Lighting: {style['lighting']}. Colour: {style['colour']}. Physics: {style['physics']}.",
        f"Audio: {audio.get('instruction', 'Environment sound only.')}",
    ]
    if model != "runway":
        lines.append("Negative prompt: " + ", ".join(forbidden) + ".")
    return "\n\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--model", choices=["kling", "runway", "veo", "gemini", "generic"], default="generic")
    parser.add_argument("--mode", choices=["full", "compact"], default="full")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    validate(data)
    prompt = render(data, args.model) if args.mode == "full" else render_compact(data, args.model)
    if args.output:
        args.output.write_text(prompt, encoding="utf-8")
        print(f"Wrote {args.output} ({len(prompt)} characters)")
    else:
        print(prompt, end="")


if __name__ == "__main__":
    main()
