# NACA 2412 RC Plane: Open-Source CAD with Internal Structure

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24991026.svg)](https://doi.org/10.5281/zenodo.24991026)

A SolidWorks model of a complete built-up RC plane: a 1.96 m **NACA 2412** wing, a sheet-box fuselage, a conventional tail and tricycle landing gear. It was **built and flown at DBFC 2026 (GIKI, Pakistan)**. The internal structure is modelled, not just the outer shape: formers, doublers, trays, the payload bay with its doors and latches, and the built-up tail with its ribs and spars. Cut files for every flat wood part of the fuselage and tail, printable 1:1 templates and a general-arrangement drawing are included.

![The whole plane](images/plane-full.png)

## Why this exists

Most free RC plane models online are outer shapes only. This one models the airframe piece by piece, so you can see how the parts go together, and cut real parts from it.

It was designed for the **2026 rules of DBFC** (an RC aircraft design-build-fly competition held at GIKI, Pakistan). Those rules limit the span to 2 m, ask for two payloads dropped one at a time, and score aerobatics, including inverted flight. That is why the plane has a slightly cambered NACA 2412 wing, a fuselage with a two-door payload bay under the wing, and a large conventional tail.

The wing on its own, with its own cut files and drawings, is a separate project: [naca2412-rc-wing](https://github.com/mohammad-abdullah-asim/naca2412-rc-wing) ([DOI 10.5281/zenodo.24987155](https://doi.org/10.5281/zenodo.24987155)).

![Side view](images/plane-side.png)

## Key specifications

| Item | Value |
|---|---|
| Layout | high wing, tractor motor, conventional tail, tricycle landing gear |
| Wingspan | 1,960 mm |
| Overall length | 1,230 mm, spinner to elevator trailing edge |
| Height | 445 mm, wheels to fin tip |
| Wing | NACA 2412; chord 300 mm at the root, 210 mm at the tip; area about 0.50 m²; aspect ratio about 7.6; set at +3° to the fuselage axis |
| Horizontal tail | 600 mm span, 155 mm chord including the elevator (about 0.093 m²) |
| Vertical tail | 270 mm tall above the fuselage deck; about 0.050 m² including the rudder |
| Tail arm | about 700 mm, from the wing's quarter-chord point (on the mean chord) to the tail's quarter chord |
| Fuselage | a box of 2 mm sheet, 80 mm wide and 1,076 mm long; the tail boom narrows to 28 mm at the end |
| Landing gear | tricycle; 60 mm main wheels on a 300 mm track, 50 mm steerable nose wheel |
| Propeller | 279 mm (11 in) disc in the model |

All the main dimensions are on the general-arrangement drawing in `drawings/`.

## How the structure works

- **Fuselage box.** Two 2 mm sides run the full length, with a 2 mm bottom and top deck between them. The tail boom starts at X 300 (300 mm behind the wing's leading edge): the sides bend 2.8° inward and the bottom bends up 4° (at X 265), so the boom narrows and rises toward the tail.
- **Formers.** F1 is the 6 mm firewall at the nose, which carries the motor and the nose leg. F2 to F6 are 3 mm formers that hold the box square. F2 and F3 are the front and back walls of the payload bay.
- **Doublers.** Nose doublers stiffen the sides around the firewall. Wing doublers line the sides where the wing joins, around the 16 mm joiner sleeve, the wing-pin hole and the bolt hole.
- **Wing saddle.** The top of the fuselage under the wing follows the wing's lower surface. A curved centre cover closes it over the wing, and a front hatch on two rails closes the nose bay.
- **Payload bay.** Two doors in the bottom, between F2 and F3, each held shut by a latch pin and a servo, so the two payloads can be dropped one at a time. Floor rails, latch plates, door keepers and a pin guide are all modelled.
- **Trays.** A battery tray, a tail-servo tray behind the payload bay, a plate for the main gear on the floor, and a small plate with two uprights for the nose-steering servo.
- **Tail.** Both tail surfaces are built up from ribs:
  - The **stabiliser** has 11 ribs on a 6 mm tube spar (4 mm bore), a leading-edge strip and trailing-edge pieces between the ribs at the hinge line.
  - The **elevator** has 11 ribs, bevelled leading-edge pieces, a wedge trailing edge and a horn block.
  - The **fin** has 5 ribs on a 5 mm rod spar, a leading-edge strip and a rear spar made of 4 pieces.
  - The **rudder** has 5 ribs, 4 bevelled leading-edge pieces, a wedge trailing edge and a horn block.
  - The stabiliser passes through a slot in the tail boom. The fin's spar sits in a socket block at the end of the fuselage.
- **Systems as bodies.** The motor, spinner, servos, battery, ESC, receiver, arming plug and the two payloads are modelled as simple bodies inside the fuselage part, so the layout and balance can be checked. They are placeholders, not detailed models.

![Section through the fuselage](images/fuselage-section.png)

![The tail](images/tail.png)

## Cut files (fuselage and tail)

`cut-files/` has one DXF per part (66 files, 107 pieces in all), a parts list, and a 27-page PDF of printable 1:1 templates. All of them were generated from the model, in millimetres at 1:1.

- **`parts-list.csv`** gives every part's ID, what it is, its thickness in the model, how many to cut, its size and its DXF file.
- **Flat parts** (formers, doublers, trays, plates, hatch, doors, ribs) are the exact outline of the part's face, with all its holes. Where a part tapers slightly across its thickness (the fin and rudder ribs), the outline is the larger face.
- **Fuselage panels** are unrolled from the model:
  - The two sides are full height. The bottom, top strips, deck and end wall fit between them.
  - Each side and the bottom is one long piece, with the bend at the start of the boom flattened out. They are longer than a 1,000 mm sheet, so join two pieces if your sheet is shorter.
  - The deck, the top strip at the front of the wing saddle and the centre cover are curved in the model. Their outlines are the developed (flattened) length. Cut them slightly long and trim to fit.
- **Shaped pieces** (leading edges, bevelled hinge pieces, wedge trailing edges) are the outline seen through the thickness. Cut the outline, then sand to the shape in the model.
- **Blocks** (wing-pin sockets, fin socket, horn blocks): laminate sheet to the thickness in the parts list, then cut the outline.
- **Templates:** print `cut-templates-1to1.pdf` at 100% (actual size) and measure the 100 mm check square before cutting. The long pieces (sides, bottom, deck and fin leading edge) are split over several pages: overlap the pages so the two pairs of dashed join lines meet. Two plain strips are too long for A4 and are not drawn: the stabiliser leading edge (HT-LE) and the elevator trailing edge (ELEV-TE). Cut them to the sizes in the parts list.

The plane that flew was cut from a version of these parts laid out on the builder's own sheets, with a few material substitutions for what was available locally. The files here come straight from the model.

## Simulations

The `simulations/` folder has aerodynamic simulations of the whole plane, made in XFLR5 (a free analysis program for model aircraft). The plane was run twice: as wing and tail only, and again with its fuselage, which was built in XFLR5 from 17 cross-sections measured from this model. The drag of the parts XFLR5 cannot calculate (skin friction, the blunt nose and the landing gear) was estimated by hand and added.

- **Neutral point:** 120 mm behind the wing's leading edge at the root rib. The fuselage moves it forward from 130 mm.
- **Recommended CG for first flights:** 70–85 mm behind the leading edge at the root rib. Never put it further back than about 94 mm.
- **Best lift-to-drag ratio:** about 13.4 with the fuselage and landing gear, against about 21 without them.
- **Stall speed:** about 7.3 m/s at a flying weight of 2 kg, flaps up.

All the plots, settings and limits, and the XFLR5 project file, are in [simulations/README.md](simulations/README.md). The airfoil polars and wing-only results are in the [naca2412-rc-wing](https://github.com/mohammad-abdullah-asim/naca2412-rc-wing) project.

![Pitch stability and where to put the CG](simulations/images/pitch-stability.png)

## Not included

- **Wing internals and wing cut files:** see the [naca2412-rc-wing](https://github.com/mohammad-abdullah-asim/naca2412-rc-wing) project. The wing parts are in this model too, but the cut files here cover the fuselage and tail only.
- **Electronics and motor:** only placeholder bodies, as described above.
- **Covering film**, hinges, control horns, pushrods, screws and the wing joiner rod (not modelled).
- **The stabiliser tube and the fin rod** are modelled, but they are bought stock, not cut parts, so they have no DXF.

## Files

```
naca2412-rc-plane/
├── cad/                             SolidWorks files (zipped) and a STEP file of the whole plane
├── cut-files/                       DXF outlines, parts list and 1:1 PDF templates (fuselage and tail)
├── drawings/                        general-arrangement drawing with the main dimensions and specifications
├── images/                          renders
├── simulations/                     XFLR5 project and whole-plane analysis, with and without the fuselage (see its README)
├── naca2412-rc-plane-preview.stl    3D preview (click it on GitHub to rotate the model)
├── CITATION.cff
├── LICENSE.md
└── README.md
```

- **SolidWorks:** made in SolidWorks 2026. It opens in that version or newer. Open `WHOLE PLANE ASSEMBLY.SLDASM` from the zip. Some parts show rebuild warnings when they open; they are warnings, not errors, and the geometry is complete.
- **No SolidWorks?** Open the `.STEP` file in Fusion 360, Onshape, FreeCAD, CATIA or almost any other CAD program.
- **Coordinates:** X runs from the nose to the tail, Y is up and Z is to the left (as seen by a pilot sitting in the plane). X 0 is the wing's leading edge at the root.

## Status and limitations

- **Built and flown at DBFC 2026 (GIKI, Pakistan).**
- No strength or weight figures are given here. Check the structure for your own aircraft and loads before building.

## How to cite

If you use or adapt this design, please credit it. Use the **"Cite this repository"** button on GitHub, or cite the DOI [10.5281/zenodo.24991026](https://doi.org/10.5281/zenodo.24991026), which always points to the latest version.

## License

This work is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may use, share and adapt it for any purpose, including commercially, as long as you give credit. See `LICENSE.md`.

## Credits

- **Author:** Mohammad Abdullah Asim, Islamabad, Pakistan
- **Airfoil:** NACA 2412, from the NACA four-digit series. Coordinates from Airfoil Tools.
- **Acknowledgement:** design calculations and modelling guidance were worked out with the help of Claude, an AI assistant made by Anthropic. All modelling was done by the author.
