# Supplementary material: search and screening log

Search date: 13/12/2026. Publication window: 2022 to 2026.

## 1. Queries per database

**arXiv** (export API; titles and abstracts; categories cs.SE or cs.AI; submitted 2022-01-01 to 2026-12-13)

```
(ti/abs: "large language model" OR "language model" OR LLM OR GPT OR ChatGPT OR "generative AI" OR "code LLM" OR agent)
AND (ti/abs: "test repair" OR "test case repair" OR "test maintenance" OR "test update" OR "test case update"
     OR "test evolution" OR "co-evolution" OR "broken test" OR "obsolete test" OR "flaky test"
     OR "test script repair" OR "locator repair")
AND (cat:cs.SE OR cat:cs.AI) AND submittedDate:[202201010000 TO 202612132359]
```

**IEEE Xplore** (Command Search, All Metadata, year range 2022 to 2026). The field-by-field version exceeded the limit on search terms and returned no results.

```
("large language model" OR "language model" OR LLM OR GPT OR ChatGPT OR "generative AI" OR "code LLM" OR agent)
AND ("test repair" OR "test case repair" OR "test maintenance" OR "test update" OR "test case update"
     OR "test evolution" OR "co-evolution" OR "broken test" OR "obsolete test" OR "flaky test"
     OR "test script repair" OR "locator repair")
```

**ACM Digital Library** (Advanced Search; Title, Abstract, and Keywords; E-Publication Date 2022 to 2026). The query is the same string applied to each of the three fields.

**ScienceDirect** (Title, abstract, keywords; years 2022 to 2026). The query was split into four sub-queries because ScienceDirect allows at most eight Boolean connectors per field. The LLM group was shortened: "language model" subsumes "large language model", and LLM subsumes "code LLM".

| Sub-query | Test-term group | Records |
|---|---|---|
| q1 | "test repair" OR "test case repair" OR "test maintenance" | 4 |
| q2 | "test update" OR "test case update" OR "test evolution" | 3 |
| q3 | "co-evolution" OR "broken test" OR "obsolete test" | 141 |
| q4 | "flaky test" OR "test script repair" OR "locator repair" | 1 |

LLM group used in every sub-query: ("language model" OR LLM OR GPT OR ChatGPT OR "generative AI" OR agent).

**Not used**
- Scopus: not accessible to the authors.
- SpringerLink: the search cannot be restricted to titles and abstracts. The full-text query returned 4,895 results.

## 2. PRISMA counts

| Step | Count |
|---|---|
| Records from databases | 624 (arXiv 277, IEEE Xplore 123, ACM DL 75, ScienceDirect 149) |
| Records from other sources (snowballing) | 4 |
| Duplicates removed (normalized-title match) | 35 |
| Records screened (title and abstract) | 593 |
| Excluded at title and abstract | 562 |
| Full-text assessed | 31 |
| Excluded at full text | 10 |
| Included | 21 |

**Excluded at full text**
1. Lee, "Practical limits of autonomous test repair" (arXiv:2605.01471). EC2: repairs tests that the system itself generated.
2. Atlow et al., CI production system (arXiv:2612.14604, found through snowballing). EC3: about 41% of merged fixes change product code.
3. Xu et al., arXiv:2312.05778. EC1: earlier version of the ICST 2025 paper.
4. "Intent-Preserving Regeneration of End-to-End Tests from DOM Changes Using LLMs" (ICCTA 2026). IC3: pilot evaluation without quantitative results.
5. "Test Script Repair of Deep Learning Library Testing" (FSE Companion 2025, 3 pages). EC4: short paper.
6. Tu et al., "Trace: Test repair via agent-based context extraction with LLMs" (APSEC 2025). EC5: full text not accessible.
7. Chen et al., "Enhancing test code update for synchronizing with production code changes" (KATE, IEEE TSE 2026). EC5: full text not accessible.
8. Tao et al., "Intent-driven web UI tests repair with LLM" (LetTe, AEMCSE 2025). EC5: full text not accessible.
9. Gökkaya Karabulut et al., "Automating web UI test maintenance for Angular framework migration using GitHub Copilot" (AICCONF 2026). EC5: full text not accessible.
10. Chang, "HealTest: A hybrid self-healing framework for robust UI test automation" (EIECS 2026). EC5: full text not accessible.

**Included studies found only through snowballing:** CEPROT, NIODebugger, and Fedriga et al.
- CEPROT uses no LLM term in its abstract.
- NIODebugger's abstract uses "flaky tests". IEEE Xplore did not match it to the phrase "flaky test".
- Fedriga et al. (QUATIC 2025) is in press and not yet indexed. Its data were extracted from the authors' publicly available master's thesis, which reports the same study.

## 3. Study added by the search of 13/12/2026

| Study | Source | Labels |
|---|---|---|
| Liu et al., unit test evolution (PACMSE/ISSTA 2026, open access) | ACM DL | T1; K2, K4; C1, C2, C3, C4 |

## 4. Note on screening

For this update search, an AI tool (Claude) ran the queries in the authors' browser and proposed preliminary title-and-abstract decisions. Two members independently reviewed all of these decisions, and disagreements were resolved through discussion.

## 5. Publication status of the included studies (checked 18/12/2026)

| Status | Studies |
|---|---|
| Peer-reviewed journal or conference main track (16) | TaRGET, UTFix, CEPROT, SYNTER, ReAccept, MuMuTestUp, CommitUp (ASE 2025), TestUpdater (ASE 2025), Liu et al., FlakyFix, FlakyDoctor, FlakyGuard, NIODebugger, TUSR, Xu et al. (ICST 2025), Fedriga et al. (QUATIC 2025, in press) |
| Workshop paper (2) | Fulcini et al. (VST @ SANER 2026), TAM-Eval (VST @ SANER 2026) |
| arXiv preprint, no peer-reviewed version found (3) | TEBench, Finding the Pivots, TestEvo-Bench |

Findings that rest on the three preprints are treated as provisional in the paper. Re-check this status before any resubmission.
