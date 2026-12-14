# Supplementary material: quality assessment evidence

Scores: 1 = yes, 0.5 = partly, 0 = no. Maximum 6.

The scores were drafted with AI assistance (Claude) from the full text of each study. For every score, the table records the section or table where the evidence appears. Two authors then verify each score against the paper.

## Scoring rules

| Item | 1 | 0.5 | 0 |
|---|---|---|---|
| QA1: objectives or RQs | Numbered RQs | Objectives given only as a list of contributions | None |
| QA2: dataset described and public | Described, and a replication package or dataset is linked | Described, but the data are internal or not released | Not described |
| QA3: baseline or alternative configuration | Compared with another tool, or with controlled alternative configurations | Only successive repair stages of the same setup | No comparison |
| QA4: beyond compile and pass | Coverage, mutation score, developer acceptance, or a systematic manual check of intent | Only static similarity (EM, BLEU, CodeBLEU), or a manual check mentioned but not quantified | Only pass or fail counts |
| QA5: cost | Any concrete figure for time, tokens, or money | Only part of a run timed, or figures only in a chart | None, or qualitative remarks only |
| QA6: limitations or threats | Dedicated section | Scattered remarks only | None |

## Evidence per study

| Study | QA1 | QA2 | QA3 | QA4 | QA5 | QA6 | Total |
|---|---|---|---|---|---|---|---|
| TaRGET [1] | 1: three RQs (Sec. 1, 4) | 1: code on GitHub, TaRBench on figshare | 1: CEPROT, SUTCopy, NoContext; three models; IO1–IO4 | 0.5: EM, plausible repair, BLEU, CodeBLEU; no coverage | 0: hardware only (Sec. 4.9), no time or cost | 1: Sec. 4.10 Threats to Validity | 4.5 |
| UTFix [2] | 1: RQ1–RQ5 (Sec. 5.1) | 1: artifact site in the Data Availability statement | 1: baseline and four slicing ablations | 1: coverage (Sec. 6.2); manual review of 10 repairs | 1: about $0.0034 per repair; runtimes (Sec. 5.3, 6.3) | 1: Sec. 8 | 6 |
| CEPROT [3] | 1: RQ1–RQ4 (Sec. V) | 1: replication package on GitHub | 1: KNN, SITAR, LSTM, NMT; ablations | 1: compilability 48%, JaCoCo coverage, human evaluation (Sec. VI) | 1: training and inference time (Table IV) | 1: Sec. VII-E | 6 |
| SYNTER [4] | 1: RQ1–RQ4 (Sec. V) | 1: artifact on GitHub (Introduction) | 1: CEPROT, NaiveLLM | 1: repairability judged by two developers (Table II) | 0.5: context-building time; token counts only in Fig. 7; no money | 1: Sec. VI-A Limitations, VI-B Threats | 5.5 |
| ReAccept [5] | 1: RQ1–RQ4 (Sec. 4.1) | 1: replication package on GitHub | 1: RG, KNN, NMT, SITAR, CHOSEN, CEPROT; ablations | 1: update coverage rate with JaCoCo (Sec. 4.2.3) | 0: iteration counts only, no time, tokens, or money | 1: Sec. 4.5 | 5 |
| MuMuTestUp [6] | 1: RQ1–RQ3 (Sec. 7) | 1: artifact on GitHub (Data Availability) | 1: TaRGET, ReAccept, TestUpdater; ablations | 1: line and branch coverage, PIT mutation score (Table 4) | 1: 41.56 s and $0.0595 per test with GPT-4.1 (Sec. 7.1) | 1: Sec. 8.4 | 6 |
| CommitUp [35] | 1: RQ1–RQ3 (Sec. V) | 1: dataset and code on GitHub | 1: TaRGET, LLM-Standalone, SYNTER, ReAccept; ablations | 1: full coverage rate with JaCoCo; manual redundancy check (Sec. VI) | 1: 9–13 s and $0.0015–$0.0140 per update (Table II) | 1: Sec. VI, with a Limitations paragraph | 6 |
| TestUpdater [36] | 1: RQ1–RQ3 (Sec. VI) | 1: replication package on GitHub (footnote 1) | 1: CEPROT, TaRGET, SYNTER, NaiveLLM; ablations | 1: line and branch coverage (Table III) | 1: 71.8 s, 4 LLM calls, about 2,197 tokens per update (Sec. VII-E) | 1: Sec. VII-F | 6 |
| Finding the Pivots [38] | 1: RQ1–RQ5 (Sec. 3.1) | 1: replication package (Sec. 8; anonymous link) | 1: context levels, pipelines, reasoning modes, TestUpdater prompting | 0.5: compile and pass plus an LLM judge for oracle weakening; no coverage | 1: USD and tokens per case (Tables 4–5) | 1: Sec. 5 | 5.5 |
| Liu et al. [43] | 1: RQ1–RQ4 | 1: artifact on Zenodo (10.5281/zenodo.21696965) | 1: prompt designs, ICL methods, existing approaches (RQ4) | 1: code coverage | 1: token consumption | 1: Threats to Validity section | 6 |
| FlakyFix [7] | 1: RQ1–RQ3 (Sec. 3.1) | 1: labeled dataset on figshare | 1: CodeBERT and UniXcoder, FSL and FNN; prompts with and without labels | 0.5: execution of only 35 tests plus manual equivalence check; otherwise CodeBLEU | 0: no figures | 1: Sec. 5 | 4.5 |
| FlakyDoctor [8] | 1: RQ1–RQ4 (Sec. 4) | 1: GitHub and Zenodo (ISSTA version, Sec. 7) | 1: ODRepair, iFixFlakies, DexFix; ablations | 1: all patches checked manually for false positives; 19 PRs merged | 1: $0.12–$0.35 and 87–233 s per test (Sec. 4.5) | 0.5: no dedicated section; remarks in Sec. 4.1 and 3.4 | 5.5 |
| FlakyGuard [9] | 1: RQ1–RQ5 (Sec. IV) | 0.5: industrial Uber data; artifact site linked, but the data release is unclear | 1: FlakyDoctor, BFS variants, Agentless, AutoCodeRover | 1: developer acceptance 51.8%, developer survey | 0.5: time per fix only (Sec. IV-D) | 1: Sec. IV-G | 5 |
| NIODebugger [34] | 1: RQ1–RQ3 (Sec. IV) | 1: tool on GitHub; scripts and patches in the artifact repository | 1: iFixFlakies, ODRepair; four LLMs; ablations | 1: correctness checked by a Java developer, 50 reruns; PRs accepted | 0: qualitative remarks only | 1: Sec. V | 5 |
| Fulcini et al. [10] | 1: RQ1–RQ3 (Sec. III) | 0.5: apps listed (Table I), no artifact for the tests or repairs | 1: Healenium-Appium; one vs. several interactions | 0.5: repaired tests inspected for intent (Sec. V-A), not quantified | 0: only "two to three times longer" | 1: Sec. V-A | 4 |
| Fedriga et al. [19] | 1: numbered RQs (thesis Ch. 1, Sec. 3.2) | 0.5: Bitwarden described; extraction scripts linked, repaired tests not released | 0.5: successive stages (zero-shot, retry, developer CoT); no other tool or LLM | 0: success means it compiles and passes | 0: none | 0: no limitations section | 2 |
| TUSR [18] | 1: RQ1–RQ4 (Sec. 4) | 1: dataset and code on GitHub (Data Availability) | 1: METER, ExtRep, ITeM, GUIDER, COSER; ablations (RQ4) | 0.5: repair success counts; manual annotation used only for test-unit splitting | 1: 4.2–259.8 min per script; about $0.01 per attempt; tokens | 1: Threats to Validity section | 5.5 |
| Xu et al. [37] | 1: RQ1–RQ4 (Sec. I) | 1: data and scripts on GitHub (MIT license) | 1: WATER, VISTA, edit distance, WebEvo, SFTM; self-correction ablation | 1: manual review of repairs caught a change of intent (Sec. VII); two annotators for ground truth | 1: time per statement (Sec. VII); token estimate | 1: Sec. XI | 6 |
| TEBench [16] | 1: RQ1–RQ4 (Sec. 4) | 1: benchmark on GitHub plus a leaderboard | 1: static heuristic baseline vs. seven agent configurations | 1: coverage overlap with JaCoCo (Table 6) | 0: none | 1: Sec. 6 | 5 |
| TAM-Eval [17] | 0.5: contributions list only | 1: benchmark on GitHub | 1: six LLMs, attempts 1–3 | 1: coverage and mutation score (Sec. IV-A) | 0: settings only | 0: no limitations section | 3.5 |
| TestEvo-Bench [39] | 0.5: contributions list only (Sec. 1) | 1: dataset on Hugging Face (CC BY 4.0) | 1: four harness–model configurations | 1: coverage and mutation score on passing tests | 1: $0.33–$2.03 per task, run time, tokens (Tables 1, 10) | 1: Sec. 6 Limitations | 5.5 |

Summary: total scores range from 2 to 6 (median 5.5). 11 of the 21 studies report concrete cost figures.

## Notes for the verifying authors

- Fedriga et al. was scored on the master's thesis because the QUATIC 2025 paper is not yet available. Re-score it if the conference version becomes accessible.
- TUSR QA4 needs a check of how the paper decides that a repaired script is correct, for example whether it is judged by hand against the test intent.
- Evidence for Xu et al. comes from the arXiv version (2312.05778), which the ICST 2025 paper is based on.
