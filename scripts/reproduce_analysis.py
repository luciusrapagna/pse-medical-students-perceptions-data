# -*- coding: utf-8 -*-
"""Reproduces every number reported in the manuscript from the de-identified data in ../data.

Usage:  python scripts/reproduce_analysis.py
Output: results/analysis_report.txt and results/*.csv
"""
from pathlib import Path
import pandas as pd
from scipy.stats import kruskal, spearmanr

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "results"
OUT.mkdir(exist_ok=True)

units = pd.read_csv(DATA / "coded_meaning_units_deidentified.csv")
part = pd.read_csv(DATA / "participant_level_matrix.csv")
N, U = len(part), len(units)
lines = [f"Participants: {N}   Analytic meaning units: {U}   Words: {part.interview_words.sum():,}"]

# 1. Theme and subtheme coverage (participant level; a participant counts once per code)
def coverage(col):
    g = units.groupby(col).agg(participants=("participant_id", "nunique"), meaning_units=("meaning_unit_id", "size"))
    g["participants_pct"] = (100 * g.participants / N).round(1)
    g["meaning_units_pct"] = (100 * g.meaning_units / U).round(1)
    return g
th, sub = coverage("theme_id"), coverage("subtheme_id")
th.to_csv(OUT / "theme_coverage.csv"); sub.to_csv(OUT / "subtheme_coverage.csv")
lines += ["", "THEME COVERAGE", th.to_string(), "", "SUBTHEME COVERAGE", sub.to_string()]

# 2. Co-occurrence matrix (participants with both themes)
T = ["T1", "T2", "T3", "T4"]
co = pd.DataFrame({a: {b: int(((part[a] == 1) & (part[b] == 1)).sum()) for b in T} for a in T})
co.to_csv(OUT / "theme_cooccurrence.csv")
lines += ["", "CO-OCCURRENCE (participants)", co.to_string()]

# 3. Descriptives by activity topic (Table 1)
q = lambda s: f"{s.median():.0f} ({s.quantile(.25):.0f}-{s.quantile(.75):.0f})"
t1 = part.groupby("activity_topic").agg(n=("participant_id", "size"), words=("interview_words", q),
                                        units=("meaning_units", q), themes_mean=("n_themes", "mean"), themes_sd=("n_themes", "std")).round(2)
t1.to_csv(OUT / "table1_by_topic.csv")
lines += ["", "TABLE 1 BY TOPIC", t1.to_string(),
          f"Overall: words {q(part.interview_words)}; units {q(part.meaning_units)} (range {part.meaning_units.min()}-{part.meaning_units.max()}); "
          f"themes {part.n_themes.mean():.2f} (SD {part.n_themes.std():.2f}), median {part.n_themes.median():.0f}"]

# 4. Exploratory tests
groups = [g for _, g in part.groupby("activity_topic")]
h1 = kruskal(*[g.n_themes for g in groups]); h2 = kruskal(*[g.interview_words for g in groups])
rho = spearmanr(part.interview_words, part.n_themes)
lines += ["", "EXPLORATORY TESTS",
          f"Themes per participant by topic: Kruskal-Wallis H = {h1.statistic:.2f}, p = {h1.pvalue:.3f}",
          f"Words per interview by topic:    Kruskal-Wallis H = {h2.statistic:.2f}, p = {h2.pvalue:.3f}",
          f"Words vs themes:                 Spearman rho = {rho.statistic:.2f}, p = {rho.pvalue:.3f}"]

(OUT / "analysis_report.txt").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
