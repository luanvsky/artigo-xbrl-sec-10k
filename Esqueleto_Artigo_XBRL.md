# Empirical Characterization of XBRL Validation Defects in SEC 10-K Filings

## Authors

- Victor Cesar Santos de Melo
- Prof. Dr. Fabio Gomes Rocha
- Prof. Dr. Methanias Colaco Junior

## Abstract
XBRL filings are machine-readable artefacts validated by rule engines before
publication, yet the residual validation defects that survive those checks have
not been characterised quantitatively. This study measures which classes of
validation findings remain in SEC 10-K filings and how they are distributed
across filings. We validated 100 randomly selected 10-K filings from 2026 Q1
with Arelle 2.45.3 under the SEC `efm-blocking` disclosure system, together with
the EFM, SEC Inline Transforms, and Xule/DQCRT plugins, running each filing
twice to test determinism. Two coders independently classified the 30 message
codes that the validator produced into an eleven-class defect taxonomy
(kappa = 0.918, 95% CI 0.789–1.000) and divergences were adjudicated. The 200
runs activated the three plugins in every case, and 99 of the 100 filing pairs
produced equivalent logs after normalization. The first run produced 4,547
warning/error entries, which expanded to 10,764 referenced observations;
96 filings contained at least one. Structural/schema findings lead the
observation count (31.40%), followed by dimensional (30.04%), taxonomy-concept
(24.60%), and Inline XBRL exposure (13.72%) findings. At the filing level the
order reverses: Inline XBRL exposure affects 86.46% of filings and
taxonomy-concept findings 78.12%, while structural findings reach only 9.38%.
Four codes concentrated in three filings account for 60.0% of all observations,
so occurrence counts describe a few noisy filers rather than the population.
We contribute a reproducible measurement pipeline, a validated code
classification procedure, and evidence that occurrence-level and filing-level
prevalence answer different questions about XBRL validation defects.

**Keywords:** XBRL, SEC, EFM, Arelle, empirical software engineering, validation defects

## 1. Introduction

Financial statements filed with the U.S. Securities and Exchange Commission
(SEC) are no longer plain documents. Since the Inline XBRL mandate, each 10-K
filing carries a machine-readable instance that must satisfy a layered set of
automated checks before the SEC accepts it: the EDGAR Filing Manual (EFM)
validation rules, the SEC Inline XBRL transformations, and the data quality
rules maintained by the Data Quality Committee (DQC) and executed through Xule.
Filers therefore operate under continuous automated scrutiny, and the validator
output is itself an artefact that can be observed, counted, and classified.

The literature on XBRL adoption has concentrated on why organisations adopt or
resist the standard, not on what remains broken after adoption. Skrypnyk and
Ivanovych (2026) synthesise the public sector experience and organise the
obstacles into four dimensions: technical, organisational, institutional, and
resource-related. Among the technical obstacles they list taxonomy complexity,
integration with legacy financial management systems, and data quality. They
state explicitly that "ensuring accuracy, completeness, and consistency of
tagged data demands robust validation protocols and quality assurance
processes", and they identify validation as an ongoing challenge rather than a
solved problem. The claim is plausible and widely repeated, but the study is
qualitative: it rests on a review of 28 sources and on comparative case
analysis of documented implementations, and it does not measure how often
validation findings actually survive in published filings, nor which kinds
dominate.

That measurement gap matters for both research and practice. For research, a
characterisation of residual validation findings is a prerequisite for studying
their causes: without knowing which classes exist and how they are distributed,
it is impossible to relate them to filer characteristics, to tooling, or to
reporting complexity. For practice, filers and regulators need to know whether
the validation layer is close to deterministic and whether a small number of
rules or a small number of filers drives most of the output, because those two
answers imply very different remediation strategies.

This study addresses the gap with an empirical characterisation of SEC 10-K
filings. We validate a random sample of 100 filings from 2026 Q1 with Arelle
under the SEC `efm-blocking` disclosure system, execute each filing twice to
test determinism, extract and deduplicate the referenced observations, and
classify them into an eleven-class taxonomy whose reliability is estimated with
two independent coders. Four questions guide the work:

- **RQ1:** Which classes of validation defects are observed in SEC 10-K
  instances?
- **RQ2:** What is the absolute and relative prevalence of each class?
- **RQ3:** Does the classification reach substantial agreement between two
  coders?
- **RQ4:** Does Arelle produce deterministic results for the same instance and
  configuration?

The contributions are: (i) a reproducible pipeline that separates log entries
from referenced observations and records hashes for every package; (ii) an
auditable classification procedure with a neutral guide, blind sheets, Cohen's
kappa, and documented adjudication; and (iii) evidence that occurrence-level
frequency and filing-level prevalence order the defect classes almost inversely,
because a handful of filings emit thousands of findings. The last point implies
that studies reporting only one of the two measures can reach opposite
conclusions about which defect class dominates.

## 2. Related Work

### 2.1 XBRL as a reporting technology

XBRL tags individual data elements in financial reports so that software can
extract, validate, and compare them without manual re-entry (Debreceny et al.,
2005). Early evidence associated the standard with reduced collection time and
fewer transcription errors (Bovee et al., 2002), and later work examined whether
national taxonomies fit existing reporting practice (Valentinetti & Rea, 2011).
These studies establish the rationale for adoption and the fit problem; they do
not examine the residual findings that survive validation.

### 2.2 Adoption barriers in the public sector

The base study for this work (Skrypnyk & Ivanovych, 2026) reviews the public
sector literature and groups barriers into four dimensions. Technical barriers
include taxonomy complexity, integration with legacy financial management
information systems, and data quality assurance. Organisational barriers include
resistance to change, limited understanding of the technology, and insufficient
resource allocation (Henderson et al., 2012). Institutional barriers include
fragmented governance, absent mandates, and weak engagement with standard
setters (Cordery et al., 2019). The authors also report that meaningful adoption
requires three to five years and sustained leadership.

Two features of that study define the gap this paper fills. First, its evidence
is documentary: a review of 28 sources plus comparative case analysis of the
United States federal government, European Union member states, and Australian
state governments. Second, validation appears as a *claimed* difficulty rather
than a measured phenomenon. The same limitation appears in the adoption
literature more broadly: non-adoption and adoption determinants are studied
(Doolin & Troshani, 2007; Dunne et al., 2013), but the quality of the artefacts
produced by adopters is not characterised quantitatively.

### 2.3 XBRL validation and quality rules

On the regulatory side, the SEC operates EFM validation, Inline XBRL
transformation checks, and DQC rules. These are engineering artefacts with
published implementations, and open-source tools such as Arelle execute them.
The rules are numerous and change across taxonomy releases, which makes the
validator itself an object of study: its determinism, its message construction,
and the way it expands a single grouped message into many fact-level references
all affect any measurement built on its output. We are not aware of prior work
that reports the reproducibility of this specific validation stack on a random
sample of filings, nor one that separates log entries from referenced
observations when counting findings.

### 2.4 Taxonomy work and reliability in empirical software engineering

Empirical software engineering treats classification instruments as
measurement devices that require validation before use. Two practices are
standard and are adopted here: an instrument is calibrated on a pilot before
being applied at scale, and its reliability is estimated with an agreement
coefficient rather than reported as self-evident. Cohen's kappa is the usual
choice for two coders and nominal categories; this study adopts 0.61 as the
threshold for substantial agreement, as fixed in advance in the experimental
protocol. A second, less frequently reported safeguard is a check that the
coders did not reuse each other's answers; we operationalise it as the
proportion of rationale texts that are identical across sheets.

A third concern is the unit of analysis. When a rule can fire hundreds of times
in one artefact, coding each firing as an independent observation inflates the
apparent sample and can produce very high agreement that reflects the rule
rather than the coder. We therefore estimate reliability at the level of the
message code and apply the resulting categories to the observations, which is
the design most consistent with the fact that the taxonomy is rule-determined.

### 2.5 Positioning

Table 2.1 summarises the difference between the base study and this one.

| Aspect | Skrypnyk & Ivanovych (2026) | This study |
|---|---|---|
| Object | Adoption of XBRL by public sector entities | Validation findings in published SEC 10-K filings |
| Evidence | 28 sources; comparative case analysis | 100 randomly selected filings; 200 validation runs |
| Method | Qualitative synthesis and thematic analysis | Quantitative characterisation with reliability estimation |
| Validation | Discussed as an implementation barrier | Measured, classified, and counted |
| Unit | Barrier category | Referenced validation observation |
| Reliability | Not applicable | Cohen's kappa with two independent coders |

The two studies are complementary rather than competing: the base study explains
why organisations struggle to adopt the standard, and this one measures what the
resulting artefacts contain once adoption has occurred.

## 3. Research Method

### 3.1 Study Goal

The study follows the Goal–Question–Metric structure:

- **Analyze** XBRL instances published by the SEC
- **For the purpose of** characterisation
- **With respect to** defect class and frequency
- **From the perspective of** empirical software engineering researchers
- **In the context of** 10-K filings

### 3.2 Research Questions and Hypotheses

Four research questions and four hypotheses were fixed in advance in the
experimental protocol.

| ID | Question or hypothesis |
|---|---|
| RQ1 | Which classes of validation defects are observed in SEC 10-K instances? |
| RQ2 | What is the absolute and relative prevalence of each class? |
| RQ3 | Does the classification reach substantial agreement between two coders? |
| RQ4 | Does Arelle produce deterministic results for the same instance and configuration? |
| H1 | Structural/Schema is the most prevalent class. |
| H2 | The sum of Structural/Schema and Type/Format exceeds the sum of the remaining classes. |
| H3 | Agreement between two coders reaches Cohen's kappa ≥ 0.61. |
| H4 | Two consecutive runs of the same instance produce equivalent output after normalization. |

H1 and H2 are exploratory characterisations and are evaluated by the ordering of
estimates and their intervals rather than by a significance test. H3 and H4 are
instrument-validation criteria: if they fail, the measurement itself is not
trustworthy.

### 3.3 Sample

- **Source and form:** SEC Financial Statement Data Set, 10-K submissions.
- **Completed instrumental pilot:** SEC 2026 Q2; 570 eligible records in the
  sampling frame; 10 submissions drawn with seed `20261220`.
- **Pilot input:** the complete XBRL ZIP package of each submission; SHA-256
  recorded in `piloto_SEC/manifest.json`.
- **Main sample:** 100 filings from SEC 2026 Q1, randomly selected from **4,262
  eligible filings** with seed `20261220`.
- **Status of the main sample:** collected and validated. The 100 XBRL packages
  and 200 logs are recorded in `amostra_principal_SEC/manifest.json`, with the
  SHA-256 of each package.
- **Exclusions:** no replacement was needed; no sampled filing was discarded.
  The absence of exclusions is itself a result of the identified-download
  protocol, which retries transient failures instead of dropping filings.

### 3.4 Instrument

| Component | Version |
|---|---|
| Arelle | 2.45.3 (64-bit) |
| Python | 3.12.10 |
| Operating system | Windows 64-bit |
| Disclosure system | `efm-blocking` |
| SEC EFM rules | v78 (release 26.3) |
| EFM plugin | 1.26.3 |
| SEC Inline Transforms | 19.2 |
| Xule / DQCRT | 3.0.30057 |

Validation output is an XML log. Plugin activation is confirmed **from the log
itself**, not from the process exit code, because a zero exit code does not
establish that the EFM, transformation, and DQC checks actually ran. Plugin
commits, package hashes, logs, and both repetitions of every filing are recorded
in the manifest, so the exact configuration can be reconstructed.

### 3.5 Pilot

- Ten submissions validated twice (20 runs); EFM, SEC Inline Transforms, and
  Xule/DQCRT confirmed in 20/20.
- All ten log pairs were equivalent after normalization of operational fields.
- The 15 warning/error entries were expanded and deduplicated into 198
  referenced observations for coding calibration.
- The coding guide, the blind sheets, and the taxonomy were prepared on the
  pilot. Final reliability was estimated on the main sample at the level of the
  30 message codes (Section 4.3), not on the pilot, because the pilot has only
  ten filings and a heavy imbalance between codes.
- Details are in `Relatorio_Piloto_SEC_2026Q2.md`,
  `Codebook_Classificacao_XBRL_v0.1.md`, and `piloto_SEC/manifest.json`.

### 3.6 Data Analysis

- **Unit of analysis:** one occurrence of a fact or schema reference in the log,
  deduplicated by accession, message code, rule concept, fact QName, file, line,
  fragment, context, and unit. Grouped messages are expanded by reference; a
  duplicate alert for the same key counts once.
- **Frequencies:** absolute and relative frequency per class, using observations
  as the denominator.
- **Filing-level prevalence:** filings with at least one observation of the
  class, using the filings that produced any observation as the denominator.
- **Intervals:** cluster bootstrap resampling filings for shares, because codes
  are concentrated within a few filings; Wilson interval for prevalence.
- **Reliability:** Cohen's kappa with a 95% bootstrap interval, computed only
  after two independent classifications and at the level of the message code.
- **Independence check:** proportion of rationale texts that are identical
  across the two sheets; a ratio at or above 0.9 invalidates the agreement
  estimate.
- **Hypotheses:** H1 and H2 are evaluated by the ordering of estimates and their
  intervals; H3 and H4 are binary instrument-validation criteria.
- **Sensitivity analysis:** planned with the `efm` profile on a subsample. It was
  not executed and is declared as a limitation.

## 4. Results

### 4.1 Instrumental pilot

The pilot covered 10 SEC 10-K submissions from 2026 Q2. Arelle completed two
runs per submission, and the logs confirmed EFM, SEC Inline Transforms, and
Xule/DQCRT in all 20 runs. All 10 pairs were equivalent after normalization.

The first run produced 15 warning/error log entries (14 warnings and one
error). Splitting grouped entries into individual references and deduplicating
identical alerts yielded 198 candidate observations: 184 hidden facts eligible
for transformation, six hidden facts without a reference, six uses of
deprecated concepts, one DQC negative-value occurrence, and one schema
namespace-import error. These are validator observations, not yet
human-confirmed defect classes.

| Candidate observation from the pilot logs | Count | Share of pilot observations |
|---|---:|---:|
| Hidden facts eligible for transformation | 184 | 92.93% |
| Hidden facts without a reference | 6 | 3.03% |
| Uses of deprecated concepts | 6 | 3.03% |
| DQC negative-value occurrence | 1 | 0.51% |
| Schema namespace-import error | 1 | 0.51% |
| **Total candidate observations** | **198** | **100.00%** |

Shares are rounded and use 198 as the denominator; they are descriptive pilot
counts, not filing-level prevalence estimates.

### 4.2 Main study results

The main sample comprises 100 SEC 10-K filings from 2026 Q1, randomly selected
from 4,262 eligible filings with a fixed seed. Arelle 2.45.3, configured with
the `efm-blocking` disclosure system, EFM release v78, SEC Inline Transforms,
and Xule/DQCRT, completed two runs for every filing (200 runs in total). All
runs returned exit code 0 and activated the three plugins. DQCRT activity was
recorded in 194 of the 200 runs; three filings produced no such record in
either run.

Ninety-nine of the 100 filing pairs were equivalent after normalization. The
single remaining divergence (filing 87) differs only in the order of the
sentences that enumerate dimensional members; message codes, severity, and
references are identical. Two mechanical sources of variation were removed by
normalization before this comparison: the order of members inside set-valued
properties and the order of concept enumerations inside messages.

The first run produced 4,547 warning/error log entries. Splitting grouped
entries into individual references and deduplicating identical alerts yielded
10,764 observations (4,153 warnings and 6,611 errors) across 30 distinct
message codes. Ninety-six filings produced at least one observation.

Table 4.2. Most frequent message codes in the main sample.

```{=latex}
\begin{center}
\footnotesize
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{8.6cm}rrr@{}}
\toprule
Message code & Observations & Share & Filings \\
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

Four codes observed in only three filings account for 6,458 observations
(60.0% of the total). Occurrence-level shares therefore overstate the
population reach of these alerts, which is why the next section reports
filing-level prevalence and cluster-bootstrap intervals alongside them.

### 4.3 Inter-coder reliability

The 30 message codes were classified independently by two coders, one in
software engineering and one in accounting and financial auditing. Both received
the same guide, with the eleven categories, worked examples, and rules for the
confusing cases, and each received only their own sheet. Coding was done at the
level of the message code because the taxonomy is rule-determined: in the pilot,
every occurrence of a given code received the same category.

The coders agreed on 28 of the 30 codes (93.33% observed agreement). Cohen's
kappa was 0.918 (95% bootstrap CI 0.789–1.000), above the 0.61 threshold set for
H3. Expected agreement by chance was 0.184, and the coders used the category
labels with the same relative frequency (Table 4.3), so the high kappa is not an
artefact of a skewed marginal distribution. No rationale text was repeated
between the sheets, which supports the independence of the two codings.

Table 4.3. Labels used by each coder.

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

Two codes were classified differently: `DQC.US.0015.5496` and
`DQC.US.0099.9533`. In both, coder A chose `CALCULO` and coder B chose
`REGRA_SEMANTICA`. Adjudication applied the decision rules of the guide: the
first code concerns a negative value, so it is a rule about the sign of the
value, and the second concerns an expected relationship rather than an
arithmetic mismatch, since no sum is violated. Both were therefore adjudicated
as `REGRA_SEMANTICA`. The two codes account for three of the 10,764
observations, so adjudication does not change the substantive results.

### 4.4 Defect classes

Table 4.4 reports the distribution of the 10,764 observations under the
adjudicated classification.

Table 4.4. Distribution of observations and filing-level prevalence by class.

```{=latex}
\begin{center}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lrrllrrl@{}}
\toprule
Class & Observations & Share & 95\% CI (share) & Filings & Prevalence & 95\% CI (prev.) \\
\midrule
\texttt{ESTRUTURA\_SCHEMA} & 3,380 & 31.40\% & 0.40--40.71\% & 9 & 9.38\% & 5.01--16.87\% \\
\texttt{DIMENSIONAL} & 3,233 & 30.04\% & 0.00--43.58\% & 3 & 3.12\% & 1.07--8.79\% \\
\texttt{TAXONOMIA\_CONCEITO} & 2,648 & 24.60\% & 10.50--63.32\% & 75 & 78.12\% & 68.86--85.22\% \\
\texttt{IXBRL\_EXIBICAO} & 1,477 & 13.72\% & 5.41--37.84\% & 83 & 86.46\% & 78.20--91.91\% \\
\texttt{CALCULO} & 11 & 0.10\% & 0.00--0.45\% & 3 & 3.12\% & 1.07--8.79\% \\
\texttt{REGRA\_SEMANTICA} & 9 & 0.08\% & 0.00--0.36\% & 3 & 3.12\% & 1.07--8.79\% \\
\texttt{CONSISTENCIA} & 4 & 0.04\% & 0.00--0.06\% & 2 & 2.08\% & 0.57--7.28\% \\
\texttt{TIPO\_FORMATO} & 2 & 0.02\% & 0.00--0.10\% & 1 & 1.04\% & 0.18--5.67\% \\
\texttt{FORMULA}, \texttt{EXTENSAO}, \texttt{NAO\_CLASSIFICAVEL} & 0 & 0.00\% & --- & 0 & 0.00\% & 0.00--3.85\% \\
\bottomrule
\end{tabular}}
\end{center}
```

Shares use the 10,764 observations as the denominator; prevalence uses the 96
filings that produced at least one observation. Intervals for shares resample
filings, not observations, because the codes are heavily clustered within a few
filings.

Two readings of prevalence disagree. At the observation level,
`ESTRUTURA_SCHEMA` is the largest class (31.40%), followed closely by
`DIMENSIONAL` (30.04%). At the filing level, `IXBRL_EXIBICAO` reaches 86.46% of
filings and `TAXONOMIA_CONCEITO` reaches 78.12%, while `ESTRUTURA_SCHEMA` appears
in only 9.38% and `DIMENSIONAL` in 3.12%. The divergence is produced by
concentration: the four codes behind `ESTRUTURA_SCHEMA` and `DIMENSIONAL` occur
in three filings but account for 6,458 observations. A class that dominates the
count can therefore be rare across filings, and the opposite also holds.

### 4.5 Hypotheses

- **H1 (Structural is the most prevalent class): partially supported.** It
  holds at the observation level (31.40% against 30.04% for `DIMENSIONAL`), but
  the confidence intervals overlap almost completely and the ordering does not
  hold at the filing level (9.38% against 86.46% for `IXBRL_EXIBICAO`).
- **H2 (Structural/Schema plus Type/Format exceed the remaining classes): not
  supported.** The two classes sum to 31.42% of observations, against 68.58% for
  the remaining classes.
- **H3 (kappa >= 0.61 between coders): supported.** Cohen's kappa was 0.918
  (95% CI 0.789–1.000) on the 30 message codes, with two disagreements
  adjudicated as described in Section 4.3.
- **H4 (two runs produce equivalent normalized logs): supported.** 99 of 100
  filing pairs were equivalent after normalization; the single divergence is
  limited to sentence ordering inside one message, with identical codes,
  severity, and references.

## 5. Discussion

### 5.1 Instrument reliability

The pilot supports the technical repeatability of the configured validation
pipeline: all 10 filings produced equivalent normalized logs in two runs.
Normalization therefore removed operational variation without removing the
substantive findings used in this comparison. The main sample confirms this at
larger scale: 99 of 100 pairs were equivalent, and the single divergence was
confined to the order of sentences inside one message.

That result has a methodological consequence for anyone measuring validator
output. Two mechanical sources of variation — the order of members inside
set-valued properties and the order of concept enumerations inside messages —
initially made four filings look non-deterministic. A naive comparison of raw
log hashes would have reported 96% determinism and attributed the difference to
the rule engine. Inspecting the actual entries showed that codes, severity, and
references were identical in every case. The lesson is that reproducibility
claims about rule-based validators must specify their normalization, because
message *construction* can vary while message *content* does not.

### 5.2 Measurement: entries, observations, and prevalence

The distinction between 15 log entries and 198 referenced observations in the
pilot, and between 4,547 entries and 10,764 observations in the main sample, is
central to this study. A grouped validator message refers to many facts, so
counting entries alone understates the volume of findings by a factor of two or
more. Conversely, counting observations alone overstates the reach of a rule:
four codes present in three filings account for 6,458 observations, which is
60.0% of the total.

The two measures answer different questions and can reverse the ranking of
classes. `ESTRUTURA_SCHEMA` leads observations with 31.40% but appears in only
9.38% of filings, while `IXBRL_EXIBICAO` appears in 86.46% of filings with
13.72% of observations. Reporting only occurrence shares would describe the
anatomy of a few very noisy filings; reporting only filing prevalence would hide
how often each rule fires. This is why the protocol fixed both measures in
advance and why the intervals for shares resample filings rather than
observations.

### 5.3 Comparison with the adoption literature

The base study organises public sector barriers into technical, organisational,
institutional, and resource dimensions, and states that ensuring accuracy,
completeness, and consistency of tagged data requires robust validation and
quality assurance (Skrypnyk & Ivanovych, 2026). Our results give that claim a
measurable form and also qualify it.

*Taxonomy complexity.* The base study treats taxonomy complexity as a technical
barrier. Our data show it as the second most widespread finding in practice:
deprecated-concept alerts (`EFM.6.05.42`) reach 78.12% of filings, the highest
filing-level prevalence among rule classes. Taxonomy management is therefore not
only a design problem at adoption time but a recurring maintenance problem:
concepts deprecated by a taxonomy release keep appearing in filings long after
the release. This connects to the fit problem documented by Valentinetti and Rea
(2011), who examined whether national taxonomies matched existing reporting
practice; our evidence suggests the mismatch persists dynamically as taxonomies
evolve.

*Legacy system integration.* The base study identifies integration with legacy
financial management systems as a technical barrier. Our structural findings
(`ESTRUTURA_SCHEMA`, 31.40% of observations) are consistent with generation-side
problems: elements used without a presentation relationship, facts without a
schema definition, `roleRef` declarations missing from linkbases, and namespaces
referenced without an import. These are not judgement errors about accounting
meaning; they are artefacts of the toolchain that produces the instance, which
supports the argument that legacy integration and submission tooling are part of
the causal chain.

*Validity of the barrier framing.* Cordery et al. (2019) described XBRL as "a
solution looking for a problem" when explaining non-adoption. Our data suggest a
more precise formulation for adopters: the problem the standard solves
(machine-readability) is real, but the residual defect load is unevenly
distributed. Most filings carry few findings, while a small number carry
thousands. A barrier model that treats "data quality" as a uniform organisational
weakness would misallocate remediation effort; the evidence points to a
concentrated, toolchain-linked problem.

*Organisational and institutional dimensions.* Our design cannot test the
organisational or institutional barriers, since we observe artefacts rather than
organisations. Henderson et al. (2012) modelled adoption determinants and Doolin
and Troshani (2007) examined organisational adoption; both operate at a level our
data do not reach. What we can say is that the pattern of findings is compatible
with their account: if adoption capability varies across filers, the resulting
artefacts should vary in quality, and concentration is what that variation would
look like from the validator's side.

### 5.4 Implications for practice

For filers, the actionable signal is rule-level, not class-level. Two checks
affect most filings (hidden-fact handling at 86.46% and deprecated concepts at
78.12%), and both are mechanically detectable before submission. A filer that
fixes only these two would remove the findings that affect the largest share of
submissions.

For regulators and tool builders, the concentration result argues for triage by
filing rather than by rule count. A pipeline that surfaces "this submission
produced 2,216 dimensional errors" is more informative than one that reports the
same rule firing twice.

For researchers, the reliability design matters as much as the taxonomy. Coding
at the message-code level produced a defensible kappa on 30 units; coding at the
observation level would have produced a much higher but meaningless coefficient,
because identical rule firings are not independent judgements.

### 5.5 Relationship to the pilot

The pilot is a measurement and repeatability check, not a test of H1 or H2. Its
198 observations must not be read as confirmed defects or as a prevalence
estimate: they come from ten filings whose taxonomy was still being calibrated,
and the first pair of pilot coding sheets had to be discarded because the answers
were reused. The main sample, with independent coding, is the basis for the
substantive claims in this paper.

The main sample adds a measurement lesson that the pilot could not show. The
class that dominates the observation count is not the class that dominates the
filings. `ESTRUTURA_SCHEMA` leads observations with 31.40% but appears in only
9.38% of filings, while `IXBRL_EXIBICAO` appears in 86.46% of filings with
13.72% of observations. Four codes present in three filings are responsible for
6,458 observations, which is 60.0% of the total.

For practice, the implication is that a small number of filers generate a large
share of validator output, so a tool that triages by volume will spend most of
its effort on a handful of submissions. Rule-level prevalence, such as the
86.46% of filings with hidden-fact alerts and 78.12% with deprecated-concept
alerts, is a better indicator of which checks affect the population of filings.

## 6. Threats to Validity

- **Construct validity:** SEC EFM/Xule findings are proxies for rule-triggered
  XBRL issues, not ground-truth accounting defects. Classification was done at
  the message-code level, which assumes that a rule always describes the same
  kind of problem; the pilot supported that assumption within ten filings.
- **Internal validity:** results depend on Arelle 2.45.3, the recorded SEC EFM
  and plugin versions, and the normalization/deduplication rules. The
  repeatability result applies only to the tested configuration.
- **External validity:** the sample covers 100 SEC 10-K filings from 2026 Q1; it
  does not support generalization to other form types, periods, validators, or
  jurisdictions. Four codes concentrated in three filings account for 60.0% of
  observations, so occurrence-level shares are sensitive to a few submissions.
- **Conclusion validity:** kappa was estimated on 30 message codes, not on
  10,764 occurrences. The estimate therefore describes the reliability of the
  classification rules, and its interval is wide because the number of coded
  units is small.
- **Reliability of the pilot coding:** the first pair of pilot sheets returned on
  27 November 2026 contained the same categories and identical rationale texts
  in all 198 rows, indicating reused answers. That pair was not used to report
  kappa; reliability was estimated on the code-level sheets described in
  Section 4.3.
- **Scope of the sensitivity analysis:** the planned comparison against the
  `efm` (non-blocking) profile was not executed. The reported findings therefore
  describe the blocking configuration only, and the study cannot state how many
  additional findings the non-blocking profile would surface.

## 7. Reproducibility and Data Availability

All artefacts needed to repeat the study are kept with the manuscript.

- **Pipeline:** `Executar_Piloto_SEC.py` performs selection, download,
  double validation, extraction, and deduplication. `Analisar_Codificacoes_XBRL.py`
  computes kappa, class frequencies, and intervals. Both are covered by
  automated tests.
- **Provenance:** every XBRL package is recorded with its SHA-256 hash, source
  URL, and validation logs in `amostra_principal_SEC/manifest.json` and
  `piloto_SEC/manifest.json`. The manifest also records the Arelle version,
  Python version, and plugin commits, so the exact configuration can be
  reconstructed.
- **Instrument:** the coding guide (`Guia_Codificador_XBRL_v0.1.md`), both blind
  sheets, and the adjudicated sheet are provided, which allows the reliability
  analysis to be audited line by line.
- **Data source:** filings are public SEC EDGAR archives. We redistribute only
  derived outputs (logs, counts, sheets) and do not re-host the original
  packages.
- **Licensing:** SEC filings are public domain; Arelle and the plugins retain
  their own licenses, which are cited by commit rather than redistributed.

## 8. Conclusion

The study answers the four research questions with a reproducible pipeline and
an auditable classification. RQ1 is answered by eight classes actually observed
in the sample, with `FORMULA`, `EXTENSAO`, and `NAO_CLASSIFICAVEL` absent. RQ2
has two answers that must be reported together: structural/schema findings
dominate the observation count (31.40%), while Inline XBRL exposure dominates
filings (86.46%). RQ3 is answered by kappa = 0.918 (95% CI 0.789–1.000) on the
30 message codes. RQ4 is answered by 99 of 100 equivalent filing pairs after
normalization, with the single divergence limited to sentence ordering inside
one message.

Three conclusions follow. First, XBRL validation findings in SEC 10-K filings
are dominated by a small number of rules rather than by a small number of
classes: 74 filings carry deprecated-concept alerts and 83 carry hidden-fact
alerts, which makes these the checks with population reach. Second, occurrence
counts and filing prevalence can order the classes almost inversely, because a
few filings emit thousands of findings; studies that report only one of the two
measures risk describing either the anatomy of a handful of filings or a
distribution that no single filing experiences. Third, the validator itself is
nearly deterministic once mechanical ordering artefacts are normalized, so
differences between runs should not be attributed to the rule engine without
checking message construction.

Future work should replicate the design on other form types and quarters,
compare `efm` against `efm-blocking` at scale, and investigate the three filings
that account for most of the observation volume to determine whether they
reflect submission tooling problems rather than isolated preparer errors.

## Acknowledgments

The authors thank the second coder, a financial auditing professional, for the
independent classification of the 30 message codes.

## Declarations

- **Conflict of interest:** the authors declare no competing interests.
- **Author contributions:** V. C. S. de Melo designed the study, implemented the
  pipeline, collected and analysed the data, and drafted the manuscript;
  F. G. Rocha and M. Colaco Junior supervised the study and revised the
  manuscript. The second coder performed the independent classification and
  reviewed the coding guide.
- **Funding:** [PREENCHER — informar financiamento ou declarar ausência.]
- **Data availability:** derived data, logs, manifests, and coding sheets are
  available as described in Section 7.

## References

### Academic sources

Baldwin, A. A., Brown, C. E., & Trinkle, B. S. (2006). XBRL: An impacts
framework and research challenge. *Journal of Emerging Technologies in
Accounting, 3*(1), 97–116. https://doi.org/10.2308/jeta.2006.3.1.97

Bovee, M., Ettredge, M. L., Srivastava, R. P., & Vasarhelyi, M. A. (2002). Does
the year 2000 XBRL taxonomy accommodate current business financial-reporting
practice? *Journal of Information Systems, 16*(2), 165–182.
https://doi.org/10.2308/jis.2002.16.2.165

Cordery, C. J., Fowler, C. J., & Mustafa, K. (2019). A solution looking for a
problem: Factors associated with the non-adoption of XBRL. *British Accounting
Review, 51*(1), 49–59. https://doi.org/10.1016/j.bar.2018.09.002

Debreceny, R., Felden, C., Ochocki, B., Piechocki, M., & Piechocki, R. (2005).
XBRL for interactive data: Engineering the information value chain.
*International Journal of Digital Accounting Research, 5*(9), 1–51.
https://doi.org/10.4192/1577-8517-v5_1

Doolin, B., & Troshani, I. (2007). Organizational adoption of XBRL. *Electronic
Markets, 17*(3), 199–209. https://doi.org/10.1080/10196780701503195

Dunne, T., Helliar, C., Lymer, A., & Mousa, R. (2013). Stakeholder engagement in
internet financial reporting: The diffusion of XBRL in the UK. *British
Accounting Review, 45*(3), 167–182. https://doi.org/10.1016/j.bar.2013.06.012

Henderson, D., Sheetz, S. D., & Trinkle, B. S. (2012). The determinants of
inter-organizational and internal in-house adoption of XBRL: A structural
equation model. *International Journal of Accounting Information Systems, 13*(2),
109–140. https://doi.org/10.1016/j.accinf.2012.02.001

Skrypnyk, M., & Ivanovych, V. (2026). Integration of XBRL technology in public
sector financial reporting: Implementation barriers and best practices.
*Journal of Applied Computer Science & Mathematics, 20*(1/40), 10–19.
https://doi.org/10.4316/JACSM.202601002

Troshani, I., & Rao, S. (2007). Drivers and inhibitors to XBRL adoption: A
qualitative approach to build a theory in under-researched areas. *International
Journal of E-Business Research, 3*(4), 98–111.
https://doi.org/10.4018/jebr.2007100106

Troshani, I., Rowbottom, N., & Lymer, A. (2018). Drivers of XBRL adoption: An
institutional theory perspective. *Managerial Auditing Journal, 33*(8/9),
756–777. https://doi.org/10.1108/MAJ-03-2017-1530

Valentinetti, D., & Rea, M. A. (2011). Adopting XBRL in Italy: Early evidence of
fit between Italian GAAP taxonomy and current reporting practices of Italian
listed companies. *International Journal of Accounting Information Systems,
12*(4), 345–362. https://doi.org/10.1016/j.accinf.2011.09.001

### Software, standards, and technical documentation

Arelle. (2026). *Arelle XBRL processor* (Version 2.45.3) [Computer software].
https://github.com/Arelle/Arelle

Arelle. (2026). *Arelle-EDGAR: SEC EFM validation and Inline XBRL
transformations* (Commit 4891c4c) [Computer software].
https://github.com/Arelle/EDGAR

Data Quality Committee. (2026). *US GAAP financial reporting taxonomy rules and
guidance*. XBRL US. https://xbrl.us/data-quality/rules-guidance/

Data Quality Committee. (2026). *dqc_us_rules* (Commit 819f102) [Computer
software]. https://github.com/DataQualityCommittee/dqc_us_rules

U.S. Securities and Exchange Commission. (2026). *EDGAR Filer Manual, Volume II:
EDGAR filing*, Release 26.3 (EFM v78). Washington, DC: SEC.

U.S. Securities and Exchange Commission. (2026). *Structured data: XBRL and
Inline XBRL resources*. https://www.sec.gov/data-research/structured-data

U.S. Securities and Exchange Commission. (2026). *Accessing EDGAR data*.
https://www.sec.gov/os/accessing-edgar-data

XBRL US. (2026). *XULE: An open-source XBRL rule processor*.
https://xbrl.us/xule/

---

**Nota ao autor:** as referências acadêmicas foram transcritas da lista
bibliográfica do artigo base (Skrypnyk & Ivanovych, 2026) e conferidas no PDF
`INTEGRATION OF XBRL TECHNOLOGY IN PUBLIC SECTOR.pdf`. As fontes técnicas foram
verificadas em 27/11/2026: os repositórios e as páginas do XBRL US e da SEC
responderam HTTP 200. O PDF do EDGAR Filer Manual não pôde ser verificado por
bloqueio automatizado do site da SEC; a versão citada (Release 26.3, EFM v78)
vem do manifesto da execução, que registra o commit `4891c4c` do plugin
Arelle-EDGAR correspondente a `edgar26.3`. Antes de submeter, confirme a URL
direta do manual e a data de acesso.
