# Prototype parts list

Proposed parts for the first prototype. **Nothing has been bought or tested yet.** Prices and stock were checked on 22 December 2026, so check them again before ordering.

## Main parts

| Part | Choice | Qty | Price each | Stock when checked |
|---|---|---|---|---|
| Board | [Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/), the version **without pins**, because the case has only 3 mm above them | 1 | about $15 | Not checked |
| Camera | [Arducam B0200](https://www.welectron.com/Arducam-B0200-1080P-Low-Light-Wide-Angle-USB-Camera-Module-with-Microphone-for-Computer) | 2 | €63.90 including German VAT | In stock, low quantity |
| Supercapacitor power board | Home-made, see [power-board](power-board/README.md) | 1 | about €26 for the converter and two capacitors, seen only in search results; protection and small parts not priced | Capacitors often out of stock |
| USB hub | [Waveshare USB HUB HAT (B)](https://www.waveshare.com/usb-hub-hat-b.htm) | 1 | $6.99 | Not checked |
| GPS | [USB GPS receiver](https://thepihut.com/products/usb-gps-receiver-with-2m-extension-cable-compatible-with-raspberry-pi-lattepanda-jetson-nano) | 1 | about £13, seen only in a search result | Not checked |

These come to roughly €190 before shipping and small electronic parts.

## Also needed (no model chosen, not priced)

- USB microSD card reader, for the removable video card
- 2 microSD cards: one for the system, one high-endurance card for video
- 5 V car USB adapter, 3 A or more, that measures 5.25 V or less, and a short USB-A to USB-C cable rated for 3 A
- USB cable for the rear camera, up to 5 m in total including the camera's own 1 m cable
- Push button, status light and buzzer
- Acrylic foam tape for the windscreen plate and the cord anchors, such as 3M VHB 5952, and isopropyl alcohol to clean the glass
- 3 mm polyester cord and two small steel snap hooks, one cord and hook for the unit and one for the rear camera, see the [placement guide](placement-guide.md#4-the-safety-cord)
- ASA filament for the case. PETG is acceptable for winter testing, PLA is not

The hub's four ports are all used: front camera, rear camera, card reader and GPS.

## Details needed for the design

**Camera, Arducam B0200** ([datasheet](https://www.welectron.com/mediafiles/productimg/arducam/Amazon/B0200_2MP_Low_Light_USB2.0_Camera_Datasheet.pdf))

- Sony IMX291 sensor, H.264 at 1920×1080 and 30 frames per second, microphone included
- 100° diagonal view
- 300 mA maximum at 5 V
- Camera board rated −20 to +70 °C, but **its lens only to +60 °C in use** (+85 °C in storage)
- Board 38 × 38 mm, mounting holes at 28 × 28 mm and 34 × 34 mm (from the shop page)
- 1 m cable by default; 2, 3 and 5 m are listed as options

**Ready-made alternative to the power board, AQEX Stubborn Balance Zero**, [€68.33 with Greek tax](https://lectronz.com/products/aqex-stubborn-balance-zero-ups-hat-rpi-zero-2-wh), 1 left ([maker's page](https://www.aqex.eu/stubborn-balance-zero-raspberry-pi-zero-ups-hat-hybrid-supercap.html))

- Hybrid supercapacitor, −20 to +65 °C
- Input 5.0 to 5.2 V through USB-C, 2 to 3 A recommended; output 5 V, up to 3.5 A
- 65 × 30 × 21 mm plus an 11 mm header for the 450F version; 24 mm instead of 21 mm for 850F and 1100F. The shop page doesn't say which version is sold
- Claimed run time at full load on a Pi Zero 2 WH: 13 minutes for the 450F version
- Signals: GPIO 23 goes low when power is lost, GPIO 24 warns of low charge, GPIO 25 tells the board to cut the power
- "AUTO" mode waits for enough charge before starting the Pi. "ON" mode starts at once, but the maker says safety features are lost

**USB hub, Waveshare USB HUB HAT (B)** ([wiki](https://www.waveshare.com/wiki/USB_HUB_HAT_(B)))

- Connects to the back of the Pi Zero 2 W with spring pins, so no soldering
- Waveshare says the pins carry up to 3 A

**Board, Raspberry Pi Zero 2 W** ([product brief](https://datasheets.raspberrypi.com/rpizero2/raspberry-pi-zero-2-w-product-brief.pdf))

- One microSD slot and one USB data port, −20 to +70 °C

## Backup board: Orange Pi Zero 2W

Use this if both cameras can't record together on the Raspberry Pi, which is the biggest open risk. The Pi has one USB port that everything shares. This board has **four separate USB 2.0 connections**, so each camera gets its own and no hub is needed.

| | Raspberry Pi Zero 2 W (first choice) | Orange Pi Zero 2W (backup) |
|---|---|---|
| USB | 1 port, shared through the hub | 4 separate: 2 USB-C on the board, 2 more on the add-on board |
| Heat rating | −20 to +70 °C | **None found**, so it needs its own heat test |
| Memory | 512 MB | 1 to 4 GB |
| Size | 65 × 30 mm | 65 × 30 mm, but the ports are in different places |
| Linux | Supported by the maker | Maker's own images, or Armbian, where volunteers maintain it |
| Price | see above | $12.90 with 1 GB, plus $4.90 for the add-on board, at launch in 2023 |

- **Where:** [AliExpress listing](https://www.aliexpress.com/item/1005012396666845.html), which also sells the Zero 3 and 3B. Choose **Zero 2W** and include the 24-pin add-on board. The current price wasn't readable.
- **Power:** all four USB connections work only if 5 V goes in through the pins, which is how our power board does it. One needs a change to a Linux settings file ([kernel source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/arm64/boot/dts/allwinner/sun50i-h618-orangepi-zero2w.dts)).
- **Stability:** one owner had [repeated crashes](https://forum.armbian.com/topic/31654-orange-pi-zero-2w/page/2/) that seemed to stop with a stronger 5 V supply.
- **Changes needed:** the Waveshare hub is not used, and the case needs different openings.

Sources: [maker's page](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-Zero-2W.html), [launch prices](https://www.cnx-software.com/2023/09/09/orange-pi-zero-2w-raspberry-pi-zero-2w-alternative-4gb-ram/), [Armbian](https://www.armbian.com/orange-pi-zero-2w/).

## Test before relying on these parts

1. Both cameras recording together for an hour, through the hub, with the card reader in use. If this fails, try the [backup board](#backup-board-orange-pi-zero-2w).
2. The home-made power board, following its [bench test](power-board/README.md#bench-test). It now needs an adjustable power supply with a current limit.
3. Repeated power cuts while recording.
4. Whether the car's 12 V socket really turns off with the engine. Check after ten minutes and again after at least an hour. If it stays on, the camera will never stop.

## Heat limit

The Pi and the camera boards are rated to 70 °C, but the camera lenses only to 60 °C in use. A car parked in summer sun can exceed both, so take the unit down on hot days until the cooling is improved.

## Considered and rejected

| Part | Reason |
|---|---|
| Power bank | Lithium batteries don't tolerate the heat behind a windscreen |
| AQEX power board | Works, but too expensive. Kept above as a ready-made alternative |
| Supercapacitor soldered straight onto the Pi's 5 V pins | Only about 15% of its energy is usable, and the Pi gets no warning that power has gone |
| SJCAM SJ4000 as a USB camera | [720p only](https://support.sjcam.com/support/solutions/articles/9000255332-how-to-use-sjcam-action-camera-as-pc-webcam-) over USB, may need a button press at each start, contains a lithium battery |
| Raspberry Pi 4 | Rated only to 50 °C |
| Raspberry Pi 5 | No hardware video encoder, and uses more power |
| [Radxa Cubie A7S](https://www.aliexpress.com/item/1005010745254577.html) | Runs too hot. Radxa staff say it can [pass 100 °C and shut down](https://forum.radxa.com/t/extreme-throttling-introduced-on-a733/30688) in a stress test. [Rated 0 to 60 °C](https://docs.radxa.com/en/cubie/a7s) |
| [Radxa ZERO 3W](https://www.aliexpress.com/item/1005007614734251.html) | Good on paper: two separate USB ports and a 1080p60 video encoder. But [rated 0 to 50 °C](https://dl2.radxa.com/zero3/docs/hw/3w/radxa_zero_3w_product_brief.pdf), the limit that ruled out the Pi 4 |
| Orange Pi Zero 3 and 3B, same listing as the backup board | Larger than the Zero 2W: about [50 × 55 mm](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-Zero-3.html) and [56 × 89 mm](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-3B.html). No heat rating found |
| [Radxa Camera 4K](https://www.aliexpress.com/item/1005006991383002.html), IMX415 | Not USB: a [150 mm ribbon cable and uncompressed video](https://dl.radxa.com/accessories/camera-4k/radxa_camera_4k_product_brief.pdf), so it can't go at the back of the car and the board must do the compression. The best of the three Radxa cameras, worth another look if a later version needs a 4K front camera |
| [Radxa Camera 8M](https://www.aliexpress.com/item/1005006991546297.html), IMX219 | Same ribbon cable. [Narrower view, 74° against 100°](https://dl2.radxa.com/accessories/camera-8m-219/radxa_camera_8m_219_product_brief_Revision_1.0.pdf) |
| [Radxa Camera 13M](https://www.aliexpress.com/item/1005009615865020.html), IMX214 | Same ribbon cable. [Narrower view, 78°](https://dl.radxa.com/accessories/camera-13m-214/radxa_camera_13m_214_product_brief.pdf). Autofocus can hunt on a vibrating windscreen (our judgement) |
