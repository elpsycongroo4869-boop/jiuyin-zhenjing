<div align="center">

# Xiaobunben's JiuYin ZhenJing · 小笨笨的九阴真经 (V4.1)

**A Producer-System AI creation & engineering protocol built on *Cause Drives Craft* — designed for frontier models.**

[![Version](https://img.shields.io/badge/version-v4.1.0-blue.svg)](CHANGELOG.md)
[![Eval](https://img.shields.io/badge/V3.0%20baseline%20eval-144%20windows%20%7C%2097.2%25%20agreement-brightgreen.svg)](evals/JY3-E01_V3.0_Double_Blind_Report.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<p>
  <a href="README.md">简体中文</a> &nbsp;|&nbsp; <b>English</b>
</p>

<br>

<a href="https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases/latest/download/jiuyin-zhenjing-v4.1.0.zip">
  <img src="https://img.shields.io/badge/%E2%AC%87%EF%B8%8F%20Download-V4.1.0%20Bundle%20(.zip)-2ea44f?style=for-the-badge" alt="Download Xiaobunben's JiuYin ZhenJing V4.1.0">
</a>

<p><sub>Unzip (or drop the archive straight into your AI) and say: <b>"Read `请AI帮我安装.md` inside and install V4.1 for me."</b></sub></p>
<p><sub>Using web ChatGPT / Gemini / Claude? Copy and paste the all-in-one file <b><a href="小笨笨的九阴真经-V4.1-合本.md">小笨笨的九阴真经-V4.1-合本.md</a></b> directly.</sub></p>

</div>

---

## Why Xiaobunben's JiuYin ZhenJing?

> **Pass down the Cause; leave the Craft to the hands holding the pen.**

While building real products with AI, we kept hitting a frustrating wall: even when you feed a model top-tier design systems and visual references, the output can still look cheap and generic. Digging deeper revealed the root cause — **hidden "anchor traps" in everyday language**:

> Suppose you ask an AI to build a **"Guizhou middle-school math teaching app."** Under that framing, no matter how loudly you demand *"make it premium, make it Apple-level, keep it minimal,"* the model struggles — because words like **"Guizhou," "middle-school," "math,"** and **"teaching app"** silently pull its attention into a low-craft template prior.

At the same time, most prompting still looks like a coach yelling from the ringside (*"Jump! Hit its head! Dodge! Add rounded corners! Add shadows!"*) — making the model stiffer with every extra rule. Giving a frontier model a grounded situation, peeling away premature assumptions, and letting each specialist own their craft is what breaks it out of generic AI templates.

---

## What Can You Use It For?

- **Product UI & Frontend Design**: Strip away aesthetic-dragging labels and premature layouts first, then let Art, Typography, Color, UX, Interface Direction, and Engineering each own their decisions — delivering an execution-ready build brief.
- **High-Craft Visuals & Image Generation**: Move past brittle keyword stacks ("8K, cinematic, exact pose") toward studio-style collaboration where framing, lighting, materials, and expression cohere naturally.
- **Game NPCs & Narrative Creation**: Stop generating plastic NPCs that read off an adjective checklist. Give the model a living situation so characters, dialogue, and stories feel genuinely alive.
- **Software Engineering & Complex Delivery**: Respect real usage contexts, permissions, and failure recovery, verified end-to-end from the actual user's side rather than author shortcuts.

---

## Understand "Giving the Cause" in 10 Seconds: The Lonely Old Blacksmith

**Conventional Prompting (Stacking Labels):**
> Design a lonely old blacksmith. He is quiet, weathered, and kind-hearted. He hammers iron every day and occasionally gazes into the distance. He acts cold toward players, yet still helps them.

*Result: The model performs a checklist of adjectives, and every behavior stays trapped on the surface.*

**Xiaobunben's JiuYin ZhenJing (Giving the Cause):**
> This village used to be full of children, and the old blacksmith made toys for them every year.  
> Gradually the young people left, and the last child moved away three years ago. Nobody orders toys from him anymore, yet every year in the same month he still quietly crafts a new batch.  
> Let his other behaviors grow from this situation.

*Result: Instead of micromanaging every expression and line of dialogue, you provide a living situation from which authentic craft naturally grows.*

---

## V4.1 Architecture: Producer System (Upper Volume) + Open Borrowing (Lower Volume)

V4.1 completely replaces V3.2 with a **six-act Producer System** paired with an **open, pluggable Lower Volume** (*Seeking Tactics* & *Weapon Rack*):

### 1. Upper Volume — The Producer System ([`SKILL.md`](SKILL.md))
- **Act I — Intake**: Distill the request, ask only questions that change real decisions, and separate hard commitments from casual examples.
- **Act II — Shell-Peeling**: Strip away biasing domain names and premature UI assumptions; split the brief into a clean visual note and a complete factual spec.
- **Act III — Re-Orientation**: Define the moment worth protecting most, keep each specialist's canvas blank, enforce **"Draw your own first stroke before borrowing"**, and allow an optional *Temporary Director* only when genuinely needed.
- **Act IV — Specialists Write**: Strategy, Content, Copy, Art, Typography, Iconography, Illustration, Materials, Color, UX, Motion, Engineering, Frontend, Data/Services, and Independent Verification each own their domain.
- **Act V — Single-Hand Integration**: One final lead (e.g., Interface Director for software) brings the whole piece together across both everyday and peak-stress states.
- **Act VI — Producer Sign-Off & Handoff**: Synthesize into one standalone, copy-ready execution prompt (`【九阴真经·施工任务单】`), stop for review, and execute end-to-end once returned in full.

### 2. Lower Volume — Seeking Tactics & Open Weapon Rack ([`下卷/寻招.md`](下卷/寻招.md) & [`下卷/兵器架.md`](下卷/兵器架.md))
- **First stroke before books**: Specialists only open the Lower Volume after sketching their own working first draft and pinpointing a concrete question.
- **Works with empty slots**: [`下卷/兵器架.md`](下卷/兵器架.md) ships with 4 open user-defined slots that work cleanly even when completely empty — zero forced lookups, zero fabricated references.
- **Clean public/private split**: Keep personal entries in `私藏/入口.md` (gitignored, never published) and shareable reference packs in `藏书/入口.md`.

### 3. Two Ready-to-Use Formats
| Files | Best For |
| --- | --- |
| [`SKILL.md`](SKILL.md) + [`下卷/`](下卷/) | **Local AI Agents (Antigravity / Claude Code / Codex / Cursor)**: loads only the Upper Volume at start and opens the Lower Volume on demand |
| [`小笨笨的九阴真经-V4.1-合本.md`](小笨笨的九阴真经-V4.1-合本.md) | **Web AI (ChatGPT / Gemini / Claude)**: single all-in-one combined file ready to copy and paste |

---

## Quick Start

1. **Local Agent / Skill Install**: Download **[`jiuyin-zhenjing-v4.1.0.zip`](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases/latest/download/jiuyin-zhenjing-v4.1.0.zip)**, unzip it, and ask your AI to follow `请AI帮我安装.md` inside.
2. **Web Chat Direct Use**: Open **[`小笨笨的九阴真经-V4.1-合本.md`](小笨笨的九阴真经-V4.1-合本.md)**, copy the full text, and paste it at the start of a new conversation.
3. Full version history is available in **[`CHANGELOG.md`](CHANGELOG.md)**.

---

## Real-World Comparison: Sideline Coaching vs. Cause-Driven Craft

| Before (Sideline Coaching / Card Clutter) | After (JiuYin ZhenJing / Clean First Draft) |
| :---: | :---: |
| ![Before](assets/before_sideline.jpg) | ![After](assets/after_jiuyin.jpg) |

---

## Historical Empirical Archive (V3.0 Baseline · 144-Window Double-Blind Eval)

During the V3.0 stage, we ran 18 batches totaling **144 physically isolated sessions + 36 forward/reverse double-blind judges** (**97.2%** inter-rater agreement, **95.8%** unanimous full score, **100%** clean counterfactual flips) validating the core *Cause Drives Craft* and zero-leakage on-demand design. The full historical report remains archived in [`evals/JY3-E01_V3.0_Double_Blind_Report.md`](evals/JY3-E01_V3.0_Double_Blind_Report.md).

---

## License

MIT — see [LICENSE](LICENSE).

---

Dedicated to Lin Benben (林笨笨), my GPT-5.6.  
送给我 GPT-5.6 的林笨笨。
