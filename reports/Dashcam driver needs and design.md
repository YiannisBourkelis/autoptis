# Build a recorder that proves it works

Drivers want an appliance: it starts with the car, records everything, survives heat, stays out of sight, and gives up a normal video file on the one day they need it. **The complaint repeated most is not poor picture quality. It is a missing clip**, usually because the camera had stopped earlier and nobody noticed. So the most important feature to add to your list is proof of recording: the device checks that both video files are really growing on the card, and sounds a repeating alarm when they are not. Of your 12 requirements, three hold as written, six need a change, and three conflict with something else: encryption with playing the card anywhere, a long loop with data protection guidance, and audio with Greek criminal law. The recommended version one is a shaded recorder box away from the windscreen, two USB cameras that compress their own video, a power controller wired to the car battery and the ignition, a supercapacitor (a small energy store that handles heat better than a battery) instead of a power bank, and a removable video card separate from the system storage. Its picture will be weaker than a good commercial camera; its advantages are honest alarms, open files, no account and optional encryption. **Nothing here has been tested on hardware**, and the first test should be two cameras recording at once on one small board.

**How to read the claims.** A linked statement comes from a source that was read for the notes. *Search extract* means only a search result was seen, so trust it less. *Calculation* and *estimate* are arithmetic or approximations, not measurements. *Judgement* is a design opinion. Forum evidence shows which problems repeat, not how often cameras fail.

## Drivers forgive average video, not missing video

"Many" below means five or more independent threads or communities, and "several" means two to four. People post when something breaks, enthusiasts are over-represented, and Reddit could not be read at all.

| What drivers report | Strength of evidence | What it means for Autoptis |
|---|---|---|
| The clip was missing when it mattered. One camera had [stopped two months before the accident](https://dashcamtalk.com/forum/threads/had-an-accident-and-checked-the-footage-turned-out-that-the-camera-stopped-recording-2-months-ago.47303) | Many (10+ threads, 2016 to 2026) | Reliability comes before every other feature |
| The camera failed silently. "[A blinking red light... does not guarantee that it's actually recording](https://dashcamtalk.com/forum/posts/32872/)" | Many | Check the files, not the process or the power light |
| Memory cards fail or corrupt, though [some owners report no trouble](https://news.ycombinator.com/item?id=42203967) | Many, with real disagreement | Good card, health checks, clear warning |
| Heat kills batteries. "[5 Nextbases and all the batteries have gone kaput](https://www.pistonheads.com/gassing/topic.asp?h=0&f=153&t=2066432)" | Many, supported by temperature measurements | No lithium battery in the hot area |
| Phone apps and Wi-Fi disconnect, or [cannot connect at all](https://dashcamtalk.com/forum/posts/613225/) | Many | Keep card removal as the dependable route |
| [Forced login and internet](https://dashcamtalk.com/forum/threads/v3-41-blues.48579/) to see your own video | Many | No account, ever |
| Too many beeps, but people still want errors: "[turn off voice notifications EXCEPT for error notifications](https://dashcamtalk.com/forum/posts/462461/)" | Many | Quiet when healthy, loud when failing |
| Number plates unreadable at night or in motion | Many, supported by tests | Promise "best effort" only |
| Impact sensors [lock files at random until the card is full](https://dashcamtalk.com/forum/threads/g1w-keeps-locking-files.19337/) | Several | Limit the space for locked clips |
| A wrong clock made the loop [delete the wrong files](https://dashcamtalk.com/forum/threads/huge-gaps-of-missing-video-weeks.34921/) | Many, but mostly 2017 to 2019 | Delete by sequence number, not by date |

**What they like** is just as consistent. Many want a "[fit and forget item](https://www.pistonheads.com/gassing/topic.asp?h=0&f=153&t=2066432)", a capacitor instead of a battery, a discreet look, operation without internet, and a removable card: "[I usually just pop the card out and read it directly](https://tildes.net/~tech/1oz3/what_dashcam_do_you_use)". Several want the [electronics off the windscreen](https://dashcamtalk.com/forum/posts/450393/), a [rear camera](https://www.ozbargain.com.au/node/866081), and a [save button that keeps more than 30 seconds](https://dashcamtalk.com/forum/posts/490625/). When the clip exists, it works: one $100 camera [defeated a fake witness statement](https://www.ozbargain.com.au/node/866081).

**What they don't use** is driver-assistance alerts such as lane-departure warnings. Experienced owners commonly say they [turn them off](https://dashcamtalk.com/forum/posts/538822/), although a few like them. There are no usage statistics. Screens, speed stamps and parking mode divide opinion.

**Testers and owners seem to disagree, but they measure different things.** Picture quality is 50% of the score at the Swiss motoring club [TCS](https://www.tcs.ch/mam/Digital-Media/PDF/Booklets/dashcams-2025-testresultate-im-uberblick.pdf) and 70% at the Australian consumer group [CHOICE](https://www.choice.com.au/transport/cars/accessories/articles/how-we-test-dashboard-cameras). Our reading is that testers judge a new camera over a short period, while owners live with it for years. Build for the owner first, then work on night video, where [only 3 of 18 tested cameras gave sharp footage](https://www.test.de/Dashcams-im-Test-Viele-schwaecheln-bei-Dunkelheit-6263647-0/). Price and sensor name don't guarantee success: a $279 camera with a premium sensor [failed most plate tests](https://www.thesmarthomehookup.com/best-dash-cams-of-2026-16-cameras-tested-head-to-head/), and exposure settings mattered more.

**Be realistic about picture quality.** The current market norm is a 4K front camera. The Viofo A229 Pro stores its front video at [57 megabits per second](https://dashcamtalk.com/viofo-a229-pro/). A 1080p camera at 10 megabits has about a quarter of the pixels and under a fifth of the data (calculation). That should be enough to show what happened, but not enough to promise plates at night (judgement).

## Three requirements hold, six change, three conflict

The verdicts are judgement based on the linked evidence.

| # | You asked for | Verdict | Why, and what changes |
|---|---|---|---|
| 1 | Start when the engine starts | **Met with a change** | Follow the ignition-switched wire, not the engine. Battery voltage is unreliable because modern alternators can run [below 12.5 V while driving](https://www.victronenergy.com/media/pg/Orion-Tr_Smart_DC-DC_Charger_-_Isolated/en/automatic-engine-shutdown-detection.html). Recording with the ignition on and the engine off is harmless; stopping while driving is not |
| 2 | Stop and shut down when the engine stops | **Met with a change** | Wait 5 to 10 seconds first, because power can dip when the engine starts. Also add a way to wake the device while parked, or requirement 12 cannot work |
| 3 | Graceful shutdown, no corruption | **Met as asked, not yet proven** | Permanent battery power gives time to close files. A supercapacitor covers sudden loss. Only a power-cut test can confirm it |
| 4 | Linux | **Met as asked** | Cameras that compress their own video also avoid special vendor drivers (see the board section) |
| 5 | Easy playback by removing the card | **Met with a change** | The video card must be separate from the system storage. iPhone accepts a card with [only a single data partition](https://support.apple.com/en-lk/guide/iphone/external-storage-devices-iph95baac91f/16.0/ios) |
| 6 | Optional encryption against thieves | **Conflicts with 5** | An encrypted file cannot also play in any phone or PC. Make it optional and off by default |
| 7 | Loop recording | **Conflicts with data protection guidance** | Technically simple. The problem is length: regulators object to continuous recording. Use a short default loop with automatic saving of events |
| 8 | Two USB cameras attached to the device | **Met with a change** | Use USB, but place the cameras on cables. A rear-facing camera at the windscreen films your passengers, and the electronics would sit in the hottest place |
| 9 | Audio with the video | **Conflicts with Greek law** | Fit a microphone but keep it off by default. Add a short voice-note button |
| 10 | Small power bank or supercapacitor | **Power bank: no. Supercapacitor: yes** | Your concern about heat is correct. One Anker power bank is rated only to [35 °C in use](https://lp.ankerjapan.com/hubfs/aoos/manual/A1681Safety.pdf) |
| 11 | No internet needed | **Met as asked** | The device then needs its own battery-backed clock |
| 12 | Phone viewing without an app | **Met with a change** | It works through the phone's browser over the device's own Wi-Fi. The user must join by hand and accept a "no internet" message |

**Must-haves missing from your list:** proof of recording with an alarm, automatic event saving with a space limit, a save button, a clock that stays correct, a heat cut-off, protection against draining the car battery, a unique Wi-Fi password, and a one-press stop.

## Eight conflicts, and how version one settles them

### Card format: exFAT for video, ext4 for the system

A filesystem is the way files are organised on a card. exFAT opens on Windows, Mac, iPhone and most Android phones. ext4, the usual Linux choice, opens on none of them without extra tools. Android's own code mounts [only FAT and exFAT](https://android.googlesource.com/platform/system/vold/+/refs/heads/main/model/PublicVolume.cpp) on removable cards.

ext4 has a journal, a log that repairs its structure after a power cut. exFAT [has none in its basic form](https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification). But ext4's advantage is smaller than it looks: a file being written [can still end up cut short](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-003610-WP-3-Making%20a%20more%20resilient%20file%20system.pdf), and neither format can prevent [damage inside the card itself](https://www.cactus-tech.com/wp-content/uploads/2019/03/CTWP005-WriteAbort-v3.pdf).

**Decision:** use both, on separate storage. The Linux system sits on internal storage that is read-only in normal use, with a small ext4 area for settings and logs. The removable card holds one exFAT partition with recordings only. Four things protect it: the supercapacitor, one-minute files, a crash-safe video format, and a check each time the card is mounted. No source gives a corruption rate for this combination, so test 4 below decides whether it is good enough.

### Encryption: one choice for the whole device, not a compromise per file

The same file cannot be open to everybody and closed to a thief. Leave encryption **off by default** and state the cost during set-up: "With this on, the card will not play directly in a phone or computer."

When it is on, use public-key encryption for each file. Think of an open padlock: the camera can lock a file but has no key to open it. The device therefore starts without a PIN, and a thief who takes the whole camera gets no readable video from finished files. File sizes, times and the number of recordings stay visible. The open [age format](https://raw.githubusercontent.com/C2SP/C2SP/main/age.md) fits because it encrypts in small chunks and allows several keys. Disk encryption such as LUKS is weaker here, because the key must be stored in the camera or typed at every start.

Playback then works in two ways. On a phone, you type your passphrase into the camera's web page, and the camera decrypts and streams normal video. It can also keep the current trip's keys in memory while it has power, so recent clips open without the passphrase. On a computer, you use a small tool. An encrypted card put directly into an iPhone will not play. **If you lose both the passphrase and the printed recovery sheet, the video is gone.** Tesla has [encrypted clips by default since May 2026](https://www.notateslaapp.com/news/4225/tesla-enables-dashcam-clip-encryption-in-update-202620), but viewing them outside the car needs a Tesla login. An offline design avoids that.

### Loop length: short by default, long by informed choice

Several drivers want a full day or more on the card. The Greek regulator's published position objects to [continuous operation and sound recording](https://www.dpa.gr/sites/default/files/2019-09/ANNUAL_2016_V3.0_WEB_VIEW.PDF), but adds that the balance could change if the device records only around an accident. Germany's highest civil court treated a [recording of about four hours](https://mi.uni-wuppertal.de/fileadmin/Abteilung/MT/news/BGH-Dashcamurteil_15.5.2018.pdf) as permanent recording, and pointed to short, overwritten, event-based storage as the better design.

**Decision:** a default loop of about **10 minutes**, with automatic saving of events. This loses less than it seems to. Recording stops with the ignition, so the last 10 minutes before you park stay on the card until you drive again. The weak case is damage you discover several trips later. For that, offer a longer loop as a clear choice, limited to 24 hours of recording, and delete unlocked files after 72 hours when the clock is known to be right. The deletion order still follows sequence numbers. The 72-hour figure comes from [EU guidance](https://edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201903_video_devices_en_0.pdf), which asks for stronger reasons beyond that point. The 10-minute and 24-hour figures are judgement. Whether a 10-minute buffer satisfies the Greek regulator is **untested**.

A short loop also changes the role of the impact sensor. With a long loop, many drivers sensibly switch it off. With a short one, it is what saves the evidence. One-minute files make this simple: lock the file before the event, the file during it and the file after it. Unless power is lost, that gives at least one full minute on each side, as [one UK police force asks](https://operationsnap.devon-cornwall.police.uk), and about three minutes in total, a length [accepted in one Austrian case](https://dsb.gv.at/faqs/foto-video). When the space for locked clips is full, the oldest sensor clips go first and button-saved clips go last.

### Audio: off, with a voice-note button for plates

Drivers give good reasons for audio. The common advice is to [read the plate aloud](https://www.ozbargain.com.au/node/866081). But Greek Penal Code article 370A punishes recording your own conversation with someone [without their express consent](https://mindigital.gr/wp-content/uploads/2022/12/nomos_5002_2022.pdf), with up to ten years in prison, and using such a recording carries the same maximum.

**Decision:** three audio modes. *Off* is the default. *Voice note* records about 20 seconds after a button press, so you can speak a plate number. *Always on* needs a deliberate choice and a warning about consent. Store sound as a separate track so a clip can be exported without it, and show clearly whether audio is on, because one driver read a plate aloud and [later found the sound was off](https://dashcamtalk.com/forum/threads/what-would-your-ideal-dashcam-be.37810/). A driver dictating alone is not a conversation, but passengers may be heard. That reading is ours and needs a lawyer.

You suggested a camera microphone or a board microphone. Use a separate one near the driver, with a physical off switch. A switch is easier to trust than a software setting, and camera sound would add load to the shared USB connection (judgement).

### Board: copy HALPI2's power circuit, not its computer

A video encoder is the hardware that compresses video. H.264 is the common compressed format that nearly every device plays. HALPI2 is an open hardware board built around the Raspberry Pi Compute Module 5 (a small plug-in computer), whose chip family [has no H.264 encoder](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-010033-WP-1-H.264%20encoding%20performance%20on%20Raspberry%20Pi%205_series%20computers.pdf). Its processor would have to do the work, using about 68% of its capacity for two streams at the better quality setting (calculation). The Pi Zero 2 W has an encoder rated for [a single 1080p stream](https://datasheets.raspberrypi.com/rpizero2/raspberry-pi-zero-2-w-product-brief.pdf), so it should not be expected to compress two. Its driver also exists [only in Raspberry Pi's own version of Linux](https://github.com/raspberrypi/linux/tree/HEAD/drivers/staging/vc04_services).

**This stops mattering if the cameras do the compression.** Some USB cameras output H.264 directly, and the board only copies the data to the card. Neither board then needs an encoder. HALPI2 is useful for something else: its [power section](https://docs.hatlabs.fi/halpi2/technical-reference/hardware/) handles car voltage, a supercapacitor bank and controlled shutdown, and its [CERN-OHL-S licence](https://raw.githubusercontent.com/hatlabs/HALPI2-hardware/main/README.md) matches your `hardware/` folder. Three details must change. It is rated only to 60 °C, it waits for its capacitors to charge before starting, which would delay recording by 7 to 19 seconds (calculation), and its documentation mentions no ignition input.

### Camera position: attached by cable, not to the box

"Attached at first" is fine on the desk, where heat and view don't matter. In the car, separate them. An Arizona study measured dashboards up to [85 °C](https://pmc.ncbi.nlm.nih.gov/articles/PMC6204985), and a Florida study measured cabin air of about [66 °C](https://publications.energyresearch.ucf.edu/wp-content/uploads/2018/06/FSEC-PF-160-89.pdf). A small camera on the glass and a box low in the shade avoids direct sun on the electronics, blocks less of the driver's view, and hides the recorder from thieves. It does not avoid hot cabin air, so the box must still survive about 70 °C.

### Shutdown versus phone viewing

If the device switches off with the ignition, a parked driver cannot look at a clip on the phone. **Decision:** a Wi-Fi button wakes the device without recording, and it switches off after 10 idle minutes or when the car battery is low. This is another reason to connect it to permanent battery power.

### Two storage devices versus one card slot

This conflict appeared only when the notes were compared, and was checked against the datasheets for this report. The Pi Zero 2 W has [one microSD slot and one USB port](https://datasheets.raspberrypi.com/rpizero2/raspberry-pi-zero-2-w-product-brief.pdf). The larger Compute Module 4 offers its card interface [only on versions without built-in storage](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf). On either board, the simplest arrangement is to keep the system in the normal slot or built-in storage, and connect the removable video card through a **USB card reader**. That reader shares the USB connection with both cameras, so it must be part of the first test.

## Version one: reliability first, extras later

| Feature | Group | Reason |
|---|---|---|
| Start and stop with the ignition | Must | Your requirement, and the most basic driver expectation |
| Supercapacitor for sudden power loss | Must | Crashes, blown fuses and unplugging give no warning |
| Front and rear 1080p, 30 frames per second, as separate files | Must | One failed camera must not stop the other |
| One-minute, crash-safe H.264 MP4 files | Must | A power cut costs seconds, and the files play everywhere |
| Separate system storage and removable exFAT video card | Must | The only layout found that suits iPhone, Android, Windows and Mac |
| Proof-of-recording check with repeating alarm | Must | Answers the most repeated complaint |
| Loop by sequence number, with a chosen length | Must | A wrong clock must never delete the wrong video |
| Automatic event lock, limited to 20 to 30% of the card | Must | Saves evidence without filling the card |
| Save button | Must | [Some impact sensors never triggered in tests](https://www.which.co.uk/reviews/dash-cams/article/how-to-buy-the-best-dash-cam-aGsJg2n9WYFK) |
| Battery-backed clock | Must | Correct time supports evidence, and there is no internet |
| Heat sensor, warning and safe cut-off | Must | Hot cabins reach the limits of these parts |
| Low-battery cut-off, 1 mA or less when parked | Must | The device must never stop the car from starting |
| Audio off by default, voice-note button, optional full audio | Must | Meets your request with the least legal risk |
| Optional per-file encryption with recovery sheet | Must | Your requirement; the first item to move to 1.1 if time is short |
| Browser viewing over button-activated Wi-Fi | Must | Your requirement; no app and no account |
| One-press "stop recording" | Must | Needed for privacy and for countries with strict rules |
| GPS for time, position and speed in a side file | Should | Corrects the clock and supports a claim, but a clock chip is enough to start |
| Second copy of locked clips on internal storage | Should | Helps if [police take the only card](https://singletrackworld.com/forum/topic/serious-rta-accident-evidence/) or it fails |
| Fingerprint (SHA-256 hash) of each locked file | Should | A cheap way to show a file was not changed; no source requires it |
| Trim and download a clip on the phone | Should | Smaller files are easier to send |
| Joining home Wi-Fi | Should, in 1.1 | Avoids the phone's "no internet" problem |
| Parking mode | Later | Drains the battery, needs a fast wake-up, and has the highest privacy risk |
| Better front sensor, 4K or HDR | Later | Needs a stronger board and creates more heat |
| Blurring faces and plates | Later | Needed only for publishing |
| Cabin camera | Later or never | Films passengers |
| Cloud, mobile data, driver-assistance alerts | Later or never | Against the offline goal, and commonly switched off |

## Recommended architecture for version one

```text
 Windscreen                         Low in the cabin, in the shade
 +---------------+   USB cable     +------------------------------------+
 | Front camera  |-----------------| Recorder box                       |
 +---------------+                 |  - Linux board and powered USB hub |
 Rear window                       |  - internal system storage         |
 +---------------+   USB, max 5 m  |  - removable video card (exFAT)    |
 | Rear camera   |-----------------|  - clock, motion and heat sensors  |
 +---------------+                 |  - power controller                |
 Near the driver                   |  - supercapacitor bank             |
 +---------------+   thin cable    |                                    |
 | Light, buzzer,|-----------------|                                    |
 | buttons, mic  |                 +-----+-----------+----------+-------+
 +---------------+                       |           |          |
                                      battery     ignition    ground
                                      (power)     (signal)
```

### Power

Use three wires: permanent battery power, an ignition-switched wire used only as a signal, and ground. A small always-on microcontroller (a tiny, simple computer) makes the power decisions, so a frozen Linux system cannot drain the car.

| Situation | What the controller does |
|---|---|
| Ignition on | Powers the board at once |
| Ignition off for 5 to 10 seconds | Asks Linux to shut down, then cuts power when it confirms |
| No confirmation after 60 seconds | Cuts power anyway |
| Ignition returns during shutdown | Lets it finish, then starts again |
| Battery power disappears | Runs a fast shutdown on the supercapacitor |
| Battery below about 12.0 V while parked | Cuts power |

These times and voltages are starting values to adjust, not sourced figures. If battery power disappears while the ignition is on, treat it as a possible crash and lock the last files (judgement). In one 2022 crash the [electrical supply was cut and nothing was saved](https://dashcamtalk.com/forum/posts/580473/).

**A supercapacitor** stores a small amount of energy and tolerates heat better than a battery. A common lithium cell is limited to [60 °C in use and 45 °C when charging](https://cdn.shopify.com/s/files/1/0613/3327/4870/files/35eDatasheet.pdf). One automotive supercapacitor is rated to [85 °C, but only at 2.3 V instead of its normal 2.7 V](https://datasheets.kyocera-avx.com/SCCU25B256SRBQ.pdf).

That limit corrects one figure in the notes, which charge four 2.7 V cells to 10.0 V in total. For 85 °C the total should be **9.2 V**. Four 50-farad cells (farads measure storage size) at 9.2 V still give about 36 seconds at 7.5 W when new, and about 25 seconds after losing 30% of their capacity (calculation, assuming 80% efficiency). The target is 20 seconds. An exact 50-farad part with this heat rating still has to be chosen. The expected load is roughly 5.3 W for a fully busy Pi Zero 2 W and two cameras, before the hub and card reader (estimate).

One question stays open. Draining the capacitors while parked makes them last longer, but refilling them takes about 18 seconds at 2.5 A (calculation). During that time they cannot cover the voltage dip when the engine starts. Draining them only partly is the likely answer, and test 9 should check it.

The 12 V input also needs a fuse, protection against reversed wires, a surge clamp (a part that absorbs voltage spikes), and a voltage converter rated for 60 V or more. Without protection in the car itself, spikes can reach [65 to 87 V](https://www.ti.com/lit/pdf/snva681).

### Board, cameras and storage

| Part | Recommendation | Main reason | Main risk |
|---|---|---|---|
| Board for the prototype | Raspberry Pi Zero 2 W, [$15](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) | Low power, low heat, enough for copying video | 512 MB of memory, one USB port, and a 70 °C limit that hot cabin air can reach |
| Board if the prototype fails on heat or USB | Compute Module 4 | [Rated to 85 °C](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf), and can take an extra USB controller | Current full price not found; needs a carrier board, the base it plugs into |
| Cameras | Two USB modules with H.264 output, such as the [Arducam UB020202](https://cdn.shopify.com/s/files/1/0176/3274/files/UB020202_IMX291_160_UVC_Camera_Datasheet.pdf) | 1080p at 30 frames, −20 to +70 °C, cable up to 5 m, microphone included | Its 160° lens is wider than ideal, no HDR (balancing very bright and dark areas) is stated, and its price was not found |
| USB hub | Powered separately | Two cameras can draw 600 mA (calculation); a Pi Zero port gives [500 mA](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) | One more part that can fail |
| Video card | High-endurance or industrial microSD. One Kingston industrial model lists [power-loss protection and 85 °C](https://www.kingston.com/datasheets/SDCIT2_en.pdf) | Made for constant writing | Price not collected |

**The USB trap.** Each camera reserves part of the USB connection when it starts. Two cameras can reserve so much that [the second refuses to start](https://www.github.com/mainsail-crew/crowsnest/issues/109), even if the real data is small. The usual Linux fix [works only for uncompressed video](https://raw.githubusercontent.com/torvalds/linux/master/drivers/media/usb/uvc/uvc_video.c), so it will not help here. This is the largest technical risk in the design.

If the cameras offered only MJPEG (each frame stored as a separate picture), the board would have to decode and compress everything again. That needs a stronger, hotter board.

### Video format and start-up time

Record **H.264 video in MP4 files of one minute**. A normal MP4 writes its index at the end, so a power cut can make the [whole file nearly impossible to recover](https://obsproject.com/blog/obs-studio-hybrid-mp4). A fragmented MP4 is written in small complete pieces, so only the last piece is lost. In a small local test done for the notes, not a published source, a fragmented file cut at 60% still played on a Mac, while the normal MP4 did not open. FFmpeg can [write fragments and convert the file to a normal MP4 when it closes](https://ffmpeg.org/ffmpeg-formats.html). Encrypted files should stay fragmented until export.

At 10 megabits per second for each camera, both together use 9 GB per hour, so a 10-minute loop needs 1.5 GB and a 24-hour loop 216 GB (calculation). Time, position and speed go in a side file, because drawing them on the picture means compressing the video again.

Aim for the first recorded frame about **5 seconds** after power-on. This is an estimate that combines measurements from two different boards, and it needs a trimmed Linux image. A standard system took [about 12 seconds](https://kittenlabs.de/blog/2024/09/01/extreme-pi-boot-optimization/) on the Zero 2 W before any recording software could start. User-timed commercial cameras took [9 to 24 seconds](https://dashcamtalk.com/forum/posts/604267).

### Encryption, phone access and clock

**Encryption:** every finished piece of video passes through one "seal" step from the first version of the code, even when encryption is off. Adding or delaying encryption is then a small change. The key pair is created on the device with a generated passphrase of five or more words, not a short PIN, and event data and thumbnails are encrypted too.

**Phone:** press the Wi-Fi button, scan one QR code to join, and scan a second to open the page at a fixed numeric address. iPhone [stays on a network without internet](https://developer.apple.com/forums/thread/660216) if the user joined by hand, but may leave when the screen locks. Android [asks whether to switch to mobile data](https://consumer.huawei.com/en/support/content/en-us00664064), and the user must choose to stay. Don't imitate a hotel login page; Apple calls that "[generally a bad idea](https://developer.apple.com/forums/thread/734344)" for such devices.

**Wi-Fi security:** keep it off until requested, switch it off after 10 idle minutes, and generate a unique password on first start. In one study, [14 of 15 brands used identical default passwords](https://i.blackhat.com/Asia-25/Asia-25-Chen-Drive-Thru-Car-Hacking-wp.pdf). The Zero 2 W has only 2.4 GHz Wi-Fi, so measure the download speed. If a later board uses 5 GHz, EU rules for road vehicles allow only [5150 to 5250 MHz at 40 mW](https://docdb.cept.org/download/4500).

**Clock:** use a separate clock chip with a coin cell rated for heat. A BR2032 cell is rated to [85 °C](https://energy.panasonic.com/dam/master/pdf/en/datasheet/lithium/BR2032_Datasheet_EN.pdf). The suggested chip, the DS3231SN, would drift about 9 seconds a month at worst (calculation; its temperature grade is from a search extract). GPS or the phone page can correct it.

### Alerts

A hidden box needs a small control piece near the driver, with a light, a buzzer and buttons. One short tone at start means both cameras are writing. A steady light means they still are. A fault gives a blinking light and a sound that repeats, and the fault sound ignores any volume setting. The light must follow **verified file growth on the card**, not the state of the program. A watchdog, a timer that restarts a frozen system, should be fed only while new frames from both cameras reach the card. When the device gets too hot, it switches off Wi-Fi first, then stops cleanly with a warning.

## Test the USB cameras before designing anything

Test 1 comes first because it is the cheapest test that can kill the design. Test 2 costs even less, but failing it would only change how files are finished, so run it while the parts are in the post. The pass limits are judgement.

| # | Test | Cost | Pass | If it fails |
|---|---|---|---|---|
| 1 | **Two cameras at once.** Buy one H.264 camera and check how much USB capacity it reserves. Then add the second. Run both with the hub and USB card reader on a Pi Zero 2 W for one hour, and repeat 20 cold starts | About $95 to $120 for board and cameras (calculation: the $15 board plus two similar cameras at [$39.99](https://www.arducam.com/?p=98779) or [$52.10](https://www.globalsources.com/product/imx323-camera-module_1210527825f.htm) each, both prices from search extracts); hub, reader and cards extra | Both start every time, no lost frames, low processor load | Try lower camera settings, then a board with separate USB controllers |
| 2 | **Playback.** Put normal and fragmented MP4 files on a Linux-formatted exFAT card. Open them on iPhone, Android, Windows and Mac, and from a local web page, two videos at once | Almost free | Everything plays and seeks | Convert on closing, or send a smaller preview |
| 3 | **Night picture.** Drive the same route with these cameras and a borrowed commercial dash cam | Low if borrowed | You accept the result | Choose another camera before designing a case |
| 4 | **Power cuts.** Cut power at least 200 times while recording to exFAT | Low; may destroy cards | All closed files play and only seconds are lost | Another card, then reconsider ext4 and give up easy card reading |
| 5 | **Timing and power.** Measure start-up time, shutdown time and power use | Low | First frame in about 5 s, shutdown well under 20 s | Trim the system, or resize the supercapacitor |
| 6 | **Phone connection.** Join, lock, unlock, seek and save on a current iPhone and two or three Android brands | Low | A person who has never seen it succeeds without help | Improve the instructions; move home Wi-Fi earlier |
| 7 | **Encryption.** Encrypt both streams live, then cut the power in the middle of a file | Free | No lost frames, and the part before the cut can be recovered | Shorter files, or move encryption to 1.1 |
| 8 | **Heat.** Leave the unpowered device at 80 °C for three hours, the [method CHOICE uses](https://www.choice.com.au/transport/cars/accessories/articles/how-we-test-dashboard-cameras), then start it. Then run it at 70 °C | Medium; needs a proper heat chamber | It starts, records and closes files | Compute Module 4, or a different position |
| 9 | **Car power on the bench.** Simulate engine-start dips, stop-start, spikes and reversed wires | Medium to high | No restart and no damage | Redesign the input before it goes near a car |
| 10 | **Event sensor.** Tune it on real roads and with simulated impacts | Low | Potholes don't lock files; hard braking does | Adjust, and rely on the save button |

A supercapacitor board such as the [Geekworm UPS Scap](https://wiki.geekworm.com/UPS_Scap_5V5A) can help with test 5. It is sold for the Pi 5, so check that it fits first. It has no documented protection against car voltage spikes, so **do not connect it directly to a car**. A real summer temperature log at the windscreen and at the box position must wait for hot weather, so use the heat chamber until then.

## Eleven decisions only you can make

| Decision | Recommendation | What the other choice means |
|---|---|---|
| Default loop length | 10 minutes, with a longer option | A long default pleases more drivers but is harder to defend legally |
| Camera position | On cables, box in the shade | One windscreen unit is simpler to install, but hotter and it films the cabin |
| Is 1080p with modest night video acceptable for version one? | Yes, if test 3 satisfies you | A better sensor means a stronger, hotter and more expensive board |
| Is the extra cost of a second storage device acceptable? | Yes | One shared card fails on iPhone, and removing it removes the system |
| Is "the card won't play directly" acceptable when encryption is on? | Yes, because no design avoids it | Otherwise drop encryption |
| Roadside access when encrypted | Allow the current trip without a passphrase while the device has power; keep crash clips encrypted | Always asking is safer but slower; unencrypted crash clips are easy to hand over, but a thief can watch them |
| Is permanent loss after a forgotten passphrase acceptable? | Yes, with a printed recovery sheet | Any "reset" that recovers video also helps a thief |
| Audio options | Off, voice note, and always-on with a warning | Leaving out always-on lowers the legal risk further |
| Installation | Wired to the fuse box | A 12 V plug is easier, but some sockets [stay live](https://ownersmanual.kia.com/full_webhelp/CV1/2023/en_US/topics/t00353.html) or cut power without warning |
| Personal project, published design, or product for sale | Publish the design first | Selling units brings CE, vehicle and cybersecurity duties |
| Copyleft components such as FFmpeg, exFAT tools and `hostapd` | Run them as separate programs, after a licence check | Your repository rules require your approval; the licences were not checked |

## Legal points for Greece and the EU

This is design input, not legal advice.

**No Greek law was found that bans or clearly permits dash cams, and the position is unclear.** The regulator's specific statements are from [2014](http://www.dpa.gr/sites/default/files/2020-12/ANNUAL_2014_V2.0_WEB_VIEW.PDF) and 2016, under a law that has since been repealed; nothing specific to dash cams was found after the GDPR. The EU's top court has held that a fixed home camera which also films public space is [not purely private use](http://publications.europa.eu/resource/celex/62013CJ0212). EU guidance says a dash cam should not be [constantly recording traffic and people near the road](https://edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201903_video_devices_en_0.pdf), and that unneeded functions such as audio should be absent or off.

**Privacy may also decide whether the video is useful.** The Greek Constitution [prohibits using evidence](https://www.hellenicparliament.gr/UserFiles/f3c70a23-7696-49db-9148-f24dce6a27c8/001-156%20aggliko.pdf) acquired in breach of its privacy and personal data articles. Germany's highest civil court [accepted dash cam video despite a data protection breach](https://mi.uni-wuppertal.de/fileadmin/Abteilung/MT/news/BGH-Dashcamurteil_15.5.2018.pdf); Greek courts may not. Press reports say Greek courts have [accepted footage in some cases](https://www.topontiki.gr/2026/11/02/dash-cam-stin-ellada-ine-paranomes-i-epitreponte-i-kameres-sto-parmpriz-tou-aftokinitou-ti-lei-o-nomos/), but they name none.

**The saving method matters abroad.** Austria's regulator favours [automatic saving, short clips, overwriting and encryption](https://dsb.gv.at/faqs/foto-video), and is suspicious of designs that depend on a manual button. That is why automatic saving comes first here and the button second. Luxembourg is [also restrictive](https://cnpd.public.lu/fr/dossiers-thematiques/surveillance/dashcams.html). The German motoring club ADAC says [not to use one in Portugal, Belgium or Switzerland](https://www.adac.de/verkehr/recht/verkehrsvorschriften-deutschland/dashcam/), although other sources disagree. The one-press stop covers these trips.

**The Greek Highway Code affects the mount.** [Law 5209/2025](https://www.nrso.ntua.gr/wp-content/uploads/%CE%9A%CE%9F%CE%9A_NEW.pdf) bans objects at the windscreen that restrict the driver's view. It allows filming with a device while driving only if the device sits in a special position. Use a small fixed camera high behind the mirror, no live picture while driving, and no cables across airbags.

**Selling changes everything.** Commercial supply brings [radio equipment rules](http://publications.europa.eu/resource/celex/32014L0053), [vehicle interference rules](http://publications.europa.eu/resource/celex/42017X0260) and the [Cyber Resilience Act](http://publications.europa.eu/resource/celex/32024R2847), which applies fully from 11 December 2027. Free open source software that its maker does not monetise is largely outside that act. How it treats open hardware files was not checked. A device built only for yourself is not clearly exempt from the radio rules either, so use a ready-certified radio module.

**Ask a Greek data protection lawyer three questions:** what buffer length is acceptable, whether voice notes and passenger consent work under article 370A, and whether such video is admissible as evidence.

## What the evidence cannot tell us

**No hardware result exists.** No published measurement was found for two USB cameras with a USB card reader on a Pi Zero 2 W, the full system's start-up or shutdown time, live encryption speed on that board, or exFAT under repeated power cuts.

**The heat data has a hole.** No study was found that measured air at the top of a windscreen or in the places where a recorder box would sit. The camera on the glass may exceed its 70 °C rating, and moving the box does not help it.

**Failure rates are unknown.** No neutral statistics were found for cards, capacitors, brands or theft. The forum evidence has no Reddit content, and the section on home-built Linux cameras is the thinnest.

**Some facts were not fully read.** Many web pages were read through an automated summariser. Camera prices, some Android behaviour, the clock chip's grade and several Wi-Fi details come from search extracts. Check each part against its datasheet before buying in quantity.

**Some topics were not researched:** locking USB connectors, vibration standards, surge-clamp selection, fuse-tap ratings, waste-electronics and product-liability rules, and Greek retail prices. Apple's best explanation of iPhone Wi-Fi behaviour dates from 2020 and needs checking on current versions.

## Conclusion

The research moves the difficult part of the project. Whether one small board can record two USB cameras is a question that a cheap test can answer. Being sure that they were recorded, on a hot day and after a power cut, is the harder problem. No mature open source dash cam with two USB cameras was found, and those practical failures are where most hobby versions stop. That is the space Autoptis can fill, and it does not require beating a commercial camera on picture quality.

Buy one H.264 camera, a Pi Zero 2 W, a powered hub and a card reader, and run the first two tests. Don't choose a case, a supercapacitor or a circuit board until both cameras start reliably every time. While the parts are in the post, settle the loop length and the camera position, because those two decisions change the design most.
