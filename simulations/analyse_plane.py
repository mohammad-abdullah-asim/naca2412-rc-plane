"""Post-process the XFLR5 whole-plane results (with and without the fuselage) and draw the plots.

Run from the simulations/ folder:  python analyse_plane.py
Needs numpy and matplotlib. Reads the polar .txt files XFLR5 exported; writes plots to images/
and the key numbers to results-summary.json.
"""
import json, os, re, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = os.path.join(HERE, "images")
os.makedirs(OUT, exist_ok=True)

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.titlecolor": INK,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "lines.linewidth": 2, "legend.frameon": False, "legend.labelcolor": INK2,
    "figure.dpi": 150, "savefig.facecolor": "white",
})
NUM = re.compile(r"^\s*-?\d+\.\d+\s+-?\d")

def plane_polar(path):
    a = np.array([l.split() for l in open(path) if NUM.match(l) and len(l.split()) >= 13], float)
    return dict(alpha=a[:, 0], CL=a[:, 2], CDi=a[:, 3], CDv=a[:, 4], CD=a[:, 5], Cm=a[:, 8])

fus = plane_polar(os.path.join(HERE, "plane_with-fuselage_polar_T1_12ms.txt"))
bare = plane_polar(os.path.join(HERE, "plane_no-fuselage_polar_T1_12ms.txt"))

# geometry of the XFLR5 model
S, MAC, XLE_MAC, XCG_RUN = 0.503, 0.2597, 0.0121, 0.080
RHO, G, CLMAX = 1.225, 9.81, 1.2
pct = lambda x: (x - XLE_MAC) / MAC * 100

def summarise(p):
    m = (p["alpha"] >= -3) & (p["alpha"] <= 5)
    s_cl = np.polyfit(p["alpha"][m], p["CL"][m], 1)
    s_cm = np.polyfit(p["alpha"][m], p["Cm"][m], 1)
    dcm = s_cm[0] / s_cl[0]
    xnp = XCG_RUN - dcm * MAC
    a_trim = np.interp(0, p["Cm"][::-1], p["alpha"][::-1])
    ld = p["CL"] / p["CD"]; j = np.argmax(ld)
    return dict(CLa_per_deg=s_cl[0], dCm_dCL=dcm, XNP_m=xnp, NP_pctMAC=pct(xnp),
                alpha_trim=a_trim, CL_trim=np.interp(a_trim, p["alpha"], p["CL"]),
                LD_max=ld[j], CL_LDmax=p["CL"][j], alpha_LDmax=p["alpha"][j],
                CD_at_CL0=np.interp(0, p["CL"], p["CD"]))
res = {"with_fuselage": summarise(fus), "no_fuselage": summarise(bare)}
for k, v in res.items():
    print(k, {kk: round(float(vv), 4) for kk, vv in v.items()})

f = res["with_fuselage"]
cg = {}
for sm in (0.10, 0.15, 0.20, 0.25):
    x = f["XNP_m"] - sm * MAC
    cg["margin_%d" % (sm * 100)] = x * 1000
    print("static margin %2d%% -> CG %.1f mm behind root LE (%.1f%% MAC)" % (sm * 100, x * 1000, pct(x)))
res["cg_mm_for_margin"] = cg

speeds = []
print("\nweight  stall  best-L/D speed  elevator-neutral trim (CG 80 mm)")
for m in (1.5, 2.0, 2.5, 3.0):
    W = m * G
    Vs = np.sqrt(2 * W / (RHO * S * CLMAX))
    Vld = np.sqrt(2 * W / (RHO * S * f["CL_LDmax"]))
    Vt = np.sqrt(2 * W / (RHO * S * f["CL_trim"]))
    speeds.append(dict(mass_kg=m, stall=Vs, best_LD=Vld, trim=Vt))
    print(" %.1f kg  %.1f    %.1f            %.1f" % (m, Vs, Vld, Vt))
res["speeds_m_s"] = speeds

drag = []
print("\n2.0 kg in level flight:")
for V in (9, 10, 12, 15, 18):
    CL = 2 * 2.0 * G / (RHO * V * V * S)
    CD = np.interp(CL, fus["CL"], fus["CD"])
    D = 0.5 * RHO * V * V * S * CD
    drag.append(dict(V=V, CL=CL, CD=CD, drag_N=D, power_W=D * V))
    print("  %2d m/s: CL %.2f  CD %.4f  drag %.2f N  power %.1f W" % (V, CL, CD, D, D * V))
res["level_flight_2kg"] = drag
json.dump(res, open(os.path.join(HERE, "results-summary.json"), "w"), indent=1, default=float)

# ---------- Figure 1: pitch stability with / without fuselage + CG guide ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1.1, 1]))
a0 = ax[0]
a0.plot(fus["CL"], fus["Cm"], color=BLUE, label="with fuselage")
a0.plot(bare["CL"], bare["Cm"], color=ORANGE, label="wing + tail only")
a0.axhline(0, color=AXIS, lw=1, zorder=0)
for p, r, col in ((fus, f, BLUE), (bare, res["no_fuselage"], ORANGE)):
    a0.plot([r["CL_trim"]], [0], "o", ms=8, color=col, mec="white", mew=2)
a0.annotate("trim with elevator neutral", (f["CL_trim"], 0), xytext=(0.62, 0.075), color=INK, fontsize=9,
            arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
a0.set(title="Pitching moment, CG 80 mm behind the root LE", xlabel="plane lift coefficient CL", ylabel="pitching moment Cm about the CG")
a0.legend(loc="lower left", fontsize=9)
a1 = ax[1]; a1.grid(False)
for sp in ("left", "top", "right"):
    a1.spines[sp].set_visible(False)
a1.set_yticks([]); a1.set_xlim(-10, 310); a1.set_ylim(0, 1)
x10 = 1000 * (f["XNP_m"] - 0.10 * MAC)
a1.plot([0, 300], [0.46, 0.46], color=AXIS, lw=6, solid_capstyle="round", zorder=0)
a1.axvspan(70, 85, ymin=0.30, ymax=0.62, color=BLUE, lw=0)
a1.axvspan(85, x10, ymin=0.30, ymax=0.62, color="#9dc8f7", lw=0)
a1.axvline(1000 * f["XNP_m"], ymin=0.28, ymax=0.70, color=INK, lw=2)
a1.axvline(1000 * res["no_fuselage"]["XNP_m"], ymin=0.28, ymax=0.62, color=ORANGE, lw=1.5, ls=(0, (3, 2)))
a1.text(77.5, 0.70, "first flights\n70–85 mm", ha="center", va="bottom", color=INK, fontsize=9)
a1.text(1000 * f["XNP_m"] + 14, 0.66, "neutral point %.0f mm\n(%.0f mm without the fuselage)" % (1000 * f["XNP_m"], 1000 * res["no_fuselage"]["XNP_m"]),
        ha="left", va="bottom", color=INK, fontsize=9)
a1.text((85 + x10) / 2, 0.25, "never behind\n%.0f mm" % x10, ha="center", va="top", color=INK2, fontsize=8.5)
a1.set_xlabel("distance behind the leading edge at the root rib (mm)")
a1.set_title("Where to balance the plane")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "pitch-stability.png")); plt.close(fig)

# ---------- Figure 2: drag polar and L/D ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
ax[0].plot(fus["CD"], fus["CL"], color=BLUE, label="with fuselage, gear and nose drag")
ax[0].plot(bare["CD"], bare["CL"], color=ORANGE, label="wing + tail only")
ax[0].set(title="Whole-plane drag polar (12 m/s)", xlabel="drag coefficient CD", ylabel="lift coefficient CL", xlim=(0, 0.1))
ax[0].legend(loc="lower right", fontsize=8.5)
ax[1].plot(fus["CL"], fus["CL"] / fus["CD"], color=BLUE, label="with fuselage, gear and nose drag")
ax[1].plot(bare["CL"], bare["CL"] / bare["CD"], color=ORANGE, label="wing + tail only")
ax[1].plot([f["CL_LDmax"]], [f["LD_max"]], "o", ms=8, color=BLUE, mec="white", mew=2)
ax[1].annotate("best L/D ≈ %.1f at CL %.2f" % (f["LD_max"], f["CL_LDmax"]), (f["CL_LDmax"], f["LD_max"]),
               xytext=(0.62, 6.5), color=INK, fontsize=9, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
ax[1].set(title="Lift-to-drag ratio", xlabel="lift coefficient CL", ylabel="L / D", xlim=(0, 1.3), ylim=(0, 24))
for a_ in ax:
    a_.axhline(0, color=AXIS, lw=1, zorder=0)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "drag-polar.png")); plt.close(fig)
print("plots written to", OUT)
