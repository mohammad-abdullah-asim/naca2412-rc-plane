# Simulations: the whole NACA 2412 RC plane (XFLR5)

These are whole-plane simulations of the DBFC 2026 plane in this repository. They include the wing, the tail and fin, and the fuselage. They were run in **XFLR5 v6.62**, a free program for model aircraft.

The NACA 2412 airfoil polars and the wing-only results are in the **naca2412-rc-wing** repository, in its `simulations` folder. This folder builds on them. The polars of the tail airfoil (NACA 0009) are here, in `polars/`.

![The plane with its fuselage in XFLR5, with the lift along the span drawn in green](images/xflr5-plane-with-fuselage.jpg)

Simulations were set up and run with help from an AI assistant.

## Results at a glance

| What | Wing + tail only | With the fuselage |
|---|---|---|
| Neutral point (behind the leading edge at the root rib) | 130 mm | **120 mm** |
| Neutral point as a share of the mean chord | 46% | 41% |
| Best lift-to-drag ratio (L/D) | 21 | **13.4**, at CL 0.75 |
| Drag coefficient at zero lift | 0.015 | 0.030 |
| Recommended CG for first flights | | **70–85 mm** behind the leading edge at the root rib |
| Furthest-back safe CG (10% static margin) | | **94 mm** |

## What the words mean

- **CL, CD and Cm** are the lift, drag and pitching-moment coefficients of the whole plane: lift, drag and nose-up/nose-down twist, with the effects of speed and size removed. They use the wing area (0.503 m²) and the mean chord (260 mm) as reference sizes.
- **Mean aerodynamic chord (MAC)** is the chord of an "average" rectangular wing that behaves like this tapered one. Here it is 260 mm long, starting 12 mm behind the root leading edge.
- **Neutral point (NP)** is the balance point at which the plane would have no natural pitch stability. The **centre of gravity (CG)** must be in front of it.
- **Static margin** is the gap between the CG and the NP, as a percentage of the MAC. A bigger margin gives a calmer, more stable plane that needs more elevator.
- **L/D** is lift divided by drag. It is also the plane's glide ratio: at an L/D of 13, the plane glides 13 m forward for every metre it drops.

## How the plane was modelled

All the dimensions were measured from the SolidWorks model:

- **Wing:**
  - NACA 2412, 1,960 mm span, chord 300 mm tapering to 210 mm.
  - Set at **+3°** to the fuselage, with no dihedral.
- **Tail:**
  - Horizontal tail: NACA 0009, 600 × 155 mm, set at **0°**. Its leading edge is 738 mm behind the wing's leading edge and 45 mm below it.
  - Fin: NACA 0009, 270 mm tall. Its chord is 230 mm at the root and 150 mm at the tip.
  - The tail ribs in the CAD are 9% thick, so the NACA 0009 is a close match. Its XFoil polars, at Reynolds numbers from 30k to 3M, are in `polars/`.
- **Fuselage:** XFLR5 cannot import a SolidWorks or STL model. Instead, it builds a fuselage from cross-sections. The fuselage was sliced at **17 stations** from the spinner to the tail, and each cross-section was entered with its true width, top and bottom (`fuselage-body.txt`). This model includes:
  - the spinner and motor;
  - the 80 × 114 mm box;
  - the tail boom, which narrows to 28 mm wide;
  - the top of the fuselage under the wing, kept 2 mm below the wing so the two surfaces do not overlap.

XFLR5 works out the fuselage's effect on lift and pitch with a **panel method**. That method treats the air as frictionless, so it gives no drag for the fuselage. The drag of the parts XFLR5 cannot calculate was therefore estimated by hand and added as "extra drag":

| Extra drag item | How it was estimated | Drag area (CD × area) |
|---|---|---|
| Fuselage skin friction | Turbulent skin friction (Cf 0.0045 at 12 m/s, form factor 1.07) on the fuselage's 0.336 m² surface area | 0.0016 m² |
| Blunt fuselage nose | Exposed firewall face (80 × 114 mm minus the motor = 0.0081 m²) × drag coefficient 0.25 | 0.0020 m² |
| Main landing gear | Front-facing area of the wheels and legs measured from the CAD (4,310 mm²) × 0.5 | 0.0022 m² |
| Nose landing gear | Front-facing area measured from the CAD (1,410 mm²) × 0.5 | 0.0007 m² |
| **Total** | | **0.0065 m²** (adds 0.013 to CD) |

These are rough hand estimates and could easily be 50% out either way. They are entered in the XFLR5 analysis under *Extra drag*. Items 2–4 are entered as 0.01 m² × a scaled coefficient, because XFLR5 only shows areas to three decimals; the drag comes out the same.

**Analysis settings:** XFLR5's ring-vortex method (VLM2) with viscous drag, with the fuselage panels switched on ("Ignore body panels" off). The run used 12 m/s at sea-level air density, with the CG 80 mm behind the root leading edge. The same run without the fuselage is included for comparison.

## 1. Pitch stability and where to put the CG

![Pitch stability and CG range](images/pitch-stability.png)

- **The plane is stable in pitch, with or without the fuselage.** If a gust raises the nose, the plane pushes it back down by itself.
- **The fuselage moves the neutral point forward, from 130 mm to 120 mm.** A fuselage in front of the wing is destabilising, so this is what theory predicts. XFLR5 reports the same value (XNP = 0.120 m).
- **Recommended CG for the first flights: 70–85 mm behind the leading edge at the root rib**, about 22–28% of the MAC. That gives a static margin of about 13–19%. Measure it at the root rib, with the plane ready to fly: battery in, payloads loaded. For the very first flight, aim for the front half of that range.
- **Never balance it further back than about 94 mm.** That is a 10% margin. The propeller is not in the model and is also slightly destabilising, so stay well in front of this point.
- **Elevator-neutral trim:** with the CG at 80 mm and the tail at 0°, the plane balances at CL ≈ 0.34 with the elevator straight. That is a little fast; see the speed table below. Slight up-elevator trim slows it down. Moving the CG forward needs more up-elevator.

## 2. Drag and lift-to-drag ratio

![Drag polar and L/D](images/drag-polar.png)

- The fuselage, landing gear and blunt nose **double the zero-lift drag**, from CD 0.015 to 0.030. This brings the best L/D down from 21 to about **13.4**. The wing on its own reaches about 25; see the wing repository.
- The best L/D is reached at CL ≈ 0.75. That is fairly high: because of the extra drag, the plane glides most efficiently when it flies slower.

Drag and power needed for level flight at a flying weight of **2.0 kg**. These figures come from the 12 m/s polar and ignore the small effect of Reynolds number:

| Speed | CL | CD | Drag | Power to push the air (drag × speed) |
|---|---|---|---|---|
| 9 m/s | 0.79 | 0.059 | 1.47 N | 13 W |
| 10 m/s | 0.64 | 0.048 | 1.49 N | 15 W |
| 12 m/s | 0.44 | 0.038 | 1.69 N | 20 W |
| 15 m/s | 0.28 | 0.033 | 2.29 N | 34 W |
| 18 m/s | 0.20 | 0.031 | 3.11 N | 56 W |

The motor and propeller together are typically only about 50% efficient. The battery therefore has to supply roughly twice the power in the last column just to fly level, and more to climb.

## 3. Flying speeds (estimate)

The exact flying weight is not known. The table below uses a maximum CL of **1.2** and assumes sea-level air and **flaps up**.

| Flying weight | Stall speed | Best-glide speed (best L/D) | Elevator-neutral trim speed (CG 80 mm) |
|---|---|---|---|
| 1.5 kg | 6.3 m/s (23 km/h) | 8.0 m/s | 11.8 m/s |
| 2.0 kg | 7.3 m/s (26 km/h) | 9.2 m/s | 13.6 m/s |
| 2.5 kg | 8.1 m/s (29 km/h) | 10.3 m/s | 15.2 m/s |
| 3.0 kg | 8.9 m/s (32 km/h) | 11.3 m/s | 16.7 m/s |

The maximum CL of 1.2 comes from the wing-only run, where the first wing section reaches its maximum lift at CL ≈ 1.23 (see the wing repository), with a small margin taken off. The run with the fuselage cannot give its own value; see the limits below. Stall speed goes up with the square root of weight, so carrying the payloads raises it.

## Limits of these simulations

- **XFLR5's own guidelines advise against including a fuselage in the analysis.** The program warns about this in the plane editor. Its fuselage model is approximate, especially where the wing meets the body.
- **The lift spike above the fuselage is an artefact of the program.** In the image at the top, the part of the wing over the fuselage shows a tall spike of lift. It comes from how XFLR5 joins a thin wing surface to a panelled fuselage. Because of it, the run with the fuselage stops at 7°: that wing strip reaches the airfoil's maximum lift there. This does **not** mean the real wing stalls at 7°. Stall speeds therefore use the wing-only result.
- **The extra drag is a hand estimate** (see the table above), and could be 50% out either way. The propeller, the propeller wash, the servo horns, the gaps and the payload doors are not included. The real drag is probably higher.
- **No propeller is modelled.** A propeller also moves the neutral point slightly forward, which the CG advice allows for.
- **Flaps are not deflected**, and **nothing has been checked against flight tests.**

## Files

| File | What it is |
|---|---|
| `naca2412-rc-plane.xfl` | The XFLR5 project: airfoils, polars, the wing on its own, the plane without the fuselage, and the plane with the fuselage, each with its analysis and operating points. Open it in XFLR5 v6.62 or newer. |
| `naca2412-rc-plane-with-fuselage.xml`, `naca2412-rc-plane-no-fuselage.xml` | The two plane definitions in XFLR5's XML format (Plane → Import plane from XML) |
| `polars/` | The 12 NACA 0009 tail-airfoil polars as text, at Re 30k to 3M (the NACA 2412 polars are in the wing repository) |
| `fuselage-body.txt` | The 17 fuselage cross-sections, in XFLR5's body text format (Body editor → Other → Import body definition from a text file) |
| `plane_with-fuselage_polar_T1_12ms.txt`, `plane_no-fuselage_polar_T1_12ms.txt` | Whole-plane polars at a fixed speed of 12 m/s: CL, CD and Cm against α. Here α is the fuselage angle; the wing sits 3° higher. |
| `*_oppoint_alpha*.txt` | Lift and drag along the span at single angles |
| `analyse_plane.py` | The Python script that works out the numbers above and draws the plots (`python analyse_plane.py`) |
| `results-summary.json` | The numbers the script works out |
| `images/` | The plots and XFLR5 views |
