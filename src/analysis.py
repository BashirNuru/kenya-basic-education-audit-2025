"""Produce the figures and summary tables used in the README.

Usage:
    python src/analysis.py [csv] [figures_dir]
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "processed" / "sdbe_audit_fy2024-25_data.csv"
FIG = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "reports" / "figures"

BLUE, LIGHT, GREY, TEXT, MUTED = "#2a78d6", "#b5cff0", "#c4c4bb", "#1f1f1f", "#6b6b6b"
SOURCE = "Source: Report of the Auditor-General on the State Department for Basic Education, FY ended 30 June 2025"

plt.rcParams.update({
    "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": MUTED, "axes.titleweight": "bold", "axes.titlesize": 12,
    "axes.titlelocation": "left", "figure.dpi": 150, "savefig.bbox": "tight",
})


def load(path: Path = CSV) -> pd.DataFrame:
    df = pd.read_csv(path)
    for col in ["budget_or_target", "actual", "variance", "pct_of_budget_or_target"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def footer(fig, text=SOURCE):
    fig.text(0.01, -0.5 / fig.get_figheight(), text, fontsize=7.5, color=MUTED, ha="left")


def capitation_yoy(df: pd.DataFrame) -> plt.Figure:
    cap = df[(df.section == "Capitation") & df.budget_or_target.notna()].copy()
    cap["name"] = cap.indicator.str.replace(" capitation", "", regex=False)
    cap = cap.sort_values("budget_or_target")
    prev, cur = cap.budget_or_target / 1e9, cap.actual / 1e9
    change = (cur - prev) / prev * 100
    total_change = (cur.sum() - prev.sum()) / prev.sum() * 100
    fig, ax = plt.subplots(figsize=(8, 3.8))
    y = range(len(cap))
    ax.barh([i + 0.2 for i in y], prev, height=0.38, color=LIGHT, label="FY2023/24")
    ax.barh([i - 0.2 for i in y], cur, height=0.38, color=BLUE, label="FY2024/25")
    for i, (p, c, ch) in enumerate(zip(prev, cur, change)):
        ax.text(p + 0.8, i + 0.2, f"{p:.2f}", va="center", color=MUTED, fontsize=9)
        ax.text(c + 0.8, i - 0.2, f"{c:.2f} ({ch:+.1f}%)", va="center", color=TEXT, fontsize=9)
    ax.set_yticks(list(y), cap.name)
    ax.set_xlabel("Kshs billion")
    ax.set_xlim(0, prev.max() * 1.25)
    ax.set_title(f"Capitation fell {abs(total_change):.0f}% in a year, led by Free Day Secondary\n"
                 f"Kshs {prev.sum():.1f} bn (FY2023/24) to Kshs {cur.sum():.1f} bn (FY2024/25)")
    ax.legend(frameon=False, loc="lower right")
    footer(fig, SOURCE + ", pp. 54-55, 104-105")
    return fig


def targets_scorecard(df: pd.DataFrame) -> plt.Figure:
    t = df[df.section == "Performance against targets"].copy()
    build_words = ["classroom", "aborator", "renovated", "WASH", "computing", "desktop", "teacher training colleges", "asbestos"]
    t["build"] = t.indicator.str.contains("|".join(build_words), case=False)
    t["pct"] = t.actual / t.budget_or_target * 100
    t = t.sort_values("pct")
    fig, ax = plt.subplots(figsize=(8.5, 7))
    colors = [BLUE if b else GREY for b in t.build]
    ax.barh(t.indicator, t.pct.clip(upper=130), color=colors)
    ax.axvline(100, color=MUTED, ls="--", lw=1)
    ax.text(101.5, len(t) - 0.4, "100% of target", ha="left", va="bottom", color=MUTED, fontsize=8)
    for i, (p, a, tg, b) in enumerate(zip(t.pct, t.actual, t.budget_or_target, t.build)):
        if p == 0:
            ax.plot(0, i, "o", color=BLUE, ms=4)
        ax.text(136, i, f"{p:.0f}%  ({a:,.0f} / {tg:,.0f})", va="center", fontsize=8, color=BLUE if b else MUTED)
    ax.set_xlim(0, 130)
    ax.set_xlabel("% of FY2024/25 target achieved")
    zeros, builds = int(((t.pct == 0) & t.build).sum()), int(t.build.sum())
    ax.set_title(f"{zeros} of {builds} infrastructure targets (blue) delivered nothing;\nenrolment and exam targets came close")
    footer(fig, SOURCE + ", pp. 22-37 (department's self-reported figures)")
    return fig


def spending_composition(df: pd.DataFrame) -> plt.Figure:
    p = df[(df.section == "Budget vs actual - payments") & (df.indicator != "Total payments")].sort_values("actual")
    share = p.actual / p.actual.sum() * 100
    fig, ax = plt.subplots(figsize=(8, 3.2))
    colors = [BLUE if i == len(p) - 1 else GREY for i in range(len(p))]
    ax.barh(p.indicator, p.actual / 1e9, color=colors)
    for i, (v, s, u) in enumerate(zip(p.actual / 1e9, share, p.pct_of_budget_or_target)):
        ax.text(v + 1, i, f"Kshs {v:.2f} bn  ({s:.1f}% of spend; {u:.0f}% of budget)", va="center", fontsize=8.5)
    ax.set_xlim(0, p.actual.max() / 1e9 * 1.6)
    ax.set_xlabel("Kshs billion, FY2024/25 actual payments")
    ax.set_title(f"{share.iloc[-1]:.0f}% of payments are grants and subsidies, mostly capitation")
    footer(fig, SOURCE + ", p. 67")
    return fig


def programme_execution(df: pd.DataFrame) -> plt.Figure:
    p = df[(df.section == "Programme execution") & (df.note == "sub-programme") & (df.budget_or_target > 0)].copy()
    p["gap"] = p.budget_or_target - p.actual
    p = p.sort_values("gap")
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = [BLUE if g == p.gap.max() else GREY for g in p.gap]
    ax.barh(p.indicator, p.gap / 1e6, color=colors)
    ax.axvline(0, color=MUTED, lw=0.8)
    ax.set_xlabel("Kshs million unspent (negative = overspent)")
    ax.set_title("Free Primary Education left the largest unspent balance\n(Kshs 1.25 bn of Kshs 24.0 bn)")
    footer(fig, SOURCE + ", p. 70")
    return fig


def infrastructure_grants() -> plt.Figure:
    # Figures from the Auditor-General's report, p. 57 (Basis for Conclusion, item 1).
    groups = ["209 approved schools", "106 schools not on\napproved list", "11 overfunded schools", "57 underfunded schools"]
    approved = [756.5, 0, 97.0, 377.5]
    received = [84.0, 672.5, 381.0, 181.5]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    y = range(len(groups))
    ax.barh([i + 0.2 for i in y], approved, height=0.38, color=GREY, label="Approved budget")
    ax.barh([i - 0.2 for i in y], received, height=0.38, color=BLUE, label="Actually received")
    for i, (a, r) in enumerate(zip(approved, received)):
        ax.text(a + 8, i + 0.2, f"{a:,.1f}", va="center", fontsize=8.5, color=MUTED)
        ax.text(r + 8, i - 0.2, f"{r:,.1f}", va="center", fontsize=8.5)
    ax.set_yticks(list(y), groups)
    ax.invert_yaxis()
    ax.set_xlabel("Kshs million")
    ax.set_xlim(0, 900)
    ax.legend(frameon=False, loc="lower right")
    ax.set_title("Approved schools got 11% of their infrastructure grants\nwhile Kshs 672.5 m went to schools never approved")
    footer(fig, SOURCE + ", p. 57")
    return fig


def headline_numbers(df: pd.DataFrame) -> pd.DataFrame:
    get = lambda sec, ind: df[(df.section == sec) & (df.indicator == ind)].iloc[0]
    rec = get("Budget vs actual - receipts", "Total receipts")
    prev = get("Budget vs actual - receipts", "Total receipts (prior year)")
    cap = get("Capitation", "Total capitation not confirmed by auditor")
    exp = get("Statement of financial performance", "Total expenses (as printed)")
    staff = get("Staffing", "Staff in post vs approved establishment (Auditor-General)")
    return pd.DataFrame([
        ("Receipts FY2024/25 (Kshs bn)", round(rec.actual / 1e9, 2), 67),
        ("Receipts as % of final budget", round(rec.pct_of_budget_or_target, 1), 67),
        ("Change in receipts vs FY2023/24 (%)", round((rec.actual - prev.actual) / prev.actual * 100, 1), "67, 105"),
        ("Capitation not confirmed (Kshs bn)", round(cap.actual / 1e9, 2), 55),
        ("Unconfirmed capitation as % of expenses", round(cap.actual / exp.actual * 100, 1), "55, 63"),
        ("Staff in post as % of establishment", round(staff.actual / staff.budget_or_target * 100, 1), 60),
    ], columns=["measure", "value", "pdf_page"])


def main() -> None:
    plt.switch_backend("Agg")
    df = load()
    FIG.mkdir(parents=True, exist_ok=True)
    for name, fig in [("capitation_yoy", capitation_yoy(df)), ("targets_scorecard", targets_scorecard(df)),
                      ("spending_composition", spending_composition(df)), ("programme_execution", programme_execution(df)),
                      ("infrastructure_grants", infrastructure_grants())]:
        fig.savefig(FIG / f"{name}.png")
        plt.close(fig)
        print(f"Saved {FIG / name}.png")
    print(headline_numbers(df).to_string(index=False))


if __name__ == "__main__":
    main()
