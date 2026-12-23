# Case

The 3D-printed case, windscreen mount and rear camera pod for the first prototype.

**This is an untested design.** Nobody has printed it or tried it in a car. Its sizes, clearances and strength figures are calculations. Have someone qualified check it before you use it, and read the [placement guide](../placement-guide.md) first.

## What is here

| Folder | Contents |
|---|---|
| [`print/`](print/) | One STL file for each printed part, in mm, already turned the right way up for the print bed |
| [`step/`](step/) | The same parts as STEP files for other CAD programs, plus the whole assembly. These aren't turned for printing |
| [`source/`](source/) | The editable source of the model: parts, assembly, strength tests, build steps and scenes. It is the text format of the "3D Builds" tool on claude.ai. Its calculated meshes and stress results are left out |

If you change the source, export the STL and STEP files again, so that all three match.

## Print settings

Use **ASA**. PETG will do for winter tests only, and PLA softens in a warm car. **STL files carry no settings, so set the walls and infill yourself.** The strength estimates depend on them.

| File in `print/` | Print | Walls | Infill | Supports | Size on the bed, mm |
|---|---|---|---|---|---|
| `hood.stl` | 1 | 5 | 100 % | No | 138 × 81 × 82 |
| `chassis.stl` | 1 | 4 | 30 % | No | 138 × 82 × 50 |
| `hinge_plate.stl` | 1 | 5 | 100 % | No | 100 × 64 × 21 |
| `glass_plate.stl` (windscreen plate) | 1 | 5 | 100 % | No | 126 × 62 × 9 |
| `cord_anchor.stl` | 1 | 5 | 100 % | No | 60 × 55 × 19 |
| `rear_cord_anchor.stl` | 1 | 5 | 100 % | No | 40 × 34 × 19 |
| `camera_head_print_2.stl` | 2 | 3 | 25 % | No | 42 × 26 × 41 |
| `pod_shell.stl` | 1 | 4 | 25 % | No | 56 × 50 × 30 |
| `pod_lid.stl` | 1 | 4 | 40 % | **Yes** | 50 × 46 × 7 |
| `rear_mount.stl` | 1 | 4 | 40 % | No | 121 × 50 × 50 |
| `rear_glass_plate.stl` | 1 | 5 | 50 % | No | 60 × 40 × 17 |
| `save_button.stl` | 1 | 3 | 40 % | No | 25 × 24 × 7 |
| `small_button_print_3.stl` | 3 | 3 | 40 % | No | 12 × 12 × 7 |

Keep the parts the way up that they come. Turning one changes the direction of its layers, and with it the strength. Air the room, because ASA gives off fumes.

**Look over every part before you use it.** Bend it gently and look along its layers. Don't use one with cracks, or with gaps between its layers: in most of our strength estimates, a poor print could break.

## Before you print

- Record from both cameras for an hour on the bench. If one drops out, the board has to change, and this case with it.
- Measure your own parts against the model. The camera's lens holder, the hub's spacers, the GPS cable exit and the space for fuses F2 and F3 are not confirmed.
- The case is tight around the hot parts of the power board. See [size and layout](../power-board/README.md#size-and-layout).
- The rear window mount has no strength estimate yet.
