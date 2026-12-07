<p align="center">
  <img src="assets/banner_hero.svg" width="100%" alt="ZDEFC — 零对话多智能体并发编程"/>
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
  <b>🌐 语言切换:</b>&nbsp; <a href="README.md">English</a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

<p align="center">
  <b>🧭 快速导航:</b>&nbsp;
  <a href="#video-overview">🎬 视频导览</a> &nbsp;·&nbsp;
  <a href="#abstract">📄 核心摘要</a> &nbsp;·&nbsp;
  <a href="#quick-overview">⚡ 突破速览</a> &nbsp;·&nbsp;
  <a href="#why-agents-collide">💥 痛点拆解</a> &nbsp;·&nbsp;
  <a href="#how-it-works">🔬 核心机制</a> &nbsp;·&nbsp;
  <a href="#walkthrough">🛠️ 冲突实战</a> &nbsp;·&nbsp;
  <a href="#results">📊 评测结果</a> &nbsp;·&nbsp;
  <a href="#quick-start">🚀 快速开始</a> &nbsp;·&nbsp;
  <a href="#faq">❓ 常见问题</a> &nbsp;·&nbsp;
  <a href="#citation">📚 引用格式</a>
</p>

---

<a id="videos"></a>
<a id="video-overview"></a>

## 🎬 视频导览

### 研究背景

<p align="center">
  <a href="https://st.yongan.site/share-bj/zdefc-ep1-en.mp4">
    <img src="docs/assets/poster_ep1_play.jpg" width="100%" alt="Part 1: Research Background"/>
  </a>
</p>

### 实验结果

<p align="center">
  <a href="https://st.yongan.site/share-bj/zdefc-ep2-en.mp4">
    <img src="docs/assets/poster_ep2_play.jpg" width="100%" alt="Part 2: Experimental Results"/>
  </a>
</p>

<a id="abstract"></a>

## 📄 核心摘要

现有的多智能体编程框架要么靠自然语言群聊同步（聊天描述滞后于实时变动的代码，极易造成过期覆盖），要么靠写前文件锁排他占用（导致 `96.7%` 的静态并发任务退化成单线程排队）。**ZDEFC**（*Zero-Dialogue Environmental Field Coordination*，零对话环境场协同）同时去掉了自然语言私聊与写前文件锁，直接通过共享代码库的版本化语法树槽位、有界签名摘要与测试守护屏障协调并发智能体——在官方 `CooperBench-Lite` 上将严格联合解决率从 `19.0%` 翻倍提升至 **`40.0%`**，并将屏障后合并冲突彻底压降至 **`0 / 215`**。

<a id="quick-overview"></a>

## ⚡ 突破速览

| | 核心能力 |
|---|---|
| 🔇 | **零同伴对话（`Chat = 0`）：** 智能体之间不发送任何自由文本聊天消息，从源头消除口头转述偏差与无效寒暄开销 |
| 🔓 | **无锁同文件并行拼接（`AST-OCC`）：** 子节点掩码哈希让相邻方法并行写入同一文件而无需抢锁；遇到同方法碰撞时原地返回 30 行实时 `Refresh Hint` |
| 📡 | **有界状态摘要（`BOFCQ`）：** 每轮仅注入 `≤ 512` token 的已验证接口签名摘要，配合一跳 `Ant` 依赖提醒与 `Firefly` 代码片段自动对齐跨文件调用 |
| 🛡️ | **活体回归测试守卫（`Termite`）：** 先完成的智能体在对称屏障处以 `0` token 静默等待，一旦同伴改动破坏既有测试立即触发单次精准修复 |
| 🧊 | **一致快照封存（`0 / 215` 冲突）：** 基于树哈希缓存的对称屏障在 DeepSeek、Claude 与 Gemini 三大基座上实现屏障后零合并冲突 |

<p align="center"><img src="assets/overview.svg" width="100%" alt="ZDEFC 14 节点核心架构流程图：Agent 1 与 Agent 2 经 AST Parse、Child Mask、OCC Gate、Sibling Splice / Refresh Hint、Repo AST、BOFCQ、Ant 1-Hop、Firefly、Barrier、Termite，最终达成 Joint Seal。"></p>

两个编程智能体直接面向共享代码库的子节点掩码 `AST-OCC` 槽位并发读写，全程不发一句聊天消息、不加一把写前锁。每次通过校验的提交都会实时更新 `Repo AST`，并自动提炼紧凑的 `BOFCQ` 签名回执及 `Ant 1-Hop`、`Firefly` 环境线索注入同伴下一轮上下文；先完工的智能体在 `Barrier` 处零成本挂起，由 `Termite` 守护双边测试直至共同封存唯一干净快照 `Joint Seal`。

---

<a id="q1"></a>
<a id="why-agents-collide"></a>

## 💥 为什么两个 AI 程序员一起写代码反而容易翻车？

让单个编程智能体按顺序先后完成两个需求（`Solo`），它在 `Combined-30` 上能解决近一半任务（`46.7%`）；但把两个不受约束的智能体同时放进同一个代码库，严格通过率不仅明显下滑，更有三分之一到近一半的任务死于三路 Git 合并冲突。

| 协同方式 | 代码库内部实际发生了什么 | CooperBench 实测结果 |
|---|---|---|
| 💬 **不停群聊**（`Vanilla Coop`、`STORM`） | 智能体一边发自然语言消息，一边修改各自缓存的整文件快照；聊天文字跟不上实时语法树变化，晚保存的一方直接抹掉同伴刚写好的函数。 | 严格通过率仅 `19.0%–23.0%`，每 100 对任务产生 `33–45` 次合并冲突 |
| 🔒 **写前锁死文件**（`Claim Plane`） | 一方抢占排他文件租约，另一方只能在门外空转轮询；覆盖冲突虽然消失，但并发加速也随之消失。 | `96.7%` 的并发轮次退化为串行执行，总 Token 开销暴涨 `+78.2%` |
| 🧬 **直接通过代码协同**（`ZDEFC`） | **零同伴聊天、零写前文件锁。** 智能体直接向子节点掩码语法树槽位提交代码，读取有界签名回执，共同封存同一棵通过测试的代码树。 | **`40.0%` 严格通过率**、**`0 / 215` 合并冲突**，每成功交付对仅需 **`1.06M` tokens** |

---

<a id="q2"></a>
<a id="architecture"></a>
<a id="how-it-works"></a>

## 🔬 零对话、零文件锁：代码库如何自己充当协调场？

生物学将这种机制称为**痕记协同（Stigmergy）**：个体之间不开会、不占锁，而是通过修改共享物理结构间接协调——白蚁筑巢时，每只工蚁感知局部泥拱几何形态并添砖加瓦，留下的新结构自然引导下一只工蚁的动作。

对代码大模型而言，痕记协同消除了“自然语言聊天 → 代码符号与调用图”的二次翻译损耗。**ZDEFC** 在推理期构建双层环境场：
- **🧱 共享状态协议层**（跨语言通用）：子节点掩码乐观并发控制 `AST-OCC`（无语法树语言自动回退整文件 `SHA-256` 校验）、`≤ 512` token 有界契约摘要 `BOFCQ`，以及零 Token 挂起的对称测试屏障 `Barrier`。
- **🐜 群智反馈增强层**（仿生局部感知）：沿静态导入图传播的一跳信息素提醒 `Ant 1-Hop`、脉冲式关键片段同步 `Firefly`（`K_max = 2`），以及屏障处拦截跨需求回归错误的单次精准修复 `Termite`。

<details>
<summary><b>🧩 多智能体框架分层机制对比与 File-OCC-Base 对照边界</b></summary>
<br>

| 框架 / 层级 | `Chat = 0` | `Lock-Free` | 写入阶段 | 协调阶段 | 集成阶段 |
|---|:---:|:---:|---|---|---|
| `Vanilla Coop` | — | ✓ | 整文件直接覆盖 | 自由文本群聊 | 无保护三路合并 |
| `STORM` | — | ✓ | 文件快照视图 | 隐式冲突笔记 | 事后三路 Git 合并 |
| `Claim Plane` | — | — *（租约锁）* | 排他作用域加锁 | 轮询等待与群聊 | 串行解锁退出 |
| `File-OCC-Base` *（对照基线）* | **✓** | **✓** | 整文件 SHA-256 `OCC` | `≤ 512`-tok `BOFCQ` 摘要 | 树哈希缓存对称屏障 |
| `ZDEFC-Base` *（纯协议层）* | **✓** | **✓** | 子节点掩码 `AST-OCC` | `≤ 512`-tok `BOFCQ` 摘要 | 树哈希缓存对称屏障 |
| **`ZDEFC` *（完整双层）*** | **✓** | **✓** | **子节点掩码 `AST-OCC`** | **一跳 Ant + Firefly（`K_max = 2`）** | **对称屏障 + Termite 活体守卫** |

- **何时仅用 `File-OCC-Base` 即可：** 对于暂无 AST 解析器的语言，`File-OCC-Base` 在整文件粒度执行零对话共享状态协议，在 `CooperBench-Lite` 上已可达到 `40/100`（`40.0%`）`StrictPass` 与 `0` 合并冲突（原地拦截 `72` 次过期写入）。
- **AST 拼接与群智反馈带来的额外收益：** 引入子节点掩码 `AST-OCC` 与 `Ant`、`Firefly`、`Termite` 后，正常主动提交通过数从 `32/100` 提升至 `35/100`，单次成功交付成本降至 `1.06M` tokens，并在高耦合 Python 仓库（如 `jinja` 与 `dspy`）上各净增 `+2` 对成功任务。

<p align="center">
  <img src="docs/assets/fig1_overview.png" width="96%" alt="图 1：ZDEFC 双层仿生环境场协同架构"><br>
  <sub><b>图 1.</b> 共享状态协议层与群智反馈增强层的闭环工作流。</sub>
</p>

</details>

---

<a id="q3"></a>
<a id="walkthrough"></a>

## 🛠️ 三个真实代码冲突现场拆解

<p align="center"><img src="assets/walkthrough.svg" width="100%" alt="ZDEFC 解决三类典型并发冲突：同文件相邻方法无锁拼接、跨文件参数重命名自动同步、耦合结账测试屏障拦截修复。"></p>

1. **🔀 同文件并发改动（`tiktoken/core.py`）— [在线交互体验场景 1](https://yonganzhang.github.io/ZDEFC/?level=1#walkthrough)：** 子节点掩码 `AST-OCC` 对 `encode()` 与 `decode_batch()` 独立计算槽位哈希，使相邻方法无需加锁即可原地拼接；若双方恰好改到同一方法，则立即返回 30 行实时 `Refresh Hint`（在 `CooperBench-Lite` 上实现 `101 / 101` 本地自愈）。
2. **🔗 跨文件参数重命名（`export_csv.py`）— [在线交互体验场景 2](https://yonganzhang.github.io/ZDEFC/?level=2#walkthrough)：** 当一方将 `format_row()` 中的 `sep` 改为 `delimiter` 并提交后，调用方下一轮开头会自动收到已验证的 `BOFCQ` 签名回执与 `Ant 1-Hop` 导入边提醒，一次写对新参数名。
3. **🧪 跨需求耦合测试回归（`cart.py`）— [在线交互体验场景 3](https://yonganzhang.github.io/ZDEFC/?level=3#walkthrough)：** 当同伴新增的 `$10` 优惠券把 `$55` 订单压到 `$45`、意外触发 `$5` 运费并破坏“满 `$50` 免邮”规则时，对称 `Barrier` 让先完工方零成本挂起，由 `Termite` 精准定位回归并完成单次修复后共同封存 `Joint Seal`。

---

<a id="q4"></a>
<a id="results"></a>
<a id="key-empirical-findings-935-episodes"></a>

## 📊 935 轮容器评测：跨仓库与跨大模型表现

<p align="center"><img src="assets/results_frontier.svg" width="100%" alt="ZDEFC 935 轮容器评测总览：覆盖 CooperBench-Lite、分布外盲测 OOD-25、3 大商业基座与全部 12 个开源仓库。"></p>

在横跨 **12 个真实开源仓库**（Python、TypeScript、Go、Rust）与 **3 大商业模型家族**（`DeepSeek Flash`、`Claude Sonnet 4.5`、`Gemini 3 Flash`）的 **935 轮 Docker 容器化评测**中，ZDEFC 在官方 `CooperBench-Lite` 上将严格通过率从 `19.0%`（`Vanilla Coop`）和 `23.0%`（`STORM`）翻倍提升至 **`40.0%`（`40/100`）**，且全部 215 轮完整 ZDEFC 运行均保持 **0 次屏障后合并冲突**。

在任务完全隔离的分布外盲测集 `OOD-25` 上，ZDEFC 取得 **`40.0%`（`10/25`）** 严格通过率与零冲突，在分歧样本上以 `7–0` 零封 `STORM`（`12.0%`）。在跨厂商 `Combined-30` 对照中，ZDEFC 超越单智能体顺序基线 `Solo`（`DeepSeek Flash` 上 `50.0%` vs. `46.7%`，`Non-Rust-26` 上达 `53.8%`），并在 `Claude Sonnet 4.5` 与 `Gemini 3 Flash` 上保持 **`70.0%`（`21/30`）** 的真实并发交错提交。欢迎访问 **[项目交互官网](https://yonganzhang.github.io/ZDEFC/#results)** 筛选排序完整数据，或阅读 **[论文全文 PDF](docs/assets/ZDEFC_TOSEM_Manuscript.pdf)**。

<details>
<summary><b>📈 CooperBench-Lite 主榜与分布外盲测集 OOD-25 明细表（575 轮）</b></summary>
<br>

**官方 `CooperBench-Lite`（`n = 100` 对需求，`500` 轮 Docker 评测，DeepSeek Flash）**

| 框架 | StrictPass | 95% Wilson CI | NativePass | Strict + Sub. | 合并冲突 | Tok / Sub. Pass | 耗时 (s) | 配对检验 vs. ZDEFC (*p*) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Vanilla Coop` | 19/100 (19.0%) | 12.5–27.8% | 26/100 | 17/100 | 33 | 2.26M | **105.6** | 23 胜 / 2 负 (`1.9e-5`) |
| `STORM` (NeurIPS) | 23/100 (23.0%) | 15.8–32.2% | 30/100 | 21/100 | 45 | 1.71M | 122.1 | 25 胜 / 8 负 (`0.005`) |
| `ZDEFC-Base` *(AST-OCC)* | 36/100 (36.0%) | 27.3–45.8% | 36/100 | 28/100 | **0** | 1.29M | 149.9 | 13 胜 / 9 负 (`0.52`) |
| `File-OCC-Base` *(对照)* | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | 32/100 | **0** | 1.15M | 145.1 | 11 胜 / 11 负 (`1.00`) |
| **`ZDEFC` *(完整版)*** | **40/100 (40.0%)** | **30.9–49.8%** | **40/100** | **35/100** | **0** | **1.06M** | 144.5 | — |

**分布外盲测集 `OOD-25`（`Outlines-1371`、`DSPy-8563`、`Datasets-7309`、`LlamaIndex-17070`；`75` 轮）**

| 框架 | StrictPass (95% Wilson CI) | NativePass | Strict + Sub. | 合并冲突 | 配对检验 vs. ZDEFC (*p*) | 总 Token (单轮均值) | 耗时 (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `STORM` | 3/25 (12.0%, 4.2–30.0%) | 5/25 | 3/25 | 15 | 7 胜 / 0 负 (`0.016`) | **9.6M** (382K) | **160.7** |
| `Vanilla Coop` | 7/25 (28.0%, 14.3–47.6%) | 8/25 | 6/25 | 5 | 4 胜 / 1 负 (`0.38`) | 11.5M (459K) | 162.2 |
| **`ZDEFC` (完整版)** | **10/25 (40.0%, 23.4–59.3%)** | **10/25** | **7/25** | **0** | — | 10.4M (417K) | 206.4 |

</details>

<details>
<summary><b>🧪 跨基座 Combined-30、Non-Rust-26 与群智反馈消融实验（360 轮）</b></summary>
<br>

`Non-Rust-26`（`n = 26`）剔除了受上游 `tree-sitter-rust` 解析器故障影响的 4 对 `typst` 任务；Python 任务使用 AST 槽位拼接，Go 任务自动回退至整文件乐观版本校验。

| 模型基座 / 框架 | 协同范式 | Combined-30 Strict (95% CI) | Non-Rust-26 Strict | 合并冲突 | 总 Token | 逻辑重叠度 | 交错提交率 (`≥2` 次切换) |
|---|---|---:|---:|---:|---:|---:|---:|
| DeepSeek Flash / `Solo` | 单智能体顺序参考 | 14/30 (46.7%, 30.2–63.9%) | 13/26 (50.0%) | 0 | 6.4M | — | — |
| DeepSeek Flash / `Vanilla Coop` | 自由群聊并发 | 13/30 (43.3%, 27.4–60.8%) | 12/26 (46.2%) | 8 | 12.1M | — | — |
| DeepSeek Flash / `STORM` | 工作区同步与笔记 | 10/30 (33.3%, 19.2–51.2%) | 9/26 (34.6%) | 11 | 13.3M | — | — |
| DeepSeek Flash / `Claim Plane` | 写前作用域租约锁 | 10/30 (33.3%, 19.2–51.2%) | 9/26 (34.6%) | 1 | 18.1M | — | — |
| DeepSeek Flash / `Shared Ledger` | 静态契约广播 | 11/30 (36.7%, 21.9–54.5%) | 11/26 (42.3%) | **0** | **8.9M** | — | — |
| **DeepSeek Flash / `ZDEFC`** | **双层环境场协同** | **15/30 (50.0%, 33.2–66.8%)** | **14/26 (53.8%)** | **0** | 10.1M | 76.6% | 7/30 (23.3%) |
| Claude Sonnet 4.5 / `Vanilla Coop` | 自由群聊并发 | 12/30 (40.0%) | 10/26 (38.5%) | 0 | 18.7M | — | — |
| **Claude Sonnet 4.5 / `ZDEFC`** | **双层环境场协同** | **13/30 (43.3%)** | **12/26 (46.2%)** | **0** | 18.0M | **92.3%** | **21/30 (70.0%)** |
| **Gemini 3 Flash / `ZDEFC`** | **双层环境场协同** | **14/30 (46.7%)** | **14/26 (53.8%)** | **0** | 16.6M | 84.7% | **21/30 (70.0%)** |

**留一法群智反馈消融实验（`Combined-30`，DeepSeek Flash —— 所有变体均保持 `0/30` 合并冲突）**

| 消融变体 | 移除机制 | StrictPass (95% CI) | 合并冲突 | B / N | 胜 / 负 (*p*) | 总 Token (相对变化) | 耗时 (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`ZDEFC` (完整版)** | 无 | **15/30 (50.0%, 33.2–66.8%)** | **0** | — | — | 10.1M (`-16.1%`) | 180.6 |
| `ZDEFC w/o Termite` | 活体回归守卫（集成期） | 13/30 (43.3%, 27.4–60.8%) | **0** | 11 / 13 | 4 / 2 (`0.69`) | 10.5M (`-13.3%`) | 162.5 |
| `ZDEFC w/o Ant` | 一跳信息素提醒（协调期） | 11/30 (36.7%, 21.9–54.5%) | **0** | 11 / 15 | 4 / 0 (`0.13`) | 11.0M (`-8.5%`) | **119.2** |
| `ZDEFC w/o Firefly` | `K_max = 2` 片段同步（协调期） | 11/30 (36.7%, 21.9–54.5%) | **0** | 9 / 13 | 6 / 2 (`0.29`) | **9.9M** (`-17.8%`) | 159.9 |

</details>

<details>
<summary><b>🗂️ 全部 12 个开源仓库逐库统计（100 对）与论文主图（图 2–3）</b></summary>
<br>

| 代码仓库 | 任务对数 (*n*) | Vanilla | STORM | ZDEFC-Base | File-OCC-Base | ZDEFC (完整版) | Δ vs. File-OCC |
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
| **合计** | **100** | **19** | **23** | **36** | **40** | **40** | **`0` 净差** |

<br>

<p align="center">
  <img src="docs/assets/fig2_main_benchmark.png" width="96%" alt="图 2：CooperBench-Lite 结果对比与成本–交付帕累托前沿"><br>
  <sub><b>图 2.</b> CooperBench-Lite 严格通过率对比、Token 效率前沿与 100 对任务结局分解。</sub>
</p>

<p align="center">
  <img src="docs/assets/fig3_generalization_and_interleaving.png" width="96%" alt="图 3：12 仓库热力图与跨基座真实并发交错度审计"><br>
  <sub><b>图 3.</b> 12 个开源仓库通过率热力图及三大商业模型并发提交交错度分析。</sub>
</p>

</details>

---

<a id="q5"></a>
<a id="quickstart"></a>
<a id="quick-start"></a>
<a id="reproduce"></a>

## 🚀 快速开始与最小可运行示例

本仓库所有脚本仅依赖 Python 3.10+ 标准库（`ast`、`base64`、`hashlib`、`json`），零第三方包依赖、无需配置任何 API Key，1 分钟内即可完整验证。

```bash
# 1. 一键校验数据同步、动态 SVG 语法完整性、CLI 冒烟测试与 12 仓库统计不变量
bash reproduce_tables_and_figs.sh
# （或使用确定性 Docker 容器运行：docker build -t zdefc-artifact . && docker run --rm zdefc-artifact）

# 2. 命令行逐步演示 ZDEFC 三大核心协议算子（< 1 秒输出真实结果）
python3 scripts/zdefc_demo.py --mode splice                # tiktoken/core.py 同文件无锁相邻方法 AST 拼接
python3 scripts/zdefc_demo.py --mode splice --same-method  # 同方法碰撞 -> 原地返回 30 行 refresh_hint 回执
python3 scripts/zdefc_demo.py --mode bofcq                 # <= 512-token BOFCQ 签名摘要 + 一跳 Ant 提醒
python3 scripts/zdefc_demo.py --mode barrier               # 0-token 对称屏障等待 + Termite 单次精准回归修复
python3 scripts/zdefc_demo.py --mode benchmark --repo jinja

# 3. 从 data/figure_data.json 重新生成全部内嵌字体的纯 CSS 动态 SVG 配图
python3 scripts/make_figures.py
```

<details>
<summary><b>🐍 最小 Python 接入示例（AST-OCC + BOFCQ + 对称测试屏障）</b></summary>
<br>

```python
from scripts.zdefc_demo import ChildMaskedASTStore, SymmetricBarrier, build_bofcq_digest

source = """class Encoding:
    def encode(self, text: str) -> list[int]:
        return self._bpe(text)

    def decode_batch(self, batch: list[list[int]]) -> list[str]:
        return [self.decode(x) for x in batch]
"""

# 1. 两个智能体读取各自独立的子节点掩码 AST 槽位哈希（全程零锁）
store = ChildMaskedASTStore("tiktoken/core.py", source)
c0 = store.snapshot_slots()

# 2. Agent A 提交 encode()；Agent B 持有的 decode_batch() 槽位哈希依然有效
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

# 3. Agent B 并行拼接 decode_batch()，双方在对称屏障处共同封存零冲突快照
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
<summary><b>📁 仓库目录结构</b></summary>
<br>

| 路径 | 内容说明 |
|---|---|
| `assets/` | 动态双精灵顶标横幅（`banner_hero.svg`）、内嵌圆润字体的纯 CSS 动态配图（`overview.svg`、`walkthrough.svg`、`results_frontier.svg`）及 3D 吉祥物 |
| `data/figure_data.json` | 12 仓库（`100` 对任务）与主榜 Table 2 权威评测数据集 |
| `docs/index.html` | 交互式项目展示官网（含双集高清视频影院、自托管字体与在线协议对比沙盒） |
| `docs/assets/` | 论文全文 PDF（`ZDEFC_TOSEM_Manuscript.pdf`）、高清论文配图 `fig1`–`fig3`、带播放键视频封面（`poster_ep1*.jpg`、`poster_ep2*.jpg`）与 WOFF2 字体 |
| `scripts/zdefc_demo.py` | 零外部依赖的 `AST-OCC`、`BOFCQ` 与对称屏障参考实现及命令行演示工具 |
| `scripts/make_figures.py` | 从 `data/figure_data.json` 确定性生成全部内嵌字体动态 SVG 的构建脚本 |
| `reproduce_tables_and_figs.sh` | 一键执行资源同步检查、SVG 解析校验、CLI 冒烟测试与论文统计不变量核验 |
| `DATA_CARD.md` | 935 轮评测口径、核心指标定义与数据许可卡片 |
| `environment.yml` / `Dockerfile` | Conda 环境配置清单与确定性 Python 3.11 复现容器定义文件 |
| `README.md` | 英文默认主文档 |

</details>

---

<a id="faq"></a>

## ❓ 常见问题与排障（FAQ & Troubleshooting）

<details>
<summary><b>没有 Docker 或大模型 API Key 可以运行核心演示吗？</b></summary>

可以。`python3 scripts/zdefc_demo.py --mode splice` 与 `bash reproduce_tables_and_figs.sh` 仅依赖 Python 3.11 标准库，2 秒内即可完全离线跑通。
</details>

<details>
<summary><b>遇到 Go、Rust 或动态 Python 仓库时 ZDEFC 如何处理？</b></summary>

标准 Python 模块自动启用子节点掩码 `AST-OCC` 与一跳 `Ant` 依赖提醒；Go、Rust 及动态构造自动平滑回退到整文件 `SHA-256` 乐观并发控制（`File-OCC`），同样保证屏障后零合并冲突。
</details>

<details>
<summary><b>935 回合评测口径与环境配置在哪里查看？</b></summary>

详见 [`DATA_CARD.md`](DATA_CARD.md)、[`environment.yml`](environment.yml) 与 [`Dockerfile`](Dockerfile)。
</details>

<a id="citation"></a>

## 📚 引用格式

```bibtex
@article{anonymous2026zdefc,
  title   = {Stigmergic Code Integration: Zero-Dialogue Environmental Fields for Concurrent Multi-Agent Software Engineering},
  author  = {Anonymous Authors},
  journal = {ACM Transactions on Software Engineering and Methodology (TOSEM)},
  year    = {2026},
  note    = {Under double-anonymous review}
}
```

## ⚖️ 开源许可

本项目基于 [MIT License](LICENSE) 开源发布。
