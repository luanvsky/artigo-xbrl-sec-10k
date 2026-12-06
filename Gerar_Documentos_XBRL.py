from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Inches, Pt


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "Roteiro_e_Protocolo_XBRL_v0.4.docx"


def add_heading(doc, text, level=1):
    return doc.add_heading(text, level=level)


def add_bullets(doc, items):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def add_numbered(doc, items):
    for item in items:
        doc.add_paragraph(item, style="List Number")


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(0.75)
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)

styles = doc.styles
styles["Normal"].font.name = "Times New Roman"
styles["Normal"].font.size = Pt(11)

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("Empirical Characterization of XBRL Validation Defects\n")
run.bold = True
run.font.size = Pt(16)
run = title.add_run("An SEC 10-K Filing Study")
run.bold = True
run.font.size = Pt(14)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.add_run(
    "Victor Cesar Santos de Melo\n"
    "Prof. Dr. Fabio Gomes Rocha\n"
    "Prof. Dr. Methanias Colaco Junior"
)

doc.add_paragraph("Version 0.4 - preliminary submission draft")
doc.add_paragraph("Submission target: conference or seminar")
doc.add_paragraph("Internal submission deadline: 20 December 2026")

add_heading(doc, "Abstract", 1)
doc.add_paragraph(
    "This study proposes an empirical characterization of residual validation defects "
    "in XBRL instances published by the U.S. Securities and Exchange Commission (SEC). "
    "The study treats a filing instance as a declarative software artifact and applies "
    "the Arelle processor with Edgar Filer Manual rules to one quarter of 10-K filings. "
    "A calibrated defect taxonomy, two-coder agreement, and determinism checks will "
    "support a reproducible prevalence analysis. This preliminary manuscript contains "
    "the frozen protocol and paper structure; observed results will be added after the "
    "pilot and primary collection."
)
doc.add_paragraph(
    "Keywords: XBRL, SEC, Edgar Filer Manual, Arelle, empirical software engineering, "
    "validation defects"
)

add_heading(doc, "1. Introduction", 1)
doc.add_paragraph(
    "The base study maps qualitative implementation barriers to XBRL adoption in public "
    "sector financial reporting but does not quantify defects in published instances."
)
doc.add_paragraph(
    "This gap motivates a quantitative characterization of validation defects observable "
    "in public XBRL artifacts. The object of study is the published instance, not the "
    "financial correctness of a company or the accounting validity of a reported number."
)

add_heading(doc, "2. Related Work", 1)
doc.add_paragraph(
    "The related-work section must synthesize prior work on XBRL validation, SEC filing "
    "rules, defect taxonomies, empirical software engineering, and reproducibility. "
    "The present protocol does not claim to be a systematic literature review unless "
    "the search, selection, quality assessment, and synthesis steps are executed."
)

add_heading(doc, "3. Research Goal and Questions", 1)
doc.add_paragraph(
    "Goal: analyze XBRL 10-K instances published by the SEC for the purpose of "
    "characterization with respect to defect class and frequency from the perspective "
    "of empirical software engineering researchers in the context of filings from one "
    "complete SEC quarter."
)

questions = [
    "RQ1: Which validation-defect classes occur in SEC 10-K instances?",
    "RQ2: What is the absolute and relative frequency of each class?",
    "RQ3: Does defect classification achieve substantial agreement between two coders?",
    "RQ4: Does Arelle produce deterministic results for the same instance and configuration?",
]
add_bullets(doc, questions)

add_heading(doc, "4. Hypotheses", 1)
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
for i, text in enumerate(["ID", "Hypothesis", "Type"]):
    table.rows[0].cells[i].text = text
rows = [
    ("H1", "The Structural class is the most prevalent in the sample.", "Descriptive"),
    ("H2", "Structural plus Data Type prevalence exceeds the remaining classes combined.", "Comparative"),
    ("H3", "Two-coder agreement reaches Cohen's kappa of at least 0.61.", "Reliability"),
    ("H4", "Normalized Arelle output is identical across repeated executions.", "Instrument reliability"),
]
for values in rows:
    cells = table.add_row().cells
    for i, value in enumerate(values):
        cells[i].text = value

doc.add_paragraph(
    "H1 and H2 are exploratory in the absence of an established SEC prevalence baseline. "
    "H3 and H4 are instrument-qualification criteria."
)

add_heading(doc, "5. Study Design", 1)
add_bullets(doc, [
    "Object: published XBRL instance.",
    "Unit of analysis: individual validation-defect occurrence.",
    "Population: 10-K filings published by the SEC in the selected quarter.",
    "Primary sample: 100 randomly selected 10-K instances.",
    "Pilot sample: 10 instances for determinism and approximately 100 defects for calibration.",
    "Study type: observational cross-sectional characterization with instrument validation.",
    "Initial quarter: 2026-Q1, to be confirmed against the available SEC package.",
])

add_heading(doc, "6. Variables", 1)
variable_table = doc.add_table(rows=1, cols=3)
variable_table.alignment = WD_TABLE_ALIGNMENT.CENTER
variable_table.style = "Table Grid"
for i, text in enumerate(["Variable", "Type", "Operational definition"]):
    variable_table.rows[0].cells[i].text = text
variable_rows = [
    ("Defect class", "Nominal", "Structural, Data Type, Calculation, Formula, Dimensional, Extension, Consistency"),
    ("Absolute frequency", "Ratio", "Number of occurrences of a class"),
    ("Relative frequency", "Ratio", "Occurrences in a class divided by analyzed facts"),
    ("Cohen's kappa", "Continuous", "Agreement between two independent coders"),
    ("Determinism", "Binary", "Normalized output is equal across two executions"),
]
for values in variable_rows:
    cells = variable_table.add_row().cells
    for i, value in enumerate(values):
        cells[i].text = value

add_heading(doc, "7. Defect Taxonomy", 1)
add_numbered(doc, [
    "Structural: invalid hierarchy, order, identifiers, contexts, units, or references.",
    "Data Type: value incompatible with a declared type or format.",
    "Calculation: arithmetic relationship violation.",
    "Formula: assertion or formal-expression failure.",
    "Dimensional: invalid dimension, member, or dimensional combination.",
    "Extension: taxonomy extension or namespace defect.",
    "Consistency: inconsistency across facts, periods, or related elements.",
    "Not Classifiable: a temporary pilot category that will be resolved or reported explicitly.",
])

add_heading(doc, "8. Instrumentation", 1)
add_bullets(doc, [
    "Primary instrument: Arelle 2.45.3.",
    "Ruleset: SEC Edgar Filer Manual rules included in Arelle.",
    "Baseline: efm-blocking.",
    "Sensitivity: efm.",
    "Output: structured XML log produced with --logFile.",
    "Extracted fields: messageCode, level, file, line, column, and text.",
    "Integrity: SHA-256 hash of every downloaded package and instance.",
    "Environment: fixed Python, operating system, Arelle version, machine, and script manifest.",
])
doc.add_paragraph(
    "The process exit code will not be used as a primary outcome. Defect evidence will "
    "be extracted from the XML log."
)

add_heading(doc, "9. Pilot Procedure", 1)
add_numbered(doc, [
    "Download the SEC package and record its manifest.",
    "Execute 10 pilot instances twice.",
    "Normalize and compare the XML logs.",
    "Verify that all required fields can be extracted.",
    "Randomly select approximately 100 defect occurrences.",
    "Have two coders classify the sub-sample independently.",
    "Calculate Cohen's kappa and a 95% confidence interval.",
    "If kappa is below 0.41, redesign the taxonomy and repeat calibration.",
    "If kappa is 0.41-0.60, revise the protocol and require a new pilot.",
    "Proceed only if kappa is at least 0.61.",
])

add_heading(doc, "10. Statistical Analysis", 1)
add_bullets(doc, [
    "Report absolute counts and relative frequencies.",
    "Use exact or bootstrap confidence intervals.",
    "Calculate kappa with 95% confidence interval.",
    "Use instance-clustered bootstrap resampling to preserve dependence.",
    "Evaluate H1 by class ranks and confidence intervals.",
    "Evaluate H2 by comparing Structural plus Data Type with all remaining classes.",
    "Repeat the sensitivity analysis under the efm ruleset.",
])

add_heading(doc, "11. Threats to Validity", 1)
threat_table = doc.add_table(rows=1, cols=3)
threat_table.alignment = WD_TABLE_ALIGNMENT.CENTER
threat_table.style = "Table Grid"
for i, text in enumerate(["Validity", "Threat", "Mitigation"]):
    threat_table.rows[0].cells[i].text = text
threat_rows = [
    ("Construct", "The instrument does not measure accounting quality.", "Define the outcome as residual validation defect."),
    ("Construct", "The taxonomy may omit message types.", "Calibration and explicit Not Classifiable category."),
    ("Internal", "Selective exclusion.", "Record every excluded filing and reason."),
    ("Internal", "Defects within one filing are dependent.", "Instance-clustered bootstrap."),
    ("External", "Only SEC 10-K filings are included.", "Explicitly limit generalization."),
    ("Conclusion", "Low coder agreement.", "Require kappa >= 0.61."),
]
for values in threat_rows:
    cells = threat_table.add_row().cells
    for i, value in enumerate(values):
        cells[i].text = value

add_heading(doc, "12. Planned Results", 1)
doc.add_paragraph(
    "Observed results must replace this section: sample characteristics, pilot results, "
    "determinism evidence, message counts, prevalence table, Cohen's kappa, H1/H2 "
    "results, sensitivity results, and exclusion log."
)

add_heading(doc, "13. Reproducibility", 1)
add_bullets(doc, [
    "Publish scripts and a command manifest.",
    "Publish normalized logs or a reproducible conversion procedure.",
    "Publish instance hashes and exclusion reasons.",
    "Record Arelle version and EFM ruleset.",
    "Document seed and software environment.",
])

add_heading(doc, "14. Submission Timeline", 1)
timeline = [
    ("26/11", "Freeze quarter, ruleset, authors, and conference call."),
    ("03/12", "Complete determinism and kappa pilot."),
    ("10/12", "Complete primary collection."),
    ("16/12", "Complete analysis and manuscript."),
    ("18/12", "Complete advisor and co-author review."),
    ("20/12", "Submit and archive the submitted package."),
]
for date, action in timeline:
    doc.add_paragraph(f"{date}: {action}", style="List Bullet")

add_heading(doc, "15. References", 1)
references = [
    "Colaco Junior, Methanias. IA para a Galera Toda: Agentes e Inovacao Experimental Sem Codigo. 2025.",
    "Kitchenham, B.; Charters, S. Guidelines for Performing Systematic Literature Reviews in Software Engineering. EBSE, 2007.",
    "Wohlin, C. et al. Experimentation in Software Engineering. Springer, 2012.",
]
for reference in references:
    doc.add_paragraph(reference)

doc.save(OUTPUT)
print(OUTPUT)
