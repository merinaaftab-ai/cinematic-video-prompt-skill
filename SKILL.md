---
name: professional_video_prompt_writing
description: Write professional image-to-video prompts with element, count, size, position, camera, action and continuity locks. Use before generating recurring-character or locked-environment scenes.
---

# Professional Video Prompt Writing

## Core rule

A prompt cannot rescue incompatible input frames. Lock the frames first, then describe only the motion that connects them. Exact centimetres alone do not stop drift; combine approved images, identical canvas geometry, normalized measurements, relative scale, exact counts, one action per clip and frame-by-frame QA.

Before writing any final prompt, fill `references/prompt-template.md` completely. The template is mandatory: input geometry, count equation, right-to-left character cards, every visible element measured, relative size lock, action timeline, camera lock, dedicated forbidden-actions section, approval gate and QA. Do not generate when a required field is empty.

Every prompt must be built with `scripts/prompt_builder.py` from a scene JSON file. The builder validates matching frame geometry, count equation, right-to-left character order, complete character cards, measured elements, camera, style and forbidden actions. Keep the full lock prompt for approval and QA. When a model has a character limit, also render compact mode and split the clip instead of deleting locks silently.

## 1. Prepare compatible frames

- Use the same aspect ratio and preferably the same pixel size for first and last frames.
- For a 16:9 film, prepare both frames at 1920x1080 before generation.
- Never stretch an image to fit. Crop, pad or outpaint only with approval, then lock the result.
- Clean player controls, timelines, borders, watermarks and screenshots from every frame.
- If first and last frames use different camera positions, treat the move as a major camera move and consider splitting the clip.

## 2. Build an element inventory

List every element that can drift:

- People: exact total count, main people, background people, order left to right.
- Identity: age, height order, build, hair, face direction, clothing colours.
- Props: exact count, owner, colour, pattern, side, start place and end place.
- Architecture: doors, windows, walls, floor, ceiling, openings and their count.
- Furniture: exact count, capacity, orientation, open entry side and spacing.
- Small objects: clock, board, cabinet, radiator, books, plants, bottles and signs.
- Forbidden additions: name likely inventions explicitly, such as extra child, fire extinguisher, new bench, new door or new window.

Never write only "students" or "people" when the count matters. Write the arithmetic, for example: "7 boys total: 3 main boys plus 4 boys already seated; no eighth boy."

## 3. Name every character from right to left

Before writing the prompt, name recurring characters by their position in the approved frame, from right to left. Keep the same names in the first frame, action, last frame and QA. Never rename a character because the camera moved.

For every character write a complete card:

- Name and starting position.
- Apparent height and width in the frame, plus height order against the other characters.
- Body build, age, hair colour, length and style, face visibility.
- Head angle, body angle, shoulder direction, hip direction, feet direction, stance, posture and gaze.
- Clothing type, colours, fit and exact uniform details.
- Backpack or prop: owner, colour, pattern, size, start place and end place.
- Shoes: colour, type and any special footwear.
- Start position, walking path, turning direction, entry side or corner, seat or end position.
- Final gaze and final action.
- Forbidden changes for that character.

Example structure:

`Boy R, rightmost boy: height ..., body ..., clothes ..., backpack ..., shoes ..., starts ..., walks ..., enters ..., sits ..., finally looks ...`

`Boy M, middle boy: ...`

`Boy L, leftmost boy: ...`

The prompt is incomplete if any character lacks movement, height, bag, shoes or final position.

## 4. Size-lock every element in the image

Measure every visible element, not only the main subject: people, doors, windows, benches, desks, bags, shoes, clock, board, cabinet, radiator, lights, plants, bottles, books and background objects. Measure on a normalized 0-1000 canvas. Record for each element:

`name | x_min | y_min | x_max | y_max | width % | height % | centre x/y %`

Then translate the measurements into three locks:

1. Frame lock: apparent position and size in the approved frame.
2. Relative lock: size compared with a stable neighbour, such as boy height, door height, bench length or clock diameter.
3. Real-world lock: equal doors stay equal; a door remains a normal school door; benches keep the same length and seat height; people keep the same height order.

Perspective warning: apparent size must change naturally when the camera or person moves. Do not demand that a background door keep the same percentage of frame height while the camera approaches it. Lock its real proportions, alignment and relationship to the wall and people at the same depth.

Useful wording:

- "Both classroom doors have identical real height and width, identical top and bottom alignment, and never resize independently."
- "Boy 1, Boy 2 and Boy 3 keep the same height order and body proportions in every frame."
- "The clock remains round, at the same wall position, with the same diameter relative to the whiteboard."
- "No element grows, shrinks, stretches, morphs or changes count."

## 5. One clip, one action

Split complex action before spending credits. A clip should contain one main action and one main camera move.

Bad single clip: walk down corridor, enter room, split to different benches, remove bags, place three bags, sit, look at clock, camera rises and focuses on clock.

Safer chain:

1. Corridor walk to classroom door.
2. Enter classroom, walk around bench corners, place bags and sit.
3. Seated boys look at clock; camera rises and focuses on clock.

The last frame of each clip becomes the first frame of the next. Anchor identity back to the approved reference, not to a drifted generated frame.

## 6. Prompt order

Write in this order and do not summarize when delegating:

1. Format: duration, horizontal 16:9, photorealistic, one continuous shot, no cut.
2. Frame roles: exact first frame, exact last frame, reference-only images.
3. Count lock: total people and background people arithmetic.
4. Character lock: order, heights, bodies, clothes, shoes, props.
5. Environment lock: architecture, furniture, objects, colours, light.
6. Size and position lock: normalized measurements and relative proportions.
7. Action timeline: second by second, one physical path per person.
8. Camera timeline: start position, movement, end framing and focus target.
9. End state: exact final positions, gaze, props and clock.
10. Exclusions: additions, disappearances, morphing, text, UI, voice and music.
11. Audio: no generated speech unless dialogue is the approved purpose; environment sound only when narration is added later.

## 7. Physical action wording

Describe the path, not only the destination:

- Name the side and corner each person uses.
- State exact step count, starting foot, step length, walking speed, every turn angle and every pause.
- State what the body must go around.
- State what must never be crossed, climbed or passed through.
- Give each prop a start place, removal hand, strap order, movement path, placement hand and exact end place.
- Describe knee bend, hip movement, sitting movement, head turn angle and eye gaze timing.
- End with gaze direction, final body angle and camera focus target.

## 8. Approval and generation gate

Before generating, show the user:

- First and last frames.
- Right-to-left character cards with movement, height, bag, shoes and final position.
- Element, count and size inventory for every visible element.
- Size map or measurement table.
- Full exact prompt, never a summary.
- Model, duration, aspect ratio, cost and remaining balance.

Generate once. Do not regenerate a second take without explicit approval. Report credits spent and balance after every build.

## 9. Professional model-guide rules

- Put camera first: shot size, movement, direction, speed and end framing.
- Separate subject motion, camera motion, scene motion and style.
- Write one movement per sentence with a physical verb, direction, speed and body part.
- Name first-frame and last-frame roles explicitly.
- Add lighting source and direction, lens, focus target and depth of field.
- Add physics: gravity, foot contact, furniture contact, prop weight, contact shadows and occlusion.
- Use positive stability wording for Runway. Use a negative prompt field only where the model supports it.
- Check the model character limit. A full lock sheet can exceed the prompt box; split the action into shorter clips rather than summarizing away locks.

## 10. QA before delivery

Extract frames at 0 seconds, every second, and the final frame. Check:

- Person count and background count.
- Height order, clothes, shoes and prop owner.
- Door count, equal door size, top and bottom alignment.
- Window, bench, cabinet, board and clock count and position.
- Bench entry path and capacity.
- Prop end places.
- Final gaze and camera focus.
- Added or vanished elements.
- Aspect ratio, added voice, text and UI.

Any failed lock means reject the take. Name the exact failure, spent credits and remaining balance before asking for another route or spend.
