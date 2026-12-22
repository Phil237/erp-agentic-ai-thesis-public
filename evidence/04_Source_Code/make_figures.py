import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import os

os.makedirs("fig", exist_ok=True)
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "font.size": 9,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
    "savefig.dpi": 300,
})

INK = "#1a1a1a"
GREY = "#8a8a8a"
LGREY = "#e8e8e8"
ACC = "#2f4f6f"
ACC2 = "#7a9bb8"


def box(ax, x, y, w, h, text, fc="white", ec=INK, fs=8.5, bold=False, lw=1.0):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.008",
                       fc=fc, ec=ec, lw=lw)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            color=INK, fontweight="bold" if bold else "normal", linespacing=1.35)


def arrow(ax, x1, y1, x2, y2, style="-|>", lw=1.0, ls="-", color=INK):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                                 mutation_scale=10, lw=lw, ls=ls, color=color,
                                 shrinkA=0, shrinkB=0))



# ---------------------------------------------------------------- Figure 0.1
def fig_focus():
    fig, ax = plt.subplots(figsize=(6.5, 4.1))
    ax.set_xlim(-0.02, 1.02); ax.set_ylim(0.0, 1.0); ax.axis("off")

    # top row
    box(ax, 0.00, 0.72, 0.28, 0.20,
        "The ERP system\nshared data, integrated\nprocesses, standard rules,\ncontrols and audit trail", fs=7.0)
    box(ax, 0.72, 0.72, 0.28, 0.20,
        "Changing requirements\ncustomer changes, supply\ndisruption, regulation,\nmarket pressure", fs=7.0)
    box(ax, 0.355, 0.72, 0.29, 0.20,
        "ERP-supported\nbusiness process\n(for example, order\nfulfilment)", fc=LGREY, fs=7.0, bold=True)
    arrow(ax, 0.28, 0.82, 0.355, 0.82)
    arrow(ax, 0.72, 0.82, 0.645, 0.82)
    ax.text(0.14, 0.945, "gives stability and control", fontsize=6.4, color=GREY, ha="center", va="bottom", style="italic")
    ax.text(0.86, 0.945, "presses for adaptation", fontsize=6.4, color=GREY, ha="center", va="bottom", style="italic")

    # middle: tension and question
    arrow(ax, 0.50, 0.72, 0.50, 0.605)
    ax.text(0.52, 0.662, "How far can the process adapt?", fontsize=7.0, color=INK, ha="left", va="center")

    box(ax, 0.02, 0.36, 0.38, 0.20,
        "Technological capabilities\nintegration, automation,\nmodularity, orchestration,\nplatform services", fs=7.0)
    box(ax, 0.60, 0.36, 0.38, 0.20,
        "Organisational conditions\ngovernance, readiness,\nskills, coordination,\nexternal pressure", fs=7.0)
    arrow(ax, 0.40, 0.46, 0.60, 0.46, style="<|-|>")
    ax.text(0.50, 0.495, "interact", fontsize=6.6, color=GREY, ha="center", va="bottom", style="italic")

    arrow(ax, 0.50, 0.36, 0.50, 0.255)
    box(ax, 0.12, 0.10, 0.76, 0.15,
        "ERP-enabled process agility\nthe ability of the process to adapt while the ERP\nkeeps its data and controls intact",
        fc=LGREY, fs=7.0, bold=False)

    ax.text(0.50, 0.025,
            "Research question: how do capabilities and conditions together enable or constrain this ability?",
            fontsize=6.6, ha="center", va="center", color=INK, style="italic")

    fig.savefig("fig/fig_0_1_focus.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1.1
def fig_prisma():
    fig, ax = plt.subplots(figsize=(6.9, 8.3))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    XM, WM = 0.135, 0.435
    XS, WS = 0.625, 0.365
    H = 0.088

    main_rows = [
        (0.855, "Identification",
         "Records identified from ScienceDirect\n14 queries across 5 streams   n = 928"),
        (0.690, "Screening",
         "Records screened at title, abstract\nand keywords   n = 540"),
        (0.535, "Retrieval",
         "Reports sought for retrieval\nn = 52"),
        (0.390, "Eligibility",
         "Reports assessed for eligibility\nat full text   n = 30"),
        (0.245, "Included",
         "Studies included in the review\nn = 44"),
    ]

    for y, stage, text in main_rows:
        dark = stage == "Included"
        box(ax, XM, y, WM, H, text, fc=(ACC if dark else LGREY), ec=(ACC if dark else INK),
            bold=dark, fs=9.4 if dark else 8.7)
        if dark:
            ax.texts[-1].set_color("white")
        ax.text(XM - 0.010, y + H / 2, stage, fontsize=7.4, color=GREY, style="italic",
                rotation=90, ha="right", va="center")

    # side boxes
    box(ax, XS, 0.855, WS, H, "Records identified from\nother sources\nn = 0", fs=7.6)
    box(ax, XS, 0.645, WS, 0.181,
        "Records excluded   n = 488\n\n"
        "T1  no enterprise-system context  373\n"
        "T6  publication type  45\n"
        "T8  out of domain  28\n"
        "T2  no agility phenomenon  23\n"
        "T4  technology incidental  11\n"
        "T3  wrong agility domain  8", fs=6.9, fc="#f7f7f7")
    box(ax, XS, 0.535, WS, H, "Reports not retrieved\nn = 22", fs=7.6)
    box(ax, XS, 0.390, WS, H,
        "Reports excluded   n = 8\nF2: process-agility\nphenomenon insufficient", fs=7.2, fc="#f7f7f7")

    for y in (0.855, 0.690, 0.535, 0.390):
        arrow(ax, XM + WM, y + H / 2, XS, y + H / 2, lw=0.9)

    for y1, y2 in [(0.855, 0.778), (0.690, 0.623), (0.535, 0.478), (0.390, 0.333)]:
        arrow(ax, XM + WM / 2, y1, XM + WM / 2, y2, lw=1.1)

    ax.text(XM + WM / 2 + 0.012, 0.816, "388 duplicates removed", fontsize=7,
            color=GREY, style="italic", ha="left", va="center")

    box(ax, XM + 0.012, 0.095, 0.190, 0.085,
        "Appraised and\nextracted in full\nn = 22", fc="white", fs=8)
    box(ax, XM + 0.233, 0.095, 0.190, 0.085,
        "Abstract-level\nevidence only\nn = 22", fc="white", fs=8)
    arrow(ax, XM + WM / 2, 0.245, XM + 0.107, 0.182, lw=0.9)
    arrow(ax, XM + WM / 2, 0.245, XM + 0.328, 0.182, lw=0.9)

    ax.text(0.135, 0.030,
            "Side boxes give records removed at each stage. Reason-code definitions are in\n"
            "Appendix D; the appraisal and extraction record is Appendix B.",
            fontsize=6.9, color=GREY, va="bottom")
    fig.savefig("fig/fig_1_1_prisma.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2.1
def fig_streams():
    streams = ["S1  ERP and process agility", "S2  Technological capability",
               "S3  Cloud and serverless", "S4  Agentic AI", "S5  Organisational conditions"]
    raw = [422, 152, 51, 131, 172]
    uniq = [372, 56, 50, 131, 57]
    inc = [30, 8, 1, 14, 8]
    ft = [13, 4, 0, 9, 4]

    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    y = range(len(streams))
    h = 0.26
    ax.barh([i + h for i in y], raw, height=h, color=LGREY, edgecolor=GREY, lw=0.6,
            label="Raw records retrieved")
    ax.barh(list(y), uniq, height=h, color=ACC2, edgecolor="none", label="Unique after deduplication")
    ax.barh([i - h for i in y], inc, height=h, color=ACC, edgecolor="none",
            label="Included after full-text stage")

    for i, (r, u, n, f) in enumerate(zip(raw, uniq, inc, ft)):
        ax.text(r + 6, i + h, str(r), va="center", fontsize=7.5, color=GREY)
        ax.text(u + 6, i, str(u), va="center", fontsize=7.5, color=INK)
        ax.text(n + 6, i - h, f"{n}  ({f} full text)", va="center", fontsize=7.5, color=ACC)

    ax.set_yticks(list(y))
    ax.set_yticklabels(streams, fontsize=8)
    ax.set_xlabel("Records", fontsize=8)
    ax.set_xlim(0, 500)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=7.5, loc="lower right",
              bbox_to_anchor=(1.0, 1.02), ncol=3, handlelength=1.4, columnspacing=1.4)
    ax.grid(axis="x", color="#dddddd", lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig("fig/fig_2_1_streams.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2.2
def fig_codes():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.9),
                             gridspec_kw={"width_ratios": [1.45, 1]})

    labels = ["Enabling", "Conditional", "Mixed", "Neutral", "Constraining", "Unsupported"]
    vals = [12, 7, 2, 1, 0, 0]
    cols = [ACC, ACC2, GREY, GREY, "#c9c9c9", "#c9c9c9"]
    axes[0].bar(labels, vals, color=cols, edgecolor="none", width=0.62)
    for i, v in enumerate(vals):
        axes[0].text(i, v + 0.15, str(v), ha="center", fontsize=8, color=INK)
    axes[0].set_ylim(0, 13.5)
    axes[0].set_ylabel("Studies (n = 22)", fontsize=8)
    axes[0].set_title("(a) Reported relationship", fontsize=8.5, loc="left")
    axes[0].tick_params(axis="x", labelsize=7.5, rotation=25)
    for t in axes[0].get_xticklabels():
        t.set_ha("right")

    lab2 = ["Direct", "Adjacent"]
    val2 = [14, 8]
    axes[1].bar(lab2, val2, color=[ACC, ACC2], edgecolor="none", width=0.5)
    for i, v in enumerate(val2):
        axes[1].text(i, v + 0.15, str(v), ha="center", fontsize=8)
    axes[1].set_ylim(0, 16)
    axes[1].set_title("(b) Proximity of evidence", fontsize=8.5, loc="left")
    axes[1].tick_params(labelsize=8)

    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e4e4e4", lw=0.6)
        ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig("fig/fig_2_2_codes.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2.3
def fig_years():
    years = ["2020", "2021", "2022", "2023", "2024", "2025", "2026"]
    vals = [1, 8, 4, 7, 5, 2, 17]
    fig, ax = plt.subplots(figsize=(6.0, 2.7))
    ax.bar(years, vals, color=[ACC if y != "2026" else ACC2 for y in years],
           edgecolor="none", width=0.62)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.3, str(v), ha="center", fontsize=8)
    ax.set_ylabel("Included studies", fontsize=8)
    ax.set_xlabel("Publication year", fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e4e4e4", lw=0.6)
    ax.set_axisbelow(True)
    ax.set_ylim(0, 20)
    fig.tight_layout()
    fig.savefig("fig/fig_2_3_years.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 3.1
def fig_framework():
    fig, ax = plt.subplots(figsize=(6.6, 8.2))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    X, W = 0.035, 0.715
    layers = [
        (0.780, 0.150, "LAYER 1  ·  ANCHORAGE",
         "ERP process model, data model and transactional controls;\n"
         "where process logic resides\n"
         "integrity constraints that any adaptation must respect"),
        (0.565, 0.150, "LAYER 2  ·  CAPABILITY",
         "Runtime flexibility  ·  event-driven integration\n"
         "modularity  ·  API and service integration\n"
         "agent orchestration  ·  cloud and serverless platforms*"),
        (0.350, 0.150, "LAYER 3  ·  CONVERSION",
         "Governance and accountability  ·  explainability\n"
         "staged adoption with prerequisites\n"
         "human and relational conditions"),
        (0.135, 0.150, "LAYER 4  ·  REALISED AGILITY",
         "Tolerance of deviation  ·  attention to change\n"
         "revision of execution\n"
         "preservation of integrity and accountability"),
    ]
    for y, h, title, body in layers:
        shaded = title.startswith("LAYER 1") or title.startswith("LAYER 4")
        box(ax, X, y, W, h, "", fc=(LGREY if shaded else "white"), ec=INK, lw=0.9)
        ax.text(X + 0.022, y + h - 0.030, title, fontsize=8.2, fontweight="bold",
                color=ACC, ha="left", va="center")
        ax.text(X + 0.022, y + h / 2 - 0.022, body, fontsize=7.3, color=INK,
                ha="left", va="center", linespacing=1.5)

    for y1, y2 in [(0.780, 0.715), (0.565, 0.500), (0.350, 0.285)]:
        arrow(ax, X + W / 2, y1, X + W / 2, y2, lw=1.2)

    xf = 0.795
    ax.annotate("", xy=(xf, 0.845), xytext=(xf, 0.210),
                arrowprops=dict(arrowstyle="-|>", color=ACC, lw=1.1,
                                linestyle=(0, (4, 2)), mutation_scale=11))
    ax.plot([X + W, xf], [0.210, 0.210], color=ACC, lw=1.1, ls=(0, (4, 2)))
    ax.plot([X + W, xf], [0.845, 0.845], color=ACC, lw=1.1, ls=(0, (4, 2)))
    ax.text(xf + 0.062, 0.530, "adaptation residue\nfeeds back into the\nprocess model",
            fontsize=6.9, color=ACC, rotation=90, va="center", ha="center",
            linespacing=1.6)

    ax.text(0.5, 0.965, "ERP-ENABLED PROCESS AGILITY", fontsize=10.5, ha="center",
            fontweight="bold", color=INK)
    ax.text(0.035, 0.045,
            "*Retained in Layer 2 as a hypothesis only: no included study examines the relationship\n"
            "between cloud or serverless platforms and a process-level agility outcome (P7).",
            fontsize=6.8, color=GREY, va="bottom")
    fig.savefig("fig/fig_3_1_framework.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 3.2
def fig_confidence():
    props = ["P1  Location of process logic", "P2  Event-driven separation",
             "P3  Integration through reconfiguration", "P4  Governance of autonomy",
             "P5  Explainability", "P6  Stalled adoption without conditions",
             "P7  Cloud and serverless"]
    # 0 none, 1 very low, 2 low, 3 moderate
    levels = [3, 2, 2, 2, 2, 3, 0.6]
    designs = [
        "2 full-text designs (technical + observational)",
        "2 design-science, single setting",
        "2 qualitative cases + 2 abstract-level",
        "argued consistently; untested",
        "prototype + meta-analysis",
        "2 full-text designs, no counter-case",
        "no direct evidence",
    ]
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ys = list(range(len(props)))[::-1]
    cols = {3: ACC, 2.5: ACC, 2: ACC2, 0.6: "#cfcfcf", 0: "#ffffff"}
    for y, p, lv, d in zip(ys, props, levels, designs):
        c = ACC if lv >= 2.5 else (ACC2 if lv == 2 else "#cfcfcf")
        ax.barh(y, lv, height=0.5, color=c, edgecolor="none")
        ax.text(-0.08, y, p, ha="right", va="center", fontsize=8)
        ax.text(lv + 0.08, y, d, ha="left", va="center", fontsize=7, color=GREY)
    ax.set_xlim(0, 6.6)
    ax.set_ylim(-0.7, len(props) - 0.3)
    ax.set_yticks([])
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["none", "very low", "low", "moderate"], fontsize=7.5)
    ax.set_xlabel("Confidence the evidence supports the proposition", fontsize=8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis="x", color="#e4e4e4", lw=0.6)
    ax.set_axisbelow(True)
    ax.text(0, -2.15, "Where a proposition is stronger as argument than as evidence (P4),\n"
            "the lower grade is plotted.",
            fontsize=6.8, color=GREY, ha="left", va="top")
    fig.tight_layout()
    fig.savefig("fig/fig_3_2_confidence.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 4.1
def fig_scenario():
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    ax.set_xlim(0, 1); ax.set_ylim(0.0, 1.0); ax.axis("off")

    ax.text(0.5, 0.975, "A confirmed customer order is changed", fontsize=8.6, ha="center",
            va="center", fontweight="bold", color=INK)

    steps = ["Sales\norder", "Stock\navailability", "Purchasing", "Production\nplanning",
             "Warehouse", "Transport", "Invoicing"]
    n = len(steps); w = 0.118; gap = (1 - 0.02 - n * w) / (n - 1)
    x0 = 0.01
    for i, t in enumerate(steps):
        x = x0 + i * (w + gap)
        box(ax, x, 0.80, w, 0.10, t, fs=6.8, fc=LGREY if i == 0 else "white", bold=(i == 0))
        if i < n - 1:
            arrow(ax, x + w, 0.85, x + w + gap, 0.85, lw=0.9)
    ax.text(0.01, 0.925, "Processes touched by the change", fontsize=6.8, color=GREY, ha="left", style="italic")

    # layer 1 band
    ax.add_patch(Rectangle((0.01, 0.675), 0.98, 0.085, fc="#f3f3f3", ec="#bdbdbd", lw=0.8))
    ax.text(0.02, 0.7175, "Layer 1\nAnchorage", fontsize=7.0, fontweight="bold", va="center", color=INK, linespacing=1.3)
    ax.text(0.30, 0.7175,
            "One shared data model and rule set: stock, prices, credit limits, audit trail.\n"
            "These stay correct while the order changes.",
            fontsize=6.5, va="center", color=INK, linespacing=1.4)

    rows = [
        (0.505, "Layer 2\nCapability",
         "means of change",
         "Change reaches downstream steps through events or interfaces (P2, P3).\n"
         "The order flow can be altered while running if process logic is separable (P1).\n"
         "An agent could propose a revised plan: feasible, not shown effective (P4).",
         "#ffffff"),
        (0.315, "Layer 3\nConversion",
         "makes capability usable",
         "Who may approve the change, and who is told.\n"
         "Whether the change can be explained, traced and reversed (P4, P5).\n"
         "Whether the people involved are ready to use the new route (P6).",
         "#ffffff"),
        (0.135, "Layer 4\nRealised agility",
         "what the business sees",
         "The change is absorbed, noticed in time and carried through all steps.\n"
         "Integrity and accountability are kept. Leftover workarounds feed back.",
         "#ffffff"),
    ]
    for y, title, sub, body, fc in rows:
        ax.add_patch(Rectangle((0.01, y), 0.98, 0.15, fc=fc, ec="#9a9a9a", lw=0.8))
        ax.text(0.02, y + 0.098, title, fontsize=7.0, fontweight="bold", va="center", color=INK, linespacing=1.3)
        ax.text(0.02, y + 0.030, sub, fontsize=6.2, va="center", color=GREY, style="italic")
        ax.text(0.30, y + 0.075, body, fontsize=6.5, va="center", color=INK, linespacing=1.45)

    for y in (0.675, 0.505, 0.315):
        arrow(ax, 0.5, y, 0.5, y - 0.02, lw=0.8)

    ax.text(0.01, 0.075,
            "Cloud or serverless hosting is not placed in the chain: the review found no evidence on its effect on agility (P7).",
            fontsize=6.3, color=GREY, va="center", ha="left")
    ax.text(0.01, 0.030,
            "Illustrative scenario built from the mechanisms in the reviewed studies. No included study observes the whole chain.",
            fontsize=6.3, color=GREY, va="center", ha="left", style="italic")

    fig.savefig("fig/fig_4_1_scenario.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


for f in (fig_focus, fig_scenario, fig_prisma, fig_streams, fig_codes, fig_years, fig_framework, fig_confidence):
    f()
print("figures written")
