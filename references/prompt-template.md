# Professional Video Prompt Template

Fill every field before writing the final prompt. Do not generate if any required field is empty.

## 1. Input frames

- First frame file:
- Last frame file:
- First frame size and aspect ratio:
- Last frame size and aspect ratio:
- Output size and aspect ratio:
- Same canvas geometry: yes / no
- If no, approved crop, pad or outpaint plan:
- Reference-only images and their exact role:
- Player UI, timeline, border or watermark removed: yes / no

## 2. Count lock

- Total people in first frame:
- Main characters:
- Background people:
- Total people in last frame:
- People entering:
- People leaving:
- Count equation:
- Forbidden extra people:

## 3. Character cards, right to left

Repeat for every character. Name characters by position in the approved frame, from right to left. Keep the same name in every frame.

### Character R, rightmost character

- Name:
- Start position x/y:
- Apparent width and height in frame:
- Height order compared with other characters:
- Age and body build:
- Hair colour, length, style and hairline:
- Face visible or hidden:
- Head angle in degrees:
- Body angle in degrees relative to camera:
- Shoulder direction:
- Hip direction:
- Feet direction and stance:
- Gaze direction:
- Arm and hand position:
- Posture:
- Clothing type, colours, fit and details:
- Backpack or prop colour, pattern and size:
- Backpack or prop start place:
- Backpack or prop end place:
- Shoes type and colour:
- Walking path:
- Turning direction:
- Entry side or corner:
- Seat or final position:
- Final gaze:
- Final action:
- Forbidden changes:

### Character M, middle character

- Name:
- Start position x/y:
- Apparent width and height in frame:
- Height order compared with other characters:
- Age and body build:
- Hair colour, length, style and hairline:
- Face visible or hidden:
- Head angle in degrees:
- Body angle in degrees relative to camera:
- Shoulder direction:
- Hip direction:
- Feet direction and stance:
- Gaze direction:
- Arm and hand position:
- Posture:
- Clothing type, colours, fit and details:
- Backpack or prop colour, pattern and size:
- Backpack or prop start place:
- Backpack or prop end place:
- Shoes type and colour:
- Walking path:
- Turning direction:
- Entry side or corner:
- Seat or final position:
- Final gaze:
- Final action:
- Forbidden changes:

### Character L, leftmost character

- Name:
- Start position x/y:
- Apparent width and height in frame:
- Height order compared with other characters:
- Age and body build:
- Hair colour, length, style and hairline:
- Face visible or hidden:
- Head angle in degrees:
- Body angle in degrees relative to camera:
- Shoulder direction:
- Hip direction:
- Feet direction and stance:
- Gaze direction:
- Arm and hand position:
- Posture:
- Clothing type, colours, fit and details:
- Backpack or prop colour, pattern and size:
- Backpack or prop start place:
- Backpack or prop end place:
- Shoes type and colour:
- Walking path:
- Turning direction:
- Entry side or corner:
- Seat or final position:
- Final gaze:
- Final action:
- Forbidden changes:

## 4. Environment element inventory

Measure every visible element on a normalized 0-1000 canvas. Include doors, windows, trees, walls, floor, ceiling, lights, benches, desks, chairs, board, clock, cabinet, books, radiator, curtains, plants, bottles, trash bin and background objects.

| Element | Count | x_min | y_min | x_max | y_max | Frame width % | Frame height % | Centre x/y % | Estimated real size | Place in room | Colour/material | Must not change |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| Door 1 |  |  |  |  |  |  |  |  |  |  |
| Door 2 |  |  |  |  |  |  |  |  |  |  |
| Window group 1 |  |  |  |  |  |  |  |  |  |  |
| Window group 2 |  |  |  |  |  |  |  |  |  |  |
| Trees outside |  |  |  |  |  |  |  |  |  |  |
| Bench 1 |  |  |  |  |  |  |  |  |  |  |
| Bench 2 |  |  |  |  |  |  |  |  |  |  |
| Desk 1 |  |  |  |  |  |  |  |  |  |  |
| Clock |  |  |  |  |  |  |  |  |  |  |
| Board |  |  |  |  |  |  |  |  |  |  |
| Cabinet/bookcase |  |  |  |  |  |  |  |  |  |  |
| Radiator |  |  |  |  |  |  |  |  |  |  |
| Floor |  |  |  |  |  |  |  |  |  |  |
| Walls |  |  |  |  |  |  |  |  |  |  |
| Ceiling/lights |  |  |  |  |  |  |  |  |  |  |  |  |
| Corridor width/height/length |  |  |  |  |  |  |  |  |  |  |  |  |
| Classroom width/height/depth |  |  |  |  |  |  |  |  |  |  |  |  |
| Curtains |  |  |  |  |  |  |  |  |  |  |  |  |
| Plants |  |  |  |  |  |  |  |  |  |  |  |  |
| Books |  |  |  |  |  |  |  |  |  |  |  |  |
| Trash bin |  |  |  |  |  |  |  |  |  |  |  |  |

## 5. Relative size lock

- Doors equal in real height and width: yes / no
- Door top alignment:
- Door bottom alignment:
- Character height order:
- Backpack size compared with character torso:
- Bench length and seat height compared with characters:
- Clock diameter compared with board:
- Window height compared with wall:
- Elements that must never grow, shrink, stretch or morph:

## 6. Action timeline

One clip, one main action. Split the clip if the action list is too long.

- 0-1s:
- 1-2s:
- 2-3s:
- 3-4s:
- 4-5s:
- Final second:
- Character R path:
- Character M path:
- Character L path:
- Exact number of steps for each character:
- Which foot starts:
- Step length and walking speed:
- Every turn, direction and angle in degrees:
- Every pause and pause duration:
- Hand used to remove backpack:
- Shoulder the backpack strap leaves first:
- Backpack movement path in the air:
- Hand or hands used to place backpack:
- Exact backpack placement movement:
- Knee bend, hip movement and sitting movement:
- Head turn direction, angle and timing:
- Eye gaze movement:
- Final body angle and posture:
- Objects that must not be crossed, climbed or passed through:
- Exact end positions:
- Exact final gaze:

## 7. Camera lock

- Start camera position:
- Camera height:
- Camera movement:
- Camera direction:
- End framing:
- Focus target at start:
- Focus target at end:
- Cut allowed: no
- Zoom allowed:
- Shake allowed: no

## 8. Exclusions

- No extra person:
- No disappearing person:
- No extra door:
- No extra window:
- No extra bench or desk:
- No added object:
- No morphing:
- No size change:
- No colour change:
- No text, UI or watermark:
- No generated voice:
- No music:

## 9. Audio

- Generated speech allowed: no / yes
- Environment sounds allowed:
- Narration added later: yes / no
- Music added later: yes / no

## 10. Final prompt assembly order

1. Format and duration.
2. Exact first and last frame roles.
3. Count lock.
4. Character cards, right to left.
5. Environment inventory and size lock.
6. Relative size lock.
7. Action timeline.
8. Camera lock.
9. Exact end state and final gaze.
10. Exclusions and audio.

## 11. Approval gate

- First frame shown:
- Last frame shown:
- Character cards complete:
- Every element measured:
- Full prompt shown, not summarized:
- Model:
- Duration:
- Aspect ratio:
- Cost:
- Balance before:
- User approval:

## 12. QA after generation

- Frame at 0s checked:
- Every second checked:
- Final frame checked:
- Person count correct:
- Character heights and order correct:
- Bags and shoes correct:
- Doors equal and unchanged:
- Windows and trees unchanged:
- Benches and desks unchanged:
- Clock position, shape and time correct:
- Final gaze correct:
- Camera focus correct:
- No added or vanished element:
- Credits spent:
- Balance after:
- Accept or reject:

## 13. Forbidden actions, dedicated section

Write this section separately. Do not hide it inside the action description.

- Extra person, duplicate person, missing person:
- Extra or missing hand, arm, leg, foot, finger or head:
- Sudden appearing object:
- Sudden disappearing object:
- Morphing, teleporting or melting:
- Passing through bench, desk, door, wall or person:
- Climbing over bench or desk:
- Floating, sliding feet or walking without foot contact:
- Backpack teleporting, changing owner or changing place:
- Door, window, bench, cabinet, board or clock resizing:
- Clock changing shape or time:
- Clothing, hair, shoe or backpack colour changing:
- Text, UI, watermark or logo appearing:
- Generated speech or music:
- Model-specific negative prompt field:
- Positive stability wording for models that reject negative phrasing:

## 14. Professional prompt additions from model guides

- Camera first: shot size, camera movement, direction, speed, end framing.
- Subject motion, camera motion, scene motion and style are separate.
- One movement per sentence.
- First frame and last frame roles are named explicitly.
- Lighting source, direction and quality.
- Lens, focus target and depth of field.
- Temporal beats by second.
- Physics: gravity, foot contact, furniture contact, prop weight, contact shadows and occlusion.
- Positive phrasing for Runway; negative prompt field only where the model supports it.
- Model character limit checked before generation.
- Full lock sheet for approval and QA; model-ready prompt compressed without dropping count, identity, path, end state or forbidden actions.
