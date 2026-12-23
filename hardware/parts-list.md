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
- 5 V car USB adapter for the 12 V socket, with a USB-A port that gives 3 A or more at 5 V and measures 5.25 V or less, see [car adapter and cable](#car-adapter-and-cable)
- USB-A to USB-C power cable rated for 3 A, no longer than the route needs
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

**Backup power: why home-made**

Decided on 23 December 2026: the home-made [power board](power-board/README.md), with two 50 F capacitors, inside the camera case. There, the unit can still save its files if a crash pulls out the cable. The ready-made boards suit that place less: they are rated only to 65 °C, their makers warn against heat, and the SCap board is too big for the [case](case/README.md). The home-made board's capacitors are rated to [85 °C at 2.5 V](https://datasheets.kyocera-avx.com/AVX-SCC-3.0V.pdf).

The ready-made boards we compared:

| | Seengreat SCap UPS Board | AQEX Stubborn Balance Zero |
|---|---|---|
| Price | [$25.78](https://seengreat.com/product/353/scap-ups-board-supercapacitor-ups-module-5v-output-5v-24v-input) from the maker, shipping not shown. €29.50 on Amazon.nl and €37.50 on Amazon.it, seen only in search results | [€68.33 with Greek tax](https://lectronz.com/products/aqex-stubborn-balance-zero-ups-hat-rpi-zero-2-wh), 1 left |
| Stores energy in | Two ordinary supercapacitors, 50 F each | One hybrid supercapacitor, 450 F or more. The shop page doesn't say which version is sold |
| Run time when new | [56 s at 1 A, 36 s at 1.5 A](https://seengreat.com/wiki/208/scap-ups-board) | 13 minutes at full load for the 450F version, on a Pi Zero 2 WH |
| Temperature in use | −40 to +65 °C. The maker also says not to use it in high temperatures | −20 to +65 °C. The [manual](https://www.aqex.eu/downloads/stubborn-balance-zero_v1.0-user_manual_en_hu.pdf) says to protect it from high temperatures and direct sunlight |
| Size | 85 × 56 mm, height not given | 65 × 30 × 21 mm plus an 11 mm header (450F), 24 mm instead of 21 mm for the larger ones. Needs the Pi **with** pins |
| Input | 5 to 24 V, USB-C or screw terminals. Keep the 5 V car adapter, because the maker lists no protection against a car's voltage spikes | 5.0 to 5.2 V through USB-C. Charges at 2 A on top of what the Pi uses, so it needs a strong adapter |
| When the engine starts | Powers the camera at once while it charges, from its [circuit diagram](https://seengreat.com/upload/file/139%20Scap%20UPS%20Board/SCap%20UPS%20Board%20V1.2.pdf). Not tested | Waits in "AUTO" mode until it holds enough charge. The manual says up to several minutes if it was deeply discharged |
| While parked | Runs itself empty, as long as the Pi stays on after it has saved its files | Cuts the power to the Pi and stays charged |
| Signals | One: 3.3 V with power, 0 V without | GPIO 23 power lost, GPIO 24 low charge, GPIO 25 tells the board to cut the power |

**Two things to know about the SCap board:**

- **If the engine stops only briefly, the Pi must not switch itself off.** This board can't start it again until it has run empty. The software has to save the files, wait, and carry on recording if power returns.
- **It protects less than the home-made design.** Its [charger chip](https://static.chipdip.ru/lib/914/DOC012914784.pdf) balances the two capacitors with only about 50 mA and charges at about 800 mA. If one capacitor failed as a short circuit, the other could go well above its 2.7 V rating (our reading of the circuit, not a test). That matters more in a case near people's faces.

**Rechargeable batteries that stand the heat**

They exist, but we found no ready-made Raspberry Pi board that uses one. Each needs its own charging circuit.

| Battery | Charging | In use | Notes |
|---|---|---|---|
| [Panasonic BK120AAWX](https://energy.panasonic.com/dam/master/pdf/en/datasheet/nickel-metal/BK120AAWX_Datasheet_EN_250601.pdf), nickel-metal hydride, AA, made for car backup | −20 to +70 °C | −40 to +105 °C possible, −30 to +60 °C recommended | Storage up to 85 °C for less than a week, 55 °C for less than a month. No shop price found |
| [Tadiran TLI-1550A](https://tadiranbat.com/wp-content/uploads/2025/02/TLI-1550A-rev-H.pdf), lithium-ion, AA | −40 to +85 °C, 50 mA at most when hot | −40 to +85 °C | 330 mAh. The maker has to approve how it is used. Priced for industry |
| Lithium titanate (LTO) | up to about [60](https://www.lifepo4-battery.com/Products/Cylindrical-battery-cell/LTO-18650-1.3AH.html) to [65 °C](https://drc.bz/wp-content/uploads/2019/07/OSN_POWER_LTO-40AH_datasheet.pdf) | the same | No better than a supercapacitor. The larger cell may be stored at up to 45 °C only |
| Ordinary lithium-ion | [0 to 45 °C](https://cdn.shopify.com/s/files/1/0613/3327/4870/files/35eDatasheet.pdf) | −10 to +60 °C | Don't use it in a hot car |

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

## Car adapter and cable

Decided on 23 December 2026: the unit takes its power from the car's 12 V socket, through a 5 V USB adapter. **Never connect the 12 V itself to the unit.** No adapter model is chosen yet.

**Adapter:**

- **3 A or more at 5 V from one USB-A port.** The unit can draw about 2.4 A while empty capacitors charge (calculation), so the common 2.4 A ports leave no margin. That rules out the [Belkin CCB001](https://www.belkin.com/au/support-article/?articleNum=316653) and the [TP-Link CP230](https://www.tp-link.com/fi/products/details/cp230.html).
- **5 V only, if you can find one.** Many fast chargers can also give 9 or 12 V. Our board never asks for that, but a faulty one could still send it and blow fuse F1.
- **A known maker,** and a snug fit that doesn't work loose.
- **Check its temperature range.** The Belkin is rated for use from 0 to 55 °C and the TP-Link only to 40 °C. A parked car can get hotter than both.

**Cable:** in the BYD Dolphin the socket is low on the centre console, under the screen ([page 8](https://bydauto.gr/wp-content/uploads/2025/02/%CE%95%CE%B3%CF%87%CE%B5%CE%B9%CF%81%CE%AF%CE%B4%CE%B9%CE%BF-%CE%BA%CE%B1%CF%84%CF%8C%CF%87%CE%BF%CF%85-BYD-DOLPHIN-%CE%B1%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-%CE%AD%CE%BA%CE%B4%CE%BF%CF%83%CE%B7-ELGR.pdf#page=9)), so the cable must climb to the windscreen. Measure the route with a string first. [Measured 2 m cables](https://www.cs.auckland.ac.nz/~pgut001/pubs/usb_cable.html) ranged from about 0.12 to 0.34 Ω, and that [changes how long the capacitors last](power-board/README.md#expected-performance).

## Test before relying on these parts

1. Both cameras recording together for an hour, through the hub, with the card reader in use. If this fails, try the [backup board](#backup-board-orange-pi-zero-2w).
2. The home-made power board, following its [bench test](power-board/README.md#bench-test). It needs an adjustable power supply with a current limit. Also measure the current of the whole unit while it records, because the running time depends on it.
3. Repeated power cuts while recording.
4. Whether the car's 12 V socket really turns off with the engine. Check after ten minutes and again after at least an hour. If it stays on, the camera will never stop. The manual of the first test car, a BYD Dolphin, says its socket works [only with the ignition on](https://bydauto.gr/wp-content/uploads/2025/02/%CE%95%CE%B3%CF%87%CE%B5%CE%B9%CF%81%CE%AF%CE%B4%CE%B9%CE%BF-%CE%BA%CE%B1%CF%84%CF%8C%CF%87%CE%BF%CF%85-BYD-DOLPHIN-%CE%B1%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-%CE%AD%CE%BA%CE%B4%CE%BF%CF%83%CE%B7-ELGR.pdf#page=167).

## Heat limit

The Pi and the camera boards are rated to 70 °C, but the camera lenses only to 60 °C in use. A car parked in summer sun can exceed both, so take the unit down on hot days until the cooling is improved.

## Considered and rejected

| Part | Reason |
|---|---|
| Power bank | Ordinary lithium batteries don't tolerate the heat behind a windscreen |
| Blue 9 to 24 V supercapacitor board from AliExpress, which looks like [this one from LC Technology](http://www.chinalctech.com/cpzx/Programmer/Power_Module/718.html) | Can't run from the 5 V car adapter, and lists no protection against a car's voltage spikes. Charges its capacitors to their full 2.7 V, with no margin. No temperature rating, and no fuse or balancing parts visible in the photos. At 90 × 56 × 26 mm, too big for the case |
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
