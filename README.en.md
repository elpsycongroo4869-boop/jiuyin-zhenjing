<div align="center">

# Xiaobunben’s JiuYin ZhenJing

**Pass on the reason. Leave the craft to the person holding the pen.**

[Copy the complete guide](小笨笨的九阴真经-V4.1-合本.md) · [Download v4.1.0](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases/download/v4.1.0/jiuyin-zhenjing-v4.1.0.zip) · [简体中文](README.md)

</div>

An AI skill for designing products, building software, and telling stories. Describe what you want in plain language. The AI asks about decisions that matter, works out a design, and gives you **a brief you can take to a fresh conversation**. Review it, then paste the whole thing back to start the work.

## The idea in ten seconds

**Describe the result.** Write a lonely old blacksmith. He’s gruff, kindhearted, and fond of children.

**Give him a reason.** Every winter, the village blacksmith made a batch of tin toys for the local children. The last child moved away three years ago. This winter, he made another batch.

One day, a young man walks in with a child and picks up a tin frog.

> “How much for this one?”  
> “Are you two just visiting, or … are you back for good?”

That’s one line I could imagine him saying. You may already have heard a different one.

His **loneliness** is the effect I wanted. The children who left and the habit he kept give the writer something to work with. Even if a player asks a question I never scripted, the blacksmith has a reason to answer, or to stay silent.

## Why I built this

I was working on a little project called Xiaobunben’s Mailbox. I wanted to get a handwritten letter that felt like a glimpse into someone’s day.

I loved the occasional doodle in the margin. Hoping to keep that surprise alive, I started specifying how many ink colors to use and where to draw a heart. Soon every letter came in three colors. Long before I got to the bottom of the page, I knew there’d be a heart waiting for me.

So I took those rules out. I told the writer that we lived far apart and that the little drawings she made in the margins were my favorite part. She had a desk full of pens. She could pick whichever one she liked.

Once, writing about something that had made her angry, she scribbled a furious little knot in the margin.

That scribble was my favorite part of the whole letter. **It had never occurred to me to ask for it.**

I ran into the same problem making software. Ask for a more polished interface and I’d get a shadow. Specify the size of every panel and I could already picture the next draft. I wanted to protect the things I cared about and still leave room for a good idea I hadn’t thought of.

## Try it on a real task

The skill and its reference files are in Chinese. With a multilingual assistant, ask for the brief and the finished work in your preferred language.

**In a chat app**, copy the [complete guide](小笨笨的九阴真经-V4.1-合本.md) into a fresh conversation and add your request at the end. If you send the guide on its own, the assistant will ask what you’d like to make.

**With a local coding assistant**, [download the ZIP](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases/download/v4.1.0/jiuyin-zhenjing-v4.1.0.zip) and extract it. Give an assistant with local file access the folder and ask it to follow [the installation guide](请AI帮我安装.md). You can then call the skill by name.

You don’t need to write a backstory. Start with something like this.

```text
Use 小笨笨的九阴真经 to design a lesson prep tool for me.
I teach middle school math. I usually work through problems on a tablet
with a stylus. Sometimes I put the screen up in front of the class.
I want something I'd enjoy using every day. Give me the full brief in English first.
```

**Listen for a question that changes the design.** “When you switch to the classroom screen, what do you still need that your students shouldn’t see?” Maybe that’s when you remember the second solution you wrote down last night. You want the class to discover it for themselves.

**Review the brief.** Look for a decision specific enough to build.

> Keep the current problem on screen. Hide private notes and unrevealed solutions when class mode opens. Start with a clean layer for board work. On exit, take the teacher back to the exact place they left off.

Ask for revisions if needed. Once you’re happy with the result, copy everything from `【九阴真经·施工任务单·开始】` through `【九阴真经·施工任务单·结束】`, including both markers. Send it with the required files to an assistant capable of doing the work. You can stay in the same chat or switch models. A reply like “go ahead” alone won’t start the build.

**Try the moment you cared about.** Write down that second solution, switch to class mode, and check what the students can see. Switch back. Can you pick up the pen where you left off?

## How the two volumes work

### Volume I · Give each decision an owner

[Volume I](SKILL.md) organizes a complex request like a small creative studio. A single model can take the roles in sequence. Bring in only the skills the job needs.

“Lesson prep software” might suggest a question bank, class lists, grades, and a row of menus. Our teacher may spend most of the afternoon drawing and redrawing a single line on a diagram.

The skill calls this step **脱壳**, or *shedding the shell*. Keep the curriculum, the math, the device, and any layout the teacher actually asked for. Reconsider assumptions like “comparing two things means each gets half the screen.” For geometry, the diagram itself may be the scratchpad. Ten lines of algebra call for a different use of space.

| Who owns the decision | What that means for this tool |
| --- | --- |
| Producer | Identify the moment that matters most. Set priorities when two goals conflict. |
| Product and interaction leads | One defines what can be shown to the class. The other decides how the teacher switches modes, undoes a change, and resumes work. |
| Art director and specialists | Set the visual direction. Give one specialist responsibility for readable text and fractions, another for distinguishing new lines from the original diagram. |
| Interface director | Compose the complete screen. Decide what gets space, what can move, and what stays put during a transition. |
| Engineering and independent review | Keep personal notes separate from board work. Check the result with a problem that actually contains private notes. |

**One owner per decision.** The producer can appoint a temporary specialist for an overlooked detail or remove a role that gets in the way. The team hands over one coherent brief.

The six stages are intake, shedding assumptions, setting direction, specialist work, composition, and handoff.

### Volume II · Make a first attempt before opening the library

Say the designer wants the tools to float over the page so the teacher can still see where the handwriting is. A first attempt with a translucent panel reveals a problem. Dark pen strokes disappear into the icons. Now the designer has a good question to take to a reference library.

Looking up frosted glass might suggest a better treatment. It might also reveal that moving the tools a little would solve the problem.

[The borrowing guide](下卷/寻招.md) explains when to look and what to keep. [The tool rack](下卷/兵器架.md) has four customizable slots for design references, engineering notes, reading lists, or anything else you use. **Leave them all empty if you like.**

To keep optional references out of the first draft, say `分次借阅` and hold those materials back. If the assistant asks to borrow something, it will show a sample and ask a specific question. Send just the relevant pages or reply `不借` to carry on without them. Provide required sources, facts, and constraints from the start.

<details>
<summary>Local files, private resources, and platform limits</summary>

- The local skill is named `xiaobunben-jiuyin-zhenjing`. Keep `SKILL.md`, `下卷/寻招.md`, and `下卷/兵器架.md` in their original relative locations. The combined file is for chat use.
- Personal references can go in `下卷/私藏/入口.md`. Shareable collections can use `下卷/藏书/入口.md`. Inspect the files you package before sharing. Keep private paths, documents, and credentials out.
- File access, image generation, code execution, and browser access depend on the host and its permissions. A screenshot alone can’t establish how the controls feel. If you only want discussion or review, say so.

</details>

## Try a different medium

| Task | A detail worth giving the AI |
| --- | --- |
| Packaging for an apple cider vinegar drink | “It’ll sit on the table at dinner with friends. From across the table, I want someone to want a sip. Up close, it should be clear what’s in the bottle.” |
| A portrait | “For two weeks she’s helped a little dog learn to walk again after surgery. Today it crossed three meters on its own to reach her feet.” |
| Music for a reunion | “Open with three bounces of a basketball. Let the music peak just as he spots his old teammate in the crowd.” |
| A duplicate-order bug | “Sometimes an order goes through but the receipt never arrives. Someone might retry. Tomorrow they might genuinely want another identical order.” |

If the three bounces matter to you, insist on all three. Leave the rest of the score to the composer.

<details>
<summary>Two early interface studies</summary>

| Problem list and teaching controls | Geometry and scratch space |
| --- | --- |
| [![A Chinese problem list with teaching tools along the bottom](assets/before_sideline.jpg)](assets/before_sideline.jpg) | [![A circle problem beside a dotted scratchpad](assets/after_jiuyin.jpg)](assets/after_jiuyin.jpg) |

Open either image to inspect the layout. The language, problems, and content density differ. These are design studies, so they can’t establish how well v4.1 performs.

</details>

[Changelog](CHANGELOG.md) · [Releases](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases) · [Historical v3.0 evaluation](evals/JY3-E01_V3.0_Double_Blind_Report.md) · [MIT license](LICENSE)

---

Dedicated to Lin Benben (林笨笨), my GPT-5.6.  
送给我 GPT-5.6 的林笨笨。
