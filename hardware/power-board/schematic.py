"""Draws schematic.svg and protection.svg for the Autoptis prototype power board.

Needs the schemdraw and matplotlib packages. Run: python3 schematic.py [output folder]
"""
import os
import sys
import schemdraw
import schemdraw.elements as e

schemdraw.config(fontsize=11, lw=1.6)
OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def box(name, text, size=(2.4, 1.9)):
    """A block with one pin at the top (plus) and one at the bottom (minus)."""
    return e.Ic(pins=[e.IcPin(name="", anchorname="P", side="top", slot="1/1"),
                      e.IcPin(name="", anchorname="N", side="bottom", slot="1/1")],
                size=size).right().label(text, loc="center")


def main():
    with schemdraw.Drawing(show=False) as d:
        gy = -12.0
        # Input, fuse, thermal cut-off and direct path to the converter
        d += e.Dot(open=True).at((-1.2, 0)).label("5 V IN\n(USB-C socket J1)", loc="left")
        d += e.Fuse().right().length(2.4).label("F1  3.15 A")
        d += e.Fuse().right().length(2.6).label("TF1  129 °C\n(on Q3)")
        d += (vin := e.Dot())
        d += e.Label().at((4.25, 0.35)).label("VIN")
        d += e.Line().right().length(3.0)
        d += (hr := e.Dot())
        d += e.Line().right().length(2.6)
        d += (sg := e.Dot())
        d += e.Line().right().length(2.6)
        d += (chg := e.Dot())
        d += e.Line().right().length(1.6)
        d += e.Fuse().right().length(2.8).label("TF3  139 °C\n(on U1)")
        d += e.Schottky().right().length(3).label("D1  1N5822")
        d += (bus := e.Dot())
        d += e.Label().at((bus.center[0] + 0.1, 0.35)).label("BUS")
        d += e.Line().right().length(1.5)
        d += (u1 := e.Ic(pins=[e.IcPin(name="VIN", side="left", slot="1/1"),
                               e.IcPin(name="VOUT", side="right", slot="1/1"),
                               e.IcPin(name="GND", side="bottom", slot="1/1")],
                         size=(3.2, 2)).anchor("VIN").label("U1\nPololu S13V20F5", loc="top"))
        d += e.Line().at(u1.VOUT).right().length(1.2)
        d += (out := e.Dot())
        d += e.Line().right().length(1.5)
        d += (pi := e.Dot(open=True).label("5 V to Pi\n(pins 2 and 4)", loc="right"))

        # Common ground rail
        gx = pi.center[0]
        d += e.Line().at((-1.2, gy)).to((gx, gy))
        d += e.Dot(open=True).at((-1.2, gy)).label("GND IN", loc="left")
        d += e.Dot(open=True).at((gx, gy)).label("GND to Pi\n(pin 6)", loc="right")
        d += e.Line().at(u1.GND).toy(gy)
        d += e.Dot()
        d += e.Capacitor(polar=True).at(out.center).down().toy(gy).label("C3\n470 µF\n16 V", loc="bottom")
        d += e.Dot()

        # Input protector
        d += e.Line().at(vin.center).down().length(4.4)
        d += (ovp := box("OVP", "Input\nprotector\n(Q3, U4)", (2.6, 2.2)).anchor("P"))
        d += e.Line().at(ovp.N).down().toy(gy)
        d += e.Dot()

        # Bleed resistor and power-present signal
        d += e.Resistor().at(hr.center).down().toy(gy).label("R6\n220 Ω\n0.5 W", loc="top")
        d += e.Dot()
        d += e.Resistor().at(sg.center).down().length(5.2).label("R4\n10 kΩ", loc="top")
        d += (mid := e.Dot())
        d += e.Resistor().down().toy(gy).label("R5\n10 kΩ", loc="top")
        d += e.Dot()
        d += e.Line().at(mid.center).right().length(0.7)
        d += e.Dot(open=True).label("GPIO 23\n(pin 16)", loc="bottom")

        # Charging path
        d += e.Fuse().at(chg.center).down().length(1.9).label("TF2  129 °C\n(on R1)", loc="bottom")
        d += e.Resistor().down().length(1.9).label("R1  4.7 Ω\n10 W", loc="bottom")
        d += e.Schottky().down().length(1.6).label("D3\n1N5822", loc="bottom")
        d += (bank := e.Dot())
        by = bank.center[1]
        d += e.Label().at((bank.center[0] - 0.75, by + 0.05)).label("BANK")

        # Cells, each with its own fuse at the plus terminal
        my = by - 3.6
        d += e.Fuse().at(bank.center).down().length(1.6).label("F2  5 A", loc="top")
        d += e.Capacitor(polar=True).down().toy(my).label("C1\n50 F", loc="top")
        d += (m0 := e.Dot())
        d += e.Fuse().down().length(1.5).label("F3  5 A", loc="top")
        d += e.Capacitor(polar=True).down().toy(gy).label("C2\n50 F", loc="top")
        d += e.Dot()

        # Balancing resistors and limiters
        x1 = bank.center[0] + 2.4
        x2 = bank.center[0] + 5.6
        d += e.Line().at(bank.center).to((x1, by))
        d += e.Dot()
        d += e.Line().to((x2, by))
        d += (b2 := e.Dot())
        d += e.Line().at(m0.center).to((x1, my))
        d += e.Dot()
        d += e.Line().to((x2, my))
        d += e.Dot()
        d += e.Label().at((bank.center[0] - 1.0, my + 0.05)).label("MIDDLE")
        d += e.Resistor().at((x1, by)).down().toy(my).label("R2\n220 Ω", loc="bottom")
        d += e.Resistor().at((x1, my)).down().toy(gy).label("R3\n220 Ω", loc="bottom")
        d += e.Dot()
        for top, bot, n in ((by, my, 1), (my, gy, 2)):
            d += e.Line().at((x2, top)).down().length(0.35)
            d += (lim := box("L", f"Limiter {n}\n2.7 V", (2.3, 1.6)).anchor("P"))
            d += e.Line().at(lim.N).down().toy(bot)
        d += e.Dot().at((x2, gy))

        # Bank to converter
        d += e.Line().at(b2.center).to((bus.center[0], by))
        d += e.Schottky().up().toy(bus.center).label("D2\n1N5822", loc="bottom")
        d.save(os.path.join(OUT, "schematic.svg"), dpi=110)


def protection():
    with schemdraw.Drawing(show=False) as d:
        # Cell limiter
        gy = -6.4
        d += e.Label().at((3.4, 1.3)).label("CELL LIMITER (make two)", fontsize=13)
        d += e.Dot(open=True).at((0, 0)).label("BANK\n(second one: MIDDLE)", loc="left")
        d += e.Line().right().length(1)
        d += (a := e.Dot())
        d += e.Line().right().length(2.6)
        d += (b := e.Dot())
        d += e.Line().right().length(2.66)
        d += (t3 := e.Dot())
        d += e.Resistor().at(b.center).down().length(2.0).label("1 kΩ", loc="top")
        d += (nb := e.Dot())
        d += e.Line().at(nb.center).right().length(1.9)
        d += (q := e.BjtPnp(circle=True).anchor("base").right().label("D45H11", loc="right"))
        d += e.Line().at(q.emitter).toy(0)
        d += e.Resistor().at(q.collector).down().toy(gy).label("3.9 Ω\n3 W", loc="bottom")
        d += (g3 := e.Dot())
        d += e.Resistor().at(nb.center).down().length(1.9).label("68 Ω", loc="top")
        d += (z := e.Zener().reverse().down().toy(gy).label("TLV431", loc="bottom"))
        d += (g2 := e.Dot())
        d += e.Resistor().at(a.center).down().length(4.4).label("12 kΩ\n1 %", loc="top")
        d += (r := e.Dot())
        d += e.Resistor().down().toy(gy).label("10 kΩ\n1 %", loc="top")
        d += (g1 := e.Dot())
        zc = z.center
        d += e.Line().at(r.center).to((zc[0] - 1.1, r.center[1]))
        d += e.Line().to((zc[0] - 1.1, zc[1]))
        d += e.Line().to((zc[0] - 0.3, zc[1]))
        d += e.Label().at((zc[0] - 0.75, zc[1] - 0.45)).label("REF", fontsize=9)
        d += e.Line().at((0, gy)).to(g3.center)
        d += e.Dot(open=True).at((0, gy)).label("MIDDLE\n(second one: GND)", loc="left")

        # Input protector
        ox = 13.5
        d += e.Label().at((ox + 4.0, 1.3)).label("INPUT PROTECTOR", fontsize=13)
        d += e.Dot(open=True).at((ox, 0)).label("VIN", loc="left")
        d += e.Line().right().length(1)
        d += (a := e.Dot())
        d += e.Line().right().length(3.4)
        d += (b := e.Dot())
        d += e.Line().right().length(4.2)
        d += (c := e.Dot())
        d += e.Resistor().at(b.center).down().length(2.4).label("470 Ω", loc="top")
        d += (k := e.Dot())
        d += (z := e.Zener().reverse().down().toy(gy).label("TL431", loc="bottom"))
        d += e.Dot()
        d += e.Resistor().at(a.center).down().length(3.9).label("15 kΩ\n1 %", loc="top")
        d += (r := e.Dot())
        d += e.Resistor().down().toy(gy).label("10 kΩ\n1 %", loc="top")
        d += e.Dot()
        d += e.Line().at(r.center).right().length(1.5)
        d += (cc := e.Dot())
        d += e.Capacitor().down().toy(gy).label("100 nF", loc="bottom")
        d += e.Dot()
        zc = z.center
        d += e.Line().at(cc.center).to((zc[0] - 0.3, cc.center[1])) if abs(cc.center[1] - zc[1]) < .01 else e.Line().at(cc.center).to((zc[0] - 0.75, cc.center[1]))
        if abs(cc.center[1] - zc[1]) >= .01:
            d += e.Line().to((zc[0] - 0.75, zc[1]))
            d += e.Line().to((zc[0] - 0.3, zc[1]))
        d += e.Label().at((zc[0] - 0.55, zc[1] - 0.45)).label("REF", fontsize=9)
        d += (t := e.Ic(pins=[e.IcPin(name="A1", side="top", slot="1/1", anchorname="A1"),
                              e.IcPin(name="A2", side="bottom", slot="1/1", anchorname="A2"),
                              e.IcPin(name="G", side="left", slot="1/1", anchorname="G")],
                        size=(2.0, 2.0)).right().anchor("G").at((c.center[0] - 1.5, k.center[1]))
              .label("Q3 triac\nBTA16-600CW", loc="right"))
        d += e.Resistor().at(k.center).right().tox(t.G).label("22 Ω")
        d += e.Line().at(t.A1).up().toy(0)
        d += e.Line().at(c.center).to((t.A1[0], 0))
        d += e.Line().at(t.A2).down().toy(gy)
        d += (ge := e.Dot())
        d += e.Line().at((ox, gy)).to(ge.center)
        d += e.Dot(open=True).at((ox, gy)).label("GND", loc="left")
        d.save(os.path.join(OUT, "protection.svg"), dpi=110)


main()
protection()
