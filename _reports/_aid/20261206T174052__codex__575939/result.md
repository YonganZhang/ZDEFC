把现有 `#walkthrough` 的三张静态代码页改成三个可单步操作的小实验。首页已有的双态代码预览只需加一个 **Try both edits** 入口，直接打开第一例。每例共用一份初始代码、一组操作和一个步号，桌面并排显示 **Vanilla Chat / Pre-Write Lock / ZDEFC**。访客点一次，三栏同时回应同一个动作。

### 1. 两个人改同一个文件，第二次保存后还剩什么？

沿用网页的 `tiktoken/core.py`。A 给 `encode` 加一种编码方式，B 给 `decode_batch` 加并行解码。依次点 **Read original → Save A → Save B**。每栏始终显示这两个方法的关键一行，最后一次点击是重点。

| Vanilla Chat | Pre-Write Lock | ZDEFC |
|---|---|---|
| B 从旧副本整文件保存。并行解码出现，A 刚加的编码分支从屏幕上消失。标明这是一次旧副本覆盖示例。 | A 持有覆盖两个方法的类范围租约。B 的保存显示“等待 A 释放”；点 **Release & retry** 后 B 重读并保存，两项都留下。 | A 保存后，只改变自己的方法版本。展开类摘要可见两个方法体各用一个子节点占位符表示。B 的方法版本仍匹配，保存后两行都留下。 |

加一个 **Edit the same method** 开关，让 B 也改 `encode`。重放最后一步，ZDEFC 拒绝旧版本并展示局部 `refresh_hint`。这一次拒写让访客看懂系统究竟检查什么。整文件无条件覆盖和带版本校验的 File-OCC 应分别命名，后者在 Lite-100 同样取得 40/100 StrictPass。

### 2. 参数改名了，调用方下一步该写什么？

用一个教学用的收据导出器。A 曾告诉 B “用 `sep` 指定分隔符”，随后实际提交 `format_row(items, *, delimiter)`。B 负责直接调用它的 `export_csv`。点 **Commit rename → Start B’s turn**，再让访客从 `sep=","` 和 `delimiter=","` 中选一行，三栏都可打开当前源码核实，并运行同一个示例调用。

- **Vanilla Chat** 保留原话及发送时的版本。照原话选会看到 Python 报出未知关键字；主动查源码就能选对。
- **Pre-Write Lock** 显示 A 持有格式化函数的租约，B 可以编辑另一个函数。租约说明谁能写，参数名仍需打开源码确认。
- **ZDEFC** 在 B 回合开始时显示最新已提交签名、符号和改动行，标注 BOFCQ 摘要上限 **≤512 tokens**。旁边单列 Ant 提醒，显示调用边 `export_csv → format_row`。切换 B 到无依赖的 `write_log`，保留相同提交摘要，撤去一跳提醒。访客看到“改了什么”和“跟我有关吗”分别由谁回答。

### 3. 两人都做完了，交出去的是哪一版？

给购物车加免费配送门槛和优惠券。验收条件写在代码上方：“原价 50 元即可免运费，即使用券减到 45 元。”点 **Apply coupon before shipping**。这次修改用折后价判断免运费。让访客既能看补丁，也能看到具体回归：预期运费 0 元，实际 5 元。

| Vanilla Chat | Pre-Write Lock | ZDEFC |
|---|---|---|
| 两人从同一基线各自改写结账函数的返回行。点 **Integrate**，展开两份补丁和有冲突的那一行。 | 两人争用结账函数的租约。A 释放后 B 才能写；两项可以串行落盘。运行联合测试仍会发现运费回归。 | 展示已经发生的写入次序 A→B→A。A 此时先通过测试并提交，暂停等待，等待期间消耗 0 个模型 token。B 的下一次修改触发 Termite，显示失败测试。点 **Use original subtotal** 修好后验证联合树；同一树哈希的重复验证命中缓存，两人的最终补丁显示相同哈希。 |

把“原价判运费”测试放在 Termite 旁，把“相同快照封存”放在屏障旁。Termite 首次失败给一次定向修复，再次失败只警告。历史数据另放一行：ZDEFC 实测 **0/215 提交屏障后合并冲突**（100 + 25 + 3×30）；Combined-30 至少两次交替写入的比例分别为 DeepSeek 7/30、Claude 和 Gemini 各 21/30。去掉 Termite 的对照同样是 0/30 冲突。测试回归、合并冲突和写入交替各有独立读数。

**落地方式。** 在现有 `showWalkthrough` 处用本地 JS 保存案例、步号、分支选择；用同一个渲染函数从初始状态重放到当前步。复用现有代码框、细分隔线和等宽字，只高亮本步变化行，同时用文字标明“已保存 / 等待 / 需重读”。手机切换策略时保留步号。提供原生按钮、上一步和重置，默认静止。案例标为 *Illustrative replay*，实测数字链接到现有 `#results`。README 在已有 Code Walkthrough 图前放三行英文入口，各自深链到对应案例，链接文字直接提问：**Which edit survives? / Which argument should I use? / Are we submitting the same tree?**
