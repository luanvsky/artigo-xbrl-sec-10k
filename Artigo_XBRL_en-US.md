# Empirical Characterization of XBRL Validation Defects in SEC 10-K Filings (U.S. Securities and Exchange Commission)

## Authors

- Victor Cesar Santos de Melo
- Prof. Dr. Fabio Gomes Rocha
- Prof. Dr. Methanias Colaco Junior

## Abstract

XBRL filings are machine-readable artifacts validated by rule engines before publication, yet the residual validation defects that survive these checks have not been quantitatively characterized. This study measures which classes of validation findings remain in SEC 10-K filings and how they distribute across filings. We validated 100 randomly sampled 10-K filings from Q1 2026 using Arelle 2.45.3 under the SEC's `efm-blocking` disclosure system, together with the EFM, SEC Inline Transforms, and Xule/DQCRT plugins, executing each filing twice to test determinism. Two coders independently classified the 30 message types produced by the validator into a taxonomy of eleven classes (kappa = 0.918; 95% CI 0.789–1.000) and disagreements were adjudicated. All 200 executions activated the three plugins, and 99 of 100 filing pairs produced equivalent logs after normalization. The first execution generated 4,547 warning/error log entries, which expanded into 10,764 referenced occurrences; 96 filings contained at least one. Structural/Schema findings lead the occurrence count (31.40%), followed by Dimensional (30.04%), Taxonomy Concept/Version (24.60%), and Inline XBRL Presentation (13.72%). At the filing level the order reverses: Inline XBRL Presentation affects 86.46% of filings and Taxonomy Concept/Version 78.12%, while Structural/Schema reaches only 9.38%. Four codes concentrated in three filings account for 60.0% of all occurrences, so occurrence counts describe a few noisy filers rather than the population. We contribute a reproducible measurement pipeline, an auditable code classification procedure, and evidence that occurrence frequency and filing prevalence answer different questions about XBRL validation defects.

**Keywords:** XBRL, SEC, EFM, Arelle, empirical software engineering, validation defects

## 1. Introduction

Financial statements filed with the U.S. Securities and Exchange Commission (SEC) are no longer simple documents. Since the Inline XBRL mandate, every 10-K filing carries a machine-readable instance that must satisfy a layered set of automated checks before acceptance: the EDGAR Filing Manual (EFM) validation rules, the SEC Inline XBRL transformations, and the data quality rules maintained by the Data Quality Committee (DQC) and executed via Xule. Filers therefore operate under continuous automated scrutiny, and the validator output is itself an artifact that can be observed, counted, and classified.

The literature on XBRL adoption has focused on why organizations adopt or resist the standard, not on what remains defective after adoption. Skrypnyk and Ivanovych (2026) synthesize public-sector experience and organize obstacles into four dimensions: technical, organizational, institutional, and resource-related. Among technical obstacles they list taxonomy complexity, integration with legacy financial management systems, and data quality. They explicitly state that "ensuring accuracy, completeness, and consistency of tagged data requires robust validation protocols and quality assurance processes," and identify validation as an ongoing challenge, not a solved problem. The claim is plausible and widely repeated, but the study is qualitative: it relies on a review of 28 sources and comparative analysis of documented cases, and does not measure how often validation findings actually survive in published filings, nor which types predominate.

This measurement gap matters for research and practice. For research, characterizing residual validation findings is a prerequisite for studying their causes: without knowing which classes exist and how they distribute, it is impossible to relate them to filer characteristics, tooling, or reporting complexity. For practice, filers and regulators need to know whether the validation layer is nearly deterministic and whether a few rules or a few filers generate most of the output, because those two answers imply very different remediation strategies.

This study addresses the gap with an empirical characterization of SEC 10-K filings. We validated a random sample of 100 filings from Q1 2026 with Arelle under the `efm-blocking` disclosure system, executed each filing twice to test determinism, extracted and deduplicated referenced occurrences, and classified them into an eleven-class taxonomy whose reliability is estimated with two independent coders. Four questions guide the work:

- **RQ1:** Which classes of validation defect are observed in SEC 10-K instances?
- **RQ2:** What is the absolute and relative prevalence of each class?
- **RQ3:** Does classification achieve substantial agreement between two coders?
- **RQ4:** Does Arelle produce deterministic results for the same instance and configuration?

The contributions are: (i) a reproducible pipeline that separates log entries from referenced occurrences and records hashes of every package; (ii) an auditable classification procedure with a neutral guide, blind spreadsheets, Cohen's kappa, and documented adjudication; and (iii) evidence that occurrence frequency and filing prevalence order defect classes in nearly opposite ways, because a few filings emit thousands of findings. This last point implies that studies reporting only one of the two measures may reach opposite conclusions about which defect class predominates.

## 2. Related Work

### 2.1 XBRL as Reporting Technology

XBRL tags individual data elements in financial reports so programs can extract, validate, and compare them without manual re-entry (Debreceny et al., 2005). Early evidence associated the standard with reduced collection time and fewer transcription errors (Bovee et al., 2002), and later work examined whether national taxonomies fit existing reporting practice (Valentinetti & Rea, 2011). These studies establish the adoption rationale and the adherence problem; they do not examine the residual findings that survive validation.

### 2.2 Public-Sector Adoption Barriers

The base study for this work (Skrypnyk & Ivanovych, 2026) reviews public-sector literature and groups barriers into four dimensions. Technical barriers include taxonomy complexity, integration with legacy financial management information systems, and data quality assurance. Organizational barriers include resistance to change, limited understanding of the technology, and insufficient resource allocation (Henderson et al., 2012). Institutional barriers include fragmented governance, absence of mandates, and weak engagement with standard-setting bodies (Cordery et al., 2019). The authors also report that meaningful adoption requires three to five years and sustained leadership.

Two features of that study define the gap this paper fills. First, its evidence is documentary: a review of 28 sources plus comparative case analysis of the U.S. federal government, EU member states, and Australian state governments. Second, validation appears as an *alleged* difficulty, not a measured phenomenon. The same limitation arises in the broader adoption literature: non-adoption and adoption determinants are studied (Doolin & Troshani, 2007; Dunne et al., 2013), but the quality of artifacts produced by adopters is not quantitatively characterized.

### 2.3 XBRL Validation and Quality Rules

On the regulatory side, the SEC operates EFM validation, Inline XBRL transformation checks, and DQC rules. These are engineering artifacts with published implementations, and open-source tools such as Arelle execute them. The rules are numerous and change with every taxonomy version, which makes the validator itself an object of study: its determinism, the construction of its messages, and the way it expands a single grouped message into many fact references affect any measurement built on its output. We are aware of no prior work that reports the reproducibility of this specific validation stack on a random sample of filings, nor that separates log entries from referenced occurrences when counting findings.

### 2.4 Taxonomy and Reliability Work in Empirical Software Engineering

Empirical software engineering treats classification instruments as measurement devices that require validation before use. Two practices are standard and adopted here: the instrument is calibrated in a pilot before being applied at scale, and its reliability is estimated with an agreement coefficient, not declared as self-evident. Cohen's kappa is the usual choice for two coders and nominal categories; this study adopts 0.61 as the threshold for substantial agreement, fixed a priori in the experimental protocol. A second safeguard, less frequently reported, is verifying that coders did not reuse each other's answers; we operationalize this as the proportion of identical justification texts between spreadsheets.

A third concern is the unit of analysis. When a rule can fire hundreds of times in a single artifact, coding each firing as an independent observation inflates the apparent sample and can produce very high agreement that reflects the rule, not the coder. We therefore estimate reliability at the message-type level and apply the resulting categories to occurrences, which is the design most coherent with the fact that the taxonomy is rule-determined.

### 2.5 Positioning

Table 2.1 summarizes the difference between the base study and this one.

**Table 2.1.** Comparison between the base study and this study.

| Aspect | Skrypnyk & Ivanovych (2026) | This study |
|---|---|---|
| Object | XBRL adoption by public-sector entities | Validation findings in SEC-published 10-K filings |
| Evidence | 28 sources; comparative case analysis | 100 sampled filings; 200 validation executions |
| Method | Qualitative synthesis and thematic analysis | Quantitative characterization with reliability estimation |
| Validation | Discussed as implementation barrier | Measured, classified, and counted |
| Unit | Barrier category | Referenced validation occurrence |
| Reliability | Not applicable | Cohen's kappa with two independent coders |

The two studies are complementary, not competing: the base study explains why organizations struggle to adopt the standard, and this one measures what the resulting artifacts contain after adoption has occurred.

## 3. Research Method

This study follows the experiment script defined by Colaço Junior and Colaco (2026), structuring activities from **Objective Definition** onward. The experimental design adopts the Goal–Question–Metric (GQM) structure and incorporates the instrument validation practices recommended by empirical software engineering (Basili et al., 1996; Colaço Júnior, 2025, ch. 8).

### 3.1 Objective Definition

This activity corresponds to the first step of the experiment script by Colaço Junior and Colaco (2026), which establishes the study objective before any design, sampling, or instrumentation decisions. The objective was formulated using the Goal–Question–Metric (GQM) structure, recommended for empirical software engineering experiments (Basili et al., 1996; Colaço Júnior, 2025, ch. 8):

- **Analyze** XBRL instances published by the SEC
- **For the purpose of** characterization
- **With respect to** class and frequency of defects
- **From the perspective of** empirical software engineering researchers
- **In the context of** 10-K filings

The objective is intentionally descriptive, not explanatory: the study does not seek to identify causes of defects, but rather to characterize which classes of validation defect survive in published 10-K filings, how often they appear, and whether the measurement is reliable. This delimitation is deliberate because the object of study is the validator output, not the process of filing preparation by reporting entities. Consequently, subsequent design decisions — sampling, validator configuration, unit of analysis, and classification procedure — were all made to serve this characterization objective, not to test causal relationships between filer characteristics and validation defects.

The choice of 10-K filings as context is justified by three reasons. First, the 10-K is the most comprehensive annual report required by the SEC, containing complete financial statements and explanatory notes, making it the filing most likely to contain complex XBRL instances and, therefore, validation defects. Second, 10-K filings are submitted in bulk through the SEC's EDGAR system, providing a well-defined and accessible population for random sampling. Third, SEC XBRL validation (EFM, SEC Inline Transforms, and DQC) is applied to these filings at submission time, so validation findings reflect the actual state of published artifacts, not simulations or test environments.

The objective also defines the scope of validity of the study: conclusions apply to SEC 10-K filings validated with the configured validation stack (Arelle 2.45.3, `efm-blocking` disclosure system, EFM v78 rules, SEC Inline Transforms 19.2, and Xule/DQCRT 3.0.30057) and do not automatically extend to other filing types (e.g., 10-Q, 8-K) or other validation configurations.

### 3.2 Planning

#### 3.2.1 Research Questions and Hypotheses

Four research questions and four hypotheses were fixed a priori in the experimental protocol.

**Table 3.1.** Research questions and hypotheses.

| ID | Question or hypothesis |
|---|---|
| RQ1 | Which classes of validation defect are observed in SEC 10-K instances? |
| RQ2 | What is the absolute and relative prevalence of each class? |
| RQ3 | Does classification achieve substantial agreement between two coders? |
| RQ4 | Does Arelle produce deterministic results for the same instance and configuration? |
| H1 | Structural/Schema (`ESTRUTURA_SCHEMA`) is the most prevalent class. |
| H2 | The sum of Structural/Schema (`ESTRUTURA_SCHEMA`) and Type/Format (`TIPO_FORMATO`) exceeds the sum of the remaining classes. |
| H3 | Agreement between two coders achieves Cohen's kappa ≥ 0.61. |
| H4 | Two consecutive executions of the same instance produce equivalent output after normalization. |

H1 and H2 are exploratory characterizations evaluated by the ordering of estimates and their intervals, not by significance testing. H3 and H4 are instrument validation criteria: if they fail, the measurement itself is not reliable.

The hypothesis ordering reflects the experiment script logic: before interpreting any finding, one must ensure the measurement instrument is valid and reliable. H3 establishes that defect classification between two independent coders must achieve substantial agreement (Cohen's kappa ≥ 0.61, per Landis and Koch, 1977), ensuring the unit of analysis — the referenced validation occurrence — is identified consistently. H4 establishes that the validator (Arelle) produces deterministic output for the same instance and configuration, ensuring measurements are reproducible and not artifacts of random tool variation. Only if H3 and H4 are supported can H1 and H2 be interpreted as valid characterizations of the SEC 10-K population.

Each hypothesis is linked to one or more research questions: H1 and H2 answer RQ1 and RQ2 (which defect classes are observed and their prevalence), while H3 answers RQ3 (coder agreement) and H4 answers RQ4 (validator determinism). This explicit linkage ensures every research question has a corresponding hypothesis and every hypothesis is testable with data collected in the experimental protocol.

#### 3.2.2 Sample

Sampling follows the experiment script of Colaço Junior and Colaco (2026), which requires explicit definition of the population, sampling frame, sample size, and selection procedure before data collection.

- **Source and filing:** SEC Financial Statement Data Set, 10-K submissions.
- **Population:** all 10-K filings published by the SEC in Q1 2026.
- **Sampling frame:** 4,262 eligible 10-K filings from SEC Q1 2026.
- **Instrumental pilot completed:** SEC 2026 Q2; 570 eligible records in pilot sampling frame; 10 submissions sampled with seed `20261220`.
- **Pilot input:** complete XBRL ZIP package per submission; SHA-256 recorded in `piloto_SEC/manifest.json`.
- **Main sample:** 100 filings from SEC Q1 2026, randomly sampled from the 4,262 eligible filings with seed `20261220`.
- **Sample size:** 100 filings, with two validation executions per filing (200 total executions), allowing assessment of both defect prevalence and validator determinism.
- **Main sample status:** collected and validated. The 100 XBRL packages and 200 logs are registered in `amostra_principal_SEC/manifest.json`, with SHA-256 of each package.
- **Exclusions:** no substitutions were necessary; no sampled filing was discarded. The absence of exclusions is itself a result of the identified download protocol, which retries transient failures instead of discarding filings.

The sample size of 100 filings was defined in the experimental protocol as a balance between prevalence estimation precision and feasibility of manual coding of each validation occurrence. With 100 filings and approximately 100 validation occurrences per filing, the sample yields about 10,000 occurrences, sufficient to estimate relative prevalence of each defect class with narrow confidence intervals and to assess coder agreement with adequate power.

The use of a fixed seed (`20261220`) for both pilot and main sample ensures selection reproducibility: any researcher repeating the procedure with the same seed obtains the same set of filings. SHA-256 hashes of each XBRL package are recorded to allow data integrity verification and exact study replication.

#### 3.2.3 Instrument

**Table 3.2.** Validation instrument configuration.

| Component | Version |
|---|---|
| Arelle | 2.45.3 (64-bit) |
| Python | 3.12.10 |
| Operating system | Windows 64-bit |
| Disclosure system | `efm-blocking` |
| SEC EFM Rules | v78 (release 26.3) |
| EFM Plugin | 1.26.3 |
| SEC Inline Transforms | 19.2 |
| Xule / DQCRT | 3.0.30057 |

The validation instrument is the SEC's XBRL instance validation software stack, executed through Arelle, the open-source validator maintained by the SEC itself. Each stack component has a specific role in defect detection:

- **Arelle 2.45.3 (64-bit):** SEC's command-line XBRL validator, responsible for loading the instance, applying validation rules, and emitting occurrence logs.
- **Python 3.12.10:** execution environment for Arelle and experiment automation scripts (download, extraction, validator execution, log normalization).
- **Windows 64-bit:** operating system used in all executions, ensuring environment consistency between pilot and main sample.
- **Disclosure system `efm-blocking`:** SEC disclosure system that activates the full EFM validation rule set, including blocking rules that prevent submission of instances with critical defects.
- **SEC EFM Rules v78 (release 26.3):** SEC validation rule set (EFM — EDGAR Filer Manual) verifying XBRL instance conformance with schema, taxonomy, and SEC business rules.
- **EFM Plugin 1.26.3:** Arelle plugin implementing SEC EFM rules.
- **SEC Inline Transforms 19.2:** transformations for inline XBRL instances (iXBRL), the format used in SEC 10-K filings.
- **Xule / DQCRT 3.0.30057:** Xule rule engine and Data Quality Check Rules Toolkit, responsible for additional data quality rules beyond traditional EFM rules.

Configuration was kept identical between pilot and main sample to ensure result comparability. Any change in the validation stack between the two phases could introduce variation in detected defects attributable to instrument configuration rather than the XBRL instances themselves.

Validation output is an XML log. Plugin activation is confirmed **by the log itself**, not by process return code, because a zero return code does not establish that EFM, transformation, and DQC checks actually executed. Plugin commits, package hashes, logs, and both repetitions of each filing are recorded in the manifest, so the exact configuration can be reconstructed.

#### 3.2.4 Instrumental Pilot

The instrumental pilot follows the pilot activity in the experiment script of Colaço Junior and Colaco (2026), which requires validation of the collection protocol, instrument, and analysis procedures before main study execution. The pilot was executed with 10 submissions sampled from the 570 eligible records of SEC 2026 Q2, with seed `20261220`. Each submission was downloaded as a complete XBRL ZIP package, with SHA-256 recorded in `piloto_SEC/manifest.json`.

The pilot served to validate four aspects of the experimental protocol:

1. **Download protocol:** confirmed that retrying transient failures suffices to download all sampled filings without exclusions or substitutions.
2. **Arelle configuration:** confirmed that the validation stack (Arelle 2.45.3, `efm-blocking` disclosure system, EFM v78 rules, SEC Inline Transforms 19.2, Xule/DQCRT 3.0.30057) executes without configuration errors on real 10-K instances.
3. **Validation occurrence extraction:** confirmed that validation logs can be extracted and normalized consistently across executions.
4. **Classification codebook:** revealed the need to distinguish subcategories within the Structural/Schema class, given the high concentration of occurrences in few log codes.

The pilot generated 20 validation executions (two per submission) and 198 validation occurrences, distributed across 5 log codes:

- `EFM.5.02.05.14.hidden-fact-eligible-for-transform`: 184 occurrences
- `EFM.5.02.05.14.hidden-fact-not-referenced`: 6 occurrences
- `EFM.6.05.42`: 6 occurrences
- `DQC.US.0015.907`: 1 occurrence
- `xmlSchema:valueError`: 1 occurrence

The high concentration in a single log code (184 of 198 occurrences, or 93%) indicated the classification codebook needed to distinguish subcategories within the Structural/Schema class. This pilot finding directly influenced the final codebook structure, which separates structural defects from schema defects and type/format defects.

The pilot also confirmed that the two-executions-per-submission procedure is feasible and that validator determinism can be assessed by comparing the two executions' output after normalization. No protocol adjustment was needed after the pilot, and the main sample was collected following the same validated procedure.

The pilot used an independent set of 10 submissions from the second quarter of 2026 (570 eligible records), not a subsample of the main sample from the first quarter of 2026 (4,262 eligible records). Because it was instrumental — calibrating the protocol and the codebook before the main study, with the same validation configuration and the same seed — the difference in quarters does not affect the main sample estimates, and the pilot results were not aggregated with those of the main study.

Additional pilot details are in `Relatorio_Piloto_SEC_2026Q2.md`, `Codebook_Classificacao_XBRL_v0.1.md`, and `piloto_SEC/manifest.json`.

### 3.3 Operation

The experiment execution comprised double validation of each main sample filing with Arelle 2.45.3 configured per Table 3.2. Each filing was processed twice consecutively, generating 200 total executions. Activation of the three plugins (EFM, SEC Inline Transforms, Xule/DQCRT) was confirmed by the validation log content in all executions. Original XBRL packages, raw logs, and manifests with SHA-256 hashes were preserved for reproducibility.

The operation procedure follows the experiment script of Colaço Junior and Colaco (2026), which defines operation as the experimental design execution phase, including data collection, instrument execution, and evidence recording. For each of the 100 sampled filings:

1. The XBRL ZIP package was downloaded from the SEC's EDGAR system, with automatic retry of transient failures until successful download.
2. The package SHA-256 was computed and recorded in the main sample manifest (`amostra_principal_SEC/manifest.json`).
3. The package was extracted and the primary XBRL instance identified.
4. Arelle 2.45.3 was executed with the Table 3.2 configuration, generating a validation XML log.
5. Activation of the EFM, SEC Inline Transforms, and Xule/DQCRT plugins was verified by validation log content.
6. The filing was processed a second time, repeating steps 3–5, to generate the execution pair needed to assess determinism (H4).
7. Both raw XML logs were preserved, together with the original XBRL package and SHA-256 hash.

The double execution of each filing serves two purposes: (1) allow validator determinism assessment (H4) by comparing the two executions' output after normalization; and (2) provide two independent executions that can be used to estimate measurement reproducibility. Normalization removes operational fields (timestamps, file paths) that vary between executions but do not affect validation defect content.

All 200 executions completed without validator execution failures. No main sample filing needed substitution or exclusion, consistent with the pilot result.

### 3.4 Analysis and Interpretation

The analysis phase follows the experiment script of Colaço Junior and Colaco (2026), which defines analysis as the phase of processing collected data, estimating metrics, and testing hypotheses. Analysis was conducted in seven steps:

1. **Occurrence extraction and normalization:** each validation XML log was processed to extract warning and error entries. Grouped entries were expanded into individual references, and duplicate alerts for the same key were deduplicated. Normalization removed operational fields (timestamps, file paths) that vary between executions but do not affect defect content.
2. **Analysis unit definition:** a fact or schema reference occurrence in the log, deduplicated by accession, message code, rule concept, fact QName, file, line, fragment, context, and unit. Grouped messages are expanded by reference; a duplicate alert for the same key counts once.
3. **Classification by defect class:** each occurrence was classified into one of the eleven classes of the codebook — `ESTRUTURA_SCHEMA`, `DIMENSIONAL`, `TAXONOMIA_CONCEITO`, `IXBRL_EXIBICAO`, `CALCULO`, `REGRA_SEMANTICA`, `CONSISTENCIA`, `TIPO_FORMATO`, `FORMULA`, `EXTENSAO`, and `NAO_CLASSIFICAVEL` — using the Coder Guide (`Guia_Codificador_XBRL_v0.1.md`) and Classification Codebook (`Codebook_Classificacao_XBRL_v0.1.md`). Three classes (`FORMULA`, `EXTENSAO`, `NAO_CLASSIFICAVEL`) had no occurrences in the main sample (Table 4.4).
4. **Frequency estimation:** absolute and relative frequency per class, using occurrences as denominator. Filing prevalence (filings with at least one occurrence of the class) was also estimated, using filings that produced any occurrence as denominator.
5. **Confidence interval estimation:** clustered bootstrap with filing resampling for proportions, because codes concentrate in few filings; Wilson interval for filing prevalence.
6. **Reliability assessment:** Cohen's kappa with 95% bootstrap CI, computed only after two independent classifications and at the message-type level. An independence check assessed the proportion of identical justification texts between the two coding spreadsheets; a ratio ≥ 0.9 invalidates the agreement estimate, as it would indicate coders did not work independently.
7. **Hypothesis testing:** H1 and H2 are evaluated by the ordering of estimates and their intervals, not by significance testing, as they are exploratory characterizations. H3 and H4 are binary instrument validation criteria: H3 requires Cohen's kappa ≥ 0.61 (substantial agreement, Landis and Koch, 1977) and H4 requires two consecutive executions of the same instance to produce equivalent output after normalization.

A sensitivity analysis with the `efm` profile on a subsample was planned but not executed and is declared as a limitation (Section 6).

### 3.5 Packaging and Communication

Packaging and communication follow the final activity of the experiment script of Colaço Junior and Colaco (2026), which requires all experiment artifacts to be organized, documented, and made available to allow complete audit and independent replication.

Results are presented in tables with confidence intervals, figures summarizing class distribution, and narrative text connecting evidence to research questions and hypotheses. All computational artifacts (pipelines, manifests, coding spreadsheets, coder guide) are made available per Section 7, allowing complete audit and independent replication.

Packaged artifacts include:

- **Execution pipeline:** `Executar_Piloto_SEC.py` (selection, download, double validation, extraction, deduplication) and `Analisar_Codificacoes_XBRL.py` (kappa, class frequencies, intervals), both covered by automated tests.
- **Provenance:** manifests `amostra_principal_SEC/manifest.json` and `piloto_SEC/manifest.json` with SHA-256 of each XBRL package, source URL, validation logs, Arelle version, Python version, and plugin commits.
- **Classification instrument:** coding guide (`Guia_Codificador_XBRL_v0.1.md`), two blind spreadsheets, and adjudicated spreadsheet, allowing line-by-line audit of reliability analysis.
- **Protocol documentation:** experimental protocol (`Protocolo_XBRL_v0.1.md`), meta-experimental (`Meta_Experimental_XBRL.md`), pilot report (`Relatorio_Piloto_SEC_2026Q2.md`), and codebook (`Codebook_Classificacao_XBRL_v0.1.md`).
- **Data source:** public SEC EDGAR filings; we redistribute only derived outputs (logs, counts, spreadsheets), not original packages.
- **Licensing:** SEC filings are public domain; Arelle and plugins retain their own licenses, cited by commit rather than redistributed.

## 4. Results

### 4.1 Instrumental Pilot

The pilot covered 10 SEC 10-K submissions from Q2 2026. Arelle completed two executions per submission, and logs confirmed EFM, SEC Inline Transforms, and Xule/DQCRT in all 20 executions. The 10 pairs were equivalent after normalization.

The pilot is an independent calibration set from the second quarter of 2026; its results were not aggregated with the main sample from the first quarter.

The first execution produced 15 warning/error log entries (14 warnings, 1 error). Separating grouped entries into individual references and deduplicating identical alerts yielded 198 candidate observations: 184 hidden facts eligible for transformation, 6 hidden facts without reference, 6 deprecated concept uses, 1 DQC negative value occurrence, and 1 schema namespace import error. These are validator observations, not human-confirmed defect classes.

**Table 4.1.** Candidate observations extracted from pilot logs.

| Candidate observation | Count | Proportion of pilot observations |
|---|---:|---:|
| Hidden facts eligible for transformation | 184 | 92.93% |
| Hidden facts without reference | 6 | 3.03% |
| Deprecated concept uses | 6 | 3.03% |
| DQC negative value occurrence | 1 | 0.51% |
| Schema namespace import error | 1 | 0.51% |
| **Total candidate observations** | **198** | **100.00%** |

Proportions are rounded and use 198 as denominator; these are descriptive pilot counts, not filing prevalence estimates.

### 4.2 Main Study Results

The main sample comprises 100 SEC 10-K filings from Q1 2026, randomly sampled from 4,262 eligible filings with fixed seed. Arelle 2.45.3, configured with the `efm-blocking` disclosure system, EFM v78 rules, SEC Inline Transforms, and Xule/DQCRT, completed two executions per filing (200 total executions). All executions returned code zero and activated the three plugins. DQCRT activity was recorded in 194 of 200 executions; three filings produced no such record in either execution.

Ninety-nine of 100 filing pairs were equivalent after normalization. The single remaining divergence (filing 87) differs only in the order of sentences enumerating dimensional members; message codes, severity, and references are identical. Two mechanical sources of variation were removed by normalization before this comparison: member order within set-valued properties and concept enumeration order within messages.

The first execution produced 4,547 warning/error log entries. Separating grouped entries into individual references and deduplicating identical alerts yielded 10,764 observations (4,153 warnings, 6,611 errors) across 30 distinct message types. Ninety-six filings produced at least one observation.

**Table 4.2.** Most frequent message types in main sample.

```{=latex}
\begin{center}
\footnotesize
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{8.6cm}rrr@{}}
\toprule
Message code & Occurrences & Proportion & Filings \\
\midrule
\codecell{EFM.6.05.42} (deprecated concept) & 2,646 & 24.58\% & 74 \\
\codecell{ix11.12.1.2:missingReferences} & 2,374 & 22.05\% & 3 \\
\codecell{xbrldie:ExplicitMemberNotExplicitDimensionError} & 2,216 & 20.59\% & 3 \\
\codecell{EFM.5.02.05.14.hidden-fact-eligible-for-transform} & 1,356 & 12.60\% & 83 \\
\codecell{xbrldie:ExplicitMemberUndefinedQNameError} & 1,017 & 9.45\% & 3 \\
\codecell{EFM.6.12.03} (element outside presentation) & 851 & 7.91\% & 3 \\
\codecell{EFM.5.02.05.14.hidden-fact-not-referenced} & 121 & 1.12\% & 13 \\
Other 23 codes & 183 & 1.70\% & --- \\
\bottomrule
\end{tabular}
\end{center}
```

Four codes observed in only three filings account for 6,458 observations (60.0% of total). Occurrence proportions therefore overestimate the population reach of these alerts, which is why the next section reports filing prevalence and clustered bootstrap intervals alongside them.

### 4.3 Inter-Coder Reliability

The 30 message types were independently classified by two coders, one from software engineering and one from financial accounting and auditing. Both received the same guide with eleven categories, resolved examples, and rules for confusing cases, and each received only their own spreadsheet. Coding was done at the message-type level because the taxonomy is rule-determined: in the pilot, every occurrence of a given code received the same category.

Coders agreed on 28 of 30 codes (93.33% observed agreement). Cohen's kappa was 0.918 (bootstrap 95% CI 0.789–1.000), above the 0.61 threshold fixed for H3. Expected chance agreement was 0.184, and coders used category labels with the same relative frequency (Table 4.3), so the high kappa is not an artifact of skewed marginal distribution. No justification text repeated between spreadsheets, supporting independence of the two codings.

**Table 4.3.** Labels used by each coder.

| Class | Coder A | Coder B |
|---|---:|---:|
| `ESTRUTURA_SCHEMA` | 9 | 9 |
| `TAXONOMIA_CONCEITO` | 3 | 3 |
| `DIMENSIONAL` | 2 | 2 |
| `IXBRL_EXIBICAO` | 2 | 2 |
| `CONSISTENCIA` | 2 | 2 |
| `TIPO_FORMATO` | 1 | 1 |
| `CALCULO` | 5 | 3 |
| `REGRA_SEMANTICA` | 6 | 8 |
| **Total** | **30** | **30** |

Two codes were classified differently: `DQC.US.0015.5496` and `DQC.US.0099.9533`. In both, Coder A chose `CALCULO` and Coder B chose `REGRA_SEMANTICA`. Adjudication applied the guide's decision rules: the first code concerns a negative value, hence a rule about value sign; the second concerns an expected relationship, not an arithmetic discrepancy, as no sum is violated. Both were therefore adjudicated as `REGRA_SEMANTICA`. The two codes account for three of 10,764 observations, so adjudication does not alter substantive results.

### 4.4 Defect Classes

Table 4.4 reports the distribution of 10,764 observations under the adjudicated classification.

**Table 4.4.** Occurrence distribution and prevalence by class.

```{=latex}
\begin{center}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lrrllrrl@{}}
\toprule
Class & Occurrences & Proportion & 95\% CI (prop.) & Filings & Prevalence & 95\% CI (prev.) \\
\midrule
\texttt{ESTRUTURA\_SCHEMA} & 3,380 & 31.40\% & 0.40–40.71\% & 9 & 9.38\% & 5.01–16.87\% \\
\texttt{DIMENSIONAL} & 3,233 & 30.04\% & 0.00–43.58\% & 3 & 3.12\% & 1.07–8.79\% \\
\texttt{TAXONOMIA\_CONCEITO} & 2,648 & 24.60\% & 10.50–63.32\% & 75 & 78.12\% & 68.86–85.22\% \\
\texttt{IXBRL\_EXIBICAO} & 1,477 & 13.72\% & 5.41–37.84\% & 83 & 86.46\% & 78.20–91.91\% \\
\texttt{CALCULO} & 11 & 0.10\% & 0.00–0.45\% & 3 & 3.12\% & 1.07–8.79\% \\
\texttt{REGRA\_SEMANTICA} & 9 & 0.08\% & 0.00–0.36\% & 3 & 3.12\% & 1.07–8.79\% \\
\texttt{CONSISTENCIA} & 4 & 0.04\% & 0.00–0.06\% & 2 & 2.08\% & 0.57–7.28\% \\
\texttt{TIPO\_FORMATO} & 2 & 0.02\% & 0.00–0.10\% & 1 & 1.04\% & 0.18–5.67\% \\
\texttt{FORMULA}, \texttt{EXTENSAO}, \texttt{NAO\_CLASSIFICAVEL} & 0 & 0.00\% & --- & 0 & 0.00\% & 0.00–3.85\% \\
\bottomrule
\end{tabular}}
\end{center}
```

Proportions use 10,764 observations as denominator; prevalence uses the 96 filings that produced at least one observation. Proportion intervals resample filings, not observations, because codes are strongly clustered in few filings.

Two prevalence readings diverge. At the occurrence level, `ESTRUTURA_SCHEMA` is the largest class (31.40%), closely followed by `DIMENSIONAL` (30.04%). At the filing level, `IXBRL_EXIBICAO` reaches 86.46% of filings and `TAXONOMIA_CONCEITO` reaches 78.12%, while `ESTRUTURA_SCHEMA` appears in only 9.38% and `DIMENSIONAL` in 3.12%. The divergence is produced by concentration: the four codes behind `ESTRUTURA_SCHEMA` and `DIMENSIONAL` occur in three filings but account for 6,458 observations. A class that dominates the count can therefore be rare among filings, and vice versa.

### 4.5 Hypotheses

- **H1 (Structural is the most prevalent class): partially supported.** Holds at the occurrence level (31.40% vs. 30.04% for `DIMENSIONAL`), but confidence intervals overlap almost completely and the ordering does not hold at the filing level (9.38% vs. 86.46% for `IXBRL_EXIBICAO`).
- **H2 (Structural/Schema plus Type/Format exceed the remaining classes): not supported.** The two classes sum to 31.42% of observations, vs. 68.58% for the remaining classes.
- **H3 (kappa ≥ 0.61 between coders): supported.** Cohen's kappa was 0.918 (95% CI 0.789–1.000) on 30 message types, with two disagreements adjudicated as described in Section 4.3.
- **H4 (two executions produce equivalent normalized logs): supported.** 99 of 100 filing pairs were equivalent after normalization; the single divergence is limited to sentence ordering within a message, with identical codes, severity, and references.

## 5. Discussion

### 5.1 Instrument Reliability

The pilot supports the technical repeatability of the configured validation pipeline: the 10 filings produced equivalent normalized logs in two executions. Normalization therefore removed operational variation without removing the substantive findings used in that comparison. The main sample confirms this at larger scale: 99 of 100 pairs were equivalent, and the single divergence was confined to sentence order within a message.

This result has methodological consequences for anyone measuring validator output. Two mechanical sources of variation — member order within set-valued properties and concept enumeration order within messages — initially made four filings appear non-deterministic. A naive comparison of raw log hashes would have reported 96% determinism and attributed the difference to the rule engine. Inspection of actual entries showed codes, severity, and references were identical in all cases. The lesson is that reproducibility claims about rule-based validators must specify their normalization, because message *construction* can vary while *content* does not.

### 5.2 Measurement: Entries, Occurrences, and Prevalence

The distinction between 15 log entries and 198 referenced occurrences in the pilot, and between 4,547 entries and 10,764 observations in the main sample, is central to this study. A grouped validator message refers to many facts, so counting only entries underestimates finding volume by a factor of two or more. Conversely, counting only occurrences overestimates a rule's reach: four codes present in three filings account for 6,458 observations, or 60.0% of the total.

The two measures answer different questions and can invert class ordering. `ESTRUTURA_SCHEMA` leads occurrences with 31.40% but appears in only 9.38% of filings, while `IXBRL_EXIBICAO` appears in 86.46% of filings with 13.72% of occurrences. Reporting only occurrence proportions would describe the anatomy of a few very noisy filings; reporting only filing prevalence would hide how often each rule fires. This is why the protocol fixed both measures a priori and why proportion intervals resample filings, not observations.

### 5.3 Comparison with Adoption Literature

The base study organizes public-sector barriers into technical, organizational, institutional, and resource dimensions, and states that ensuring accuracy, completeness, and consistency of tagged data requires robust validation and quality assurance (Skrypnyk & Ivanovych, 2026). Our results give measurable form to that claim and also qualify it.

*Taxonomy complexity.* The base study treats taxonomy complexity as a technical barrier. Our data show it as the second most disseminated finding in practice: deprecated concept alerts (`EFM.6.05.42`) reach 78.12% of filings, the highest filing prevalence among rule classes. Taxonomy management is therefore not just a design-time adoption problem but a recurring maintenance problem: concepts deprecated by a taxonomy version continue appearing in filings long after that version. This connects to the adherence problem documented by Valentinetti and Rea (2011), who examined whether national taxonomies corresponded to existing reporting practice; our evidence suggests the mismatch persists dynamically as taxonomies evolve.

*Legacy system integration.* The base study identifies integration with legacy financial management systems as a technical barrier. Our structural findings (`ESTRUTURA_SCHEMA`, 31.40% of observations) are consistent with generation problems: elements used without presentation relationship, facts without schema definition, missing `roleRef` declarations in linkbases, and referenced namespaces without import. These are not judgment errors about accounting meaning; they are artifacts of the toolchain that produces the instance, supporting the argument that legacy integration and submission tooling are part of the causal chain.

*Barrier framing validity.* Cordery et al. (2019) described XBRL as "a solution looking for a problem" to explain non-adoption. Our data suggest a more precise formulation for adopters: the problem the standard solves (machine readability) is real, but the residual defect burden is unevenly distributed. Most filings carry few findings, while a small number carry thousands. A barrier model treating "data quality" as uniform organizational weakness would misallocate remediation effort; the evidence points to a concentrated, tooling-linked problem.

*Organizational and institutional dimensions.* Our design cannot test organizational or institutional barriers, as we observe artifacts, not organizations. Henderson et al. (2012) modeled adoption determinants and Doolin and Troshani (2007) examined organizational adoption; both operate at a level our data do not reach. What we can state is that the finding pattern is compatible with their account: if adoption capacity varies across filers, resulting artifacts should vary in quality, and concentration is exactly what that variation would look like from the validator side.

### 5.4 Practical Implications

For filers, the actionable signal is at the rule level, not the class level. Two checks affect the majority of filings (hidden fact handling, 86.46%, and deprecated concepts, 78.12%), and both are mechanically detectable before submission. A filer correcting only these two would remove findings affecting the largest share of submissions.

For regulators and tool builders, the concentration result argues for triage by filing, not by rule count. A pipeline showing "this submission produced 2,216 dimensional errors" is more informative than one reporting the same rule firing twice.

For researchers, the reliability design matters as much as the taxonomy. Coding at the message-type level produced a defensible kappa on 30 units; coding at the occurrence level would have produced a much higher, meaningless coefficient, because identical rule firings are not independent judgments.

### 5.5 Relation to Pilot

The pilot is a measurement and repeatability check, not a test of H1 or H2. Its 198 observations should not be read as confirmed defects or prevalence estimates: they come from ten filings whose taxonomy was still in calibration, and the first pilot spreadsheet pair had to be discarded because answers were reused. The main sample, with independent coding, is the basis for this paper's substantive claims.

## 6. Threats to Validity

Threats are organized per the macro division of scientific methodology (construct, internal, conclusion, external), following the structure recommended by Basili et al. (1996) and Colaço Júnior (2025, ch. 8).

### 6.1 Construct Validity

- **Findings as proxies:** EFM/Xule findings are proxies for rule-triggered problems, not reference accounting defects. Classification was done at the message-type level, assuming a rule always describes the same problem type; the pilot supported this assumption on ten filings.
- **Analysis unit:** the decision to code at the message-type level (30 units) instead of the occurrence level (10,764 units) avoids artificially inflating agreement, but reduces the number of units for kappa estimation.

### 6.2 Internal Validity

- **Instrument configuration:** results depend on Arelle 2.45.3, registered EFM and plugin versions, and normalization/deduplication rules. The repeatability result applies only to the tested configuration.
- **Validator determinism:** normalization removed mechanical ordering variation (set members, concept enumerations). A naive raw-hash comparison would have reported lower determinism; inspection confirmed codes, severity, and references were identical.

### 6.3 Conclusion Validity

- **Kappa estimation:** kappa was estimated on 30 message types, not 10,764 occurrences. The estimate therefore describes classification rule reliability, and its interval is wide because the number of coded units is small.
- **Pilot coding reliability:** the first pilot spreadsheet pair, returned on November 27, 2026, contained identical categories and justification texts across all 198 lines, indicating reused answers. That pair was not used to report kappa; reliability was estimated on the code spreadsheets described in Section 4.3.

### 6.4 External Validity

- **Sample scope:** the sample covers 100 SEC 10-K filings from Q1 2026; it does not support generalization to other filing types, periods, validators, or jurisdictions.
- **Observation concentration:** four codes concentrated in three filings account for 60.0% of observations, so occurrence proportions are sensitive to few submissions.
- **Sensitivity analysis scope:** the planned comparison with the `efm` (non-blocking) profile was not executed. Reported findings therefore describe only the blocking configuration, and the study cannot state how many additional findings the non-blocking profile would reveal.

## 7. Reproducibility and Data Availability

All artifacts needed to repeat the study are maintained with the manuscript.

- **Pipeline:** `Executar_Piloto_SEC.py` executes selection, download, double validation, extraction, and deduplication. `Analisar_Codificacoes_XBRL.py` computes kappa, class frequencies, and intervals. Both are covered by automated tests.
- **Provenance:** each XBRL package is registered with its SHA-256 hash, source URL, and validation logs in `amostra_principal_SEC/manifest.json` and `piloto_SEC/manifest.json`. The manifest also records Arelle version, Python version, and plugin commits, so the exact configuration can be reconstructed.
- **Instrument:** the coding guide (`Guia_Codificador_XBRL_v0.1.md`), two blind spreadsheets, and the adjudicated spreadsheet are provided, allowing line-by-line audit of the reliability analysis.
- **Data source:** filings are public SEC EDGAR files. We redistribute only derived outputs (logs, counts, spreadsheets) and do not re-host original packages.
- **Licensing:** SEC filings are public domain; Arelle and plugins retain their own licenses, cited by commit rather than redistributed.

## 8. Conclusion

The study answers the four research questions with a reproducible pipeline and an auditable classification. RQ1 is answered by eight effectively observed classes in the sample, with absence of `FORMULA`, `EXTENSAO`, and `NAO_CLASSIFICAVEL`. RQ2 has two answers that must be reported together: structural/schema findings dominate occurrence count (31.40%), while Inline XBRL presentation dominates filings (86.46%). RQ3 is answered by kappa = 0.918 (95% CI 0.789–1.000) on 30 message types. RQ4 is answered by 99 of 100 filing pairs equivalent after normalization, with the single divergence limited to sentence ordering within a message.

Three conclusions follow. First, XBRL validation findings in SEC 10-K filings are dominated by a small number of rules, not a small number of classes: 74 filings carry deprecated concept alerts and 83 carry hidden fact alerts, making these the checks with population reach. Second, occurrence counts and filing prevalence can order classes in nearly opposite ways, because a few filings emit thousands of findings; studies reporting only one of the two measures risk describing the anatomy of a few filings or a distribution no individual filing experiences. Third, the validator itself is nearly deterministic when mechanical ordering artifacts are normalized, so inter-execution differences should not be attributed to the rule engine without verifying message construction.

Future work should replicate the design on other filing types and quarters, compare `efm` vs. `efm-blocking` at scale, and investigate the three filings accounting for most observation volume to determine whether they reflect submission tooling problems rather than isolated preparer errors.

## Acknowledgments

The authors thank the second coder, a financial auditing professional, for the independent classification of the 30 message types.

## Declarations

- **Conflict of interest:** the authors declare no competing interests.
- **Author contribution:** V. C. S. de Melo conceived the study, implemented the pipeline, collected and analyzed data, and drafted the manuscript; F. G. Rocha and M. Colaco Junior supervised the study and reviewed the manuscript. The second coder performed independent classification and reviewed the coding guide.
- **Funding:** No external funding was received for this study. The authors received no financial support from funding agencies, commercial entities, or non-profit sectors for this research.
- **Data availability:** derived data, logs, manifests, and coding spreadsheets are available as described in Section 7.

## References

### Academic Sources

BALDWIN, A. A.; BROWN, C. E.; TRINKLE, B. S. XBRL: An impacts framework and research challenge. **Journal of Emerging Technologies in Accounting**, v. 3, n. 1, p. 97–116, 2006. DOI: 10.2308/jeta.2006.3.1.97.

BASILI, V. R.; CALDIERA, G.; ROMBACH, H. D. The Goal Question Metric approach. In: **Encyclopedia of Software Engineering**, v. 1, p. 528–532, 1994.

BASILI, V. R.; SELBY, R. W.; HUTCHENS, D. H. Experimentation in software engineering. **IEEE Transactions on Software Engineering**, v. 12, n. 7, p. 733–743, 1986.

BASILI, V. R. The role of experimentation in software engineering: Past, current, future. In: **Proceedings of the 18th International Conference on Software Engineering (ICSE 1996)**, p. 442–449, 1996. DOI: 10.1109/ICSE.1996.493416.

BOVEE, M.; ETTREDGE, M. L.; SRIVASTAVA, R. P.; VASARHELYI, M. A. Does the year 2000 XBRL taxonomy accommodate current business financial-reporting practice? **Journal of Information Systems**, v. 16, n. 2, p. 165–182, 2002. DOI: 10.2308/jis.2002.16.2.165.

CORDERY, C. J.; FOWLER, C. J.; MUSTAFA, K. A solution looking for a problem: Factors associated with the non-adoption of XBRL. **British Accounting Review**, v. 51, n. 1, p. 49–59, 2019. DOI: 10.1016/j.bar.2018.09.002.

COLAÇO JÚNIOR, M. **IA para a Galera Toda: Agentes e Inovação Experimental Sem Código**. Amazon Publishing, 2025. ISBN 978-65-01-24603-1. Chapter 8.

COLACO JUNIOR, M.; COLACO, M. Evaluation of a process for the experimental development of data mining, AI, and data science applications aligned with the strategic planning. **ResearchGate**, 2026. Available at: https://www.researchgate.net/publication/365842363_EVALUATION_OF_A_PROCESS_FOR_THE_EXPERIMENTAL_DEVELOPMENT_OF_DATA_MINING_AI_AND_DATA_SCIENCE_APPLICATIONS_ALIGNED_WITH_THE_STRATEGIC_PLANNING.

DEBRECENY, R.; FELDEN, C.; OCHOCKI, B.; PIECHOCKI, M.; PIECHOCKI, R. XBRL for interactive data: Engineering the information value chain. **International Journal of Digital Accounting Research**, v. 5, n. 9, p. 1–51, 2005. DOI: 10.4192/1577-8517-v5_1.

DOOLIN, B.; TROSHANI, I. Organizational adoption of XBRL. **Electronic Markets**, v. 17, n. 3, p. 199–209, 2007. DOI: 10.1080/10196780701503195.

DUNNE, T.; HELLIAR, C.; LYMER, A.; MOUSA, R. Stakeholder engagement in internet financial reporting: The diffusion of XBRL in the UK. **British Accounting Review**, v. 45, n. 3, p. 167–182, 2013. DOI: 10.1016/j.bar.2013.06.012.

HENDERSON, D.; SHEETZ, S. D.; TRINKLE, B. S. The determinants of inter-organizational and internal in-house adoption of XBRL: A structural equation model. **International Journal of Accounting Information Systems**, v. 13, n. 2, p. 109–140, 2012. DOI: 10.1016/j.accinf.2012.02.001.

SKRYPNYK, M.; IVANOVYCH, V. Integration of XBRL technology in public sector financial reporting: Implementation barriers and best practices. **Journal of Applied Computer Science & Mathematics**, v. 20, n. 1 (40), p. 10–19, 2026. DOI: 10.4316/JACSM.202601002.

TROSHANI, I.; RAO, S. Drivers and inhibitors to XBRL adoption: A qualitative approach to build a theory in under-researched areas. **International Journal of E-Business Research**, v. 3, n. 4, p. 98–111, 2007. DOI: 10.4018/jebr.2007100106.

TROSHANI, I.; ROWBOTTOM, N.; LYMER, A. Drivers of XBRL adoption: An institutional theory perspective. **Managerial Auditing Journal**, v. 33, n. 8/9, p. 756–777, 2018. DOI: 10.1108/MAJ-03-2017-1530.

VALENTINETTI, D.; REA, M. A. Adopting XBRL in Italy: Early evidence of fit between Italian GAAP taxonomy and current reporting practices of Italian listed companies. **International Journal of Accounting Information Systems**, v. 12, n. 4, p. 345–362, 2011. DOI: 10.1016/j.accinf.2011.09.001.

### Software, Standards, and Technical Documentation

ARELLE. **Arelle XBRL processor** (Version 2.45.3) [Software]. 2026. Available at: https://github.com/Arelle/Arelle.

ARELLE. **Arelle-EDGAR: SEC EFM validation and Inline XBRL transformations** (Commit 4891c4c) [Software]. 2026. Available at: https://github.com/Arelle/EDGAR.

DATA QUALITY COMMITTEE. **US GAAP financial reporting taxonomy rules and guidance**. XBRL US, 2026. Available at: https://xbrl.us/data-quality/rules-guidance/.

DATA QUALITY COMMITTEE. **dqc_us_rules** (Commit 819f102) [Software]. 2026. Available at: https://github.com/DataQualityCommittee/dqc_us_rules.

U.S. SECURITIES AND EXCHANGE COMMISSION. **EDGAR Filer Manual, Volume II: EDGAR filing**, Release 26.3 (EFM v78). Washington, DC: SEC, 2026. Available at: https://www.sec.gov/files/edgar/filermanual/edgarfm-vol2-v78.pdf. Accessed: Dec 9, 2026.

U.S. SECURITIES AND EXCHANGE COMMISSION. **Structured data: XBRL and Inline XBRL resources**. 2026. Available at: https://www.sec.gov/data-research/structured-data.

U.S. SECURITIES AND EXCHANGE COMMISSION. **Accessing EDGAR data**. 2026. Available at: https://www.sec.gov/os/accessing-edgar-data.

XBRL US. **XULE: An open-source XBRL rule processor**. 2026. Available at: https://xbrl.us/xule/.
