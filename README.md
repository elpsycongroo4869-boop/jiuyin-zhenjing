# 九阴真经 · JiuYin ZhenJing (V3.0)

> **一套给强模型用的「心法驭招（Cause Drives Craft）」AI 创作与工程执行协议**  
> **An AI execution and aesthetic protocol built on Cause Drives Craft — designed for frontier models.**

[![Version](https://img.shields.io/badge/version-v3.0.0-blue.svg)](CHANGELOG.md)
[![Eval](https://img.shields.io/badge/double--blind%20eval-144%20windows%20%7C%2097.2%25%20agreement-brightgreen.svg)](evals/JY3-E01_V3.0_Double_Blind_Report.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 中文

### 10 秒看懂《九阴真经》：孤独的老铁匠

为什么很多提示词写得越长，AI 做出来的东西反而越僵硬、越有“AI 味”？看一个对比就明白：

**常规提示词写法（贴标签）：**
> 设计一个孤独的老铁匠。他性格沉默，外表苍老，内心善良。每天打铁，偶尔望向远方。对玩家态度冷淡，但会提供帮助。

*结果：AI 会照着标签演戏，但所有行为都被锁在表面词句里。*

**《九阴真经》写法（给因）：**
> 这个村庄曾经有很多孩子，老铁匠每年都会给他们制作玩具。  
> 后来年轻人逐渐离开村庄，最后一个孩子也在三年前搬走了。如今已经没有人向他订做玩具，但他每年仍然会在同一个月份，悄悄制作一批新的玩具。  
> 其余行为由角色自身的处境决定。

*结果：不再替角色规定每一个表情与台词，而是给出足以长出神态与动作的真实处境，让 AI 自己写出有生命力的作品。*

> **「别人是用笔写下了这个老铁匠的一切；九阴真经是请来了一位懂分寸的作者，去写这个老铁匠。」**

---

### 从「造死模具」到「搭专业班子」

在真实的高审美生图与前端软件实战中，常见提示词习惯把所有局部细节写死（腰有多细、手放哪里、角度几度）——像造一个**死模具**，一换场景全部作废，画面也容易僵硬。

《九阴真经》走的是**「六人拍摄组」**的路子：给出活的故事处境，让服装、灯光、场景、摄影、工程等岗位各守其职。不管抛出什么新场景与约束，班子会自己商量着让位、找光、抓神态，持续长出意料之外的好作品。

#### 核心心法四句

- **每条信息，只影响它有资格影响的决定。**
- **没有哪件作品欠人一个惊喜。**
- **取一招，能让你看清一件事，便算用过。原作可以一笔不改。**
- **这一次值得锁定的结果，不必成为下一次的起点。**

---

### V3.0 架构：上卷常驻心法 + 下卷按需取招

V3.0 将全书拆分为**常驻上卷**与**按需下卷**（经 144 窗口双盲对照压测验证，零故事意象外溢）：

- **[`SKILL.md`](SKILL.md)** — Agent Skill 轻入口，指向 `上卷.md` 与 `下卷/寻招.md`。
- **[`上卷.md`](上卷.md)**（常驻心法，约 5.5 KB）— 五节核心判断：`所托`、`去毒留魂`、`分寸`、`交稿`、`验果`，足以应对绝大多数日常任务与边界防呆。
- **[`下卷/`](下卷/寻招.md)**（按需翻阅，平时不塞进上下文）— 按当下卡点翻书的八招 + 完整传球约定：

| 当下的难处 | 借哪一招 | 借它弄清什么 |
| --- | --- | --- |
| 不熟悉行内人平日怎样做 | **[借眼](下卷/借眼.md)** | 先找哪一份现场证据 |
| 只听见题材，画面已经定了 | **[换名](下卷/换名.md)** | 哪项选择该留，哪项重想 |
| 话都对，换个收信人也成立 | **[认人](下卷/认人.md)** | 哪些话只需让写信人知道 |
| 局部都好，放在一起却打架 | **[让位](下卷/让位.md)** | 该松开哪一处限制 |
| 做的人看得清，用的人跟不上 | **[后排](下卷/后排.md)** | 该改的是辨认、定位还是操作 |
| 数没算错，却可能答错了问题 | **[错开](下卷/错开.md)** | 怎样用不同的数分清两种解释 |
| 也许已经办成，却没收到回音 | **[重试](下卷/重试.md)** | 怎样认出同一次委托 |
| 想多替人做一点，怕日后碍事 | **[久用](下卷/久用.md)** | 好意从哪一刻开始添乱 |

此外，高难度或高审美任务需要分轮策划时，按需查阅 **[完整传球](下卷/完整传球.md)**。

---

### 144 窗口双盲对照实测（JY3-E01）

我们在物理隔离的空白会话中完成了 18 批、共 **144 个独立测试窗口 + 36 位正反序双盲评委** 的对照实验，完整记录（含全部 4 处评委分歧与 6 条非双满分案例）已公开在 [`evals/JY3-E01_V3.0_Double_Blind_Report.md`](evals/JY3-E01_V3.0_Double_Blind_Report.md)：

- **双盲判分一致率**：**140 / 144（97.2%）**
- **双评委一致满分率**：**138 / 144（95.8%）**
- **反转题（F01–F16）**：自然按需模式下 8 对反转题 **100% 干净翻转**
- **为什么正式版选用 B 版（上卷留短故事 + 下卷脱骨直述原则）**：实验发现下卷保留长故事虽有单点启发作用，但在 6 个窗口中引发了原故事意象外溢甚至元术语泄漏；脱骨后的 B 版实现 **0 次外溢**，且在自然按需模式下对无需下卷的题组保持 **0 次多余翻阅**。

---

### 实战对比：场边硬调 vs 心法激活（Before vs After）

| 启用前（场边硬调 / 卡片堆叠） | 启用后（心法激活 / 初稿通透留白） |
| :---: | :---: |
| ![Before](assets/before_sideline.jpg) | ![After](assets/after_jiuyin.jpg) |

---

### 快速使用

1. 将仓库中的 `SKILL.md`、`上卷.md` 和 `下卷/` 目录放入你的 Agent Skills 目录（例如 `~/.gemini/config/skills/xiaoling-yinguo/`，或对应平台的 Skills 文件夹）。
2. 在对话中提及 **「九阴真经」**、**「小绫因果」** 或 **「因果重构」** 即可激活；日常简单问答和小改动会自动收气直出，不打扰节奏。
3. 完整演进记录与踩坑复盘见 **[`CHANGELOG.md`](CHANGELOG.md)**。

---

## English

### Understand JiuYin ZhenJing in 10 Seconds

Most prompts fail because they over-specify surface symptoms instead of giving the model a reason to care.

- **Label-stacking prompt:** *"Design a lonely old blacksmith. He is quiet, weathered, kind-hearted, hammers iron every day, looks into the distance, acts cold to players, yet helps them."*
- **Cause-driven prompt (`JiuYin ZhenJing`):** *"The village used to be full of children, and the old blacksmith made toys for them every year. The last child moved away three years ago. Nobody orders toys anymore, yet every year in the same month he still quietly makes a new batch. Let his other behaviors grow from this."*

> **"Others write down everything about the old blacksmith with a pen; JiuYin ZhenJing invites a discerning author to write him."**

### V3.0 Architecture

V3.0 splits the protocol into a compact always-on **Upper Volume** (`上卷.md`) and an on-demand **Lower Volume** (`下卷/`):

- **`SKILL.md`**: Lightweight skill entry point.
- **`上卷.md`**: Core principles — Purpose (`所托`), De-biasing (`去毒留魂`), Restraint (`分寸`), Handoff (`交稿`), and Verification (`验果`).
- **`下卷/`**: 8 problem-indexed tactical pages (`借眼`, `换名`, `认人`, `让位`, `后排`, `错开`, `重试`, `久用`) plus `完整传球.md` for two-stage high-stakes handoffs — loaded only when a concrete obstacle arises.
- **`evals/`**: Full 18-batch, 144-window double-blind evaluation report (**97.2% inter-rater agreement**, **0 story leakage** in the released V3.0 B-variant).

See **[`CHANGELOG.md`](CHANGELOG.md)** for the full version history from V1.5.1 to V3.0.0.

---

## License

MIT — see [LICENSE](LICENSE).
