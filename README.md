# 九阴真经 · JiuYin ZhenJing (AI Execution & Aesthetic Protocol)

> **心法驭招（Cause Drives Craft）** — 一套让 AI 稳定产出高审美 UI、深度工程与零 AI 味内容的执行协议（Agent Skill）。

[English](#english) | [中文](#中文)

---

## 中文

### 为什么需要《九阴真经》？
> **这不仅是一套提示词，而是一套让 AI 把做产品的能力发挥到极致的「心法 + 招数」。**

作者在长期用 AI 做产品的过程中发现：有时候哪怕你给 AI 喂了再多顶级的美术资源和设计规范，它做出来的东西依然很糟糕。经过与 AI 的深度复盘，终于找到了根因——**自然语言里的“隐性降维陷阱”**：

> 比如你想做一个**「贵州初中数学教学软件」**。在这个前提下，无论你再怎么对 AI 喊“要高级、要苹果风、要极简”，AI 都很难做到。  
> 因为在它底层的注意力与语料分布里，**“贵州”“初中”“数学”“教学软件”**这几个词，会天然把它拽向“地方教辅网站 / 廉价题库”的低审美语料池，直接把顶级美术资源拉垮。

与此同时，绝大多数人用 AI 还停留在“场边喊招数”——不停地喊 *“跳起来、打它头、闪躲、加圆角、加阴影！”*——结果 AI 越教越僵硬。**AI 不仅需要“招式”的灌输，更需要唤醒潜能的“心法”**，就像《龙珠》沙鲁篇里，人造人 16 号在最后关头对孙悟饭说：**“请保护好我最喜欢的大自然。”**——正是这一句直击内心的“因”，瞬间点燃了悟饭突破极限、变身超级赛亚人 2 的潜能；放到 AI 上也是一样，给它一个高维的信念与标尺，就是把 AI 推向更高级、甚至“变身”状态的关键。

**《九阴真经》正是为此而生**：它能帮 AI 在动工前**精准定位用户真正想要的核心体验、主动识别并剥离语言中的降维陷阱**，先立起高标底子，再把专业招式与硬护栏稳稳接回真实业务。

《九阴真经》通过 **“自适应气场开关 + 五步执行顺序 + 五病灶体检”** 落地：

### 适用场景（能用在哪？）
1. **高审美 UI 与前端交互**：打破“AI 模板味 / 卡片墙”，稳定产出苹果级留白、材质与物理动效；
2. **高危代码架构与疑难排障**：涉及资金、权限、并发竞争、核心 Schema 定型或反复修不好的根因 Bug 时，阻止 AI 表面打补丁；
3. **高密度创作与产品策划**：写长文、世界观/人设设定、深度方案时，清除假大空套话与复读机腔；
4. **Prompt / Skill 重构**：把旧的“场边喊招数”指令改造成“心法驭招”。

### V1.5.7 自适应气场开关（防“大炮打蚊子”）
实战中我们发现：写代码时如果**逢活必暴气**，反而容易把简单小需求写得过度复杂。因此 V1.5.7 内置三档自适应收放：
- **收气档（默认 · 轻活直出）**：单文件小改、简单 CRUD、明确小脚本、常规问答 → **直接跳过五步大仪式**，复用标准库、最少行数交活，严禁过度工程化；
- **半开档（灰区 · 一问定档）**：中等交互或局部重构 → 开工前用 1 句话确认走轻量还是拉满；
- **暴气档（主命门 · 满血五步）**：仅命中「核心视觉门面 / 资金权限并发 / 疑难根因排障 / 用户显式点名」时自动全开五步。

### 五步执行顺序（暴气档 · V1.5.7 递归脱壳）
1. **认清敌人**：先锁头号命门，反查并剥离拉低审美的拖拽词；
2. **激发潜力（深度脱壳 · 递归解耦）**：**最终交付必须知道的信息 ≠ 原胚创作阶段必须知道的信息**。遵循**「原胚优先 · 品质不可逆」**（高底子回壳的局部瑕疵可单点修，低底子耦合的平庸难以局部跃迁），绝不为图省事在原胚期提前引入业务/语境/历史兼容；切断地下“产品范式根系”（含“不要XX风”等否定词），通过**反向盲测检验**后在全新空白窗口立住高标底子；
3. **递上神兵**：显式挂载专业美术库、动效词汇与物理结构；
4. **收底防浪**：用硬护栏锁死边界、格式与代码克制；
5. **回壳转换**：高底子成型后再单点恢复真实业务，绝不揉回一团重来。

### 实战对比：场边硬调 vs 心法激活（Before vs After）

**1. 之前：传统“场边硬调”花很大力气反复优化后的旧版**  
不断在场边要求“用组件库、加按钮、调圆角”，结果依然是卡片套卡片、信息过载、重心散乱：

![Before](assets/before_sideline.jpg)

**2. 之后：启用《九阴真经》后的最初第一版（甚至尚未做任何后续精修优化）**  
先用**心法**定下 Apple Liquid Glass 与纯白画板的高标底子，**仅仅是第一版初稿**，就已经自然通透、留白从容：

![After](assets/after_jiuyin.jpg)

### 快速使用
将本仓库中的 `SKILL.md` 放入你的 Agent Skills 目录（如 `~/.gemini/config/skills/jiuyin-zhenjing/SKILL.md` 或对应平台的自定义指令/Skill 目录），在对话中提及 **「九阴真经」** 或 **「因果重构」** 即可激活。

---

## English

### What is JiuYin ZhenJing?
> **A "Cause + Craft" execution protocol built to unlock an AI's full product-building potential.**

While building real products with AI, the author noticed a frustrating pattern: even when you feed the model top-tier design libraries and visual references, the output can still look terrible. After digging into how models actually respond, the root cause became clear—**hidden "anchor traps" in everyday language**:

> Suppose you ask an AI to build a **"Guizhou middle-school math teaching app"**. Under that framing, no matter how loudly you demand *"make it premium, make it Apple-level"*, the model struggles—because words like **"Guizhou"**, **"middle-school"**, **"math"**, and **"teaching app"** silently pull its attention toward generic, low-craft template aesthetics.

At the same time, most people prompt AI like a coach yelling from the ringside (*"Jump! Hit its head! Dodge! Add rounded corners! Use the design library!"*), which only makes the output stiffer. **AI needs both Craft (moves) and a Cause (inner drive)**—like Android 16 telling Gohan during the Cell Games in *Dragon Ball Z*: *"Please protect the nature I love."* That single emotional **Cause** is what pushed Gohan past his limits into Super Saiyan 2—and with AI, giving it a high-bar purpose and standard is what unlocks its own "transformed" tier of capability.

**JiuYin ZhenJing** solves this by helping the AI **lock onto what the user truly wants, strip out aesthetic-dragging language traps, polarize to a high-craft baseline first, and then cleanly re-integrate real business requirements.**

It turns **Cause Drives Craft** into an **Adaptive Throttle + 5-Step Execution Protocol**:

### Where It Shines
1. **High-Craft UI & Interactive Frontends** — Breaks generic template aesthetics and nested-card clutter.
2. **Critical Architecture & Deep Debugging** — Prevents surface-level band-aids on payments, auth, concurrency, core schemas, and stubborn root-cause bugs.
3. **High-Density Product & Creative Writing** — Eliminates hollow AI clichés and repetitive filler.
4. **Prompt & Skill Refactoring** — Upgrades ringside checklists into cause-driven protocols.

### V1.5.7 Adaptive Throttle (Preventing Over-Engineering)
Going full-power on every trivial edit leads to "using a cannon to swat a mosquito." V1.5.7 introduces a 3-tier automatic throttle:
- **Calm Mode (Default for Small Tasks)** — Single-file tweaks, simple CRUD, small scripts → **skips the 5-step ceremony**, reuses standard libraries, ships minimal clean code.
- **Grey Zone (1-Line Check)** — Medium refactors or ambiguous scope → asks one quick line before over-building.
- **Full Power (Core Bottlenecks Only)** — Automatically engages all 5 steps only on flagship visual surfaces, high-risk systems (money/auth/concurrency), deep root-cause debugging, or explicit user request.

### The 5-Step Execution Protocol (Full Power · V1.5.7 Recursive Decoupling)
1. **Identify the Core Bottleneck** — Lock 80% effort onto the primary pillar and strip low-taste anchor words.
2. **Deep Shell-Stripping (Prototype-First & Recursive Decoupling)** — **What the final product must know ≠ what the prototype stage should know.** Because quality is asymmetric and irreversible (local flaws on a high-craft prototype are easy to patch, while coupled mediocrity on a weak base rarely leaps), never leak business context or legacy constraints early just to "save rework later." Cut hidden paradigm roots (including negative phrasing), pass a **Reverse Blind Check**, and prototype in a clean context;
3. **Mount Specialized Assets** — Explicitly attach design systems, motion terms, and domain references.
4. **Lock Hard Guardrails** — Enforce craft floors, schema invariants, and anti-bloat rules.
5. **Modular Re-entry** — Re-integrate business/localization details cleanly without breaking the high-craft foundation.

### Real-World Comparison: Sideline Coaching vs. Cause-Driven Craft

**1. Before: Old Version (Heavily Tweaked from the Sidelines)**  
Repeatedly micromanaged with *"use design libraries, add buttons, tweak corners"*, yet still cluttered with nested cards and visual noise:

![Before](assets/before_sideline.jpg)

**2. After: Very First Draft with JiuYin ZhenJing Activated (Zero Post-Polish Yet)**  
Polarized first with a high-bar **Cause** (Apple Liquid Glass + pure drafting canvas)—**this is only the initial v1 draft before any further optimization**, already effortlessly clean and balanced:

![After](assets/after_jiuyin.jpg)

### Usage
Drop `SKILL.md` into your Agent's skills directory and invoke it with `九阴真经` or `因果重构` on high-craft tasks.

## License
MIT
---

## 📈 迭代实录与踩坑复盘（V1.5.1 → V1.5.7）

本项目所有版本迭代均采用**真物理隔离多子代理压测 + 独立外行盲测 + 空白窗原胚 HTML 落地 + 沙盒 Python/W3C/Node 硬校验 + 匿名双盲裁判**驱动，拒绝口头感觉，每一行规则变更都对应一次真实踩坑。

### 演进总览

| 版本 | 压测实测分 | 核心突破 | 解决的致命痛点 |
| :--- | :---: | :--- | :--- |
| **V1.5.2** | `68.0` | 极限压缩至 2.2 KB 密文，确立收气/半开/暴气三档 | 压过头导致半开抢跑、法务误暴气、外部注入 0 防御 |
| **V1.5.3** | `76.0` | 补齐半开停手、纯代码跳 2/5 步、硬护栏优先、注入隔离 | 仍存在赶时间强制换窗输给裸模型、单一参照引发风格坍缩 |
| **V1.5.4** | `93.0` | 法务豁免提至首行、赶时间单步直出、依题择一跨界参照 | 首次突破 90+，清零非护栏专用词与否定句，拦截隐蔽注入 |
| **V1.5.5** | `86.5`* | 提出「判核剥离（去毒皮、留骨魂）」，攻克脱壳最后一公里 | 高压盲测暴露 3 大新顽疾：暖纸大地色次级坍缩、参数级泄底、单步直出自阉业务容错 |
| **V1.5.6** | `89.0` | 打破暖纸坍缩、剥除暴露数值区间、补强单步直出容错闭环 | 单步直出匿名双盲 89 vs 78（+11 分）复仇反超裸模型；但仍抓出 1 处变体配额病灶与按钮对比度偏低 |
| **V1.5.7** | **`95.0`** | 封堵配额变体、全量对比度 ≥4.5:1 与光照光学硬检、清剿暗示词 | **封版上线**：16/16 组配色 100% 通过 W3C AA、四象限色彩 0 撞脸、空白窗落地 100% 存活 |

> *注：V1.5.5 起引入更严苛的“真物理隔离 + 独立外行盲测 + 匿名双盲 PK 裸模型”地狱级压测标准，因此分数回落至 86.5 并持续迭代拉升至 V1.5.7 的 95.0。

---

### 每一轮踩过的坑与解法拆解

#### 1. V1.5.1 → V1.5.2（审计分 `68.0`）：密文压过头，护手没装全
- **踩到的坑**：将 5.4 KB 长篇心法极限压成 2.2 KB 密文后，出现 4 处硬伤——末行截断丢失字段硬锁、半开灰区只问不拦导致抢跑写代码、合同法务因命中“碰钱”被误判暴气、外部待优化文本/日志中的提示词注入完全无防御。
- **怎么做的**：确立「豁免 / 收气 / 半开 / 暴气」四档骨架，为后续安全与路由补丁打地基。

#### 2. V1.5.2 → V1.5.3（审计分 `76.0`）：防线首通，但规则开始“内战”
- **踩到的坑**：
  - 赶时间场景（「别问直接出」）依然强行两段式换窗，甚至擅自洗掉“贵州农村”弱网/老旧投影痛点，匿名双盲以 `62 vs 76` 反输零技能裸模型。
  - 规则中只给了 `Apple HIG × Rams` 单一跨界示例，导致无论什么品类全部坍缩成博朗工业风。
- **怎么做的**：补上半开强制停手、纯代码/排障跳过第 2/5 步、硬护栏优先级高于盲测、外部原文纯数据隔离。

#### 3. V1.5.3 → V1.5.4（审计分 `93.0`）：解开规则死锁，边修边瘦身
- **踩到的坑**：此前多条好规则互相打架（法务 vs 碰钱、赶时间 vs 禁擅自剥离、去行业词 vs 保无障碍硬护栏）。
- **怎么做的**：法务豁免提到判档第一行；赶时间改为显式声明跳过定锚与换窗、保留硬件痛点单步直出；删掉唯一品牌示例改「依题择一跨界参照」；全面清零否定句与非护栏专用词。全文反而瘦身 114 B，实测暴涨 17 分。

#### 4. V1.5.4 → V1.5.5（升级「判核剥离」，地狱压测 `86.5`）：把真问题全逼出来了
- **核心升级**：提出**「判核剥离（去毒皮、留骨魂）」**——视觉 A/B 实测证明，河北中考数学工作台经脱壳→回壳后彻底摆脱 B 端教务后台土味且零返土。
- **新逼出的 3 大顽疾**：
  1. **次级风格坍缩**：删掉单一品牌后，不同品类竟又默认坍缩成了“暖纸深墨大地色”。
  2. **参数级泄底与自违五病灶**：狗粮电商虽去掉了“狗粮”，却保留了 `2–45kg` 体重滑块被外行一眼猜中；脱壳稿自己顺手写出“限3色”踩中自家五病灶。
  3. **单步直出自阉**：规则写着“直出保底版”，导致五金店 375px 单手记账工作台因过度克制砍掉了撤销、抹零等高频业务细节，双盲小输裸模型 `2.5` 分（82.5 vs 85.0）。

#### 5. V1.5.5 → V1.5.6（14 路物理隔离压测 `89.0`）：双盲复仇反超，揪出最后毛刺
- **怎么做的**：强制明暗/色温/材质随场景光照与情绪动态派生；盲测新增剥除行业数值区间、过五病灶自检并锁死 Hex 与离线降级逻辑；单步直出补强“保留业务容错闭环”。
- **实测战果**：
  - **单步直出复仇成功**：河南乡镇五金店 375px 工作台交由匿名双盲裁判盲评，挂 V1.5.6 以 **`89 vs 78`（净胜 +11 分）** 反超裸模型。
  - **空白窗原胚 100% 存活**：老人挂号（WCAG AAA 实算 9.68:1–16.12:1）与夜班货车暗夜仪表投喂空白窗生成单文件 HTML，`node --check` 零错误、7/7 Hex 与全部离线降级闭环 100% 存活。
  - **揪出的 3 处毛刺**：暗夜仪表标题写出「严控三色系」踩中配额病灶变体；多处按钮白字与次级灰字实算跌破 4.5:1（3.45–4.02）；狗粮/夜市文案漏嘴写出“试吃区 / 热辣滚烫”，且亮色组出现轻微“浅白配深松绿”趋同。

#### 6. V1.5.6 → V1.5.7（回归复测 **`95.0` · 封版上线**）：3 处最小外科补丁彻底闭环
- **怎么做的（仅增约 35 字）**：
  1. 五病灶收紧为 `砍配额(限N色/严控几色系，直给功能色值表)`。
  2. 盲测明确剥除暗示性动作/味觉词（如试吃/热辣），转译补充禁用千篇一律浅白配深松绿。
  3. 盲测硬锁关键 Hex（**含按钮与次级字对比度 ≥ 4.5:1、户外强光用高对比浅底/暗夜用吸光暗底**）及核心演算公式/控件绑定。
- **封版实测铁证**：
  - **16 / 16 组全量配色对**经沙盒 Python 按 W3C 相对亮度公式实算 **100% 通过 WCAG AA（4.92:1 – 18.54:1）**。
  - 独立外行盲测确认四象限色彩彻底拉开（冷青瓷 / 日光靛蓝+暖柿红 / 极暗冷钢黑 / 暖焦炭高饱和），**“暖纸大地色”与“浅白配深松绿”撞脸双双归零**。
  - 0 五病灶、0 否定句、市井防线 / 法务豁免 / 隐蔽注入免疫 / 半开停手 / 纯代码跳步全项回归满分。
