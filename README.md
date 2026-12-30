# LLM-Based Automated Test Repair: A Systematic Review and Taxonomy (supplementary material)

This repository holds the supplementary material for the paper *LLM-Based Automatic Test Repair: A Systematic Review and Taxonomy*. It covers 21 primary studies published from 2022 to December 2026. The last search was run on 13/12/2026.

## Contents

| File | Description |
|---|---|
| `search_log.md` | Exact query for each database (arXiv, IEEE Xplore, ACM DL, ScienceDirect), record counts, PRISMA numbers, full-text exclusions with reasons |
| `data/included_studies.csv` | The 21 included studies (ID, short name, reference number in the paper, full reference) |
| `data/extraction_table.csv` | Data extracted from each study: test type, LLM, approach, dataset, metrics, main results, and limitations (Table II of the paper) |
| `data/taxonomy_labels.csv` | Labels on the three taxonomy axes: repair target (T1–T4), LLM technique (K1–K4), input context (C1–C5) |
| `data/quality_assessment.csv` | Quality scores QA1–QA6 for each study (1 = yes, 0.5 = partly, 0 = no) |
| `qa_evidence.md` | Scoring rules and the evidence (section or table) behind every quality score |
| `verify_counts.py` | Recomputes the numbers reported in the paper from the CSV files |

## Reproducing the numbers

```
python verify_counts.py
```

The script needs Python 3.8 or later and no extra packages. It checks the PRISMA flow, the taxonomy counts, the language and platform counts, and the quality scores against the values in the paper.

## Taxonomy codes

- **T (repair target):** T1 unit tests broken by code evolution; T2 coverage-aware test maintenance; T3 flaky tests; T4 GUI, web, and mobile test scripts
- **K (LLM technique):** K1 fine-tuning; K2 prompting and in-context learning; K3 combination with program analysis; K4 iterative feedback and agents
- **C (input context):** C1 test-side context; C2 SUT changes; C3 repository context; C4 dynamic execution feedback; C5 UI context

## Quality questions

- **QA1:** Are the objectives or research questions clearly stated?
- **QA2:** Is the dataset or benchmark described and publicly available?
- **QA3:** Is the approach compared with at least one baseline or alternative configuration?
- **QA4:** Does the evaluation go beyond compilation and test passing?
- **QA5:** Is the cost reported?
- **QA6:** Are limitations or threats to validity discussed?

## How to cite

The paper has not been published yet. The citation will be added after publication.
