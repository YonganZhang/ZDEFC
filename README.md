<p align="center">
  <img src="assets/banner_hero.svg" width="100%" alt="ZDEFC — Zero-dialogue multi-agent coding"/>
</p>

<p align="center">
  <a href="docs/assets/ZDEFC_TOSEM_Manuscript.pdf"><img alt="ACM TOSEM Paper" src="https://img.shields.io/badge/ACM%20TOSEM-Paper%20(22%20pp.)-B31B1B?style=for-the-badge&logo=acm&logoColor=white"></a>
  <a href="https://yonganzhang.github.io/ZDEFC/"><img alt="Project Website" src="https://img.shields.io/badge/Website-Interactive%20Demo-0E7490?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
  <a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4"><img alt="Video Part 1" src="https://img.shields.io/badge/Video%201-The%20Idea%20(4:29)-A64B2A?style=for-the-badge&logo=youtube&logoColor=white"></a>
  <a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4"><img alt="Video Part 2" src="https://img.shields.io/badge/Video%202-The%20Proof%20(4:17)-137333?style=for-the-badge&logo=youtube&logoColor=white"></a>
</p>

<p align="center">
  <img alt="Zero Dialogue" src="https://img.shields.io/badge/Peer%20Chat-0%20Messages-0E7490?style=flat-square&logo=wechat&logoColor=white">
  <img alt="Lock-Free" src="https://img.shields.io/badge/Concurrency-Lock--Free%20AST--OCC-137333?style=flat-square&logo=git&logoColor=white">
  <img alt="Merge Conflicts" src="https://img.shields.io/badge/Post--Barrier%20Conflicts-0%20%2F%20215-2ea44f?style=flat-square&logo=githubactions&logoColor=white">
  <img alt="Python 3.11" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-Reproducible-2496ED?style=flat-square&logo=docker&logoColor=white">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-6E6E73?style=flat-square&logo=opensourceinitiative&logoColor=white"></a>
</p>

<p align="center">
  <b>🧭 Quick Navigation:</b>&nbsp;
  <a href="#-video-overview">🎬 Video Overview</a> &nbsp;·&nbsp;
  <a href="#-abstract">📄 Abstract</a> &nbsp;·&nbsp;
  <a href="#-quick-overview">⚡ Quick Overview</a> &nbsp;·&nbsp;
  <a href="#quick-start">🚀 Quick Start</a> &nbsp;·&nbsp;
  <a href="#-how-zdefc-works">🔬 How It Works</a> &nbsp;·&nbsp;
  <a href="#-benchmark-results">📊 Results</a> &nbsp;·&nbsp;
  <a href="#-citation">📚 Citation</a>
</p>

---

## 🎬 Video Overview

<p align="center">
  <a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4">
    <img src="docs/assets/poster_ep1.jpg" width="100%" alt="Part 1: Why AI coding agents clash and how ZDEFC works"/>
  </a>
</p>

<p align="center">
  <a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4">
    <img src="docs/assets/poster_ep2.jpg" width="100%" alt="Part 2: Benchmark results across 935 episodes"/>
  </a>
</p>

## 📄 Abstract

Existing multi-agent coding harnesses rely on natural-language chat (which drifts from live code) or pre-write file locks (which serialize 96.7% of runs). **ZDEFC** eliminates both—coordinating concurrent coding agents directly through the live repository syntax tree, bounded contract digests, and test-guarded barriers.

## ⚡ Quick Overview

| | Capability |
|---|---|
| 🔇 | **Zero Peer Chat:** Agents never exchange free-form natural-language messages—zero paraphrasing drift |
| 🔓 | **Lock-Free Concurrency:** Child-masked `AST-OCC` splices sibling methods in the same file without pre-write leases |
| 📡 | **Bounded Awareness (`BOFCQ`):** Compact `≤ 512`-token contract digests + 1-hop `Ant` alerts keep callers aligned across files |
| 🛡️ | **Living Regression Guard (`Termite`):** Catches partner test regressions immediately and runs targeted 1-shot repair before integration |
| 🧊 | **Zero Post-Barrier Conflicts:** Symmetric tree-hash-cached barrier seals identical joint snapshots (`0 / 215` merge conflicts across 3 LLM families) |

<p align="center"><img src="assets/overview.svg" width="100%" alt="How a ZDEFC episode works: two coding agents edit a shared repository in parallel with zero peer chat and zero pre-write locks, coordinating through child-masked AST-OCC slots, bounded BOFCQ signature digests, bio-inspired swarm cues, and a symmetric test-guarded barrier."></p>

ZDEFC lets two coding agents implement concurrent features inside a shared repository without sending natural-language messages (`Chat = 0`) or acquiring pre-write file locks. Instead of trading prose summaries that drift behind a mutating codebase, both agents read and commit directly against versioned syntax-tree slots while the repository harness extracts compact signature receipts, dependency alerts, and test diagnostics from the committed code itself. An early-finishing agent waits at zero token cost at a symmetric barrier until both features pass together on one identical snapshot.

<a id="videos"></a>


## Why do two AI coders often perform worse together than alone?

Give a single coding agent two features to build one after another (`Solo`), and it resolves nearly half of `Combined-30` (`46.7%`). Put two unconstrained agents into the same repository at the same time, and accuracy regularly drops while three-way git merges fail across a third to nearly half of all feature pairs.

Existing multi-agent frameworks copy two human habits that break down when transplanted onto large language models:

| Coordination habit | What happens inside the repository | Outcome on CooperBench |
|---|---|---|
| **Chatting nonstop** (`Vanilla Coop`, `STORM`) | Agents trade Slack-style prose notes while editing cached whole-file copies. Prose lags behind live syntax edits, so saving a stale buffer overwrites a partner's method. | `19.0%–23.0%` strict pass rate and `33–45` merge conflicts per 100 pairs |
| **Locking the file door** (`Claim Plane`) | One agent acquires an exclusive scope lease while its partner polls and waits outside. Collisions vanish only because parallelism vanishes with them. | `96.7%` of episodes serialize and provider tokens climb by `+78.2%` |
| **Coordinating through the code** (`ZDEFC`) | **Zero peer chat and zero pre-write locks.** Agents commit against child-masked AST slots, receive compact signature digests, and seal one verified tree together. | **`40.0%` strict pass rate**, **`0 / 215` conflicts**, and **`1.06M` tokens per completed pass** |

<a id="q2"></a>
<a id="architecture"></a>

## How do social insects coordinate without chatting or locking doors?

Biologists call this principle **stigmergy**: indirect coordination through a shared physical structure. Termites building a cathedral mound never hold meetings or reserve rooms; each worker senses the local geometry of the mud structure, modifies it, and leaves an updated physical state that guides the next worker.

For coding models, stigmergy fixes a representation mismatch. Conversational harnesses use **instruction-mediated conditioning**, forcing a language model to translate informal chat prose back into file paths, symbol signatures, and call graphs. **ZDEFC** uses **artifact-mediated conditioning**, routing every signal from committed AST units and executable tests across two inference-time layers: a language-agnostic **Shared-State Protocol Layer** (`AST-OCC`, `BOFCQ` signature receipts, and a zero-token symmetric barrier) and a bio-inspired **Swarm-Feedback Layer** (`Ant` 1-hop dependency trails, `Firefly` code snippets, and `Termite` regression repair).

<details>
<summary><b>Architecture comparison across multi-agent harnesses and File-OCC-Base control</b></summary>
<br>

| Harness / Layer | `Chat = 0` | `Lock-Free` | Writing stage | Coordination stage | Integration stage |
|---|:---:|:---:|---|---|---|
| `Vanilla Coop` | — | ✓ | Whole-file save | Free-form peer chat | Uncoordinated 3-way merge |
| `STORM` | — | ✓ | File snapshot view | Implicit conflict notes | Post-hoc 3-way git merge |
| `Claim Plane` | — | — *(leases)* | Exclusive scope lock | Lease polling and chat | Sequential unlock and exit |
| `File-OCC-Base` *(Control)* | **✓** | **✓** | Whole-file SHA-256 `OCC` | `≤ 512`-tok `BOFCQ` digest | Symmetric cached barrier |
| `ZDEFC-Base` *(Protocol Layer)* | **✓** | **✓** | Child-masked `AST-OCC` | `≤ 512`-tok `BOFCQ` digest | Symmetric cached barrier |
| **`ZDEFC` *(+ Swarm Feedback)*** | **✓** | **✓** | **Child-masked `AST-OCC`** | **1-Hop Ant + Firefly (`K_max = 2`)** | **Barrier + Termite Living Mold** |

- **When `File-OCC-Base` alone suffices.** If a repository uses languages without an AST grammar, `File-OCC-Base` enforces the zero-dialogue shared-state protocol at whole-file granularity and already reaches `40/100` (`40.0%`) `StrictPass` with `0` merge conflicts on `CooperBench-Lite` (paired McNemar `p = 1.00`, catching `72` stale writes locally).
- **What AST splicing and Swarm Feedback add.** Adding child-masked `AST-OCC` together with `Ant`, `Firefly`, and `Termite` lifts normal-submitted completions from `32/100` to `35/100`, lowers cost to `1.06M` tokens per completed pass, and adds `+2` net resolved pairs each on densely coupled Python repositories such as `jinja` and `dspy`.

<p align="center">
  <img src="docs/assets/fig1_overview.png" width="96%" alt="Figure 1: ZDEFC Two-Layer Bio-Inspired Coordination Architecture"><br>
  <sub><b>Figure 1.</b> Closed-loop workflow across the Shared-State Protocol Layer and the Swarm-Feedback Layer.</sub>
</p>

</details>

<a id="q3"></a>
<a id="walkthrough"></a>

## How does a ZDEFC episode unfold on real code?

<p align="center"><img src="assets/walkthrough.svg" width="100%" alt="Three concrete coding clashes resolved by ZDEFC: same-file sibling AST splicing in tiktoken/core.py, cross-file parameter rename alignment via BOFCQ and Ant, and coupled checkout tests guarded by the symmetric barrier and Termite."></p>

When two agents edit sibling methods inside `tiktoken/core.py` ([try Clash 1 live](https://yonganzhang.github.io/ZDEFC/?level=1#walkthrough)), child-masked `AST-OCC` hashes each method slot independently so both commits land without locks, while true same-method edits receive a local 30-line `refresh_hint` (`101/101` recovered locally on `CooperBench-Lite`). When an agent renames `sep` to `delimiter` in `format_row()` ([try Clash 2 live](https://yonganzhang.github.io/ZDEFC/?level=2#walkthrough)), the partner's next turn opens with a `≤ 512`-token `BOFCQ` signature receipt and a 1-hop `Ant` alert rather than stale chat prose. And when an early-finishing agent submits a `$50` free-shipping rule before its partner adds a `$10` coupon ([try Clash 3 live](https://yonganzhang.github.io/ZDEFC/?level=3#walkthrough)), the symmetric barrier holds the first agent at zero token cost while `Termite` runs a single bounded repair turn before sealing one identical snapshot (`Δ₁ = Δ₂`).

<a id="q4"></a>
<a id="results"></a>
<a id="key-empirical-findings-935-episodes"></a>

## Does silent coordination hold up across repositories and models?

<p align="center"><img src="assets/results_frontier.svg" width="100%" alt="935-episode ZDEFC benchmark outcomes across CooperBench-Lite, unseen OOD-25 holdout, and all 12 open-source repositories."></p>

Across **935 containerized CooperBench episodes** spanning 12 open-source repositories in Python, TypeScript, Go, and Rust and 3 commercial model backbones (`DeepSeek Flash`, `Claude Sonnet 4.5`, and `Gemini 3 Flash`), ZDEFC doubles strict resolution on official `CooperBench-Lite` from `19.0%` (`Vanilla Coop`, `p = 1.9e-5`) and `23.0%` (`STORM`, `p = 0.005`) to **`40.0%` (`40/100`)** while eliminating post-barrier merge conflicts across all 215 full ZDEFC runs.

On the unseen task-disjoint holdout `OOD-25`, ZDEFC resolves **`10/25` (`40.0%`)** with zero conflicts—shutting out `STORM` `7–0` on discordant pairs (`12.0%`, `p = 0.016`). Across model vendors on `Combined-30`, ZDEFC surpasses sequential `Solo` (`50.0%` vs. `46.7%` on `DeepSeek Flash`, and `53.8%` on `Non-Rust-26`) while preserving **`70.0%` (`21/30`)** genuinely interleaved commit schedules on both `Claude Sonnet 4.5` and `Gemini 3 Flash`. Interactive charts and sortable tables are also on the [website](https://yonganzhang.github.io/ZDEFC/#results); the full statistical audit is in the [paper](docs/assets/ZDEFC_TOSEM_Manuscript.pdf).

<details>
<summary><b>CooperBench-Lite main table and unseen OOD-25 holdout (575 episodes)</b></summary>
<br>

**Official `CooperBench-Lite` (`n = 100` pairs, `500` Docker episodes, DeepSeek Flash)**

| Harness | StrictPass | 95% Wilson CI | NativePass | Strict + Sub. | Conflicts | Tok / Sub. Pass | Wall (s) | Paired vs. ZDEFC (*p*) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Vanilla Coop` | 19/100 (19.0%) | 12.5–27.8% | 26/100 | 17/100 | 33 | 2.26M | **105.6** | 23 W / 2 L (`1.9e-5`) |
| `STORM` (NeurIPS) | 23/100 (23.0%) | 15.8–32.2% | 30/100 | 21/100 | 45 | 1.71M | 122.1 | 25 W / 8 L (`0.005`) |
| `ZDEFC-Base` *(AST-OCC)* | 36/100 (36.0%) | 27.3–45.8% | 36/100 | 28/100 | **0** | 1.29M | 149.9 | 13 W / 9 L (`0.52`) |
| `File-OCC-Base` *(Control)* | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | 32/100 | **0** | 1.15M | 145.1 | 11 W / 11 L (`1.00`) |
| **`ZDEFC` *(Full, Ours)*** | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | **35/100** | **0** | **1.06M** | 144.5 | — |

**Unseen Task-Disjoint Holdout `OOD-25` (`Outlines-1371`, `DSPy-8563`, `Datasets-7309`, `LlamaIndex-17070`; `75` episodes)**

| Harness | StrictPass (95% Wilson CI) | NativePass | Strict + Sub. | Conflicts | Paired vs. ZDEFC (*p*) | Total Tok (Tok/Ep) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `STORM` | 3/25 (12.0%, 4.2–30.0%) | 5/25 | 3/25 | 15 | 7 W / 0 L (`0.016`) | **9.6M** (382K) | **160.7** |
| `Vanilla Coop` | 7/25 (28.0%, 14.3–47.6%) | 8/25 | 6/25 | 5 | 4 W / 1 L (`0.38`) | 11.5M (459K) | 162.2 |
| **`ZDEFC` (Full)** | **10/25 (40.0%, 23.4–59.3%)** | **10/25** | **7/25** | **0** | — | 10.4M (417K) | 206.4 |

</details>

<details>
<summary><b>Cross-backbone Combined-30, Non-Rust-26 and Swarm-Feedback ablations (360 episodes)</b></summary>
<br>

`Non-Rust-26` (`n = 26`) excludes the 4 `typst` Rust pairs affected by an upstream `tree-sitter-rust` parser failure on unmodified HEAD; Python pairs use AST splicing and Go falls back to whole-file versioning.

| Backbone / Harness | Paradigm | Combined-30 Strict (95% CI) | Non-Rust-26 Strict | Conflicts | Total Tok | Logical Overlap | Interleaved (`≥2` sw.) |
|---|---|---:|---:|---:|---:|---:|---:|
| DeepSeek Flash / `Solo` | Sequential Reference | 14/30 (46.7%, 30.2–63.9%) | 13/26 (50.0%) | 0 | 6.4M | — | — |
| DeepSeek Flash / `Vanilla Coop` | Unconstrained Peer | 13/30 (43.3%, 27.4–60.8%) | 12/26 (46.2%) | 8 | 12.1M | — | — |
| DeepSeek Flash / `STORM` | Workspace Sync and Notes | 10/30 (33.3%, 19.2–51.2%) | 9/26 (34.6%) | 11 | 13.3M | — | — |
| DeepSeek Flash / `Claim Plane` | Pre-Write Scope Leases | 10/30 (33.3%, 19.2–51.2%) | 9/26 (34.6%) | 1 | 18.1M | — | — |
| DeepSeek Flash / `Shared Ledger` | Static Contract Broadcast | 11/30 (36.7%, 21.9–54.5%) | 11/26 (42.3%) | **0** | **8.9M** | — | — |
| **DeepSeek Flash / `ZDEFC`** | **Two-Layer Environmental** | **15/30 (50.0%, 33.2–66.8%)** | **14/26 (53.8%)** | **0** | 10.1M | 76.6% | 7/30 (23.3%) |
| Claude Sonnet 4.5 / `Vanilla Coop` | Unconstrained Peer | 12/30 (40.0%) | 10/26 (38.5%) | 0 | 18.7M | — | — |
| **Claude Sonnet 4.5 / `ZDEFC`** | **Two-Layer Environmental** | **13/30 (43.3%)** | **12/26 (46.2%)** | **0** | 18.0M | **92.3%** | **21/30 (70.0%)** |
| **Gemini 3 Flash / `ZDEFC`** | **Two-Layer Environmental** | **14/30 (46.7%)** | **14/26 (53.8%)** | **0** | 16.6M | 84.7% | **21/30 (70.0%)** |

**Leave-One-Out Swarm-Feedback Ablations (`Combined-30`, DeepSeek Flash — all variants retain `0/30` merge conflicts)**

| Variant | Removed mechanism | StrictPass (95% CI) | Conflicts | B / N | W / L (*p*) | Total Tok (Delta) | Wall (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`ZDEFC` (Full)** | None | **15/30 (50.0%, 33.2–66.8%)** | **0** | — | — | 10.1M (`-16.1%`) | 180.6 |
| `ZDEFC w/o Termite` | Living Mold (Integration) | 13/30 (43.3%, 27.4–60.8%) | **0** | 11 / 13 | 4 / 2 (`0.69`) | 10.5M (`-13.3%`) | 162.5 |
| `ZDEFC w/o Ant` | 1-Hop Pheromone (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 11 / 15 | 4 / 0 (`0.13`) | 11.0M (`-8.5%`) | **119.2** |
| `ZDEFC w/o Firefly` | `K_max = 2` Sync (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 9 / 13 | 6 / 2 (`0.29`) | **9.9M** (`-17.8%`) | 159.9 |

</details>

<details>
<summary><b>All 12 repositories (100 pairs) and publication figures (Figures 2–3)</b></summary>
<br>

| Repository | Pairs (*n*) | Vanilla | STORM | ZDEFC-Base | File-OCC-Base | ZDEFC (Full) | Δ vs. File-OCC |
|---|---:|---:|---:|---:|---:|---:|---:|
| `jinja` | 28 | 9 | 9 | 13 | 15 | **17** | `+2` |
| `click` | 20 | 3 | 1 | 4 | **8** | 6 | `-2` |
| `dspy` | 9 | 1 | 1 | **3** | 1 | **3** | `+2` |
| `pillow` | 8 | 2 | 2 | 2 | **3** | **3** | `0` |
| `typst` | 7 | 0 | **2** | **2** | 1 | 1 | `0` |
| `dirty-equals` | 5 | 0 | **1** | 0 | 0 | 0 | `0` |
| `go-chi` | 5 | 1 | 1 | **3** | 2 | 1 | `-1` |
| `outlines` | 5 | 0 | 3 | **4** | 3 | 3 | `0` |
| `tiktoken` | 5 | 2 | 1 | 3 | **4** | **4** | `0` |
| `datasets` | 3 | 1 | 1 | 1 | **2** | **2** | `0` |
| `llama-index` | 3 | 0 | 0 | 0 | 0 | 0 | `0` |
| `react-hook-form` | 2 | 0 | **1** | **1** | **1** | 0 | `-1` |
| **Total** | **100** | **19** | **23** | **36** | **40** | **40** | **`0` net** |

<br>

<p align="center">
  <img src="docs/assets/fig2_main_benchmark.png" width="96%" alt="Figure 2: CooperBench-Lite Outcomes and Pareto Frontier"><br>
  <sub><b>Figure 2.</b> CooperBench-Lite forest-dumbbell comparison, cost–delivery frontier, and 100-pair outcome breakdown.</sub>
</p>

<p align="center">
  <img src="docs/assets/fig3_generalization_and_interleaving.png" width="96%" alt="Figure 3: Per-Repository StrictPass Heatmap and Cross-Backbone Concurrency"><br>
  <sub><b>Figure 3.</b> Per-repository StrictPass heatmap across 12 codebases and concurrent edit-interleaving audit across 3 commercial backbones.</sub>
</p>

</details>

<a id="q5"></a>
<a id="quickstart"></a>
<a id="quick-start"></a>
<a id="reproduce"></a>

## Quick start and documentation

Every script in this repository runs on Python 3.10+ using only the standard library (`ast`, `hashlib`, `json`) and needs no API keys.

```bash
# 1. Verify data sync, SVG regeneration, CLI smoke check, and all 12-repo / Table 2 invariants
bash reproduce_tables_and_figs.sh
# (or inside the deterministic Python 3.11 container: docker build -t zdefc-artifact . && docker run --rm zdefc-artifact)

# 2. Step through ZDEFC's three protocol operators from the command line
python3 scripts/zdefc_demo.py --mode splice                # lock-free sibling AST-OCC splice on tiktoken/core.py
python3 scripts/zdefc_demo.py --mode splice --same-method  # same-method clash -> local refresh_hint receipt
python3 scripts/zdefc_demo.py --mode bofcq                 # <= 512-token BOFCQ digest + 1-hop Ant alert
python3 scripts/zdefc_demo.py --mode barrier               # 0-token symmetric barrier + Termite 1-shot guard
python3 scripts/zdefc_demo.py --mode benchmark --repo jinja

# 3. Rebuild all pure-CSS animated SVG figures from data/figure_data.json
python3 scripts/make_figures.py
```

<details>
<summary><b>Minimal Python integration example (AST-OCC + BOFCQ + Symmetric Barrier)</b></summary>
<br>

```python
from scripts.zdefc_demo import ChildMaskedASTStore, SymmetricBarrier, build_bofcq_digest

source = """class Encoding:
    def encode(self, text: str) -> list[int]:
        return self._bpe(text)

    def decode_batch(self, batch: list[list[int]]) -> list[str]:
        return [self.decode(x) for x in batch]
"""

# 1. Both agents snapshot independent child-masked AST slot hashes (zero locks)
store = ChildMaskedASTStore("tiktoken/core.py", source)
c0 = store.snapshot_slots()

# 2. Agent A commits encode(); Agent B's read hash on decode_batch() stays valid
ok_a, _ = store.commit_method(
    "Encoding.encode",
    c0["Encoding.encode"],
    "def encode(self, text: str) -> list[int]:\n    return self._encode_tr(text)\n",
)
digest_for_b = build_bofcq_digest(
    path="tiktoken/core.py",
    symbol="Encoding.encode:FunctionDef",
    signature="def encode(self, text: str) -> list[int]",
    delta_preview="+ return self._encode_tr(text)",
    caller_imports_symbol=False,
)

# 3. Agent B splices decode_batch() in parallel and both seal one verified tree
ok_b, _ = store.commit_method(
    "Encoding.decode_batch",
    c0["Encoding.decode_batch"],
    "def decode_batch(self, batch: list[list[int]]) -> list[str]:\n    return self._decode_par(batch)\n",
)
barrier = SymmetricBarrier()
barrier.submit_first("agent_a", ["test_encode"])
seal = barrier.submit_second(store.source, joint_tests_ok=True)
assert ok_a and ok_b and seal["post_barrier_conflicts"] == 0
```

</details>

<a id="structure"></a>

<details>
<summary><b>Repository layout</b></summary>
<br>

| Path | Contents |
|---|---|
| `assets/` | Pure-CSS animated README figures (`overview.svg`, `walkthrough.svg`, `results_frontier.svg`) |
| `data/figure_data.json` | Canonical 12-repository (`100` pairs) and Table 2 benchmark dataset |
| `docs/index.html` | Interactive project website with dual-episode cinema and live protocol simulator (zero CDN) |
| `docs/assets/` | Full manuscript (`ZDEFC_TOSEM_Manuscript.pdf`), high-res `fig1`–`fig3` PNGs, `poster_ep1.jpg`, `poster_ep2.jpg`, and synced data/SVG assets |
| `scripts/zdefc_demo.py` | Dependency-free reference implementation and CLI walkthrough of `AST-OCC`, `BOFCQ`, and the symmetric barrier |
| `scripts/make_figures.py` | Deterministic generator that builds all three pure-CSS animated SVGs from `data/figure_data.json` |
| `reproduce_tables_and_figs.sh` | One-command asset synchronization, CLI smoke check, and benchmark invariant verifier |
| `Dockerfile` | Deterministic Python 3.11 container image running `reproduce_tables_and_figs.sh` |

</details>

<a id="citation"></a>

## Citation

```bibtex
@article{anonymous2026zdefc,
  title   = {Stigmergic Code Integration: Zero-Dialogue Environmental Fields for Concurrent Multi-Agent Software Engineering},
  author  = {Anonymous Authors},
  journal = {ACM Transactions on Software Engineering and Methodology (TOSEM)},
  year    = {2026},
  note    = {Under double-anonymous review}
}
```

## License

Released under the [MIT License](LICENSE).
