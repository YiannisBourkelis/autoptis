# AGENTS.md

Guidance for AI coding agents working in this repository. People should start with [README.md](README.md).

## Project

Autoptis is an open source dashcam built from scratch, both hardware and software. The name is Greek (*αυτόπτης*, "eyewitness"). Write it **Autoptis** in text and `autoptis` in identifiers, package names and paths.

## Current state

Early planning. There is no code yet, and nothing to build, test or lint. Proposed parts are in [hardware/parts-list.md](hardware/parts-list.md), an untested power board design is in [hardware/power-board/](hardware/power-board/README.md), an untested 3D-printed case is in [hardware/case/](hardware/case/README.md), and the airbag and mounting precautions are in [hardware/placement-guide.md](hardware/placement-guide.md).

Decided for the first prototype:

- One windscreen unit in a 3D-printed case, holding both cameras. The rear camera must be removable, so it can go at the back of the car on a long USB cable
- Two USB cameras, 1080p
- Linux
- The software is written in Rust. Work on it starts when the owner has the hardware
- Power may only be present while the engine is on, so a supercapacitor must carry every shutdown
- The supercapacitor board is the home-made one in `hardware/power-board/`, with two 50 F capacitors. It goes inside the camera case, so that the unit can still save its files if a crash pulls out the cable
- 10-minute loop by default
- In the Dolphin, the unit goes on the windscreen for tests while parked only, and comes off before the car is driven. BYD's Greek manual says not to put accessories there, see [car manuals](car-manuals/README.md#pages-that-matter-for-autoptis). Driving with it needs BYD's written confirmation first
- GPS for the correct date and time
- Must work without internet
- The first test car is a BYD Dolphin, 2024 model sold in Greece, left-hand drive
- Power comes from the car's 12 V socket (the cigarette lighter socket), through a 5 V USB adapter plugged into it. The power board takes 5 V only. Never take power from the box behind the mirror, see the [placement guide](hardware/placement-guide.md#5-the-cables)

These are **not decided yet**. Ask the owner instead of assuming an answer:

- Board
- Camera model
- Linux distribution
- Final feature list, target price and target user

When one is decided, record it here and remove it from this list. When the first build, test or lint command exists, add it here with the exact command to run.

## Layout

| Path | Contents | Licence |
|---|---|---|
| `hardware/` | Electronics, enclosure and parts list | CERN-OHL-S-2.0 (`hardware/LICENSE`) |
| `software/` | Code that runs on the camera, and companion tools | MIT (`LICENSE`) |
| `car-manuals/` | An index of the test cars' manuals. The PDFs are the car makers' copyright: Git ignores them, so never force them in | The PDFs aren't ours. The index is MIT (`LICENSE`) |
| Everything else | Project documentation and configuration | MIT (`LICENSE`) |

Keep hardware design files in `hardware/` and code in `software/`, because the folder decides which licence applies. If a file doesn't clearly belong to one side, such as gateware, ask before adding it.

## Licensing rules

- Don't edit the text of either licence file.
- Before adding a third-party library, schematic, footprint, 3D model or code snippet, check that its licence is compatible with the folder it goes in. Keep its copyright notices, and tell the owner what you added and under which licence.
- Don't copy GPL or other copyleft code into `software/`. If a copyleft component is needed, raise it with the owner first.
- Don't add vendor SDKs, datasheets or binary blobs unless their terms allow redistribution. Link to them instead.

## This repository is public

- Never commit passwords, API keys, signing keys, Wi-Fi credentials or `.env` files.
- Never commit real dashcam footage, GPS tracks, licence plates or faces. Use synthetic test data.
- Ask the owner before adding supplier quotes, pricing or other business information.

## Working here

- Keep changes small and limited to what was asked.
- Commit, push or open pull requests only when asked.
- Write commit subjects as short imperative sentences, for example "Add the camera sensor comparison".
- Update the README in the folder you change when its description is no longer accurate.
- Never state a part number, electrical rating, pinout or price from memory. Check it against the datasheet or supplier page and link the source.
- Say clearly what you tested and what you didn't, especially for anything that needs real hardware.
