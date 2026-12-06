<div align="center">

<h1>Stigmergic Code Integration:<br/>Zero-Dialogue Environmental Fields for Concurrent Multi-Agent Software Engineering</h1>

<p>Relocating multi-agent coordination from free-form peer dialogue into the shared repository AST eliminates post-barrier merge conflicts and doubles concurrent feature resolution.</p>

**Anonymous Authors**, Double-Anonymous Review Artifact for ACM TOSEM

[![ACM TOSEM PDF](https://img.shields.io/badge/ACM%20TOSEM-Paper%20PDF%20(22%20pp.)-0F4C81?style=flat-square)](docs/assets/ZDEFC_TOSEM_Manuscript.pdf)
[![Interactive Website](https://img.shields.io/badge/Project%20Website-Interactive%20Explorer-11633B?style=flat-square)](https://yonganzhang.github.io/ZDEFC/)
[![CooperBench](https://img.shields.io/badge/CooperBench-935%20Docker%20Episodes-0F4C81?style=flat-square)](#results)
[![Zero Peer Chat](https://img.shields.io/badge/Protocol-Chat%20%3D%200%2C%20Lock--Free-11633B?style=flat-square)](#architecture)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square)](#reproduce)
[![MIT License](https://img.shields.io/badge/License-MIT-475569?style=flat-square)](LICENSE)

<p>
  <a href="#videos"><strong>Video Walkthroughs</strong></a> |
  <a href="#architecture"><strong>Architecture</strong></a> |
  <a href="#walkthrough"><strong>Code Walkthrough</strong></a> |
  <a href="#results"><strong>935-Episode Results</strong></a> |
  <a href="#reproduce"><strong>Reproduce</strong></a> |
  <a href="#citation"><strong>Citation</strong></a>
</p>

**935 Docker episodes, 12 open-source repositories, 3 commercial backbones, 40.0% StrictPass, 0/215 post-barrier conflicts**

<br/>
<img src="assets/overview.svg" alt="ZDEFC Closed-Loop Environmental Coordination Banner" width="98%"/>
</div>

> **In plain English:** How do two AI teammates edit the same codebase without stepping on each other? Today's harnesses either have agents chat nonstop (which drifts out of sync with actual files) or lock files (leaving the partner waiting 97% of the time); inspired by social insects (ants, fireflies, termites), **ZDEFC** turns the shared repository itself into the single source of truth with zero peer chat and zero pre-write locks.

---

<a id="videos"></a>

## Video Walkthroughs

Two English-narrated motion graphics walk through the motivation, two-layer protocol, and 935-episode evaluation (also embedded in the [Interactive Project Website](https://yonganzhang.github.io/ZDEFC/#videos)).

| Episode | Scope | Duration | Watch |
|---|---|---:|---|
| **Episode 1: Background and Breakthrough Logic** | Concurrent `tiktoken/core.py` scenario, three-stage failure breakdown, instruction- vs. artifact-mediated conditioning, and two-layer ZDEFC design | 4m29s | [Watch MP4 (1080p)](https://st.yongan.site/share-bj/zdefc-ep1-en.mp4) |
| **Episode 2: Three-Port Empirical Results** | 935-episode CooperBench campaign, 100-pair `File-OCC-Base` control (`72` stale-write rejections, `p = 1.00`), 12-repo and `OOD-25` generalization, `1.06M` token frontier, and 70% interleaved concurrency | 4m17s | [Watch MP4 (1080p)](https://st.yongan.site/share-bj/zdefc-ep2-en.mp4) |

---

<a id="architecture"></a>

## Why Zero-Dialogue Environmental Coordination?

Adding a second coding agent to a shared repository routinely scores below a single agent implementing both features sequentially (`Solo`). Across **935 containerized CooperBench episodes**, paired coding breaks down across three sequential stages:

1. **Writing stage (coarse file overwrites):** Tracking whole-file snapshots or line ranges overwrites sibling methods in shared modules, triggering post-hoc git merge conflicts on **33/100** `Vanilla Coop` pairs and **45/100** `STORM` pairs (`CooperBench-Lite`).
2. **Coordination stage (dialogue state drift):** Free-form peer chat becomes a delayed, lossy summary of a mutating syntax tree while consuming context budget needed for code inspection.
3. **Integration stage (collisions or lock serialization):** Uncoordinated commits collide at three-way merge, whereas pessimistic pre-write scope leases (`Claim Plane`) serialize **96.7%** of static episodes and inflate provider tokens by **+78.2%** (`18.1M` vs. `10.1M` on `Combined-30`).

| Coordination Paradigm / Harness | `Chat = 0` | `Lock-Free` | Writing | Coordination | Integration |
|---|:---:|:---:|---|---|---|
| Free-Form Dialogue / Blackboard | — | ✓ | — | Unstructured peer chat | Independent merge |
| Shared-Workspace Sync (`STORM`) | — | ✓ | File-level view | Implicit conflict notes | Post-hoc 3-way git merge |
| Pre-Write Authority (`Claim Plane`) | — | — (leases) | Region scope lock | Lease inspection and chat | Independent seal and lease release |
| `ZDEFC-Base` *(Shared-State Layer)* | **✓** | **✓** | Child-masked `AST-OCC` | Flat `BOFCQ` (`≤ 512` tok) | Symmetric cached barrier |
| **`ZDEFC` *(+ Swarm-Feedback, Ours)*** | **✓** | **✓** | **Child-masked `AST-OCC`** | **1-Hop Ant and `K_max=2` Firefly** | **Barrier and Termite Mold** |

> [!IMPORTANT]
> **Instruction-mediated vs. artifact-mediated conditioning:** Conversational harnesses pass partner updates as prose summaries, forcing coding models to translate natural language back into file paths, symbol signatures, and call-graph invariants. **ZDEFC** routes every signal (`BOFCQ` receipts, Ant dependency alerts, Firefly code beacons, Termite test tracebacks) directly from committed AST units and executable tests, matching the representation space on which coding models are pretrained and reinforced.

> [!TIP]
> **Choosing `File-OCC-Base` vs. full `ZDEFC`:** Language-agnostic `File-OCC-Base` isolates the zero-dialogue shared-state protocol at whole-file granularity and reaches the same **`40/100` (`40.0%`)** `StrictPass` with **`0/100`** post-barrier conflicts and **72 local stale-write rejections** (paired McNemar `p = 1.00`). Adding the Swarm-Feedback Layer (`Ant`, `Firefly`, `Termite`) lifts normal-submitted completions from `32/100` (`File-OCC-Base`) and `28/100` (`ZDEFC-Base`) to **`35/100`**, lowers token cost to **`1.06M` tokens per completed pass** (`0.93M` per strict pass), and resolves **`10/25` (`40.0%`)** on unseen `OOD-25`.

---

<a id="walkthrough"></a>

## How ZDEFC Works: Three Progressive Scenarios

Walk through each layer from simplest to deepest in the [Interactive 3-Scenario Comparison Studio](https://yonganzhang.github.io/ZDEFC/#walkthrough):

- **Level 1: [Which edit survives?](https://yonganzhang.github.io/ZDEFC/?level=1#walkthrough)** Two teammates edit sibling methods in `tiktoken/core.py` (with a toggle for same-method collisions): Vanilla Chat wipes out partner code, Pre-Write Lock blocks the second agent, and ZDEFC splices both cleanly in place.
- **Level 2: [Which argument should I use?](https://yonganzhang.github.io/ZDEFC/?level=2#walkthrough)** Agent A renames a parameter across files (`format_row` -> `export_csv`): old chat causes a `TypeError`, whereas ZDEFC delivers a bounded `BOFCQ` signature digest plus a 1-hop Ant alert only when files depend on the change.
- **Level 3: [Are we submitting the same tree?](https://yonganzhang.github.io/ZDEFC/?level=3#walkthrough)** Agent A passes a `$50` free-shipping test and submits early while Agent B applies a `$10` coupon: ZDEFC holds A at a 0-token symmetric barrier and triggers Termite's 1-shot regression repair before sealing one identical snapshot.

<div align="center">
<img src="assets/walkthrough.svg" alt="ZDEFC Concrete Code Walkthrough: Sibling AST-OCC, BOFCQ Digest, and Symmetric Barrier" width="98%"/>
</div>

Two agents edit sibling methods inside `class Encoding` in `tiktoken/core.py` without locks or peer dialogue:

<table>
<tr>
<th width="50%">1. Writing: Child-Masked <code>AST-OCC</code> Sibling Splice</th>
<th width="50%">2. Coordination: Turn-Start <code>BOFCQ</code> Digest (<code>≤ 512</code> tok, <code>Chat = 0</code>)</th>
</tr>
<tr>
<td>

```python
# Class shell hashes <CHILD:encode>, <CHILD:decode_batch>
class Encoding:
    def encode(self, text: str, ...):        # Agent 1
+       if transformers:
+           return self._encode_transformers(text)

    def decode_batch(self, batch, ...):      # Agent 2
+       if self._use_parallel_pool(len(batch)):
+           return self._decode_parallel(batch)
```
*Agent 1's commit to `encode` leaves Agent 2's read version for `decode_batch` valid. Stale writes return a local `±30`-line `refresh_hint` (`101/101` resolved locally on Lite-100).*

</td>
<td>

```json
{
  "partner_contract_frontier": [{
    "symbol": "tiktoken/core.py::Encoding.encode:FunctionDef",
    "status": "verified_pass",
    "passed": true,
    "signature": "def encode(self, text: str, *, ...)",
    "delta": "+    if transformers:\n+        return self._encode_transformers(text)"
  }],
  "partner_modified_files": ["tiktoken/core.py"],
  "partner_status": "active"
}
```
*Coupled 1-hop edits additionally receive `pheromone_alerts` (`γ=0.5, ρ=0.9, θ_τ=0.4`) and a `K_max=2` Firefly live-code beacon.*

</td>
</tr>
</table>

3. **Integration (Termite Living Mold and symmetric cached barrier):** When Agent 1 passes public tests and calls `submit`, it suspends at zero token cost (`deferred_barrier: true`) while Termite guards Agent 1's verified invariants (one targeted `termite_repair` prompt with up to 12 test IDs, then non-blocking `termite_warning`). Once Agent 2 passes on the joint tree (memoized by tree SHA-256 for `0.0s` cache hits), both seal identical snapshot `Δ₁ = Δ₂`, yielding **`0/215` post-barrier merge conflicts**.

---

<a id="results"></a>
<a id="key-empirical-findings-935-episodes"></a>

## Key Empirical Findings (935 Episodes)

<div align="center">
<img src="assets/results_frontier.svg" alt="ZDEFC 935-Episode Benchmark Results and Cost Efficiency" width="98%"/>
</div>

### Main Benchmark: Official `CooperBench-Lite` (`n = 100` pairs, `500` episodes, DeepSeek Flash)

| Harness | StrictPass | 95% Wilson CI | NativePass | Strict + Sub. | Conflicts | Tok / Sub. Pass | Wall (s) | Paired vs. ZDEFC (*p*) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Vanilla Coop` | 19/100 (19.0%) | 12.5–27.8% | 26/100 | 17/100 | 33 | 2.26M | **105.6** | 23 W / 2 L (`1.9e-5`) |
| `STORM` (NeurIPS) | 23/100 (23.0%) | 15.8–32.2% | 30/100 | 21/100 | 45 | 1.71M | 122.1 | 25 W / 8 L (`0.005`) |
| `ZDEFC-Base` *(AST-OCC)* | 36/100 (36.0%) | 27.3–45.8% | 36/100 | 28/100 | **0** | 1.29M | 149.9 | 13 W / 9 L (`0.52`) |
| `File-OCC-Base` *(Control)* | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | 32/100 | **0** | 1.15M | 145.1 | 11 W / 11 L (`1.00`) |
| **`ZDEFC` *(Full, Ours)*** | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | **35/100** | **0** | **1.06M** | 144.5 | — |

<p align="center">
  <img src="docs/assets/fig1_overview.png" alt="Figure 1: ZDEFC Overview and Two-Layer Workflow" width="96%"/><br/>
  <sub><b>Figure 1.</b> Bio-inspired coordination principles and closed-loop workflow across the Shared-State Protocol Layer and Swarm-Feedback Layer.</sub>
</p>

<p align="center">
  <img src="docs/assets/fig2_main_benchmark.png" alt="Figure 2: CooperBench-Lite Outcomes, Pareto Frontier, and Episode Composition" width="96%"/><br/>
  <sub><b>Figure 2.</b> CooperBench-Lite forest-dumbbell plot, cost–delivery frontier (<code>1.06M</code> tokens per completed pass, <code>35%</code> normal submit), and 100-pair outcome composition.</sub>
</p>

<p align="center">
  <img src="docs/assets/fig3_generalization_and_interleaving.png" alt="Figure 3: Per-Repository StrictPass Heatmap and Cross-Backbone Interleaving Audit" width="96%"/><br/>
  <sub><b>Figure 3.</b> Per-repository StrictPass heatmap across 12 codebases with net pair deltas vs. <code>File-OCC-Base</code>, and concurrent edit-interleaving audit across 3 commercial backbones.</sub>
</p>

<details>
<summary><b>Unseen Task-Disjoint Holdout: <code>OOD-25</code> (n = 25 pairs, 75 episodes, DeepSeek Flash)</b></summary>

Evaluates four cohorts absent from `CooperBench-Lite` and `Combined-30`: `Outlines-1371`, `DSPy-8563`, `Datasets-7309`, and `LlamaIndex-17070`.

| Harness | StrictPass (95% Wilson CI) | NativePass | Strict + Sub. | Conflicts | Paired vs. ZDEFC (*p*) | Total Tok (Tok/Ep) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `STORM` | 3/25 (12.0%, 4.2–30.0%) | 5/25 | 3/25 | 15 | 7 W / 0 L (`0.016`) | **9.6M** (382K) | **160.7** |
| `Vanilla Coop` | 7/25 (28.0%, 14.3–47.6%) | 8/25 | 6/25 | 5 | 4 W / 1 L (`0.38`) | 11.5M (459K) | 162.2 |
| **`ZDEFC` (Full)** | **10/25 (40.0%, 23.4–59.3%)** | **10/25** | **7/25** | **0** | — | 10.4M (417K) | 206.4 |

</details>

<details>
<summary><b>Multi-Baseline Progression and Cross-Backbone Generalization: <code>Combined-30</code> and <code>Non-Rust-26</code></b></summary>

`Non-Rust-26` (`n = 26`) excludes the 4 `typst` Rust pairs affected by an upstream `tree-sitter-rust` parser failure on unmodified HEAD, with Python pairs using fine-grained AST splicing and Go falling back to whole-file versioning.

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
<summary><b>Leave-One-Out Swarm-Feedback Ablations and Event Telemetry (<code>Combined-30</code>, DeepSeek Flash)</b></summary>

Every variant retains the Shared-State Protocol Layer (`ZDEFC-Base`) and achieves **`0/30` post-barrier merge conflicts**.

| Variant | Removed Mechanism | StrictPass (95% CI) | Conflicts | B / N | W / L (*p*) | Total Tok (Delta) | Wall (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`ZDEFC` (Full)** | None | **15/30 (50.0%, 33.2–66.8%)** | **0** | — | — | 10.1M (`-16.1%`) | 180.6 |
| `ZDEFC w/o Termite` | Living Mold (Integration) | 13/30 (43.3%, 27.4–60.8%) | **0** | 11 / 13 | 4 / 2 (`0.69`) | 10.5M (`-13.3%`) | 162.5 |
| `ZDEFC w/o Ant` | 1-Hop Pheromone (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 11 / 15 | 4 / 0 (`0.13`) | 11.0M (`-8.5%`) | **119.2** |
| `ZDEFC w/o Firefly` | `K_max=2` Sync (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 9 / 13 | 6 / 2 (`0.29`) | **9.9M** (`-17.8%`) | 159.9 |

- **Event telemetry:** On `CooperBench-Lite`, ZDEFC triggers `200` Firefly alignments and `55` Termite mold inspections (`3` escalating to 1-shot repair), while all `101/101` in-episode `AST-OCC` stale-write rejections resolve locally via `refresh_hint` (`60` / `22` / `27` on `Combined-30`, and `72` on `File-OCC-Base`).

</details>

<details>
<summary><b>Per-Repository Breakdown (12 Repositories, 100 Pairs, <code>CooperBench-Lite</code>)</b></summary>

Interactive filtering and sorting are available on the [Interactive Project Website](https://yonganzhang.github.io/ZDEFC/#results) (`data/figure_data.json`).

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

<a id="reproduce"></a>

## One-Command Reproduction

<details open>
<summary><b>Quickstart and Deterministic Invariant Verification</b></summary>

```bash
# 1. Build deterministic reproduction container (Python 3.11 + matplotlib/numpy/pillow)
docker build -t zdefc-artifact .

# 2. Verify data/doc asset sync, 12-repo 100-pair sums, and Table 2 invariants
docker run --rm zdefc-artifact   # or run directly on host: bash reproduce_tables_and_figs.sh
```

Expected output:
```text
[OK] Verified asset sync (figure_data.json + overview.svg), all 12 repositories (100 pairs), and Table 2 summary invariants!
```

</details>

<a id="structure"></a>

<details>
<summary><b>Repository Structure</b></summary>

```text
zdefc_open_source_release/
├── assets/
│   ├── overview.svg                  # Single-clock pure-CSS animated architecture banner
│   ├── walkthrough.svg               # Single-clock pure-CSS concrete tiktoken/core.py walkthrough
│   └── results_frontier.svg          # Single-clock pure-CSS 935-episode benchmark snapshot
├── data/
│   └── figure_data.json              # Canonical 12-repository & Table 2 summary benchmark snapshot
├── docs/
│   ├── index.html                    # Interactive project website (zero CDN, offline-safe)
│   └── assets/
│       ├── ZDEFC_TOSEM_Manuscript.pdf
│       ├── fig1_overview.png
│       ├── fig2_main_benchmark.png
│       ├── fig3_generalization_and_interleaving.png
│       ├── figure_data.json          # Synced copy verified by reproduce_tables_and_figs.sh
│       └── overview.svg              # Synced copy verified by reproduce_tables_and_figs.sh
├── Dockerfile                        # Reproducible Python 3.11 + matplotlib/numpy/pillow environment
├── LICENSE                           # MIT License
├── reproduce_tables_and_figs.sh      # Asset sync & benchmark invariant verification script
└── README.md
```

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
