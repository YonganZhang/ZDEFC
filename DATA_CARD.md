# ZDEFC Dataset & Artifact Data Card (`DATA_CARD.md`)

## 1. Overview
This replication package accompanies **Stigmergic Code Integration: Zero-Dialogue Environmental Fields for Concurrent Multi-Agent Software Engineering** (ACM TOSEM). It contains frozen summary tables, deterministic table/figure generation scripts, and per-episode accounting metadata covering **935 containerized CooperBench episodes** across 12 open-source repositories and 3 LLM vendor families.

## 2. Campaign Breakdown (935 Episodes Total)

| Campaign | Scale | Harnesses / Arms Evaluated | Purpose |
|---|---:|---|---|
| **CooperBench-Lite** | 100 pairs × 5 arms = 500 | `Vanilla Coop`, `STORM`, `ZDEFC-Base`, `File-OCC-Base`, `ZDEFC` (Full) | Main conflict-free resolution, granularity control, and cost Pareto frontier |
| **Combined-30 (3-Vendor & Ablations)** | 30 pairs × 12 configurations = 360 | `DeepSeek Flash` (6 baselines: `Solo`, `Vanilla Coop`, `STORM`, `Claim Plane`, `Shared Ledger`, `ZDEFC` + 3 leave-one-out `Swarm-Feedback` ablations: `w/o Termite`, `w/o Ant`, `w/o Firefly`), `Claude Sonnet 4.5` (`Vanilla Coop`, `ZDEFC`), `Gemini 3 Flash` (`ZDEFC`) | Cross-backbone universality, lock serialization (`96.7%`), mechanism attribution, and interleaved concurrency |
| **Task-Disjoint OOD-25** | 25 pairs × 3 arms = 75 | `Vanilla Coop`, `STORM`, `ZDEFC` (Full) | Unseen holdout task generalization (`p = 0.016` vs. `STORM`) |

## 3. Core Metrics & Definitions
- **`StrictPass`**: Both paired features pass all hidden evaluation tests simultaneously on the merged repository snapshot with zero git merge conflicts.
- **`Strict+Submitted`**: StrictPass achieved via normal agent termination (before hitting turn or budget limits).
- **`Post-Barrier Merge Conflicts`**: Merge conflicts remaining after symmetric barrier sealing (`0 / 215` across all full `ZDEFC` runs: `100` Lite + `90` Combined-30 + `25` OOD-25).
- **`Tokens / Completed Pass`**: Total prompt + completion tokens divided by `Strict+Submitted` passes (`1.06M` for full `ZDEFC`, `0.93M` per `StrictPass`).

## 4. Reproducibility & Verification
Run `bash reproduce_tables_and_figs.sh` (or `python3 scripts/zdefc_demo.py --mode splice`) to deterministically verify all paper tables, figure data invariants (`data/figure_data.json`), and zero-dependency AST-OCC / BOFCQ / Barrier mechanics offline.

## 5. License & Ethics
- Code, scripts, and derived aggregate data are released under the **MIT License** (`LICENSE`).
- Underlying benchmark tasks follow the upstream CooperBench open-source repository licenses. No personally identifiable information (PII) or private credentials are included.
