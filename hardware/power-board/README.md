# Power board

Keeps the camera running after the engine stops, so it can finish its video files and shut down cleanly. It plugs in between a 5 V car USB adapter and the Raspberry Pi Zero 2 W.

**This is an untested design.** All times, currents and voltages below are calculations. Complete the bench test before using it in a car, and have someone qualified check the circuit.

> **Changed on 23 December 2026.** The first version could overcharge a capacitor until it burst if one part failed. This version adds a voltage limiter for each capacitor, protection against a faulty car adapter, a second capacitor fuse and three thermal cut-offs. **Don't build the first version.**

![Circuit diagram](schematic.svg)

![The cell limiter and the input protector](protection.svg)

## How it works

1. **Engine on:** 5 V goes through D1 and the converter straight to the Pi, so recording doesn't wait for the capacitors. At the same time, C1 and C2 charge slowly through R1.
2. **Engine off:** the capacitors take over through D2 with no gap. GPIO 23 drops to 0 V, which tells the Pi that power has gone.
3. **Shutdown:** the Pi saves its files, then waits. If power returns, it starts recording again. If not, the capacitors run empty and it switches off.

There is no switch that cuts the power after shutdown. It isn't needed as long as the car's socket goes dead with the engine. **If the socket stays live, the camera never stops.**

## What protects what

| If this happens | Without protection | What is meant to stop it |
|---|---|---|
| One capacitor fails as a short circuit | The other charges to about 4.7 V. It is rated for 3.0 V and could burst | Its limiter holds it at about 2.7 V. Up to about 0.5 A then flows all the time, making about 1.2 W of heat |
| The car adapter fails and passes 12 to 14 V | Both capacitors are overcharged, and R1 starts at about 39 W | Above about 6.2 V, Q3 shorts the input and F1 blows |
| The adapter fails, but gives too little current to blow F1 | Q3 heats at up to about 5 W | TF1 opens. With less than about 1 to 2 A it may stay closed, and Q3 stays hot |
| The BANK wire touches ground, or both capacitors fail | R1 heats at about 5 W, to about 150 °C or more | TF2 should open. In cool weather it may not, so the bench test checks this |
| U1, C3 or the Pi fails and draws about 3 A | Up to about 15 W of heat. F1 doesn't blow at this current | TF3 opens, if the heat is near U1 |
| A capacitor wire is pinched | About 70 A | F2 or F3 blows |

F1 to F3 and TF1 to TF3 don't reset. If one opens, find the cause before you replace it. If a limiter has ever had to work, replace both capacitors.

**A broken limiter or input protector gives no sign.** Everything seems to work until the next fault. That is why the [bench test](#bench-test) has to be repeated once a year.

## Parts

| Ref | Part | Qty | Notes |
|---|---|---|---|
| U1 | [Pololu S13V20F5](https://www.pololu.com/product/4085) converter | 1 | 5 V output from 2.8 to 22 V input, 2 A. [€18.20 with VAT](https://www.anodas.lt/en/step-up-step-down-voltage-regulator-s13v20f5-5v-2a-pololu-4085) (search result) |
| C1, C2 | 50 F, 3.0 V supercapacitor, such as [Kyocera AVX SCCV40E506SRB](https://datasheets.kyocera-avx.com/AVX-SCC-3.0V.pdf) | 2 | 18 × 40 mm. [€4.12 each](https://www.rutronik24.com/product/kyoceraavx/sccv40e506srb/11636221.html) (search result). Often out of stock |
| D1, D2, D3 | [1N5822](https://www.st.com/resource/en/datasheet/1n5821.pdf) Schottky diode, 3 A | 3 | The stripe is the side the arrow points to |
| R1 | 4.7 Ω, 10 W wirewound, such as Yageo [SQP10AJB-4R7](https://www.element14.cn/en-CN/yageo/sqp10ajb-4r7/res-4r7-5-10w-metal-oxide-axial/dp/4064140) (search result) | 1 | 48 × 9.5 × 9 mm. Gets hot while charging. Don't use a smaller one |
| R2, R3 | 220 Ω, 1 %, 0.25 W | 2 | Keep the two capacitors equally charged |
| R4, R5 | 10 kΩ, 1 %, 0.25 W | 2 | R5 was 15 kΩ in the first version |
| R6 | 220 Ω, 0.5 W | 1 | Makes sure the signal drops to zero when power goes |
| C3 | 470 µF, 16 V, 105 °C electrolytic | 1 | |
| J1 | [Pololu USB-C socket board, item 3411](https://www.pololu.com/product/3411) | 1 | $3.95. Lets the power cable unplug. Pololu gives no current rating, so check its temperature in the bench test |

**Fuses and thermal cut-offs**

| Ref | Part | Qty | Notes |
|---|---|---|---|
| F1 | 3.15 A slow fuse, 5 × 20 mm, such as [Schurter FST 0034.3122](https://www.schurter.com/en/datasheet/typ_FST_5x20.pdf), and holder | 1 | **Never fit a larger one.** Q3, TF1 and the wires rely on it |
| F2, F3 | 5 A slow fuse with wire leads, such as [Schurter SPT 0001.2511.PT](https://www.schurter.com/en/datasheet/typ_SPT_5x20_Pigtail.pdf) | 2 | One for each capacitor. Don't leave them out |
| TF1, TF2 | Thermal cut-off, opens at 129 °C, [SCHOTT SEFUSE SF129R](https://media.schott.com/api/public/content/ff224fc379ec4eb09a770a547ac50b04) | 2 | Don't use a lower temperature. In a hot car, R1 can reach about 104 °C in normal charging |
| TF3 | The same, opens at 139 °C, SF139R | 1 | Higher, because U1 is warm in normal use |

**Two cell limiters** (quantities are for both)

| Part | Qty | Notes |
|---|---|---|
| [TLV431BQ](https://www.ti.com/lit/ds/symlink/tlv431b.pdf), TO-92 | 2 | 1.24 V reference, rated to 125 °C. Not the same part as the TL431 |
| [D45H11](https://www.onsemi.com/pdf/datasheet/d44h-d.pdf) PNP transistor, TO-220 | 2 | The metal tab is live. It must not touch anything |
| 3.9 Ω, 3 W resistor | 2 | Can stay hot for months after a capacitor fails |
| 68 Ω and 1 kΩ, 0.25 W | 2 of each | |
| 12 kΩ and 10 kΩ, 1 %, 0.25 W | 2 of each | They set the limit |

**Input protector**

| Part | Qty | Notes |
|---|---|---|
| Q3: [BTA16-600CW](https://www.st.com/resource/en/datasheet/bta16.pdf) triac, TO-220 | 1 | BTA, not BTB: its metal tab is insulated |
| U4: [TL431BQ](https://www.ti.com/lit/ds/symlink/tl431.pdf), TO-92 | 1 | 2.5 V reference, rated to 125 °C |
| 15 kΩ and 10 kΩ, 1 %, 0.25 W | 1 of each | They set the trip voltage |
| 470 Ω, 0.25 W, and 22 Ω, 0.5 W | 1 of each | |
| 100 nF ceramic capacitor | 1 | Ignores the short spike when you plug in |

Both circuits follow the TL431 datasheet's own examples (figures 9-7 and 9-8), with our own resistor values.

Also needed: perfboard, a thick USB-A to USB-C cable rated for 3 A and no longer than the route needs, and a 5 V / 3 A car USB adapter, see [car adapter and cable](../parts-list.md#car-adapter-and-cable). **Measure the adapter first: it must give 5.25 V or less.** More than that wears the capacitors out in a hot car.

Any 50 F, 3.0 V capacitor of similar quality will do, but buy both from the same batch. Vishay's MAL223051008E3 is another option. **Don't use 2.7 V parts:** the limiters can let a capacitor reach about 2.8 V.

## Connections

| Join these together | Name |
|---|---|
| J1 VBUS, F1 input | |
| F1 output, TF1 | |
| TF1 other end, TF3, TF2, R4, R6, input protector VIN | VIN |
| TF3 other end, D1 plain end | |
| TF2 other end, R1 | |
| R1 other end, D3 plain end | |
| D1 stripe, D2 stripe, U1 VIN | BUS |
| D3 stripe, F2, R2, D2 plain end, limiter 1 top | BANK |
| F2 other end, C1 plus | |
| C1 minus, F3, R2 other end, R3, limiter 1 bottom, limiter 2 top | MIDDLE |
| F3 other end, C2 plus | |
| R4 other end, R5, Pi pin 16 (GPIO 23) | Signal |
| U1 VOUT, C3 plus, Pi pins 2 and 4 | 5 V out |
| J1 GND, C2 minus, R3 other end, R5 other end, R6 other end, limiter 2 bottom, input protector GND, U1 GND, C3 minus, Pi pin 6 | GND |

- **Solder F2 and F3 straight to the plus leg of each capacitor,** within about 20 mm, and sleeve them. The wire before a fuse has no protection.
- **Cut all four capacitor legs to 3 mm first,** or to 1.5 mm if the can is longer than 41 mm, or the doors of the case won't close. Mark the plus legs before you cut. That is very short to solder, and too much heat can damage the capacitor or its vent. Kyocera's [limits](https://datasheets.kyocera-avx.com/AVX-SCC-3.0V.pdf) are an iron below 350 °C, less than 4 seconds, and never touching the can. Practise on the pieces you cut off.
- **Hold TF1 against Q3's tab, TF2 against R1 and TF3 against U1,** each with a high-temperature clip or sleeve that touches no lead. Put D1 close to TF3. When you solder a cut-off, grip its lead with pliers between the joint and its body, or the heat can open it.
- **Check the pin order of every transistor and reference** in the datasheet of the maker you bought from.
- Use wire of at least 0.75 mm² for J1, VIN, BUS, BANK, MIDDLE, 5 V out and GND.
- Don't connect the Pi's own USB power socket at the same time.

## Expected performance

Calculated for a 5.0 V input, 85 % converter efficiency and a pessimistic diode voltage drop. The load is an estimate: 5.3 W (about 1.1 A) with everything running, 2.3 W with the cameras stopped. A Pi Zero 2 W on its own has been measured at [about 0.12 A idle, with peaks of about 0.62 A](https://www.cnx-software.com/2021/12/09/raspberry-pi-zero-2-w-power-consumption/) when it works hard, and each camera takes [up to 0.3 A](https://www.welectron.com/mediafiles/productimg/arducam/Amazon/B0200_2MP_Low_Light_USB2.0_Camera_Datasheet.pdf). If the whole unit takes only 0.6 A, the running time with everything on is about 36 s when new and 22 s in the worst case.

| | New | Worst case: 10 % low and 30 % aged |
|---|---|---|
| Running time, everything on | 19 s | 12 s |
| Running time, cameras stopped after 5 s | 42 s | 24 s |
| Charging from empty to 4.0 V | 3 min 45 s | 2 min 20 s |

- **At 4.0 V** there are about 8 seconds with everything on, or 16 seconds if the cameras stop after 5 (new capacitors).
- **A long, thin cable shortens this.** Every cable loses some voltage, so the capacitors charge less. For an adapter that gives 5.0 V, with the cameras stopped after 5 s (calculation, with [cable resistances measured by someone else](https://www.cs.auckland.ac.nz/~pgut001/pubs/usb_cable.html)):

  | Cable | Voltage at the board while recording | New | Worst case |
  |---|---|---|---|
  | None (the figures above) | 5.0 V | 42 s | 24 s |
  | Good 2 m cable, 0.13 Ω | 4.8 V | 35 s | 20 s |
  | Poor 2 m cable, 0.34 Ω | 4.5 V | 23 s | 12 s |

- **Short trips:** the capacitors empty while the car is parked, so there is little or no protection for the first few minutes of a drive. A power cut then can lose the last seconds of video.
- **Smaller capacitors don't last long enough.** C1 and C2 are in series, so two of 50 F already act as one of 25 F. Two of 25 F would give about 17 s when new and 7 s in the worst case, with the cameras stopped after 5 s (calculation).
- **More time:** two 100 F, 3.0 V capacitors double the running time and the charging time. They also hold twice the energy if something goes wrong, and the case doesn't fit them.

**Protection levels,** with the tolerances of the parts:

| | Lowest | Expected | Highest |
|---|---|---|---|
| Capacitor limit | 2.66 V | 2.73 V | 2.82 V |
| Input trip voltage | 6.05 V | 6.2 V | 6.5 V |

In hard frost, with the weakest transistor the datasheet allows, a limiter could let its capacitor reach about 2.9 V, or 3.2 V if the adapter is faulty too.

## What the software must do

1. GPIO 23 low for 3 to 5 seconds means the engine is off. Ignore shorter dips.
2. Finish both video files, stop the cameras, unmount the video card and make the system storage read-only.
3. **Don't run `poweroff`.** A halted Pi would stay off if the engine started again before the capacitors were empty. Wait instead, and reboot if GPIO 23 goes high.
4. Check regularly how long the capacitors last, and warn the driver if it is too short. That can be the first sign of a failed capacitor, limiter or cut-off.

## Size and layout

The board is **61 × 48 mm** of perfboard. The 3D model shows where each part and both screw holes go. Follow it closely, because it keeps the hot parts away from the plastic:

| Part | Nearest printed plastic in the model | Target |
|---|---|---|
| R1 | 10.1 mm | 10 mm |
| 3.9 Ω resistors | 10.7 and 12.0 mm | 10 mm |
| Q3 | 10.1 mm | 10 mm |
| Both D45H11 | 5.0 and 9.2 mm | 5 mm |
| U1 | 5.1 mm | 5 mm |
| D1 | 6.0 mm | 5 mm |

- **There is almost no spare room.** Measure these distances again on your own board before you close the case.
- Lift R1 and both 3.9 Ω resistors 4 mm above the board.
- Insulate the back of the button board too. The live tabs of the two D45H11 are only 4.6 mm from it.
- The space for F2 and F3 is a guess, 6.5 × 22 mm each. Check it against your fuses.

## Bench test

Work on a surface that can't burn, wear eye protection, and keep the Pi disconnected until step 11. You need a multimeter, a thermometer probe, an adjustable power supply with a current limit, a 5 Ω, 10 W resistor and a spare 470 µF, 16 V capacitor.

**Repeat steps 1 to 7 once a year, after a crash, and whenever the running time gets shorter.** ⚠️ **First [discharge](#discharging-the-capacitors) C1 and C2 and disconnect them. A test wire across a charged capacitor carries about 50 A and can burn you.**

**Without C1 and C2**

1. Check for short circuits. Check the direction of C3, the three diodes, the transistors and the references.
2. Set the supply to 5.0 V, limited to 1.2 A, and connect it. U1 must give 4.9 to 5.1 V, and the signal wire about 2.5 V.
3. Switch off. Put the spare 470 µF capacitor from BANK (plus) to GND, so that the limiters stay steady.
4. **Limiter 1:** join MIDDLE to GND with a test wire and switch on. BANK must stay between 2.65 and 2.85 V for 10 minutes.
5. **Limiter 2:** switch off, move the wire so that it joins BANK to MIDDLE, and switch on. MIDDLE must stay between 2.65 and 2.85 V for 10 minutes. The 3.9 Ω resistors get hot.
6. **Input protector:** switch off and **remove the test wire.** Limit the supply to 1 A and turn it up slowly from 5 V. Between 6.0 and 6.6 V, the voltage must suddenly fall to about 1 V. **Don't go above 6.7 V.** The signal wire must never go above 3.3 V. Switch off at once, which also resets it.
7. **R1's cut-off:** join BANK to GND with the test wire. Set 5.0 V and 1.2 A, switch on, and stay with it for 30 minutes. **R1 gets hot enough to burn you and to melt plastic.** TF2 should open. If it does, fit a new one. If it doesn't, write down R1's temperature, the temperature 10 mm away from it, and the temperature 4 mm away from D3. The last two must stay well below your filament's softening temperature, even with 55 °C added for a hot car. Switch off, let it cool, and remove the wire and the spare capacitor.

**If any of these fails, don't fit C1 and C2.**

**With C1 and C2**

8. Check their direction, then connect 5 V. Watch each one while it charges. Neither may go above 2.85 V.
9. Put the 5 Ω resistor on the output, about 1 A. Unplug the input. The output must stay near 5 V, and the signal must drop below 0.5 V.
10. Discharge both capacitors, as described below.
11. Connect the Pi and repeat with both cameras recording. Measure the real load and running time. Then repeat with the car adapter and the cable you will use in the car, and measure the voltage at J1 once the capacitors are charged. It should stay between 4.8 and 5.25 V.
12. Let the capacitors run empty and watch the output. If it switches on and off repeatedly at the end, the design needs a voltage cut-off.
13. Unplug and reconnect the power at random moments, at least 50 times. The Pi must always return to recording.
14. After 10 minutes of charging and full load, measure R1, D1, U1 and the USB-C socket with the probe. **Don't feel them with your fingers.** The socket and its plug must not be hot.
15. **In the closed case:** discharge the capacitors, close the case, and record for an hour indoors with the probe beside the plastic nearest R1. Note how much warmer than the room it gets, and add that to 80 °C, about the hottest a parked car gets inside. The result must stay well below your filament's softening temperature.

**Not covered by this test:** a real 12 V fault with F1 blowing, and TF1 and TF3 opening. Those values come from datasheets only.

## Safety

### Discharging the capacitors

**Do this before you close the case, and again every time you open it.** They still hold about 3 V when everything looks dead.

1. Unplug the power and wait until every light is off.
2. Hold the 5 Ω, 10 W resistor between BANK and GND for about 10 minutes.
3. Measure **each capacitor on its own two legs,** not after its fuse. Both must be below 0.1 V.
4. If one isn't, hold the resistor across that capacitor's own legs until it is. A blown fuse can leave a capacitor fully charged while BANK reads zero.

### Other rules

- **Never short the capacitors.** They can deliver well over 100 A for a moment, enough to melt a tool or burn you. Take off rings and watches.
- **Keep R1, both 3.9 Ω resistors and Q3 at least 10 mm from plastic,** and D1, U1 and both D45H11 at least 5 mm. These distances are our judgement, so step 15 checks them.
- **D3 sits only about 4 mm from plastic.** It stays cool in normal use. If both capacitors fail as short circuits, it can run about 32 °C hotter than the air around it, from about 0.4 W and the 80 °C/W in its [datasheet](https://www.st.com/resource/en/datasheet/1n5821.pdf). Step 7 creates that fault, so measure D3 there.
- **Insulate the whole board** before it goes into the case. The two D45H11 tabs must not touch each other.
- **Use a good car adapter.** The input protector is a last resort. Don't connect this board to 12 V.
- **If a capacitor bulges, leaks, smells or smokes,** disconnect the power and don't touch it. If its liquid gets on your skin, wash well with soap and water. If it gets in your eyes, rinse and get medical help at once.

## Can the capacitors burst?

Yes, if they are badly overheated or overcharged. In [one university study](https://ora.ox.ac.uk/objects/uuid:cc45ddb4-9c28-4ce6-953e-5d6790bebac7/files/sr781wj56s), 13 capacitors of 25 F and 3 V were abused on purpose. Some were heated until their surface passed about 125 to 150 °C, and others were charged at 4.2 A with no voltage limit. More than half burst, because their safety vents didn't release the gas in time. Smaller capacitors are therefore no substitute for the protection on this board.

In the [maker's own tests](https://www.kyocera-avx.com/docs/techinfo/PulseSupercapacitors/Safety-of-Acetonitrile-Based-Supercapacitors.pdf), a charged capacitor didn't swell or vent when it was short-circuited, and one pierced by a nail simply stopped working.

The case has an outlet that is meant to lead the gas towards the windscreen, away from people. It hasn't been tried with real gas. See [the gas outlet](../case/README.md#the-gas-outlet), and check where the vent is on your own capacitors before you print.

## Heat

The Kyocera capacitors are rated to 65 °C at 3.0 V and 85 °C at 2.5 V. In normal use they run at about 2.4 to 2.5 V each, and are mostly empty while parked, which suits the higher limit. After a fault, a limiter holds the good one at up to 2.8 V, which is too much for a very hot car. That is one more reason for the [monthly check](../placement-guide.md#7-while-you-use-it).

Their limits fall from 3.0 V to 2.5 V between those two temperatures, which is about 2.6 V at 80 °C. An adapter that gives 5.5 V would exceed that, so measure yours.

The temperature limit of the Pololu converter was not checked.
