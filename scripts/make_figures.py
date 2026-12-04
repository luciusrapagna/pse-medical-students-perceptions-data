# -*- coding: utf-8 -*-
"""Figures for: Medical students' perceptions of school-based PSE health education (Araruama, RJ).
Usage: python make_figures.py [en|pt|both]   (default: both)
Inputs: data/summary_*.csv in this repository.
Outputs: figures/*.png (600 dpi), *.tif (600 dpi, LZW) and *.pdf (vector); Portuguese files end in _PT."""
import os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data")
OUT = os.environ.get("FIG_OUT", os.path.join(ROOT, "figures"))
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "Arial", "font.size": 9, "axes.edgecolor": "#8a8984",
    "axes.linewidth": 0.6, "xtick.color": "#52514e", "ytick.color": "#52514e",
    "axes.labelcolor": "#0b0b0b", "text.color": "#0b0b0b", "pdf.fonttype": 42,
})
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e4e3df"
THEME_COL = {"T1": "#2a78d6", "T2": "#eb6834", "T3": "#1baf7a", "T4": "#eda100"}

TXT = {
 "en": {
  "theme": {"T1": "T1. Situated learning and an expanded\nunderstanding of care",
            "T2": "T2. Relational competencies for\nhealth education and care",
            "T3": "T3. Health education in the\nschool territory",
            "T4": "T4. Negotiating constraints and\nunpredictability"},
  "sub": {},
  "steps": [
    ("Setting", "PSE extension activities delivered by first-semester medical students (FAC-UNILAGOS)\n"
                "in municipal elementary schools of Araruama-RJ (Ensino Fundamental I and II; 2nd-9th grade)\n"
                "Topics: vaccination, oral health, mental health, healthy eating,\n"
                "COVID-19 prevention, culture of peace"),
    ("Data collection", "Individual semi-structured audio-recorded interviews after the school activity\n"
                        "(April-May 2026; 7-block guide; approx. 5 min each)\n"
                        "43 audio files \u2192 40 participants (3 interviews recorded in two fragments, merged)"),
    ("Preparation", "Automated transcription; anonymisation (P01-P40);\n"
                    "linkage key stored apart from analytic files\n"
                    "Analytic corpus: 29,043 words; median 654 words per interview (IQR 484-840)"),
    ("Reflexive\nthematic analysis", "Familiarisation \u2192 meaning units \u2192 initial codes \u2192 candidate categories\n"
                                    "\u2192 contextual recoding audit \u2192 themes reviewed, defined and named\n"
                                    "140 meaning units coded; 2 retained as context only"),
    ("Analytic output", "138 analytic meaning units \u2192 11 subthemes \u2192 4 themes\n"
                        "Participant-level matrices (N = 40): coverage, co-occurrence,\n"
                        "exploratory comparison by topic")],
  "centre": "School territory as an\narticulating learning context\n(first-semester medical students, N = 40)",
  "hdr": "{p}/40 participants ({pc}%) \u00b7 {u} units",
  "xlab": "Participants whose interview included the subtheme (% of N = 40)",
  "legend": "Theme",
  "topics": {"Vaccination": "Vaccination", "Oral health": "Oral health", "Mental health": "Mental health",
             "Healthy eating": "Healthy eating", "COVID-19 prevention": "COVID-19 prevention",
             "Culture of peace": "Culture of peace"},
  "A": "A. Theme coverage by activity topic", "B": "B. Participant-level co-occurrence",
  "cb": "% of participants in topic", "dec": ".", "suffix": "",
 },
 "pt": {
  "theme": {"T1": "T1. Aprendizagem situada e compreens\u00e3o\nampliada do cuidado",
            "T2": "T2. Compet\u00eancias relacionais para\neduca\u00e7\u00e3o em sa\u00fade e cuidado",
            "T3": "T3. Educa\u00e7\u00e3o em sa\u00fade no\nterrit\u00f3rio escolar",
            "T4": "T4. Lidando com limita\u00e7\u00f5es e\nimprevisibilidade"},
  "sub": {"S1.1": "Aprendizagem situada al\u00e9m da sala de aula",
          "S1.2": "Compreens\u00e3o ampliada do cuidado, da APS e do SUS",
          "S2.1": "Comunica\u00e7\u00e3o adaptada ao p\u00fablico e educa\u00e7\u00e3o em sa\u00fade",
          "S2.2": "Empatia, escuta ativa e cuidado humanizado",
          "S2.3": "Inclus\u00e3o e pr\u00e1tica adaptativa",
          "S3.1": "Estrat\u00e9gias educativas l\u00fadicas e ativas",
          "S3.2": "Engajamento e respostas percebidas dos escolares",
          "S3.3": "Escola como espa\u00e7o promotor de sa\u00fade e intersetorial",
          "S4.1": "Limita\u00e7\u00f5es operacionais e log\u00edsticas",
          "S4.2": "Adapta\u00e7\u00e3o pedag\u00f3gica e manejo da turma",
          "S4.3": "Preparo, trabalho em equipe e imprevisibilidade"},
  "steps": [
    ("Cen\u00e1rio", "A\u00e7\u00f5es extensionistas do PSE realizadas por estudantes do 1\u00ba per\u00edodo de Medicina (FAC-UNILAGOS)\n"
                 "em escolas municipais de Araruama-RJ (Ensino Fundamental I e II; 2\u00ba ao 9\u00ba ano)\n"
                 "Temas: vacina\u00e7\u00e3o, sa\u00fade bucal, sa\u00fade mental, alimenta\u00e7\u00e3o saud\u00e1vel,\n"
                 "preven\u00e7\u00e3o da COVID-19, cultura de paz"),
    ("Coleta de dados", "Entrevistas individuais semiestruturadas gravadas em \u00e1udio ap\u00f3s a a\u00e7\u00e3o na escola\n"
                        "(abril-maio de 2026; roteiro com 7 blocos; cerca de 5 min cada)\n"
                        "43 arquivos de \u00e1udio \u2192 40 participantes (3 entrevistas gravadas em dois fragmentos, unidos)"),
    ("Prepara\u00e7\u00e3o", "Transcri\u00e7\u00e3o autom\u00e1tica; anonimiza\u00e7\u00e3o (P01-P40);\n"
                    "chave de identifica\u00e7\u00e3o guardada separadamente dos arquivos de an\u00e1lise\n"
                    "Corpus anal\u00edtico: 29.043 palavras; mediana de 654 palavras por entrevista (IIQ 484-840)"),
    ("An\u00e1lise tem\u00e1tica\nreflexiva", "Familiariza\u00e7\u00e3o \u2192 unidades de sentido \u2192 c\u00f3digos iniciais \u2192 categorias candidatas\n"
                                  "\u2192 auditoria contextual da codifica\u00e7\u00e3o \u2192 temas revisados, definidos e nomeados\n"
                                  "140 unidades de sentido codificadas; 2 mantidas apenas como contexto"),
    ("Produto anal\u00edtico", "138 unidades de sentido \u2192 11 subtemas \u2192 4 temas\n"
                          "Matrizes por participante (N = 40): cobertura, coocorr\u00eancia\n"
                          "e compara\u00e7\u00e3o explorat\u00f3ria por tema da a\u00e7\u00e3o")],
  "centre": "Territ\u00f3rio escolar como contexto\narticulador da aprendizagem\n(estudantes do 1\u00ba per\u00edodo, N = 40)",
  "hdr": "{p}/40 participantes ({pc}%) \u00b7 {u} unidades",
  "xlab": "Participantes cuja entrevista incluiu o subtema (% de N = 40)",
  "legend": "Tema",
  "topics": {"Vaccination": "Vacina\u00e7\u00e3o", "Oral health": "Sa\u00fade bucal", "Mental health": "Sa\u00fade mental",
             "Healthy eating": "Alimenta\u00e7\u00e3o saud\u00e1vel", "COVID-19 prevention": "Preven\u00e7\u00e3o da COVID-19",
             "Culture of peace": "Cultura de paz"},
  "A": "A. Cobertura dos temas por tema da a\u00e7\u00e3o", "B": "B. Coocorr\u00eancia por participante",
  "cb": "% dos participantes do grupo", "dec": ",", "suffix": "_PT",
 },
}

def save(fig, name):
    for ext, kw in (("png", {"dpi": 600}), ("pdf", {})):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), bbox_inches="tight", facecolor="white", **kw)
    plt.close(fig)

def box(ax, x, y, w, h, text, fc="#f4f3f0", ec=MUTED, fs=8.2, weight="normal", color=INK, lw=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.012", fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, weight=weight,
            color=color, linespacing=1.3, wrap=True)

def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, shrinkA=0, shrinkB=0))

def build(lang):
    L = TXT[lang]; sfx = L["suffix"]
    f = lambda v, d=1: f"{v:.{d}f}".replace(".", L["dec"])
    sub = pd.read_csv(os.path.join(SRC, "summary_subtheme_summary.csv"), encoding="utf-8-sig")
    th = pd.read_csv(os.path.join(SRC, "summary_theme_summary.csv"), encoding="utf-8-sig")
    if L["sub"]:
        sub["Final subtheme"] = sub["Final subtheme ID"].map(L["sub"])

    # Figure 1
    fig, ax = plt.subplots(figsize=(8.2, 6.4)); ax.set_xlim(-0.01, 1.01); ax.set_ylim(0, 1); ax.axis("off")
    H, gap, top, PAD = 0.135, 0.068, 0.985, 0.008   # PAD = FancyBboxPatch pad (box grows by PAD on each side)
    for i, (lab, txt) in enumerate(L["steps"]):
        y = top - (i + 1) * H - i * gap
        box(ax, 0.0, y, 0.2, H, lab, fc="#2a78d6", ec="#2a78d6", color="white", weight="bold", fs=8.6)
        box(ax, 0.23, y, 0.77, H, txt, fs=7.1 if lang == "pt" else 7.3)
        if i < len(L["steps"]) - 1:
            # from just below this box's visible edge to just above the next box's visible edge
            # box i spans y..y+H; next box top edge is at y - gap (+PAD visible)
            arrow(ax, 0.615, y - PAD - 0.006, 0.615, y - gap + PAD + 0.008)
    save(fig, "Figure_1_study_flow" + sfx)

    # Figure 2
    fig, ax = plt.subplots(figsize=(8.2, 7.0)); ax.set_xlim(-0.01, 1.01); ax.set_ylim(-0.01, 1.01); ax.axis("off")
    box(ax, 0.31, 0.435, 0.38, 0.12, L["centre"], fc="white", ec=INK, fs=8.4, weight="bold", lw=1.1)
    pos = {"T1": (0.0, 0.62), "T2": (0.52, 0.62), "T3": (0.0, 0.015), "T4": (0.52, 0.015)}
    W, HH = 0.48, 0.36
    for t, (x, y) in pos.items():
        r = th[th["Theme"] == t].iloc[0]; col = THEME_COL[t]
        ax.add_patch(FancyBboxPatch((x, y), W, HH, boxstyle="round,pad=0.006,rounding_size=0.015", fc="white", ec=col, lw=1.6))
        ax.add_patch(FancyBboxPatch((x, y + HH - 0.085), W, 0.085, boxstyle="round,pad=0.006,rounding_size=0.015", fc=col, ec=col, lw=1.6))
        ax.text(x + 0.012, y + HH - 0.042, L["theme"][t], fontsize=7.6, linespacing=1.15, weight="bold",
                color="white" if t in ("T1", "T2") else INK, va="center")
        ax.text(x + W - 0.012, y + HH - 0.105,
                L["hdr"].format(p=int(r["Participants"]), pc=f(r["Participants (%)"]), u=int(r["Meaning units"])),
                fontsize=7, color=INK2, ha="right", va="center")
        s = sub[sub["Final theme ID"] == t]
        for j, (_, rr) in enumerate(s.iterrows()):
            yy = y + HH - 0.155 - j * 0.065; frac = rr["Participants"] / 40
            ax.add_patch(plt.Rectangle((x + 0.015, yy - 0.012), 0.11, 0.024, fc=GRID, ec="none"))
            ax.add_patch(plt.Rectangle((x + 0.015, yy - 0.012), 0.11 * frac, 0.024, fc=col, ec="none"))
            label = rr["Final subtheme"]
            if len(label) > 34:
                cut = label[:34].rfind(" "); label = label[:cut] + "\n" + label[cut + 1:]
            ax.text(x + 0.135, yy, f"{rr['Final subtheme ID']} {label}  (n = {int(rr['Participants'])})",
                    fontsize=6.7, va="center", color=INK, linespacing=1.15)
    # centre box visible edges: 0.435-0.008 (bottom) and 0.555+0.008 (top); theme boxes grow by 0.006 plus line width
    for t, (x, y) in pos.items():
        cx = x + W / 2
        if y > 0.5:   # upper themes: from centre top edge up to theme bottom edge
            arrow(ax, 0.42 if x < 0.3 else 0.58, 0.555 + 0.008 + 0.006, cx, y - 0.006 - 0.012)
        else:         # lower themes: from centre bottom edge down to theme top edge
            arrow(ax, 0.42 if x < 0.3 else 0.58, 0.435 - 0.008 - 0.006, cx, y + HH + 0.006 + 0.012)
    save(fig, "Figure_2_thematic_map" + sfx)

    # Figure 3
    s = sub.copy(); s["label"] = s["Final subtheme ID"] + "  " + s["Final subtheme"]
    s = s.iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ypos, yl, cols, vals, ns = [], [], [], [], []
    k = 0
    for t in ["T4", "T3", "T2", "T1"]:
        for _, r in s[s["Final theme ID"] == t].iterrows():
            ypos.append(k); yl.append(r["label"]); cols.append(THEME_COL[t])
            vals.append(r["Participants (%)"]); ns.append(r["Participants"]); k += 1
        k += 0.6
    ax.barh(ypos, vals, height=0.62, color=cols, edgecolor="white", linewidth=1)
    for yy, v, n in zip(ypos, vals, ns):
        ax.text(v + 1, yy, f"{int(n)} ({f(v)}%)", va="center", fontsize=7.5, color=INK2)
    ax.set_yticks(ypos); ax.set_yticklabels(yl, fontsize=7.6)
    ax.set_xlim(0, 85); ax.set_xlabel(L["xlab"])
    ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.tick_params(axis="y", length=0)
    handles = [plt.Rectangle((0, 0), 1, 1, color=THEME_COL[t]) for t in ["T1", "T2", "T3", "T4"]]
    ax.legend(handles, [L["theme"][t].replace("\n", " ") for t in ["T1", "T2", "T3", "T4"]],
              loc="lower right", fontsize=6.8, frameon=False, title=L["legend"], title_fontsize=7.2)
    save(fig, "Figure_3_subtheme_coverage" + sfx)

    # Figure 4
    tbi = pd.read_csv(os.path.join(SRC, "summary_themes_by_intervention.csv"), encoding="utf-8-sig")
    order = ["Vaccination", "Oral health", "Mental health", "Healthy eating", "COVID-19 prevention", "Culture of peace"]
    nmap = tbi.groupby("Intervention")["Intervention N"].first()
    P = tbi.pivot(index="Intervention", columns="Theme", values="Percent").loc[order]
    C = tbi.pivot(index="Intervention", columns="Theme", values="Participants with theme").loc[order]
    blues = LinearSegmentedColormap.from_list("b", ["#f2f7fd", "#9cc3ee", "#2a78d6", "#123f78"])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [1.35, 1]})
    im = a1.imshow(P.values, cmap=blues, vmin=0, vmax=100, aspect="auto")
    for i in range(P.shape[0]):
        for j in range(P.shape[1]):
            v = P.values[i, j]
            a1.text(j, i, f"{int(C.values[i, j])}/{int(nmap[order[i]])}\n{v:.0f}%", ha="center", va="center",
                    fontsize=6.6, color="white" if v >= 60 else INK, linespacing=1.1)
    a1.set_xticks(range(4)); a1.set_xticklabels(["T1", "T2", "T3", "T4"])
    a1.set_yticks(range(len(order)))
    a1.set_yticklabels([f"{L['topics'][o]} (n = {int(nmap[o])})" for o in order], fontsize=7.4)
    a1.set_title(L["A"], fontsize=8.6, loc="left", weight="bold"); a1.tick_params(length=0)
    for sp in a1.spines.values(): sp.set_visible(False)
    cb = fig.colorbar(im, ax=a1, fraction=0.04, pad=0.02); cb.set_label(L["cb"], fontsize=7)
    cb.ax.tick_params(labelsize=6.5); cb.outline.set_visible(False)
    co = pd.read_csv(os.path.join(SRC, "summary_theme_cooccurrence_matrix.csv"), encoding="utf-8-sig", index_col=0)
    M = co.values.astype(float)
    a2.imshow(np.where(np.triu(np.ones_like(M, dtype=bool), k=1), np.nan, M), cmap=blues, vmin=0, vmax=40)
    for i in range(4):
        for j in range(i + 1):
            a2.text(j, i, f"{int(M[i, j])}", ha="center", va="center", fontsize=8,
                    color="white" if M[i, j] >= 24 else INK, weight="bold" if i == j else "normal")
    a2.set_xticks(range(4)); a2.set_xticklabels(co.columns); a2.set_yticks(range(4)); a2.set_yticklabels(co.index)
    a2.set_title(L["B"], fontsize=8.6, loc="left", weight="bold"); a2.tick_params(length=0)
    for sp in a2.spines.values(): sp.set_visible(False)
    fig.tight_layout(w_pad=2.2)
    save(fig, "Figure_4_heatmaps" + sfx)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "both"
    for lg in (["en", "pt"] if arg == "both" else [arg]):
        build(lg)
    print("figures written to", OUT)
