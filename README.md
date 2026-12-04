# Medical students' perceptions of the School Health Program (PSE), Araruama, Brazil: data and code

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24836290.svg)](https://doi.org/10.5281/zenodo.24836290)

Data and code supporting the manuscript **"Learning health promotion by teaching it: a qualitative study of first-semester medical students' experiences in Brazil's School Health Program"** (*Aprender promoção da saúde ensinando-a: estudo qualitativo com estudantes do primeiro período de Medicina no Programa Saúde na Escola*).

> **Versão em português** logo abaixo.

## Study in brief

- **Design:** qualitative descriptive study, reflexive thematic analysis (Braun & Clarke), reported per COREQ/SRQR.
- **Setting:** curricular extension activities of the School Health Program (*Programa Saúde na Escola*, PSE) in municipal elementary schools (*Ensino Fundamental* I and II, 2nd–9th grade) of Araruama, Rio de Janeiro, Brazil, first semester of 2026.
- **Participants:** 40 first-semester medical students of Faculdade União Araruama de Ensino (FAC-UNILAGOS), interviewed individually after delivering activities on vaccination, oral health, mental health, healthy eating, COVID-19 prevention or a culture of peace.
- **Analytic output:** 138 meaning units → 11 subthemes → 4 themes.
- **Ethics:** umbrella project on medical education in the PSE, CAAE 98036126.9.0000.0369, approval report no. 8.454.900.

## What is (and is not) in this repository

| Included | Not included (confidential) |
|---|---|
| De-identified coded meaning units (codes only, no speech) | Audio recordings |
| Participant-level matrix (participant code × topic × themes) | Transcripts, full or partial |
| Codebook (themes and subthemes, EN/PT) | Linkage key between codes and identities |
| Summary tables, analysis and figure scripts, figures (EN/PT) | Interview dates and school names |
| Interview guide (EN/PT) | |

The informed consent form authorises use of the data exclusively for scientific purposes, with participants identified only by alphanumeric codes. Verbatim speech and recordings are therefore **not** shared. The illustrative quotations published in the article are the only excerpts made public. Requests for access to further material for verification should be sent to the corresponding author and depend on approval by the Research Ethics Committee.

## Repository structure

```
data/
  coded_meaning_units_deidentified.csv   138 analytic meaning units (codes only)
  participant_level_matrix.csv           40 participants: topic, words, units, themes present
  codebook.csv                           11 subthemes / 4 themes with definitions (EN/PT)
  summary_*.csv                          aggregated tables used in the figures
scripts/
  reproduce_analysis.py                  recomputes every number reported in the manuscript
  make_figures.py                        rebuilds Figures 1–4 in English and Portuguese (_PT)
figures/                                 Figures 1–4, PNG (600 dpi) and PDF (vector)
docs/interview_guide.md                  semi-structured interview guide (EN/PT)
```

## Data dictionary

**coded_meaning_units_deidentified.csv**

| Column | Description |
|---|---|
| meaning_unit_id | Identifier of the analytic meaning unit (MU001–MU140; two contextual units excluded) |
| participant_id | Anonymous participant code (P01–P40) |
| activity_topic | PSE activity topic delivered by the participant |
| theme_id | Final theme (T1–T4, see codebook) |
| subtheme_id | Final subtheme (S1.1–S4.3, see codebook) |

**participant_level_matrix.csv**

| Column | Description |
|---|---|
| participant_id | Anonymous participant code |
| activity_topic | PSE activity topic |
| interview_words | Words in the de-duplicated analytic transcript |
| semester | Medical course semester (all = 1) |
| meaning_units | Number of analytic meaning units coded for the participant |
| T1–T4 | 1 if the participant's interview contained the theme, otherwise 0 |
| n_themes | Number of themes present (1–4) |

Counts describe the qualitative dataset and are **not** prevalence estimates. Meaning units are not independent observations; comparisons use the participant as the unit.

## How to reproduce

```bash
python -m pip install -r requirements.txt
python scripts/reproduce_analysis.py     # writes results/analysis_report.txt
python scripts/make_figures.py both      # rewrites figures/ (EN and _PT)
```

Expected key results: themes T1 25/40, T2 31/40, T3 34/40, T4 19/40; Kruskal–Wallis for themes per participant across topics H = 1.62, p = 0.899; Spearman ρ (words × themes) = 0.19, p = 0.243.

## Licence

Data, documentation and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT (see `LICENSE`).

## How to cite

RAPAGNA, L. C. **Medical students' perceptions of the School Health Program (PSE), Araruama, Brazil**: de-identified coded data and analysis code. Version 1.0.0. Genève: Zenodo, 2026. DOI: https://doi.org/10.5281/zenodo.24836290.

The DOI above identifies version 1.0.0; https://doi.org/10.5281/zenodo.24836289 always resolves to the latest version.

---

## Versão em português

Dados e código do manuscrito **"Aprender promoção da saúde ensinando-a: estudo qualitativo com estudantes do primeiro período de Medicina no Programa Saúde na Escola"**.

- **Delineamento:** estudo qualitativo descritivo com análise temática reflexiva (COREQ/SRQR).
- **Cenário:** ações de extensão curricular do Programa Saúde na Escola (PSE) em escolas municipais de Ensino Fundamental I e II (2º ao 9º ano) de Araruama (RJ), primeiro semestre de 2026.
- **Participantes:** 40 estudantes do 1º período de Medicina da FAC-UNILAGOS.
- **Ética:** projeto guarda-chuva, CAAE 98036126.9.0000.0369, parecer nº 8.454.900.

**O que está aqui:** unidades de sentido codificadas sem trechos de fala, matriz por participante, codebook, tabelas-resumo, scripts, figuras e roteiro da entrevista.
**O que não está:** áudios, transcrições, chave de identificação, datas e nomes das escolas. O TCLE autoriza o uso exclusivamente científico, com identificação por códigos; por isso as falas não são compartilhadas, exceto as citações publicadas no artigo.

**Reprodução:** `python scripts/reproduce_analysis.py` recalcula todos os números do artigo; `python scripts/make_figures.py both` refaz as Figuras 1–4 em inglês e português.

**Licença:** dados e figuras CC BY 4.0; código MIT.
