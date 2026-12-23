# Car manuals

Manuals of the cars Autoptis is tested in, one folder for each model.

**The PDF files are not on GitHub.** They are the car makers' copyright, and BYD's manuals say that no part may be copied without its written consent. Git ignores them, so they stay on the owner's computer. This page lists where each one comes from, so that anyone can download it from the maker.

## BYD Dolphin

The first test car, a 2024 model sold in Greece, left-hand drive. The files go in `byd-dolphin/`. All were downloaded on 23 December 2026 from BYD's own sites.

| File | What it is | Source |
|---|---|---|
| `owners-manual-greek-v2-2024-08.pdf` | Owner's manual, Greek, left-hand drive, second edition (August 2024), 220 pages | [BYD Greece](https://bydauto.gr/wp-content/uploads/2025/02/%CE%95%CE%B3%CF%87%CE%B5%CE%B9%CF%81%CE%AF%CE%B4%CE%B9%CE%BF-%CE%BA%CE%B1%CF%84%CF%8C%CF%87%CE%BF%CF%85-BYD-DOLPHIN-%CE%B1%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-%CE%AD%CE%BA%CE%B4%CE%BF%CF%83%CE%B7-ELGR.pdf) |
| `owners-manual-greek-v1-2023-12.pdf` | The same, first edition (December 2023), 224 pages | [BYD Greece](https://bydauto.gr/wp-content/uploads/2024/11/BYD-DOLPHIN-%CE%95%CE%93%CE%A7%CE%95%CE%99%CE%A1%CE%99%CE%94%CE%99%CE%9F-%CE%9A%CE%91%CE%A4%CE%9F%CE%A7%CE%9F%CE%A5-%CE%91%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-ELGR.pdf) |
| `rescue-sheet-greek-2023-09.pdf` | Rescue sheet for the fire service, 4 pages. **Shows where the airbags, the high-voltage parts and the 12 V battery are** | [BYD Greece](https://bydauto.gr/wp-content/uploads/2024/11/BYD-DOLPHIN-%CE%A6%CF%8D%CE%BB%CE%BB%CE%BF-%CE%B4%CE%B9%CE%AC%CF%83%CF%89%CF%83%CE%B7%CF%82-%CE%91%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-ELGR.pdf) |
| `quick-guide-greek-2024-03.pdf` | Quick guide, Greek, left-hand drive, 24 pages | [BYD Greece](https://bydauto.gr/wp-content/uploads/2024/12/BYD-DOLPHIN-%CE%93%CE%A1%CE%97%CE%93%CE%9F%CE%A1%CE%9F%CE%A3-%CE%9F%CE%94%CE%97%CE%93%CE%9F%CE%A3-%CE%91%CF%81%CE%B9%CF%83%CF%84%CE%B5%CF%81%CE%BF%CF%84%CE%AF%CE%BC%CE%BF%CE%BD%CE%B7-ELGR.pdf) |
| `service-intervals-greek-2024.pdf` | Service intervals for the Atto 3, Dolphin, Seal and Seal U, 1 page | [BYD Greece](https://bydauto.gr/wp-content/uploads/2024/12/Atto3DolphinSealSeal-U-%CE%94%CE%B9%CE%B1%CF%83%CF%84%CE%AE%CE%BC%CE%B1%CF%84%CE%B1-Service.pdf) |
| `owners-manual-english-right-hand-drive-2023-12.pdf` | Owner's manual, English, **right-hand drive**, so its drawings are mirrored | [BYD Ireland](https://www.bydauto.ie/assets/1/owners/owners-manuals/byd-dolphin-owners-manual-right-hand-drive-en.pdf) |

**Which Greek edition fits the car?** Check the last page of the printed manual that came with it. The page numbers below are for the second edition.

### Pages that matter for Autoptis

| Subject | What it says | Page number in the manual | Page in the PDF |
|---|---|---|---|
| Windscreen | Don't put accessories where the curtain airbags open, **nor on the windscreen**, the pillars or the roof lining (*"ούτε επίσης στο παρμπρίζ"*) | 20 | 21 |
| Wiring | Any change to the wiring may make the airbags open by mistake, or not open in a crash | 21 | 22 |
| 12 V socket | Works only with the ignition on. 10 A and 120 W at most | 166 | 167 |
| Where the socket is | Number 10 in the dashboard drawing | 8 | 9 |

The two editions say the same about these subjects.

### Where the airbags are

The rescue sheet draws airbags in the steering wheel, in the dashboard in front of the passenger, between the front seats, and along both side edges of the roof. It draws none across the windscreen. **It doesn't show how far they open,** so it doesn't answer whether something may be stuck to the windscreen. Only BYD can.

Until BYD confirms it, the unit goes on this car's windscreen **for tests while parked only.** Take it off before you drive.

### Workshop manual

**Not here.** BYD gives its repair information through [its portal for Europe](https://eurmi.byd.com/home), only to registered repair businesses whose identity it has checked. For a wiring diagram, ask a BYD dealer or a registered workshop. Don't add copies from other sites: they may be unlawful, or for a different version of the car.

## Adding another car

1. Make a folder with the maker and model, such as `car-manuals/maker-model/`.
2. Download the PDFs from the maker's own site, for the right country, year and side of the steering wheel.
3. Add a section here with the source links, and the pages on airbags, the windscreen, wiring and the 12 V socket.
