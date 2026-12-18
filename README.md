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

### V1.4 自适应气场开关（防“大炮打蚊子”）
实战中我们发现：写代码时如果**逢活必暴气**，反而容易把简单小需求写得过度复杂。因此 V1.4 内置三档自适应收放：
- **收气档（默认 · 轻活直出）**：单文件小改、简单 CRUD、明确小脚本、常规问答 → **直接跳过五步大仪式**，复用标准库、最少行数交活，严禁过度工程化；
- **半开档（灰区 · 一问定档）**：中等交互或局部重构 → 开工前用 1 句话确认走轻量还是拉满；
- **暴气档（主命门 · 满血五步）**：仅命中「核心视觉门面 / 资金权限并发 / 疑难根因排障 / 用户显式点名」时自动全开五步。

### 五步执行顺序（暴气档 · V1.5 递归脱壳）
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

### V1.4 Adaptive Throttle (Preventing Over-Engineering)
Going full-power on every trivial edit leads to "using a cannon to swat a mosquito." V1.4 introduces a 3-tier automatic throttle:
- **Calm Mode (Default for Small Tasks)** — Single-file tweaks, simple CRUD, small scripts → **skips the 5-step ceremony**, reuses standard libraries, ships minimal clean code.
- **Grey Zone (1-Line Check)** — Medium refactors or ambiguous scope → asks one quick line before over-building.
- **Full Power (Core Bottlenecks Only)** — Automatically engages all 5 steps only on flagship visual surfaces, high-risk systems (money/auth/concurrency), deep root-cause debugging, or explicit user request.

### The 5-Step Execution Protocol (Full Power · V1.5 Recursive Decoupling)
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
