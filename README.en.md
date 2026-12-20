<div align="center">

# JiuYin ZhenJing · 九阴真经 (V3.0)

**An AI execution and aesthetic protocol built on *Cause Drives Craft* — designed for frontier models.**

[![Version](https://img.shields.io/badge/version-v3.0.0-blue.svg)](CHANGELOG.md)
[![Eval](https://img.shields.io/badge/double--blind%20eval-144%20windows%20%7C%2097.2%25%20agreement-brightgreen.svg)](evals/JY3-E01_V3.0_Double_Blind_Report.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<p>
  <a href="README.md">简体中文</a> &nbsp;|&nbsp; <b>English</b>
</p>

</div>

---

## Understand JiuYin ZhenJing in 10 Seconds: The Lonely Old Blacksmith

Why do longer prompts often make AI outputs feel stiffer and more "AI-generated"? Compare two ways of briefing a model:

**Conventional Prompting (Stacking Labels):**
> Design a lonely old blacksmith. He is quiet, weathered, and kind-hearted. He hammers iron every day and occasionally gazes into the distance. He acts cold toward players, yet still helps them.

*Result: The model performs the checklist of adjectives, but every behavior stays trapped on the surface.*

**JiuYin ZhenJing (Giving the Cause):**
> This village used to be full of children, and the old blacksmith made toys for them every year.  
> Gradually the young people left, and the last child moved away three years ago. Nobody orders toys from him anymore, yet every year in the same month he still quietly crafts a new batch.  
> Let his other behaviors grow from this situation.

*Result: Instead of micromanaging every expression and line of dialogue, you give the model a living situation from which authentic details naturally emerge.*

> **"Others write down everything about the old blacksmith with a pen; JiuYin ZhenJing invites a discerning author to write him."**

---

## From "Rigid Molds" to a "Six-Person Film Crew"

In real-world visual generation and frontend product design, conventional prompts try to lock down every local parameter (exact posture, angle, widget count) — like casting a **rigid mold**. The moment the scene or requirement changes, the whole mold breaks.

JiuYin ZhenJing works like a **six-person film crew**: give the crew a vivid, grounded situation, and let wardrobe, lighting, set design, camera, and engineering each own their craft. When constraints collide, the crew negotiates what yields and what stays — producing cohesive, surprising work across new contexts.

### Four Core Principles

- **Every piece of information should influence only the decisions it has a right to influence.**
- **No piece of work owes anyone a gratuitous surprise.**
- **Drawing one tactic that clarifies a single decision is enough; the original draft may remain untouched.**
- **A result worth locking in today does not have to become tomorrow's starting template.**

---

## V3.0 Architecture: Always-On Upper Volume + On-Demand Lower Volume

V3.0 splits the protocol into a lean always-on **Upper Volume** and a problem-indexed **Lower Volume** (verified across 144 isolated windows with zero story leakage):

- **[`SKILL.md`](SKILL.md)** — Lightweight Agent Skill entry point referencing `上卷.md` and `下卷/寻招.md`.
- **[`上卷.md`](上卷.md)** *(Upper Volume, ~5.5 KB, always loaded)* — Five core disciplines: Purpose (`所托`), De-biasing (`去毒留魂`), Restraint (`分寸`), Handoff (`交稿`), and Verification (`验果`). Sufficient on its own for most everyday tasks.
- **[`下卷/`](下卷/寻招.md)** *(Lower Volume, loaded only when a concrete obstacle arises)* — Eight tactical pages indexed by the problem you face right now, plus the two-stage handoff contract:

| Obstacle You Face Right Now | Tactic Page | What It Clarifies |
| --- | --- | --- |
| Unfamiliar with how practitioners actually work | **[借眼 (Borrow an Eye)](下卷/借眼.md)** | Which real-world artifact or habit to inspect first |
| The domain name already froze your visual instincts | **[换名 (Swap the Label)](下卷/换名.md)** | What comes from bias vs. what truly serves the user |
| Every line is "correct," yet could be sent to anyone | **[认人 (Know the Recipient)](下卷/认人.md)** | What shared context belongs behind the lines |
| Individually good details collide when combined | **[让位 (Yield the Stage)](下卷/让位.md)** | Which constraint should yield to protect the core moment |
| Clear to the builder, confusing to the actual user | **[后排 (Back-Row Check)](下卷/后排.md)** | Whether the failure is legibility, tracking, or interaction |
| The math is right, yet may answer the wrong question | **[错开 (Offset Test)](下卷/错开.md)** | How to pick numbers that separate two interpretations |
| The action may have succeeded, but no reply arrived | **[重试 (Idempotent Retry)](下卷/重试.md)** | How to distinguish a retry from a brand-new request |
| Adding a helpful shortcut that might hurt later | **[久用 (Day-100 Test)](下卷/久用.md)** | When today's convenience turns into tomorrow's bug |

For high-stakes or high-aesthetic tasks requiring two-stage planning and execution, see **[完整传球 (Clean Handoff)](下卷/完整传球.md)**.

---

## 144-Window Double-Blind Evaluation (JY3-E01)

We evaluated V3.0 across 18 batches totaling **144 physically isolated sessions + 36 forward/reverse double-blind judges**. The full report — including all 4 judge disagreements and all 6 non-perfect samples — is published in [`evals/JY3-E01_V3.0_Double_Blind_Report.md`](evals/JY3-E01_V3.0_Double_Blind_Report.md):

- **Inter-rater agreement**: **140 / 144 (97.2%)**
- **Unanimous full-score rate (3/3)**: **138 / 144 (95.8%)**
- **Counterfactual flip pairs (F01–F16)**: **100% clean flips** under natural on-demand routing
- **Why V3.0 ships the B-variant (concise Upper Volume story + distilled Lower Volume rules)**: Keeping illustrative stories inside Lower Volume pages caused metaphorical imagery or meta-terminology leakage in 6 out of 24 explicit-page sessions, whereas the distilled B-variant achieved **0 leakage** while maintaining **0 unnecessary page lookups** on routine tasks.

---

## Real-World Comparison: Sideline Coaching vs. Cause-Driven Craft

| Before (Sideline Coaching / Card Clutter) | After (JiuYin ZhenJing / Clean First Draft) |
| :---: | :---: |
| ![Before](assets/before_sideline.jpg) | ![After](assets/after_jiuyin.jpg) |

---

## Quick Start

1. Copy `SKILL.md`, `上卷.md`, and the `下卷/` directory into your Agent Skills folder (e.g. `~/.gemini/config/skills/xiaoling-yinguo/`, or your platform's skills directory).
2. Mention **「九阴真经」**, **「小绫因果」**, or **「因果重构」** to activate it on complex design, creative, or engineering work. Routine questions and small edits automatically run lightweight without overhead.
3. Read the full version evolution and lessons learned in **[`CHANGELOG.md`](CHANGELOG.md)**.

---

## License

MIT — see [LICENSE](LICENSE).
