<div align="center">

<h1>ZDEFC: Multi-Agent Coding Without Chat or Locks</h1>

<p><strong>Stigmergic Code Integration via Zero-Dialogue Environmental Fields</strong></p>

<p>Two AI engineers edit the same repository in parallel, coordinated silently through the shared syntax tree and executable tests.</p>

[![Website & Cinema](https://img.shields.io/badge/Website-Film%20%26%20Interactive%20Demo-0071E3?style=flat-square)](https://yonganzhang.github.io/ZDEFC/)
[![ACM TOSEM PDF](https://img.shields.io/badge/Paper-ACM%20TOSEM%20PDF%20(22%20pp.)-1D1D1F?style=flat-square)](docs/assets/ZDEFC_TOSEM_Manuscript.pdf)
[![Quickstart](https://img.shields.io/badge/Docs-Quickstart%20%26%20CLI%20Examples-1D7D3F?style=flat-square)](#quickstart)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square)](#reproduce)
[![MIT License](https://img.shields.io/badge/License-MIT-6E6E73?style=flat-square)](LICENSE)

<p>
  <a href="#videos"><strong>Film Walkthroughs</strong></a> |
  <a href="#q1"><strong>Why Pairs Fail</strong></a> |
  <a href="#architecture"><strong>How Stigmergy Works</strong></a> |
  <a href="#walkthrough"><strong>Real Coding Clashes</strong></a> |
  <a href="#results"><strong>Benchmark Evidence</strong></a> |
  <a href="#quickstart"><strong>Quickstart &amp; Docs</strong></a> |
  <a href="#citation"><strong>Citation</strong></a>
</p>

<img src="assets/overview.svg" alt="ZDEFC Closed-Loop Environmental Coordination Overview" width="100%"/>

</div>

---

<a id="videos"></a>

## Film Walkthroughs

Two narrated short films introduce the core idea and the empirical study. Click either cover below to stream the full 1080p MP4, or open the [Website Cinema](https://yonganzhang.github.io/ZDEFC/#videos) to jump between chapters.

<a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4">
  <img src="docs/assets/poster_ep1.jpg" alt="Episode 1: The Idea (4:29)" width="100%"/>
</a>

**Episode 1 — The Idea** (`4:29`)  
Why concurrent coding agents overwrite each other's files or stall behind locks, and how ZDEFC turns the repository syntax tree itself into a silent coordination medium.  
**[Play 1080p MP4](https://st.yongan.site/share-bj/zdefc-ep1-en.mp4)** | **[Open in Website Cinema](https://yonganzhang.github.io/ZDEFC/#videos)**

<br/>

<a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4">
  <img src="docs/assets/poster_ep2.jpg" alt="Episode 2: The Proof (4:17)" width="100%"/>
</a>

**Episode 2 — The Proof** (`4:17`)  
How silent AST-level coordination behaves across twelve open-source repositories, unseen holdout tasks, and three commercial model families.  
**[Play 1080p MP4](https://st.yongan.site/share-bj/zdefc-ep2-en.mp4)** | **[Open in Website Cinema](https://yonganzhang.github.io/ZDEFC/#videos)**

---

<a id="q1"></a>

## Why Do Two AI Coders Often Score Worse Together Than Alone?

Suppose you ask two AI coding agents to build two features in the same repository at the same time. A single agent working sequentially (`Solo`) resolves nearly half of `Combined-30`, yet pairing two unconstrained agents regularly lowers accuracy or wrecks the working tree.

The problem is that current multi-agent harnesses borrow two human habits that fail for language models:

| Coordination Habit | What Happens Inside the Repository | Result in Practice |
|---|---|---|
| **1. Chatting nonstop** (`Vanilla Coop`, `STORM`) | Agents trade free-form Slack-like notes while editing cached whole-file snapshots. Prose lags behind actual syntax edits, so saving a stale buffer overwrites a partner's method. | `19.0%–23.0%` strict pass rate and `33–45` git merge conflicts per 100 pairs |
| **2. Locking the file door** (`Claim Plane`) | One agent claims a pre-write lease while the partner polls and waits outside. Collisions disappear only because concurrency disappears with them. | `96.7%` of episodes serialize and provider token usage climbs by `+78.2%` |
| **3. Coordinating through the code** (`ZDEFC`) | **Zero peer chat and zero pre-write locks.** Agents read and commit against versioned AST slots, receive compact signature digests, and seal one test-verified snapshot together. | **`40.0%` strict pass rate**, **`0 / 215` post-barrier conflicts**, and **`1.06M` tokens per completed pass** |

---

<a id="q2"></a>
<a id="architecture"></a>

## How Do Social Insects Build Together Without Chatting or Locking Doors?

Biologists call this principle **stigmergy**: indirect coordination through the shared environment. Termites building a mound never hold planning meetings or lock chambers; each worker senses the local state of the structure, modifies it, and leaves an updated physical cue that guides the next worker.

For coding models, stigmergy resolves a basic representation mismatch. Chat-based harnesses rely on **instruction-mediated conditioning**, forcing a model to translate informal prose back into file paths, function signatures, and call graphs. **ZDEFC** uses **artifact-mediated conditioning**—deriving every coordination signal directly from committed syntax nodes and executable test runs across two inference-time layers:

| Harness / Layer | `Chat = 0` | `Lock-Free` | Writing Stage | Coordination Stage | Integration Stage |
|---|:---:|:---:|---|---|---|
| `Vanilla Coop` | — | ✓ | Whole-file save | Free-form peer chat | Uncoordinated 3-way merge |
| `STORM` | — | ✓ | File snapshot view | Implicit conflict notes | Post-hoc 3-way git merge |
| `Claim Plane` | — | — *(leases)* | Exclusive scope lock | Lease polling and chat | Sequential unlock and exit |
| `File-OCC-Base` *(Control)* | **✓** | **✓** | Whole-file SHA-256 `OCC` | `≤ 512`-tok `BOFCQ` digest | Symmetric cached barrier |
| `ZDEFC-Base` *(Protocol Layer)* | **✓** | **✓** | Child-masked `AST-OCC` | `≤ 512`-tok `BOFCQ` digest | Symmetric cached barrier |
| **`ZDEFC` *(+ Swarm Feedback)*** | **✓** | **✓** | **Child-masked `AST-OCC`** | **1-Hop Ant + Firefly (`K_max = 2`)** | **Barrier + Termite Living Mold** |

> [!TIP]
> **Choosing between `File-OCC-Base` and full `ZDEFC`:** If your codebase uses languages without an AST parser, `File-OCC-Base` runs at whole-file granularity and already achieves `40/100` (`40.0%`) `StrictPass` with `0` merge conflicts on `CooperBench-Lite` (paired McNemar `p = 1.00`, catching `72` stale writes locally). Adding child-masked `AST-OCC` and swarm feedback raises normal-submitted completions from `32/100` to `35/100` and cuts cost to `1.06M` tokens per completed pass.

---

<a id="q3"></a>
<a id="walkthrough"></a>

## How Does ZDEFC Handle Real Coding Clashes Step by Step?

<div align="center">
<img src="assets/walkthrough.svg" alt="Animated Walkthrough: Sibling AST-OCC Splice, Bounded BOFCQ Digest, and Symmetric Barrier" width="100%"/>
</div>

You can toggle between `Peer Chat`, `Pre-Write Lock`, and `ZDEFC` across three concrete repository clashes in the **[Interactive Website Demo](https://yonganzhang.github.io/ZDEFC/#walkthrough)**:

| Progressive Clash | Concrete Repository Setup | Peer Chat | Pre-Write Lock | ZDEFC (`Chat = 0`) | Live Demo |
|---|---|---|---|---|---|
| **1. Same file** | Agent A edits `encode()` while Agent B edits `decode_batch()` in `tiktoken/core.py` | Stale whole-file save erases partner method | Second agent waits behind whole-file lease | Child-masked `AST-OCC` splices sibling methods in place; same-method clashes recover locally (`101/101`) | [Try Scenario 1](https://yonganzhang.github.io/ZDEFC/?level=1#walkthrough) |
| **2. Renamed parameter** | Agent A renames `sep` to `delimiter` in `format_row()` while Agent B writes caller `export_csv()` | Stale chat note causes runtime `TypeError` | Lease table carries zero parameter signatures | Turn-start `BOFCQ` receipt + 1-hop **Ant** alert + **Firefly** snippet align the call on the first edit | [Try Scenario 2](https://yonganzhang.github.io/ZDEFC/?level=2#walkthrough) |
| **3. Shared tests** | Agent A passes a `$50` free-shipping test early; Agent B subtracts a `$10` coupon in `cart.py` | Early exit misses `$5` shipping regression | Serial unlock still misses cross-feature bug | Zero-token barrier holds A while **Termite** issues one bounded repair prompt before sealing `Δ₁ = Δ₂` | [Try Scenario 3](https://yonganzhang.github.io/ZDEFC/?level=3#walkthrough) |

---

<a id="q4"></a>
<a id="results"></a>
<a id="key-empirical-findings-935-episodes"></a>

## Does Silent Coordination Hold Up Across Real Repositories and Models?

We evaluated ZDEFC across **935 containerized CooperBench episodes** spanning **12 open-source repositories** (Python, TypeScript, Go, and Rust) and **3 commercial model backbones** (`DeepSeek Flash`, `Claude Sonnet 4.5`, and `Gemini 3 Flash`) under matched 48K-token budgets.

<div align="center">
<img src="assets/results_frontier.svg" alt="ZDEFC 935-Episode Benchmark Results and Cost Frontier" width="100%"/>
</div>

### Official `CooperBench-Lite` (`n = 100` pairs, `500` Docker episodes, DeepSeek Flash)

| Harness | StrictPass | 95% Wilson CI | NativePass | Strict + Sub. | Conflicts | Tok / Sub. Pass | Wall (s) | Paired vs. ZDEFC (*p*) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Vanilla Coop` | 19/100 (19.0%) | 12.5–27.8% | 26/100 | 17/100 | 33 | 2.26M | **105.6** | 23 W / 2 L (`1.9e-5`) |
| `STORM` (NeurIPS) | 23/100 (23.0%) | 15.8–32.2% | 30/100 | 21/100 | 45 | 1.71M | 122.1 | 25 W / 8 L (`0.005`) |
| `ZDEFC-Base` *(AST-OCC)* | 36/100 (36.0%) | 27.3–45.8% | 36/100 | 28/100 | **0** | 1.29M | 149.9 | 13 W / 9 L (`0.52`) |
| `File-OCC-Base` *(Control)* | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | 32/100 | **0** | 1.15M | 145.1 | 11 W / 11 L (`1.00`) |
| **`ZDEFC` *(Full, Ours)*** | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | **35/100** | **0** | **1.06M** | 144.5 | — |

<details>
<summary><b>Publication Figures (Architecture, Pareto Frontier &amp; 12-Repository Heatmap)</b></summary>

<br/>

<p align="center">
  <img src="docs/assets/fig1_overview.png" alt="Figure 1: ZDEFC Two-Layer Bio-Inspired Architecture" width="96%"/><br/>
  <sub><b>Figure 1.</b> Two-layer ZDEFC architecture combining the Shared-State Protocol Layer with bio-inspired Swarm Feedback.</sub>
</p>

<p align="center">
  <img src="docs/assets/fig2_main_benchmark.png" alt="Figure 2: CooperBench-Lite Outcomes and Cost-Delivery Frontier" width="96%"/><br/>
  <sub><b>Figure 2.</b> CooperBench-Lite forest-dumbbell comparison, token efficiency frontier, and 100-pair outcome composition.</sub>
</p>

<p align="center">
  <img src="docs/assets/fig3_generalization_and_interleaving.png" alt="Figure 3: Per-Repository StrictPass Heatmap and Cross-Backbone Concurrency" width="96%"/><br/>
  <sub><b>Figure 3.</b> Per-repository StrictPass heatmap across 12 codebases and concurrent edit-interleaving audit across 3 model vendors.</sub>
</p>

</details>

<details>
<summary><b>Unseen Task-Disjoint Holdout: <code>OOD-25</code> (25 pairs, 75 Docker episodes)</b></summary>

Evaluates four cohorts absent from `CooperBench-Lite` and `Combined-30`: `Outlines-1371`, `DSPy-8563`, `Datasets-7309`, and `LlamaIndex-17070`.

| Harness | StrictPass (95% Wilson CI) | NativePass | Strict + Sub. | Conflicts | Paired vs. ZDEFC (*p*) | Total Tok (Tok/Ep) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `STORM` | 3/25 (12.0%, 4.2–30.0%) | 5/25 | 3/25 | 15 | 7 W / 0 L (`0.016`) | **9.6M** (382K) | **160.7** |
| `Vanilla Coop` | 7/25 (28.0%, 14.3–47.6%) | 8/25 | 6/25 | 5 | 4 W / 1 L (`0.38`) | 11.5M (459K) | 162.2 |
| **`ZDEFC` (Full)** | **10/25 (40.0%, 23.4–59.3%)** | **10/25** | **7/25** | **0** | — | 10.4M (417K) | 206.4 |

</details>

<details>
<summary><b>Cross-Backbone Generalization: <code>Combined-30</code> and <code>Non-Rust-26</code> (360 Docker episodes)</b></summary>

`Non-Rust-26` excludes the 4 `typst` Rust pairs affected by an upstream `tree-sitter-rust` parser failure on unmodified HEAD; Python pairs use AST splicing and Go falls back to whole-file versioning.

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

</details>

<details>
<summary><b>Leave-One-Out Swarm-Feedback Ablations (<code>Combined-30</code>, DeepSeek Flash)</b></summary>

Every variant keeps the Shared-State Protocol Layer (`ZDEFC-Base`) and achieves **`0/30` post-barrier merge conflicts**.

| Variant | Removed Mechanism | StrictPass (95% CI) | Conflicts | B / N | W / L (*p*) | Total Tok (Delta) | Wall (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`ZDEFC` (Full)** | None | **15/30 (50.0%, 33.2–66.8%)** | **0** | — | — | 10.1M (`-16.1%`) | 180.6 |
| `ZDEFC w/o Termite` | Living Mold (Integration) | 13/30 (43.3%, 27.4–60.8%) | **0** | 11 / 13 | 4 / 2 (`0.69`) | 10.5M (`-13.3%`) | 162.5 |
| `ZDEFC w/o Ant` | 1-Hop Pheromone (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 11 / 15 | 4 / 0 (`0.13`) | 11.0M (`-8.5%`) | **119.2** |
| `ZDEFC w/o Firefly` | `K_max = 2` Sync (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 9 / 13 | 6 / 2 (`0.29`) | **9.9M** (`-17.8%`) | 159.9 |

- **In-episode telemetry (`CooperBench-Lite`):** `200` Firefly alignments, `55` Termite mold checks (`3` escalating to 1-shot repair), and `101/101` local `AST-OCC` stale-write recoveries via `refresh_hint`.

</details>

<details>
<summary><b>Per-Repository Breakdown (All 12 Repositories, 100 Pairs)</b></summary>

Interactive sorting and filtering are also available in the [Website Benchmark Drawer](https://yonganzhang.github.io/ZDEFC/#results).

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

</details>

---

<a id="q5"></a>
<a id="quickstart"></a>
<a id="reproduce"></a>

## Documentation, Quickstart & Practical Examples

All examples below use only the Python 3.11 standard library (`ast`, `hashlib`, `json`) and run offline in under a second without external API keys.

### 1. Verify Benchmark Invariants & Asset Synchronization

```bash
# Option A: Run directly on your machine (Python 3.10+)
bash reproduce_tables_and_figs.sh

# Option B: Run inside the deterministic Python 3.11 Docker container
docker build -t zdefc-artifact . && docker run --rm zdefc-artifact
```

Expected output:

```text
[OK] Verified asset sync (figure_data.json + overview.svg), all 12 repositories (100 pairs), and Table 2 summary invariants!
```

### 2. Inspect ZDEFC's Three Protocol Operators via CLI

`scripts/zdefc_demo.py` provides an executable, dependency-free walkthrough of child-masked `AST-OCC`, `BOFCQ` turn-start digests, the symmetric test barrier, and per-repository benchmark queries:

```bash
# 1) Lock-free sibling AST-OCC splice on tiktoken/core.py (encode + decode_batch)
python3 scripts/zdefc_demo.py --mode splice

# 2) Trigger a true same-method collision to inspect the local refresh_hint receipt
python3 scripts/zdefc_demo.py --mode splice --same-method

# 3) Inspect a bounded (<= 512 token) BOFCQ turn-start digest + 1-hop Ant alert
python3 scripts/zdefc_demo.py --mode bofcq

# 4) Step through the 0-token symmetric barrier + Termite 1-shot regression repair
python3 scripts/zdefc_demo.py --mode barrier

# 5) Query canonical CooperBench-Lite outcomes for any of the 12 repositories
python3 scripts/zdefc_demo.py --mode benchmark --repo jinja
```

### 3. Minimal Python Integration Example

To embed ZDEFC's shared-state primitives inside a custom two-agent coding loop, import the three operators directly:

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

<a id="structure"></a>

<details>
<summary><b>Repository Structure</b></summary>

```text
zdefc_open_source_release/
├── assets/
│   ├── overview.svg                  # Pure-CSS animated closed-loop architecture banner
│   ├── walkthrough.svg               # Pure-CSS animated tiktoken/core.py walkthrough
│   └── results_frontier.svg          # Pure-CSS animated 935-episode benchmark snapshot
├── data/
│   └── figure_data.json              # Canonical 12-repository & Table 2 summary dataset
├── docs/
│   ├── index.html                    # Apple-clean interactive website & cinema (zero CDN)
│   └── assets/
│       ├── ZDEFC_TOSEM_Manuscript.pdf
│       ├── fig1_overview.png
│       ├── fig2_main_benchmark.png
│       ├── fig3_generalization_and_interleaving.png
│       ├── figure_data.json          # Synced copy verified by reproduce_tables_and_figs.sh
│       ├── overview.svg              # Synced copy verified by reproduce_tables_and_figs.sh
│       ├── poster_ep1.jpg            # Full-HD poster cover for Episode 1 (4:29)
│       └── poster_ep2.jpg            # Full-HD poster cover for Episode 2 (4:17)
├── scripts/
│   └── zdefc_demo.py                 # Stdlib-only CLI & Python demo of AST-OCC, BOFCQ & Barrier
├── Dockerfile                        # Deterministic Python 3.11 verification container
├── LICENSE                           # MIT License
├── reproduce_tables_and_figs.sh      # Asset sync, demo smoke test & invariant checker
└── README.md
```

</details>

---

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
