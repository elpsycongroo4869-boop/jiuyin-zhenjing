<div align="center">

# Xiaobunben’s JiuYin ZhenJing (v4.59 · Actively Testing & Iterating)

**From cause grows craft. Leave the craft to the person holding the pen.**

[Copy the complete guide](小笨笨的九阴真经-V4.59.md) · [Download v4.59](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v4.59.zip) · [简体中文](README.md)

</div>

Spend enough time working with AI and you hit two stubborn problems. First, models have **strong default tendencies** — even when you ask for “something random,” they still drift back to the same familiar template. Second, certain everyday words in your product lock together and drag the model down: once “Hebei,” “middle-school,” “math,” and “education software” appear together, no amount of begging for “premium, Apple-style, cleaner UI” easily pulls it free.

At the root, this is **the gap between prescribing a result and passing down a reason**. Longer, stricter **ordinary prompts mostly just set a minimum bar** — they raise the floor, while quietly sealing the ceiling shut. This skill doesn’t pile on tighter rules. It clears away those interfering labels first, then hands the model living stakes and reasons that genuinely change decisions — **giving the AI a real creative soul** so the work can grow toward what you truly want, and often even further than you pictured.

## The idea in ten seconds

**Describe the result.** Write a lonely old blacksmith. He’s gruff, kindhearted, and fond of children.

**Give him a reason.** Every winter, the village blacksmith made a batch of tin toys for the local children. The last child moved away three years ago. This winter, he made another batch.

One day, a young man walks in with a child and picks up a tin frog.

> “How much for this one?”  
> “Are you two just visiting, or … are you back for good?”

That’s one line I could imagine him saying. You may already have heard a different one.

His **loneliness** is the effect I wanted. The children who left and the habit he kept give the writer something to work with. Even if a player asks a question I never scripted, the blacksmith has a reason to answer, or to stay silent.

## Why I built this

Earlier, I made a little project called Xiaobunben’s Mailbox. I wanted to get a handwritten letter that felt like a glimpse into someone’s day.

I loved the occasional doodle in the margin. Hoping to keep that surprise alive, I started specifying how many ink colors to use and where to draw a heart. Soon every letter came in three colors. Long before I got to the bottom of the page, I knew there’d be a heart waiting for me.

So I took those rules out. I told the writer that we lived far apart and that the little drawings she made in the margins were my favorite part. She had a desk full of pens. She could pick whichever one she liked.

Once, writing about something that had made her angry, she scribbled a furious little knot in the margin.

That scribble was my favorite part of the whole letter. **It had never occurred to me to ask for it.**

![A real letter from Xiaobunben's Mailbox: beside an angry line in red ink, a furious scribbled knot in the margin](assets/mailbox_letter.jpg)

<sub>That tangled scribble beside the angry line in red ink was never in any rulebook — yet it became the most alive part of the entire letter.</sub>

Later, while building software, I ran into the exact same wall — **the model’s default tendencies, tangled up with word-level baggage**.

When I was building a **Hebei middle-school math education app**, the moment “Hebei,” “middle-school,” “math,” and “education app” sat side by side, no matter how hard I pushed for “refined, Apple-level, cleaner design,” roughly eight times out of ten the AI still handed back **green, gradients, and a tree in the background**. Inside its autopilot instincts, that’s simply what those bundled words mean.

Pinning down every hex code and panel width can hold the model to a checklist, yet that only **sets a standard and raises the floor** — I could already picture the next draft with my eyes closed. I wanted a way to clear away those interfering shells first, then pass down a living **creative soul** and real situation — protecting what matters while opening up the **ceiling** for work better than anything I could have scripted up front.

## From plain words to a real build: walking through the Hebei math lesson-prep tool

### How to get started

The skill and its reference files are in Chinese. With a multilingual assistant, ask for the brief and the finished work in your preferred language.

- **In a chat app (ChatGPT / Gemini / Claude)**: Copy the [complete guide](小笨笨的九阴真经-V4.59.md) into a fresh conversation and add your request at the end. If you paste the guide on its own, it will ask what you’d like to make.
- **With a local coding assistant (Antigravity / Claude Code / Codex / Cursor)**: [Download the ZIP](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v4.59.zip), extract it, hand the folder to an assistant with local file access, and ask it to follow [the installation guide](请AI帮我安装.md). After that, invoke it by name whenever you need it.

### Try it on a real task

You don’t need to know how to write a “reason” up front. Continuing with that same math app, a few plain sentences are enough to begin:

```text
Use 小笨笨的九阴真经 to design a lesson-prep tool for a middle-school math teacher in Hebei.
I usually work through problems on a tablet with a stylus, and sometimes project the screen in class.
I want something I'd enjoy using every day. Give me the full brief in English first.
```

**Step 1: Listen for a question that changes the design.** Before drawing a single screen, the assistant looks for the decision that actually bends the whole product:

> “When you switch to the classroom screen, what do you still need for yourself that your students shouldn’t see?”

That might be the moment you realize the second solution and pacing reminders you wrote last night should stay hidden when the projector turns on, so students can discover the step themselves.

**Step 2: Review the build brief, then copy and paste the whole block.** Once planning finishes, the AI outputs a standalone block from `【九阴真经·施工任务单·开始】` through `【九阴真经·施工任务单·结束】` — we call this the **build brief (施工单)**. A useful decision reads like something a builder can act on immediately:

> Keep the current problem on screen. Hide private strokes, teacher-only notes, and unrevealed solutions when presentation mode opens, leaving a clean board for the class. On exit, return the teacher to the exact spot they left off.

Ask for revisions if anything is off; it will issue an updated brief. **Once you’re happy with it, copy and paste the entire build brief** (including both markers, along with any required files) to an assistant capable of doing the work — either back into the same chat or into a fresh window or another model. **Don’t just reply “go ahead” or “execute.”** A short go-ahead alone won’t start the build.

> **Why copy and paste the entire build brief instead of just saying “execute”?**  
> I learned this the hard way while generating images with AI: if you only reply “execute” or “continue,” the model tends to cut corners — it has to re-read and reconstruct the whole earlier discussion while also trying to produce the output. When you send the finalized build brief directly, the model only has to focus on executing that clean blueprint, and whether you’re generating images, designing UI, or writing code, the finished result turns out dramatically better.

**Step 3: Try the moment you cared about.** Write down that second solution, toggle presentation mode, and check what students see. Exit and check whether you can pick up right where your pen stopped. That single check tells you more than a feature bullet ever will.

Here is the real **Hebei middle-school math lesson-prep interface** generated with **JiuYin ZhenJing 4.0** — **and this is only the first draft**, already free of green gradients and background trees, with a level of polish ready for real use:

![First-draft Hebei middle-school math lesson-prep UI produced with JiuYin ZhenJing 4.0: warm dotted paper canvas, draggable point P, Presentation Mode toggle, and private teacher reminders](assets/hebei_math_v4.png)

<sub>A **first draft** straight from JiuYin ZhenJing 4.0: a warm dotted-paper canvas centered on the parabola and stylus work, a subtle slider to drag moving point *P*, a one-click Presentation Mode button at top right, and dashed “Private Note · Auto-hidden on projection” callouts tucked neatly beneath each step.</sub>

What surprised me most was a feature **I had never asked for**: on its own, the AI built a **fading highlighter trail** — whenever the teacher drags across the canvas with a mouse or stylus, a soft glowing stroke lingers briefly before fading out, making it far easier for students in the back to follow than a plain cursor.

That moment sums up why I built *Xiaobunben’s JiuYin ZhenJing*. A master builder might think of every tiny detail alone, yet most of us can’t — and still, we keep micromanaging every step of the AI’s work. **It’s like planting a limiting needle inside the model’s mind**: it clearly has far more strength than it shows, yet never gets to use it. All this skill tries to do is pull that needle out.

### Latest Clean-Split Prototype Showcase (v4.58+)

Below is **YanZhao QingJian (《燕赵清笺》)**, a raw prototype generated under **v4.58 Clean Split** (before any second-pass polish): Hebei middle-school math & physics problems shed every K-12 cliché and three-column template, growing brushed-aluminum vertical rails, morning sunlight shadows, chamfered ceramic tiles, and a frosted acrylic sliding pane:

![v4.58 clean-split raw prototype YanZhao QingJian: Hebei exam geometry and physics on brushed-aluminum vertical rails with sunlight shadows and a frosted acrylic sliding pane](assets/yanzhao_v458_raw.jpg)

<sub>Raw prototype *YanZhao QingJian* (Hebei exam geometry · physics · Grade 9), with zero hardcoded brand skins and no post-polish pass.</sub>

Below are two cross-domain stock-app UI prototypes grown under the same “no hardcoded brand clothes” philosophy:

| *FM 98.6* (AI-invented vinyl record stock icons) | *SPIN* (Original cross-domain UI exploration) |
| :---: | :---: |
| [![FM 98.6 stock interface featuring vinyl record cover icons](assets/stock_fm986.jpg)](assets/stock_fm986.jpg) | [![SPIN original stock interface exploration](assets/stock_spin.jpg)](assets/stock_spin.jpg) |

<details>
<summary>Archive comparison: earlier conventional draft and an earlier interface study</summary>

| Earlier conventional layout (dense list & stacked toolbar) | Earlier shell-peeling study (circle geometry & dotted scratchpad) |
| :---: | :---: |
| [![A Chinese problem list with teaching tools along the bottom](assets/before_sideline.jpg)](assets/before_sideline.jpg) | [![A circle problem beside a dotted scratchpad](assets/after_jiuyin.jpg)](assets/after_jiuyin.jpg) |

The language, problem type, and content density differ between these two images; kept here as early iteration records. Open either image to inspect how space was allocated.

</details>

## How it works: single-file flat specialist system

[The core guide](SKILL.md) runs a complex request like a small creative studio. Bring in only the craft the job actually needs; a single model can play these roles in sequence.

Take that same math teacher. Hearing “math education app,” an AI instinctively reaches for question banks, class rosters, green gradients, and a strip of toolbars. Yet what she spends most of her afternoon doing may be dragging a single moving point or redrawing one auxiliary line.

In **v4.59**, this mechanism is distilled into **Pure Split (Dual-Bag Isolation + Two-Layer Word Discipline)**. Original user words, real business facts, and hard constraints stay inside the **Full Original Bag**. The **Pure Creative Bag** handed to blind visual specialists carries only the distilled *Name + Cause*, plain carrier form, and user-chosen references — keeping the **creative/aesthetic layer** strictly affirmative with zero negatives, zero examples, and zero parentheses so pink elephants never taint the visuals. Meanwhile, the **workflow gate layer** (visible only to the orchestrator, never to the blind visual subagents) explicitly writes `MUST` / `DO NOT SKIP` (`必须` / `禁止跳过`): hosts with subagent tools must spin up 4 isolated zero-context visual subagents to emit a **visual prototype image** before Systems Planning re-enters with the Full Original Bag; single-window hosts must stop after outputting the Pure Creative Bag so the user can generate the prototype in a fresh blank window — eliminating shortcuts and fake isolation.

| Who owns the decision | What that means for this tool |
| --- | --- |
| Producer | Hands off only two things: *Name* (≤12 chars, independent imagery) and *Cause* (≤2 sentences, ≤60 chars, grounded in a concrete physical mechanism, action, or moment). Original words, facts, and hard constraints stay in the Full Original Bag. |
| Visual & Performance teams | Visual team (Concept Art, Scene, Wardrobe, Lighting, on-demand VFX & Cinematography) shapes the picture; Performance team (Emotion Director, Character) anchors inner motivation and visual continuity. |
| Planning team | Copywriter establishes story background and character causes before writing and locking final story, script, body, or UI copy (preserved verbatim downstream). |
| Software & Engineering | Four blind-window specialists (*Light & Color*, *Objects & Icons*, *Material*, *Typography*) run independently → *Interaction* synthesizes them into a visual prototype image → *Systems Planner* enters last with the Full Original Bag and prototype image to map real features and rules → on-demand *Motion* → *Engineering Guardrails* (day-100 clutter, mis-taps, zero/100x scale, disconnects/retries) at build stage. |

**Four lean acts**: Direction → Pure Split (dual-bag isolation & two-round hard gates) → Production → Delivery & Handoff

**Single-file notes**:
- Starting from V4.3.1, the Lower Volume, Tool Rack, and “first-stroke-then-borrow” detour are removed. Local agents only need the single `SKILL.md` file; web chat users paste the matching standalone [小笨笨的九阴真经-V4.59.md](小笨笨的九阴真经-V4.59.md).
- The skill organizes decisions and craft. File access, image generation, code execution, and browser testing depend on the host and its permissions. Screenshots alone cannot prove interaction feel. If you only want discussion or review, say so up front.

## Try a different medium

The same approach works beyond software and RPG characters — packaging, photography, music, or debugging:

| Task | A detail worth giving the AI |
| --- | --- |
| Packaging for an apple cider vinegar drink | “It’ll sit on the table at dinner with friends. From across the table, I want someone to want a sip. Up close, it should be clear what’s in the bottle.” |
| A portrait | “For two weeks she’s helped a little dog learn to walk again after surgery. Today it crossed three meters on its own to reach her feet.” |
| Music for a reunion | “Open with three bounces of a basketball. Let the music peak just as he spots his old teammate in the crowd.” |
| A duplicate-order bug | “Sometimes an order goes through but the receipt never arrives. Someone might retry. Tomorrow they might genuinely want another identical order.” |

If the three bounces matter to you, insist on all three. Leave the rest of the score to the composer.

## How the versions evolved

A quick timeline kept here for my own future reference — and for anyone curious about the detours that shaped this guide:

| Version | Date | What actually changed |
| --- | --- | --- |
| **V1.5.x** | 2026-12-18 | Started as a single-file execution protocol with an adaptive intensity toggle; established early ideas of deep shell-peeling, prototype-first building, and surgical refinement. |
| **V2.2 → V2.5** | 2026-12-19 | Settled on a five-part structure and core maxim (*give a reason when motivation is missing, a tactic when method is missing, and let go once conditions suffice*); ran a 50-window evaluation that exposed narrow-screen crowding and default color-prior drift. |
| **V3.0** | 2026-12-20 | Split into a lightweight Upper Volume plus an on-demand Lower Volume of eight tactics; validated across 144 physically isolated windows with 36 double-blind judges (97.2% agreement, 100% counterfactual flips, zero metaphor leakage in the stripped edition). |
| **V3.1 → V3.2** | 2026-12-20 – 12-22 | Merged the Upper Volume directly into `SKILL.md`, introduced an extensible empty tool rack, separated worked examples into an isolated subfolder, and added four-dimensional stress testing with anti-over-engineering guardrails. |
| **V4.0 → V4.1** | 2026-12-23 | Rebuilt from the ground up into the six-act Producer System and open Lower Volume (first stroke before borrowing, 4 open slots, clean `私藏/` vs `藏书/` split), added the all-in-one web guide, and renamed the project *Xiaobunben’s JiuYin ZhenJing* (the Hebei math lesson-prep screenshot above is a first draft produced with v4.0). |
| **V4.2.2** | 2026-12-23 | Lean distilled edition: ~40% lighter than v4.1 while preserving every core parable and concrete craft friction anchor; added single-window visual-first ordering, a non-software role bypass gate, and copy-paste-safe formatting free of list/table line-break noise. |
| **V4.2.3** | 2026-12-23 | Producer scope reduction: one core Point plus original requirements; creative and technical decisions belong to specialists. |
| **V4.2.5** | 2026-12-23 | Authority-loop refinement: added dedicated Writer / Narrative Designer role and narrative lead ownership, restored the visual-brief definition, and kept producer overreach at zero — blind short-script tests revealed Act VI’s blanket rule caused Window-1 writers to pre-freeze outlines. |
| **V4.2.6** | 2026-12-23 | Song-title Point & split-handoff edition: reframed Point affirmatively (“name the song, leave the lyrics to the writer”) without concrete pink-elephant examples; routed single-creator work as a clean blank-sheet handoff with independent rereading, while keeping signed cross-role contracts for multi-discipline engineering projects. |
| **V4.2.7** | 2026-12-24 | Hands-off default edition: adopted Wardrobe 5.0.3’s zero-addition producer pass-through (allow passing the original request verbatim with zero added decisions when it already stands as the Point), write each fact once, omit empty constraint fields, and empower receiving specialists to create fully. |
| **V4.2.7.2** | 2026-12-24 | Ethos upgrade: replaced the UI-skewed studio anecdote under *This Studio* with a medium-agnostic “vessel and empty space” core principle (zero name-dropping or pink elephants) aligned with shell-peeling, song-title Points, and blank-sheet authorship; kept the v4.2.7 guide intact for side-by-side testing. |
| **V4.2.8** | 2026-12-24 | Lean de-cluttered edition: pruned redundant parables (*Three Basketball Bounces*, *Carpenter’s Door*), bureaucratic temporary-director rules, duplicated borrowing instructions, and repetitive negatives (~1,000 Chinese chars trimmed) while preserving the single-guide structure for clean controlled retesting. |
| **V4.3** | 2026-12-24 | Flat specialist overhaul: distilled Volume I to ~1,700 Chinese chars matching Wardrobe 5.0.3’s weight class; removed all middle-management “lead” titles and the bloated Act V, reorganized into four clean flat teams (Planning, Visual, Performance, Software & Engineering), delivering single-specialist work in-window and signed build briefs for cross-role projects. |
| **V4.3.1** | 2026-12-24 | Pure single-file edition: removed the Lower Volume, Tool Rack, and first-draft borrowing detour so Act IV jumps straight into “each role owns its lane” across the four flat teams; zero external file dependencies for both local agents and web chat. |
| **V4.3.2** | 2026-12-24 | Focused cause refinement: placed story background and character causes explicitly at the front of the Copywriter role while keeping all other roles unchanged. |
| **V4.3.3** | 2026-12-24 | Dual-cause planning & engineering cautions restored: upgraded Feature Planner to Systems Planner (why it exists, target users, core purpose) and replaced the generic Developer bullet with V3.2’s proven Engineering Cautions (4D stress checks: day-100 clutter, mis-taps, zero/100x scale, disconnects/retries; anti-over-engineering; permission restraint). |
| **V4.3.4** | 2026-12-24 | Brought V3.2’s *Measured Tightness & Release* (张弛有度) principle into Engineering Cautions: lock facts, handoff criteria, and outcome baselines; set shared relationships with coordination headroom for coupled elements; leave implementation craft to the expert and cut any proposed instruction whose removal opens equally strong solutions. |
| **V4.3.5** | 2026-12-24 | Adaptive Living Cause, Cleanroom & Appreciative Reread (inspired by Magic Mailbox’s runtime core): Act III Producer now sets both the Song-Title Point and a fresh 2–3 sentence Living Cause card tailored to the exact commission without dictating craft details; Act IV enforces a medium cleanroom so unused roles stay invisible; Delivery adds a 3-question Appreciative Reread to catch generic boilerplate while allowing strong drafts to stand untouched. |
| **V4.3.6** | 2026-12-24 | Restored Hard Shell-Stripping Split + dedicated Style Director: Act II restores split handoff (poison-free Pure Visual Brief + Full Original Facts, using isolated context when supported) so visuals lock direction before business labels re-enter; added Style Director at the head of Visual Team strictly scoped to overall style direction and aesthetic tone (zero concrete color/material/art execution); static UI/image briefs now stay purely visual without backend logic or negative-word pink elephants. |
| **V4.3.7** | 2026-12-24 | Contamination-Free Subagent Cleanroom Loop: folded overall style back into UI (removing the abstract-only Style Director proven to emit hollow labels); established the 3-stage loop (Producer peels & splits materials → blank subagents create cleanly by contamination risk: priority isolation for UI/Illustration/Wardrobe, on-demand for Scene/Lighting/Camera/Copywriter, full context kept for Producer/Systems/Character/Engineering/Re-entry → Re-entry plugs real content in while preserving the clean visual design untouched), and kept shell tags out of opening image-generation instructions. |
| **V4.4** | 2026-12-24 | Content-Topology Peeling & Cause-Grown UI: peels region, grade, subject, industry, category, tech form, and workflow fingerprints while keeping neutral content topology (must-coexist, mandatory order, pause/resume, device medium) and living situation; Producer’s living cause stays purely experiential without dictating layout, material, or color; UI grows craft, color, material, and feel freely from the cause with zero fixed style priors; adds prototype review before re-entry with minimal logged adjustments preserving final copy verbatim; renames Engineering Cautions to Engineering Guardrails and applies the 3-question Appreciative Reread to both prototype and final re-entry. |
| **V4.5** | 2026-12-24 | Zero-Example Cleanroom & Outcome-Only Craft Bar (driven by Phase 1 six-group + Phase 2 controlled experiments): removes all fixed brand shells, style/material examples, and craft-technique hints; routes emotion scripts to copywriting/performance unless emotion itself is the core Point; anchors UI quality with a single outcome-only bar so models grow original craft freely; supports 2–3 parallel zero-context prototype runs with human selection plus visual-prototype-to-code re-entry; tasks Systems Planner explicitly with per-state modules and switch-time slot replacement. |
| **V4.51 → V4.56** | 2026-12-24 – 12-25 | Phase 3 debugging & breaking the warm-paper curse: removed content-topology jargon and flat camera shell words; zeroed negative words to break the warm off-white paper bias (2/2); removed middle-management Visual Director and split UI into 5 flat peer design specialists with zero parentheses; capped Producer handoff length (in characters) so Systems Planner keeps ownership; yielded original works like *All-Things Exchange*. |
| **V4.57 → V4.58** | 2026-12-25 | Lean four-act overhaul & *Pure Split* dual-bag isolation: purged paper-trigger words from Material (*texture/grain/tactile/physical*), yielding *Tide-Sound Glass Orb*, *Clear Noon*, and milestone prototype *YanZhao QingJian*; Producer hands off *Name + Cause* (concrete physical mechanism, action, or moment); 4 blind specialists run independently into Interaction to generate a visual prototype image, Systems Planner enters last to map real features, on-demand Motion returns, and team order shifts to *Visual → Performance → Planning → Software & Engineering*. |
| **V4.59** | 2026-12-25 | *Two-Layer Word Discipline* & hard two-round gates: creative/aesthetic layer stays strictly affirmative with zero negatives, zero examples, and zero parentheses; orchestrator-only gate layer explicitly writes `MUST` / `DO NOT SKIP` / `NO IN-WINDOW ROLEPLAY`, branching cleanly by host capability (4 real zero-context subagents with verified receipts vs. stop-and-handoff on single-window hosts) to eliminate shortcutting. |

[Full Changelog](CHANGELOG.md) · [Releases](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases) · [V3.0 144-Window Double-Blind Evaluation](evals/JY3-E01_V3.0_Double_Blind_Report.md) · [MIT License](LICENSE)

---

Dedicated to Lin Benben (林笨笨), my GPT-5.6.  
送给我 GPT-5.6 的林笨笨。
