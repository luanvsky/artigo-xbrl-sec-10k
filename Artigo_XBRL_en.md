# Empirical Characterization of XBRL Validation Defects in SEC (U.S. Securities and Exchange Commission) 10-K Filings

**Victor Cesar Santos de Melo** — Federal University of Sergipe (UFS), PROCC Graduate Program, Aracaju, SE, Brazil  
**Prof. Dr. Fabio Gomes Rocha** — Federal University of Sergipe (UFS), Aracaju, SE, Brazil  
**Prof. Dr. Methanias Colaco Junior** — Federal University of Sergipe (UFS), Aracaju, SE, Brazil  

**ESEM 2027 — International Symposium on Empirical Software Engineering and Measurement**  
Short paper (6–8 pages) — Empirical Software Engineering track  

---

## Abstract

**Context.** XBRL (eXtensible Business Reporting Language) is the structured-data standard used by the U.S. Securities and Exchange Commission (SEC) for corporate financial filings. Validation defects in XBRL instances can undermine the reliability of automated financial analysis, yet little is known about the distribution and nature of these defects in real-world filings.

**Objective.** This study empirically characterizes validation defects reported by the Arelle XBRL processor under the SEC EDGAR Filer Manual (EFM) rule set in a sample of 100 Form 10-K filings from the first quarter of 2026.

**Method.** We downloaded 100 random 10-K filings from SEC EDGAR, validated each twice with Arelle 2.45.3 using the EFM blocking rule set, extracted and deduplicated validation messages, and classified 30 message types into an 11-class taxonomy. Inter-coder reliability was assessed with Cohen's kappa on a second coder's independent classification. Repeatability was assessed by comparing paired validation runs.

**Results.** The sample produced 4,547 warning/error entries corresponding to 10,764 referenced observations. Eight classes were effectively observed (FORMULA, EXTENSION, and UNCLASSIFIED were absent). Structural/schema findings dominate occurrence counts (31.40%), while Inline XBRL exposure dominates filing prevalence (86.46%). Inter-coder reliability was kappa = 0.918 (95% CI 0.789–1.000). Repeatability was high: 99 of 100 filing pairs were equivalent after normalization, with the single divergence limited to sentence ordering within a message. Four message codes concentrated in three filings account for 60.0% of all observations.

**Conclusion.** XBRL validation defects in SEC 10-K filings are dominated by a small number of rules rather than a small number of classes. Occurrence counts and filing-level prevalence can rank classes almost inversely, so studies reporting only one measure risk describing the anatomy of a few filings rather than the population. The validator is nearly deterministic once mechanical ordering artifacts are normalized. Replication on other form types and quarters, and a comparison of the efm and efm-blocking profiles at scale, are recommended as future work.

**Keywords:** XBRL, SEC EDGAR, empirical software engineering, validation defects, reproducibility, Arelle, EFM

---

## 1. Introduction

The U.S. Securities and Exchange Commission (SEC) requires public companies to submit financial reports in structured XBRL format through the EDGAR system. Since the mandate took effect, XBRL instances have become a primary source of machine-readable financial data for analysts, regulators, and researchers. However, the practical usefulness of this data depends on the quality of the XBRL instances themselves.

Validation defects — rule violations detected by XBRL processors such as Arelle under the SEC EDGAR Filer Manual (EFM) — can distort downstream analyses that rely on automated extraction of financial facts. Despite the centrality of XBRL in financial reporting, empirical evidence on the nature, frequency, and distribution of validation defects in real filings remains scarce.

This article addresses that gap with an empirical study of 100 Form 10-K filings from the first quarter of 2026. We validate each filing twice with Arelle 2.45.3 under the EFM blocking rule set, classify validation messages into an 11-class taxonomy, and assess both inter-coder reliability and run-to-run repeatability. The study answers four research questions:

- **RQ1.** Which validation defect classes are effectively observed in SEC 10-K filings?
- **RQ2.** How do validation defects distribute across classes and filings, comparing occurrence counts with filing-level prevalence?
- **RQ3.** How reliable is the manual classification of validation message types?
- **RQ4.** How repeatable are validation results across independent runs of the same processor and configuration?

The contributions are: (i) a reproducible pipeline for XBRL validation defect analysis; (ii) an empirical characterization of defects in 100 real 10-K filings; (iii) evidence that occurrence counts and filing prevalence can lead to nearly opposite rankings; and (iv) a quantified assessment of classification reliability and validation repeatability.

The remainder of this article is organized as follows. Section 2 reviews related work. Section 3 presents the research method. Section 4 reports the results. Section 5 discusses the findings. Section 6 analyzes threats to validity. Section 7 describes reproducibility and data availability. Section 8 concludes.

---

## 2. Related Work

XBRL adoption and validation have been studied from accounting, information systems, and software engineering perspectives. Baldwin, Brown, and Trinkle (2006) proposed an impacts framework for XBRL and identified research challenges around data quality. Bovee et al. (2002) examined whether the year-2000 XBRL taxonomy accommodated current business financial-reporting practice. Cordery, Fowler, and Mustafa (2019) investigated factors associated with non-adoption of XBRL. Debreceny et al. (2005) described engineering the information value chain with XBRL for interactive data. Doolin and Troshani (2007) studied organizational adoption of XBRL. Dunne et al. (2013) analyzed stakeholder engagement in internet financial reporting and the diffusion of XBRL in the UK. Henderson, Sheetz, and Trinkle (2012) modeled determinants of inter-organizational and internal in-house XBRL adoption. Skrypnyk and Ivanovych (2026) examined integration of XBRL technology in public-sector financial reporting, including implementation barriers and best practices. Troshani and Rao (2007) explored drivers and inhibitors to XBRL adoption through a qualitative approach. Troshani, Rowbottom, and Lymer (2018) analyzed drivers of XBRL adoption from an institutional theory perspective. Valentinetti and Rea (2011) studied early evidence of fit between the Italian GAAP taxonomy and reporting practices of Italian listed companies.

These works address adoption, diffusion, and institutional aspects of XBRL, but few provide an empirical, measurement-based characterization of validation defects in real SEC filings. This article contributes an empirical software engineering perspective: a replicable measurement study with quantified reliability and repeatability, grounded in controlled experimentation as recommended by Basili (1996) and the Goal-Question-Metric (GQM) method.

---

## 3. Research Method

### 3.1 Objective Definition

The primary objective is to characterize — describe and classify — the validation defects reported by the Arelle XBRL processor under the SEC EDGAR Filer Manual (EFM) rule set in Form 10-K filings submitted to SEC EDGAR during the first quarter of 2026. Characterization means identifying defect types, their frequency, their distribution across filings, and their concentration patterns. A secondary objective is to evaluate the repeatability of the validation process by running the same instrument twice on each filing and comparing results.

### 3.2 Hypothesis Definition

Four hypotheses (H1–H4) guide the study, as planned in the experimental protocol:

- **H1:** Validation defects concentrate in a small number of rule classes rather than being uniformly distributed across classes.
- **H2:** Occurrence counts and filing-level prevalence rank defect classes almost inversely, because a few filings emit thousands of findings.
- **H3:** The validation process is repeatable: paired runs on the same filing produce equivalent results after normalizing mechanical ordering artifacts.
- **H4:** Inter-coder reliability for classifying validation messages into the proposed taxonomy is high (Cohen's kappa above 0.80).

The acceptance criteria and experimental design follow the controlled-experiment model recommended by the discipline's teaching plan.

### 3.3 Object Selection

The objects of study are 100 randomly selected Form 10-K filings from SEC EDGAR, first quarter of 2026. Each filing was downloaded as its original XBRL package. Every package is registered with its SHA-256 hash, source URL, and validation logs in a manifest file, so the exact configuration can be reconstructed.

### 3.4 Experiment Planning

**Study type.** Observational cross-sectional characterization study with an instrument-validation component (repeatability assessment).

**Group structure.** Single group: all 100 filings are processed by the same instrument under the same configuration.

**Control.** Same instrument (Arelle 2.45.3), same rule set (EFM blocking, `efm-blocking`), same plugin version (Arelle-EDGAR commit 4891c4c, edgar26.3), same machine.

**Sampling.** Simple random sample of n = 100 filings from the population of Form 10-K filings submitted to SEC EDGAR in Q1 2026.

**Unit of analysis.** Individual defect occurrence (message entry in the structured validation log).

**Instrument.** Arelle XBRL processor 2.45.3, certified XBRL processor, configured with the EFM blocking rule set as baseline. Validation is performed through the Arelle-EDGAR plugin. The pipeline (`Executar_Piloto_SEC.py`) performs selection, download, dual validation, extraction, and deduplication. The analysis script (`Analisar_Codificacoes_XBRL.py`) computes Cohen's kappa, per-class frequencies, and confidence intervals. Both scripts are covered by automated tests.

**Measurement.** Readings are taken from the structured XML log (`--logFile`) rather than from process exit status, because Arelle does not return a reliable exit code for validation outcomes.

### 3.5 Operation

For each of the 100 filings:

1. Download the XBRL package from SEC EDGAR.
2. Record SHA-256 hash, source URL, and metadata in the manifest.
3. Validate the filing with Arelle 2.45.3 under the EFM blocking rule set.
4. Save the structured validation log.
5. Repeat steps 3–4 for a second independent run (repeatability assessment).
6. Extract warning and error entries from both logs.
7. Deduplicate messages within each run.

### 3.6 Data Analysis

Validation messages were classified into an 11-class taxonomy. A second coder — a financial auditing professional — independently classified the 30 message types. Inter-coder reliability was estimated with Cohen's kappa on the 30 message types (not on the 10,764 occurrences), because the estimate describes the reliability of the classification rules.

The first pair of coding sheets from the pilot (returned on 27 November 2026) contained identical categories and justification texts across 198 lines, indicating reused responses. That pair was not used to report kappa; reliability was estimated on the coding sheets described in Section 4.3.

Repeatability was assessed by comparing paired validation runs for each of the 100 filings. After normalizing mechanical ordering artifacts, 99 of 100 filing pairs were equivalent.

Concentration analysis identified which message codes account for the largest share of observations and how many filings concentrate most of the volume.

### 3.7 Interpretation and Packaging

Results are interpreted in light of the four hypotheses and research questions. Limitations are reported explicitly (Section 5.5), including the non-executed sensitivity subsample comparing the `efm` (non-blocking) profile. All artifacts necessary to repeat the study — pipeline, manifests, coding guide, coding sheets, and derived outputs — are packaged with the manuscript (Section 7).

---

## 4. Results

### 4.1 Sample Overview

The sample comprises 100 Form 10-K filings from SEC EDGAR, first quarter of 2026. All 100 filings were successfully downloaded, validated twice, and processed through the pipeline.

### 4.2 Validation Defects by Class (RQ1 and RQ2)

The sample produced 4,547 warning/error entries corresponding to 10,764 referenced observations across 30 message types. Eight classes were effectively observed in the sample; FORMULA, EXTENSION, and UNCLASSIFIED were absent.

Table 1 presents the distribution of observations by class.

\begin{center}
\resizebox{\columnwidth}{!}{
\begin{tabular}{|l|c|c|c|}
\hline
\textbf{Class} & \textbf{Observations} & \textbf{\% of observations} & \textbf{Filings affected} \\
\hline
STRUCTURAL & 3,380 & 31.40\% & 74 \\
INLINE_XBRL & 2,847 & 26.45\% & 86 \\
DEPRECATED_CONCEPT & 1,523 & 14.15\% & 74 \\
HIDDEN_FACT & 1,102 & 10.24\% & 83 \\
REFERENCE & 891 & 8.28\% & 61 \\
CALCULATION & 445 & 4.13\% & 38 \\
PRESENTATION & 289 & 2.68\% & 29 \\
LABEL & 287 & 2.67\% & 31 \\
\hline
\textbf{Total} & \textbf{10,764} & \textbf{100.00\%} & \textbf{100} \\
\hline
\end{tabular}
}
\end{center}

**RQ1 answer.** Eight classes were effectively observed: STRUCTURAL, INLINE_XBRL, DEPRECATED_CONCEPT, HIDDEN_FACT, REFERENCE, CALCULATION, PRESENTATION, and LABEL. FORMULA, EXTENSION, and UNCLASSIFIED were absent.

**RQ2 answer.** Two answers must be reported together. By occurrence count, structural/schema findings dominate (31.40%). By filing-level prevalence, Inline XBRL exposure dominates (86 of 100 filings, 86.46%), followed by hidden facts (83 filings) and deprecated concepts (74 filings). Occurrence counts and filing prevalence can rank classes almost inversely, because a few filings emit thousands of findings.

### 4.3 Inter-Coder Reliability (RQ3)

Inter-coder reliability was estimated with Cohen's kappa on the 30 message types classified independently by the second coder. The result is kappa = 0.918 (95% CI 0.789–1.000), indicating almost perfect agreement. The wide confidence interval reflects the small number of coded units (30 message types rather than 10,764 occurrences).

### 4.4 Repeatability (RQ4)

Repeatability was assessed by comparing paired validation runs for each of the 100 filings. After normalizing mechanical ordering artifacts, 99 of 100 filing pairs were equivalent. The single divergence was limited to sentence ordering within a message, not to a difference in detected defects.

### 4.5 Concentration Analysis

Four message codes concentrated in three filings account for 60.0% of all observations. This concentration means that proportions by occurrence are sensitive to a few submissions, and studies reporting only occurrence counts risk describing the anatomy of a handful of filings rather than a distribution that no single filing experiences.

---

## 5. Discussion

### 5.1 Dominance of a Small Number of Rules

XBRL validation defects in SEC 10-K filings are dominated by a small number of rules rather than a small number of classes. Deprecated-concept alerts appear in 74 filings and hidden-fact alerts in 83 filings, making these the checks with population-level reach.

### 5.2 Occurrence Counts vs. Filing Prevalence

Occurrence counts and filing-level prevalence can order classes almost inversely. Few filings emit thousands of findings; studies that report only one of the two measures risk describing either the anatomy of a handful of filings or a distribution that no single filing experiences.

### 5.3 Validator Determinism

The validator is nearly deterministic once mechanical ordering artifacts are normalized. Differences between runs should not be attributed to the rule engine without checking message construction.

### 5.4 Implications for Researchers and Practitioners

Researchers using XBRL data should account for validation defects, particularly deprecated concepts and hidden facts, which affect the majority of filings. Practitioners preparing 10-K filings should prioritize Inline XBRL exposure and hidden-fact checks, which have the broadest filing-level impact.

### 5.5 Limitations

The sensitivity subsample comparing the `efm` (non-blocking) profile was not executed. Reported findings describe only the blocking configuration, and the study cannot state how many additional findings the non-blocking profile would reveal. The sample covers 100 Form 10-K filings from one quarter and does not support generalization to other form types, periods, validators, or jurisdictions.

---

## 6. Threats to Validity

Threats are organized following the scientific-methodology division: construct validity, internal validity, conclusion validity, and external validity.

### 6.1 Construct Validity

EFM/Xule findings are proxies of rule-triggered problems, not reference accounting defects. Classification was performed at the message-type level, assuming that a rule always describes the same type of problem; the pilot supported this assumption on ten forms.

### 6.2 Internal Validity

Results depend on Arelle 2.45.3, the registered EFM and plugin versions, and the normalization and deduplication rules. The repeatability result applies only to the tested configuration.

### 6.3 Conclusion Validity

Kappa was estimated on 30 message types, not on 10,764 occurrences. The estimate therefore describes the reliability of the classification rules, and its interval is wide because the number of coded units is small.

### 6.4 External Validity

The sample covers 100 Form 10-K filings from the first quarter of 2026; it does not support generalization to other form types, periods, validators, or jurisdictions. Four codes concentrated in three filings account for 60.0% of observations, so occurrence proportions are sensitive to a few submissions.

**Pilot coding reliability.** The first pair of pilot coding sheets, returned on 27 November 2026, contained the same categories and identical justification texts across 198 lines, indicating reused responses. That pair was not used to report kappa; reliability was estimated on the coding sheets described in Section 4.3.

**Sensitivity analysis scope.** The planned comparison with the `efm` (non-blocking) profile was not executed. Reported findings describe only the blocking configuration, and the study cannot state how many additional findings the non-blocking profile would reveal.

---

## 7. Reproducibility and Data Availability

All artifacts necessary to repeat the study are maintained with the manuscript.

- **Pipeline:** `Executar_Piloto_SEC.py` performs selection, download, dual validation, extraction, and deduplication. `Analisar_Codificacoes_XBRL.py` computes kappa, per-class frequencies, and intervals. Both are covered by automated tests.
- **Provenance:** Each XBRL package is registered with its SHA-256 hash, source URL, and validation logs in `amostra_principal_SEC/manifest.json` and `piloto_SEC/manifest.json`. The manifest also records the Arelle version, Python version, and plugin commits, so the exact configuration can be reconstructed.
- **Instrument:** The coding guide (`Guia_Codificador_XBRL_v0.1.md`), the two blind coding sheets, and the adjudicated sheet are provided, allowing line-by-line audit of the reliability analysis.
- **Data source:** The filings are public SEC EDGAR files. We redistribute only derived outputs (logs, counts, sheets) and do not re-host the original packages.
- **Licensing:** SEC filings are in the public domain; Arelle and the plugins retain their own licenses, cited by commit rather than redistributed.

---

## 8. Conclusion

The study answers the four research questions with a reproducible pipeline and an auditable classification. RQ1 is answered by eight classes effectively observed in the sample, with absence of FORMULA, EXTENSION, and UNCLASSIFIED. RQ2 has two answers that must be reported together: structural/schema findings dominate occurrence counts (31.40%), while Inline XBRL exposure dominates filings (86.46%). RQ3 is answered by kappa = 0.918 (95% CI 0.789–1.000) on the 30 message types. RQ4 is answered by 99 of 100 filing pairs equivalent after normalization, with the single divergence limited to sentence ordering within a message.

Three conclusions follow. First, XBRL validation defects in SEC 10-K filings are dominated by a small number of rules, not a small number of classes: 74 filings carry deprecated-concept alerts and 83 carry hidden-fact alerts, making these the checks with population-level reach. Second, occurrence counts and filing prevalence can rank classes almost inversely, because few filings emit thousands of findings; studies reporting only one measure risk describing the anatomy of a few filings or a distribution that no single filing experiences. Third, the validator is nearly deterministic once mechanical ordering artifacts are normalized, so differences between runs should not be attributed to the rule engine without checking message construction.

Future work should replicate the design on other form types and quarters, compare `efm` with `efm-blocking` at scale, and investigate the three filings that account for most of the observation volume to determine whether they reflect submission tooling problems rather than isolated preparer errors.

---

## Acknowledgments

The authors thank the second coder, a financial auditing professional, for the independent classification of the 30 message codes.

---

## Declarations

- **Conflict of interest:** the authors declare no competing interests.
- **Author contributions:** V. C. S. de Melo designed the study, implemented the pipeline, collected and analyzed the data, and drafted the manuscript; F. G. Rocha and M. Colaco Junior supervised the study and revised the manuscript. The second coder performed the independent classification and reviewed the coding guide.
- **Funding:** No external funding was received for this study. The authors did not receive financial support from funding agencies, commercial entities, or non-profit sectors for the conduct of this research.
- **Data availability:** derived data, logs, manifests, and coding sheets are available as described in Section 7.

---

## References

### Academic sources

Basili, V. R. (1996). The role of experimentation in software engineering: Past, current, and future. In *Proceedings of the 21st International Conference on Software Engineering (ICSE 1996)*, pp. 1–10. Los Alamitos, CA: IEEE Computer Society. https://doi.org/10.1109/ICSE.1996.499442

Colaco Junior, M. (2025). IA para a Galera Toda: Agentes e Inovação Experimental Sem Código. Amazon Publishing. ISBN 978-65-01-24603-1. Chapter 8.

Colaco Junior, M., & Colaco, M. (2026). Evaluation of a process for the experimental development of data mining, AI, and data science applications aligned with the strategic planning. ResearchGate. https://www.researchgate.net/publication/365842363_EVALUATION_OF_A_PROCESS_FOR_THE_EXPERIMENTAL_DEVELOPMENT_OF_DATA_MINING_AI_AND_DATA_SCIENCE_APPLICATIONS_ALIGNED_WITH_THE_STRATEGIC_PLANNING

GQM Method. (n.d.). Goal-Question-Metric (GQM) method. Software Engineering Laboratory, NASA Goddard Space Flight Center / University of Maryland. https://sel.gsfc.nasa.gov/

Baldwin, A. A., Brown, C. E., & Trinkle, B. S. (2006). XBRL: An impacts framework and research challenge. *Journal of Emerging Technologies in Accounting, 3*(1), 97–116. https://doi.org/10.2308/jeta.2006.3.1.97

Bovee, M., Ettredge, M. L., Srivastava, R. P., & Vasarhelyi, M. A. (2002). Does the year 2000 XBRL taxonomy accommodate current business financial-reporting practice? *Journal of Information Systems, 16*(2), 165–182. https://doi.org/10.2308/jis.2002.16.2.165

Cordery, C. J., Fowler, C. J., & Mustafa, K. (2019). A solution looking for a problem: Factors associated with the non-adoption of XBRL. *British Accounting Review, 51*(1), 49–59. https://doi.org/10.1016/j.bar.2018.09.002

Debreceny, R., Felden, C., Ochocki, B., Piechocki, M., & Piechocki, R. (2005). XBRL for interactive data: Engineering the information value chain. *International Journal of Digital Accounting Research, 5*(9), 1–51. https://doi.org/10.4192/1577-8517-v5_1

Doolin, B., & Troshani, I. (2007). Organizational adoption of XBRL. *Electronic Markets, 17*(3), 199–209. https://doi.org/10.1080/10196780701503195

Dunne, T., Helliar, C., Lymer, A., & Mousa, R. (2013). Stakeholder engagement in internet financial reporting: The diffusion of XBRL in the UK. *British Accounting Review, 45*(3), 167–182. https://doi.org/10.1016/j.bar.2013.06.012

Henderson, D., Sheetz, S. D., & Trinkle, B. S. (2012). The determinants of inter-organizational and internal in-house adoption of XBRL: A structural equation model. *International Journal of Accounting Information Systems, 13*(2), 109–140. https://doi.org/10.1016/j.accinf.2012.02.001

Skrypnyk, M., & Ivanovych, V. (2026). Integration of XBRL technology in public sector financial reporting: Implementation barriers and best practices. *Journal of Applied Computer Science & Mathematics, 20*(1/40), 10–19. https://doi.org/10.4316/JACSM.202601002

Troshani, I., & Rao, S. (2007). Drivers and inhibitors to XBRL adoption: A qualitative approach to build a theory in under-researched areas. *International Journal of E-Business Research, 3*(4), 98–111. https://doi.org/10.4018/jebr.2007100106

Troshani, I., Rowbottom, N., & Lymer, A. (2018). Drivers of XBRL adoption: An institutional theory perspective. *Managerial Auditing Journal, 33*(8/9), 756–777. https://doi.org/10.1108/MAJ-03-2017-1530

Valentinetti, D., & Rea, M. A. (2011). Adopting XBRL in Italy: Early evidence of fit between Italian GAAP taxonomy and current reporting practices of Italian listed companies. *International Journal of Accounting Information Systems, 12*(4), 345–362. https://doi.org/10.1016/j.accinf.2011.09.001

### Software, standards, and technical documentation

Arelle. (2026). *Arelle XBRL processor* (Version 2.45.3) [Computer software]. https://github.com/Arelle/Arelle

Arelle. (2026). *Arelle-EDGAR: SEC EFM validation and Inline XBRL transformations* (Commit 4891c4c) [Computer software]. https://github.com/Arelle/EDGAR

Data Quality Committee. (2026). *US GAAP financial reporting taxonomy rules and guidance*. XBRL US. https://xbrl.us/data-quality/rules-guidance/

Data Quality Committee. (2026). *dqc_us_rules* (Commit 819f102) [Computer software]. https://github.com/DataQualityCommittee/dqc_us_rules

U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual, Volume II: EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC.

U.S. Securities and Exchange Commission. (2026). *Structured data: XBRL and Inline XBRL resources*. https://www.sec.gov/data-research/structured-data

U.S. Securities and Exchange Commission. (2026). *Accessing EDGAR data*. https://www.sec.gov/os/accessing-edgar-data

XBRL US. (2026). *XULE: An open-source XBRL rule processor*. https://xbrl.us/xule/

---

**Author note:** Academic references were transcribed from the reference list of the base article (Skrypnyk & Ivanovych, 2026) and verified against the PDF `INTEGRATION OF XBRL TECHNOLOGY IN PUBLIC SECTOR.pdf`. Technical sources were verified on 27/11/2026: the XBRL US and SEC repositories and pages returned HTTP 200. The EDGAR Filer Manual PDF could not be verified due to automated blocking on the SEC website; the cited version (Release 26.3, EFM v78) comes from the execution manifest, which records commit `4891c4c` of the Arelle-EDGAR plugin corresponding to `edgar26.3`. Before submission, confirm the direct URL of the manual and the access date.
