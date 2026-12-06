<div align="center">

<h1>Stigmergic Code Integration:<br/>Zero-Dialogue Environmental Fields for Concurrent Multi-Agent Software Engineering</h1>

<p>Turning the shared repository syntax tree into a lock-free, zero-dialogue coordination medium eliminates post-barrier merge conflicts and doubles concurrent feature resolution.</p>

**Anonymous Authors**, Double-Anonymous Review Artifact for ACM TOSEM

[![Interactive Studio](https://img.shields.io/badge/Interactive%20Website-3--Level%20Live%20Studio-0D4F8B?style=flat-square)](https://yonganzhang.github.io/ZDEFC/#walkthrough)
[![ACM TOSEM PDF](https://img.shields.io/badge/ACM%20TOSEM-Paper%20PDF%20(22%20pp.)-0E6B45?style=flat-square)](docs/assets/ZDEFC_TOSEM_Manuscript.pdf)
[![CooperBench](https://img.shields.io/badge/CooperBench-935%20Docker%20Episodes-0D4F8B?style=flat-square)](#results)
[![Zero Peer Chat](https://img.shields.io/badge/Protocol-Chat%20%3D%200%2C%20Lock--Free-0E6B45?style=flat-square)](#architecture)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square)](#reproduce)
[![MIT License](https://img.shields.io/badge/License-MIT-475569?style=flat-square)](LICENSE)

<p>
  <a href="#walkthrough"><strong>Interactive Walkthrough</strong></a> |
  <a href="#videos"><strong>Video Walkthroughs</strong></a> |
  <a href="#architecture"><strong>Architecture</strong></a> |
  <a href="#results"><strong>935-Episode Results</strong></a> |
  <a href="#reproduce"><strong>Reproduce</strong></a> |
  <a href="#citation"><strong>Citation</strong></a>
</p>

**935 Docker episodes across 12 repositories and 3 commercial backbones: `40.0%` StrictPass (`2.1x` Vanilla Coop), `0/215` post-barrier merge conflicts, `1.06M` tokens per completed pass**

<br/>
<img src="assets/overview.svg" alt="ZDEFC Closed-Loop Environmental Coordination Banner" width="98%"/>
</div>

### 30-Second Intuition: Chat vs. Locks vs. Stigmergy

How do two AI coding teammates work in the same repository at the same time without overwriting each other? Existing multi-agent harnesses copy two human habits that fail for LLMs; **ZDEFC** replaces both with **stigmergy** (indirect coordination through the shared artifact, inspired by ants, fireflies, and termites):

| Everyday Habit | How Existing Harnesses Coordinate | Failure Mode on `CooperBench` | Empirical Cost / Outcome |
|---|---|---|---|
| **1. Chatting nonstop** | Agents send free-form Slack-like messages while editing stale file copies (`Vanilla Coop`, `STORM`) | Chat drifts behind the live syntax tree; whole-file writes overwrite sibling methods | **19.0%–23.0%** `StrictPass`, **33–45** git merge conflicts (`Lite-100`) |
| **2. Locking the door** | One agent leases a file or scope while the partner polls and waits (`Claim Plane`) | Kills concurrency and burns context window tokens waiting on leases | **96.7%** static serialization, **+78.2%** token overhead (`Combined-30`) |
| **3. Stigmergy (`ZDEFC`)** | **Zero peer chat, zero pre-write locks**: agents coordinate directly through AST node hashes, 512-token frontier digests, and test-guarded barriers | Both agents edit in parallel (`70.0%` interleaved schedules on Claude & Gemini) and seal one verified tree | **`40.0%` `StrictPass`**, **`0/215` post-barrier conflicts**, **`1.06M` tok / completed pass** |

---

<a id="walkthrough"></a>

## Interactive 3-Level Walkthrough: From Sibling Edits to Barrier Seal

Step through all three failure modes side by side (`Vanilla Chat` vs. `Pre-Write Lock` vs. `ZDEFC`) with live state diagrams and toggleable edge cases in the **[Interactive 3-Level Studio](https://yonganzhang.github.io/ZDEFC/#walkthrough)**:

| Progressive Scenario | Concrete Multi-Agent Conflict | `Vanilla Chat` | `Pre-Write Lock` | `ZDEFC` (`Chat = 0`, Lock-Free) | Try Live |
|---|---|---|---|---|---|
| **Level 1: Which edit survives?** | Agent A edits `encode()` while Agent B edits `decode_batch()` in `tiktoken/core.py` *(plus same-method collision toggle)* | Whole-file save wipes out partner's method or triggers 3-way git conflict (`33–45/100`) | Second agent is blocked at file lease (`96.7%` serial) | Child-masked `AST-OCC` splices sibling methods in place; same-method stale writes recover locally (`101/101`) | [Open Level 1](https://yonganzhang.github.io/ZDEFC/?level=1#walkthrough) |
| **Level 2: Which argument should I use?** | Agent A renames `sep` to `delimiter` in `format_row()` while Agent B writes caller `export_csv()` | Stale chat message causes runtime `TypeError` at integration | Partner waits on cross-file scope lease (`+78.2%` tokens) | Turn-start `BOFCQ` (`≤ 512` tok) + 1-hop Ant alert + `K_max = 2` Firefly snippet align the caller automatically | [Open Level 2](https://yonganzhang.github.io/ZDEFC/?level=2#walkthrough) |
| **Level 3: Are we submitting the same tree?** | Agent A passes `$50` free-shipping rule and submits early; Agent B applies `$10` coupon in checkout | Uncoordinated early exit breaks A's test after merge | Sequential hold without cross-feature test guard | 0-token symmetric cached barrier holds A while Termite runs 1-shot regression repair (`Δ₁ = Δ₂`, `0/215` conflicts) | [Open Level 3](https://yonganzhang.github.io/ZDEFC/?level=3#walkthrough) |

<div align="center">
<img src="assets/walkthrough.svg" alt="ZDEFC Concrete Code Walkthrough: Sibling AST-OCC, BOFCQ Digest, and Symmetric Barrier" width="98%"/>
</div>

---

<a id="videos"></a>

## Video Walkthroughs

Two English-narrated 1080p walkthroughs explain the motivation, two-layer protocol, and 935-episode evaluation (also playable with chapter seek markers on the [Project Website](https://yonganzhang.github.io/ZDEFC/#videos)):

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4">
    <img src="docs/assets/poster_ep1.jpg" alt="Episode 1: Background and Breakthrough Logic (4m29s)" width="100%"/>
  </a>
  <p>
    <strong>Episode 1: Background and Breakthrough Logic</strong> (<code>4m29s</code>)<br/>
    Concurrent <code>tiktoken/core.py</code> collision walkthrough, three-stage failure anatomy, artifact-mediated vs. instruction-mediated conditioning, and the two-layer ZDEFC protocol.<br/>
    <a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4"><strong>Watch 1080p MP4</strong></a> | <a href="https://yonganzhang.github.io/ZDEFC/#videos"><strong>Watch with Chapters</strong></a>
  </p>
</td>
<td width="50%" valign="top">
  <a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4">
    <img src="docs/assets/poster_ep2.jpg" alt="Episode 2: Three-Port Empirical Results (4m17s)" width="100%"/>
  </a>
  <p>
    <strong>Episode 2: Three-Port Empirical Results</strong> (<code>4m17s</code>)<br/>
    935-episode CooperBench campaign, 100-pair <code>File-OCC-Base</code> granularity control (<code>72</code> rejections, <code>p = 1.00</code>), 12-repo and <code>OOD-25</code> holdout generalization, <code>1.06M</code> token frontier, and <code>70.0%</code> interleaved concurrency.<br/>
    <a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4"><strong>Watch 1080p MP4</strong></a> | <a href="https://yonganzhang.github.io/ZDEFC/#videos"><strong>Watch with Chapters</strong></a>
  </p>
</td>
</tr>
</table>

---

<a id="architecture"></a>

## Two-Layer Protocol Architecture

Across **935 containerized CooperBench episodes**, paired coding agents fail unless three sequential stages—**writing**, **coordination**, and **integration**—are grounded directly in the shared repository rather than peer prose:

| Coordination Paradigm / Harness | `Chat = 0` | `Lock-Free` | 1. Writing Stage | 2. Coordination Stage | 3. Integration Stage |
|---|:---:|:---:|---|---|---|
| Free-Form Dialogue (`Vanilla Coop`) | — | ✓ | Whole-file overwrite | Unstructured peer chat | Uncoordinated 3-way merge (`33/100` conflicts) |
| Shared-Workspace Sync (`STORM`) | — | ✓ | File-level snapshot | Implicit conflict notes | Post-hoc 3-way git merge (`45/100` conflicts) |
| Pre-Write Authority (`Claim Plane`) | — | — *(leases)* | Region scope lock | Lease polling and chat | Sequential lease release (`96.7%` serial) |
| `File-OCC-Base` *(Whole-File Control)* | **✓** | **✓** | Whole-file SHA-256 `OCC` | Flat `BOFCQ` (`≤ 512` tok) | Symmetric cached barrier (`0/100` conflicts) |
| `ZDEFC-Base` *(Shared-State Layer)* | **✓** | **✓** | Child-masked `AST-OCC` | Flat `BOFCQ` (`≤ 512` tok) | Symmetric cached barrier (`0/100` conflicts) |
| **`ZDEFC` *(+ Swarm-Feedback, Ours)*** | **✓** | **✓** | **Child-masked `AST-OCC`** | **1-Hop Ant + `K_max = 2` Firefly** | **Barrier + Termite Living Mold (`0/215` conflicts)** |

> [!IMPORTANT]
> **Artifact-mediated vs. instruction-mediated conditioning:** Conversational harnesses pass partner updates as natural-language summaries, forcing coding LLMs to translate chat prose back into file paths, symbol signatures, and call-graph invariants. **ZDEFC** derives every coordination signal (`BOFCQ` symbol receipts, Ant dependency alerts, Firefly code snippets, Termite pytest tracebacks) directly from committed AST units and executable tests, matching the representation space on which coding models are pretrained and reinforced.

> [!TIP]
> **When to deploy `File-OCC-Base` vs. full `ZDEFC`:** Language-agnostic `File-OCC-Base` requires zero AST parsers and reaches the same **`40/100` (`40.0%`)** `StrictPass` with **`0/100`** post-barrier conflicts and **72 local stale-write rejections** (paired McNemar `p = 1.00` vs. `ZDEFC`). Adding child-masked `AST-OCC` and the Swarm-Feedback Layer (`Ant`, `Firefly`, `Termite`) lifts normal-submitted completions from `32/100` (`File-OCC-Base`) and `28/100` (`ZDEFC-Base`) to **`35/100`**, lowers cost to **`1.06M` tokens per completed pass** (`0.93M` per strict pass), and resolves **`10/25` (`40.0%`)** on unseen `OOD-25`.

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
| `ZDEFC w/o Firefly` | `K_max = 2` Sync (Coord.) | 11/30 (36.7%, 21.9–54.5%) | **0** | 9 / 13 | 6 / 2 (`0.29`) | **9.9M** (`-17.8%`) | 159.9 |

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
│   ├── overview.svg                  # Pure-CSS animated architecture banner
│   ├── walkthrough.svg               # Pure-CSS concrete tiktoken/core.py walkthrough
│   └── results_frontier.svg          # Pure-CSS 935-episode benchmark snapshot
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
│       ├── overview.svg              # Synced copy verified by reproduce_tables_and_figs.sh
│       ├── poster_ep1.jpg            # 16:9 poster frame for Episode 1 walkthrough video
│       └── poster_ep2.jpg            # 16:9 poster frame for Episode 2 empirical results video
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
