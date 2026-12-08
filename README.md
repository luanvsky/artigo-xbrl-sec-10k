# Empirical Characterization of XBRL Validation Defects in SEC 10-K Filings

[![DOI](https://img.shields.io/badge/DOI-pending-blue)](https://github.com/luanvsky/artigo-xbrl-sec-10k)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Paper](https://img.shields.io/badge/Paper-Portugu%C3%AAs%20%7C%20English-orange)](https://github.com/luanvsky/artigo-xbrl-sec-10k)

> **Empirical Software Engineering** • **XBRL Validation** • **SEC EFM** • **Arelle** • **Reproducible Measurement**

This repository contains the complete artifact package for the paper **"Empirical Characterization of XBRL Validation Defects in SEC 10-K Filings (U.S. Securities and Exchange Commission)"** — a regular paper for the SBSI *Ideias e Resultados Emergentes* track.

## 📋 Overview

XBRL filings are machine-readable artifacts validated by rule engines before publication, yet the **residual validation defects** that survive these checks have not been quantitatively characterized. This study measures which classes of validation findings remain in SEC 10-K filings and how they distribute across filings.

**Key findings:**
- **10,764 referenced occurrences** extracted from 4,547 log entries across 100 randomly sampled 10-K filings (Q1 2026)
- **8 defect classes** effectively observed (3 absent: `FORMULA`, `EXTENSAO`, `NAO_CLASSIFICAVEL`)
- **Occurrence frequency vs. filing prevalence diverge**: Structural/Schema leads occurrences (31.40%) but affects only 9.38% of filings; Inline XBRL Presentation affects 86.46% of filings but only 13.72% of occurrences
- **Concentration effect**: 4 codes in 3 filings account for 60% of all occurrences
- **Validator near-deterministic**: 99/100 filing pairs equivalent after normalization (κ = 0.918, 95% CI 0.789–1.000)

## 📁 Repository Structure

```
.
├── Artigo_XBRL_pt-BR.tex          # Portuguese LaTeX source (camera-ready)
├── Artigo_XBRL_pt-BR.md           # Portuguese Markdown source
├── Artigo_XBRL_pt-BR.pdf          # Compiled PDF (25 pages)
├── Artigo_XBRL_en-US.md           # English Markdown version
├──
├── # Experimental Protocol & Planning
├── Protocolo_XBRL_v0.1.md         # Full experimental protocol (RQs, hypotheses, variables, taxonomy)
├── Meta_Experimental_XBRL.md      # Meta-experimental document (checklist, validation fronts, pilot design)
├── Hipoteses_e_Planejamento.md    # Hypotheses and planning notes
├──
├── # Pilot Study
├── Relatorio_Piloto_SEC_2026Q2.md # Pilot report (10 filings, 20 executions, 198 occurrences, 5 log codes)
├── piloto_SEC/
│   └── manifest.json              # Pilot provenance (SHA-256, URLs, logs, config)
├──
├── # Main Study
├── amostra_principal_SEC/
│   └── manifest.json              # Main sample provenance (100 filings, 200 executions, SHA-256)
├──
├── # Classification Instrument
├── Codebook_Classificacao_XBRL_v0.1.md      # 11-class taxonomy with decision rules
├── Guia_Codificador_XBRL_v0.1.md            # Coder guide with resolved examples
├──
├── # Reproducibility Pipeline
├── Executar_Piloto_SEC.py         # Selection, download, double validation, extraction, deduplication
├── Analisar_Codificacoes_XBRL.py  # Kappa, class frequencies, confidence intervals
└── requirements.txt               # Python dependencies
```

## 🔬 Methodology

The study follows the **experiment script** defined by Colaço Junior & Colaco (2026), structured from **Objective Definition** onward:

| Phase | Description |
|-------|-------------|
| **3.1 Objective Definition** | GQM: Analyze SEC XBRL instances for characterization of defect class/frequency |
| **3.2 Planning** | RQs/hypotheses fixed a priori; random sample (n=100) from 4,262 eligible Q1 2026 filings; seed `20261220` |
| **3.2.3 Instrument** | Arelle 2.45.3 + `efm-blocking` + EFM v78 + SEC Inline Transforms 19.2 + Xule/DQCRT 3.0.30057 |
| **3.2.4 Pilot** | 10 filings (Q2 2026) validated instrument, extraction, codebook calibration |
| **3.3 Operation** | Double validation per filing (200 executions); plugin activation confirmed by log content |
| **3.4 Analysis** | 7-step: extraction → normalization → unit definition → classification → frequency → CI → reliability → hypothesis test |
| **3.5 Packaging** | All artifacts (pipeline, manifests, spreadsheets, guides) available for audit/replication |

**Threats to validity** organized per scientific methodology macro-division:
- **Construct** (6.1): findings as proxies; analysis unit choice
- **Internal** (6.2): instrument configuration; validator determinism
- **Conclusion** (6.3): kappa estimation on 30 message types; pilot coding reliability
- **External** (6.4): sample scope (10-K Q1 2026); observation concentration; `efm` vs `efm-blocking` not compared

## 🛠️ Reproducibility

### Prerequisites
- Python 3.12+
- Arelle 2.45.3 (64-bit) with plugins: `Arelle-EDGAR` (commit `4891c4c`), `dqc_us_rules` (commit `819f102`)
- Windows 64-bit (for exact replication)

### Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Run pilot (downloads 10 filings, validates twice, extracts occurrences)
python Executar_Piloto_SEC.py

# Analyze coder agreement and class frequencies
python Analisar_Codificacoes_XBRL.py
```

### Provenance Verification
Every XBRL package is registered with SHA-256 in the manifests:
- `piloto_SEC/manifest.json` — 10 pilot packages
- `amostra_principal_SEC/manifest.json` — 100 main sample packages

Manifests also record: Arelle version, Python version, plugin commits, source URLs, validation logs.

## 📊 Results Summary

| Class | Occurrences | Proportion | Filings | Prevalence |
|-------|------------:|-----------:|--------:|-----------:|
| `ESTRUTURA_SCHEMA` | 3,380 | 31.40% | 9 | 9.38% |
| `DIMENSIONAL` | 3,233 | 30.04% | 3 | 3.12% |
| `TAXONOMIA_CONCEITO` | 2,648 | 24.60% | 75 | 78.12% |
| `IXBRL_EXIBICAO` | 1,477 | 13.72% | 83 | 86.46% |
| `CALCULO` | 11 | 0.10% | 3 | 3.12% |
| `REGRA_SEMANTICA` | 9 | 0.08% | 3 | 3.12% |
| `CONSISTENCIA` | 4 | 0.04% | 2 | 2.08% |
| `TIPO_FORMATO` | 2 | 0.02% | 1 | 1.04% |

**Hypothesis outcomes:**
- H1 (Structural most prevalent): **Partially supported** (occurrence level only)
- H2 (Structural + Type/Format > others): **Not supported**
- H3 (κ ≥ 0.61): **Supported** (κ = 0.918)
- H4 (Deterministic): **Supported** (99/100 equivalent)

## 📚 References

**Base study:** Skrypnyk & Ivanovych (2026) — *Integration of XBRL Technology in Public Sector Financial Reporting*

**Experiment script:** Colaço Junior & Colaco (2026) — *Evaluation of a Process for the Experimental Development of Data Mining, AI, and Data Science Applications Aligned with the Strategic Planning* [ResearchGate](https://www.researchgate.net/publication/365842363_EVALUATION_OF_A_PROCESS_FOR_THE_EXPERIMENTAL_DEVELOPMENT_OF_DATA_MINING_AI_AND_DATA_SCIENCE_APPLICATIONS_ALIGNED_WITH_THE_STRATEGIC_PLANNING)

**Validator stack:** Arelle 2.45.3, SEC EFM v78, SEC Inline Transforms 19.2, Xule/DQCRT 3.0.30057

## 👥 Authors

- **Victor Cesar Santos de Melo** — Conception, pipeline, data collection/analysis, manuscript
- **Prof. Dr. Fabio Gomes Rocha** — Supervision, manuscript review
- **Prof. Dr. Methanias Colaco Junior** — Supervision, manuscript review, experiment script author
- **Second coder** (financial auditing professional) — Independent classification, coding guide review

## 📄 License

- **Paper text**: MIT License (see `LICENSE`)
- **SEC filings**: Public domain (EDGAR)
- **Arelle & plugins**: Respective licenses (cited by commit)
- **Derived artifacts** (logs, counts, spreadsheets): MIT License

## 🔗 Links

- **Repository**: https://github.com/luanvsky/artigo-xbrl-sec-10k
- **SEC EDGAR Data**: https://www.sec.gov/os/accessing-edgar-data
- **Arelle**: https://github.com/Arelle/Arelle
- **XBRL US DQC Rules**: https://xbrl.us/data-quality/rules-guidance/
- **XULE**: https://xbrl.us/xule/

---

*This work was developed for the Experimental Software Engineering discipline (Federal University of Sergipe). No external funding received.*