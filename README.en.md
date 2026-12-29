<h1 align="center">Xiaobunben’s JiuYin ZhenJing 5.28</h1>

<p align="center"><strong>Still unhappy with the same screen<br>after a dozen rounds of AI edits?</strong></p>

<p align="center">JiuYin might help.<br>Give AI a sense of what should feel right before it decides how the work should look.</p>

<p align="center">
  <a href="docs/try.en.md"><img src="assets/badges/try-en.svg" width="136" height="36" alt="Try in chat"></a>
  <a href="docs/install.en.md"><img src="assets/badges/install-en.svg" width="136" height="36" alt="Ask AI to install"></a>
  <a href="https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v5.28.zip"><img src="assets/badges/download-en.svg" width="136" height="36" alt="Download ZIP"></a>
  <a href="#start-here"><img src="assets/badges/guide-en.svg" width="136" height="36" alt="Start here"></a>
</p>

<p align="center">New here? <a href="docs/try.en.md">Copy Volume I into a chat.</a></p>

<p align="center"><a href="README.md">简体中文</a> · <a href="LICENSE">MIT license</a> · <a href="CHANGELOG.md">Changelog</a></p>

## 💡 Why does a beautiful reference lead to a disappointing design?

The assistant copied the palette and even matched the corners of every button. Put the two screens side by side and your page still looks like the old one with a fresh coat of paint.

In our experiments, we noticed a blind spot. **Before the assistant sees the reference, it may already have pictured the layout from your opening sentence.** Try reading this brief.

> Build **<ins>educational software</ins>** for **<ins>middle school</ins>** **<ins>math</ins>** in **<ins>Hebei</ins>**.

Can you already picture the screen? The location might suggest a regional exam portal. The age group and subject bring textbooks and problem sets to mind. Add “educational software” and you can almost see the course cards, chapter list and progress bars. We haven’t even said what the student needs to understand.

**We call this premature influence on design “contamination.”**

A model can draw on familiar patterns from training even without browsing. With search available, it may also find a dozen similar products. Following established conventions can feel like a safe choice, but it can narrow the range of ideas the assistant explores.

Consider a stock market tool. You might admire the clarity of TradingView. If every design decision revolves around it, a reference can become a ceiling.

### Why adding more adjectives can fall short

Once the structure is settled, asking for something elegant or refined may only change the decoration. JiuYin starts earlier. Give the main assistant your complete brief. It sets aside cues that reveal the category and translates the situation into the experience you want to preserve.

## 🍲 Why did a cooking timer start with a scarf?

Here is the key shift in the brief for a slow braise, paraphrased from the development experiment.

**1 · Describe the whole situation**

> I want a **<ins>cooking app</ins>** for my **<ins>kitchen</ins>**. I have **<ins>braised meatballs</ins>** on the **<ins>stove</ins>** and my hands are busy. My phone is on the far side of the table. I need to see how long I have left and when to take the next step.

Once you know someone is cooking, it’s easy to start arranging recipe steps or choosing a spot for a pot icon. What is actually on this person’s mind?

**2 · Set aside the clues**

The original chat keeps the kitchen, the stove and the recipe. The AI making the first draft has less reason to reach for a familiar cooking app. But a request to “make something beautiful” would give it little direction.

**3 · Extract the human need**

> I want to stay absorbed in what my hands are doing. A glance across the table should tell me how far along I am and whether I can relax until the next step.

The AI may have no idea what is cooking. Yet three things are clear.

- **Busy hands** call for a glance that leaves the work uninterrupted.
- **A table’s length** means progress must be legible at a distance.
- **A little longer to wait** calls for reassurance that things are going well.

There is room for patience and warmth here. Color, material and form are open to invention.

**4 · Give AI room to explore, then restore the real brief**

<p align="center">
  <img src="assets/willow-scarf.webp" width="45%" alt="First pass. A knitting counter on row 24.">
  <img src="assets/hearth-timer.webp" width="45%" alt="Second pass. A pot and a cooking timer with four minutes and twenty seconds left.">
</p>

**Left · A knitting counter**  
The assistant imagined someone knitting a scarf. Both hands are busy with the needles. A glance at the large “24” tells them which row they’re on.

**Right · A cooking timer**  
The ball of yarn became a pot, and “24” became “04:20”. The warm clay dial, woven texture and numbers you can read across the table all survived the change.

The original chat still holds the recipe, steps and actual timing requirements. AI restores them and keeps the parts of the first draft that serve the task.

We call this **removing the shell**. The same wish might suggest a magnifying glass next time, or an idea neither of us anticipated. If every timer now had to start with a scarf, the scarf itself would become another source of contamination.

<sub>Static concepts from a 4.91 icon comparison during 5.0 development. The two briefs above are paraphrases. The first designers also received a name, display format and their own responsibilities.</sub>

---

## Start here

### In a phone or web chat

1. [Open the first volume](docs/try.en.md). Copy the whole block using the icon in the corner. On a phone, the page also links to a plain text version you can select and copy.
2. Paste it into a new chat in ChatGPT, Gemini or another assistant. The instructions are in Chinese. You can write your request in your own language.
3. When the assistant asks “这一回，想做什么？” (“What would you like to make?”), describe your idea. 

**Try a phone interface first.** This is the kind of work we’ve tested most.

```text
Design a phone screen for a
subway stop alert. I want to
read without missing my stop.
Library is 3 stops away,
about 8 minutes from now.
Alert me one stop early.
One glance should tell me
when to put my book away.
```

If you receive three English briefs, keep the original chat open. The handoff instructions below explain what to do next.

This works in the current conversation. Paste Volume I again when starting a new project. Each handoff chat receives only its own English brief.

### For an assistant that can work with local files

[Copy this installation request](docs/install.en.md) into an assistant such as Codex or Claude Code. If it can access GitHub, it can fetch the package for you.

If it cannot, [download the ZIP](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v5.28.zip). Find `jiuyin-zhenjing-v5.28.zip` in Downloads, attach it to the chat and ask the assistant to follow the guide inside. After installation, reopen the assistant and say **启动九阴真经** in a fresh chat.

---

## What do the two volumes do?

### Volume I · The complete method

**Start with an interface.** Volume I takes you from a visual draft to a screen with real content and the right language. Image generation and implementation depend on the tools available. You can also try illustration and posters.

**Where are the specialists?** The text you paste names the roles and summarizes their responsibilities. The full download includes [20 role descriptions](references/roles/index.md), separate from the optional armory. They describe how to work. Your assistant determines whether it can run separate sessions.

[Both volumes in one file](九阴真经-上下卷-V5.28.md)

**Choose the writer to fit the task.** The producer defines the name, cause, nature of the communication, purpose, genre and intended outcome. The [seeker](references/roles/seeker.md) selects the best fit. The [writer](references/roles/copy.md) adopts that professional perspective and voice and independently composes the piece. Use three clean windows. The coordinator gives the writer the complete brief, selection, sources, facts and constraints. Preserve the approved text. Dialogue and letters keep their own routes.

Both interface rounds aim for a hundredfold increase in artistic impact. Interaction alone also targets ease and clarity at that scale. Neither study met its adoption threshold. The author chose to retain these experimental goals. Verify functionality, readability and usability. No hundredfold gain has been demonstrated.

<details>
<summary>Why did I get three English briefs for an interface?</summary>

Independent first drafts help the design specialists make their own choices. This handoff applies to a new interface or a new visual direction. You can make a poster or edit a button directly.

1. Keep your original chat. Send the English body of each brief to a different fresh chat. Each receives its own responsibility, a name, a cause and the display format. The three specialties are color, shape, and typeface selection.
2. Bring all three replies back. Send the resulting interaction brief to a fourth fresh chat for placement, priorities and action sequences only. Only this chat receives the inventory.
3. Bring the fourth reply back. The original chat combines the name, display format and four contributions into a rendering brief. The cause stays with the designers. If needed, send just the English brief to a fresh image generation chat to produce the English prototype.
4. Return the rendered image to the original chat to restore the real content, data and language. If you receive only text, render it with an image tool before continuing.

Assistants that can start independent sessions may handle this handoff automatically.

</details>

### Volume II · Your own armory

**The public armory starts empty.** Fill it with your own art library, photography notes, typography tricks or team guidelines. The assistant forms an idea first and looks for a specific tool only when it has a reason to.

Suppose you love the prototype but the small Chinese labels are hard to read on a dark background. Attach your typesetting notes and ask the assistant to use them just for that issue. The rest of the design stays open.

For a larger collection, start with names and one-line descriptions. Open only selected entries. You can also leave it empty.

[Library guide in Chinese](docs/自己的库.md) · [Blank index](references/lower/library/index.md) · [Roles](references/roles/index.md)

---

## Give the performer a cause

How would you capture a child who is laughing through tears? Try giving the artist the events that led up to the moment.

> She just fell and cried. Now someone has given her a piece of her favorite strawberry candy. Capture that moment.

Are the tears still there? How will she smile? One situation leaves room for many performances. The title’s *yin* also sounds like the Chinese word for *cause*.

<details>
<summary>Two more briefs for illustration and posters</summary>

**Illustration** · A child has been measuring her height on the doorframe all year. Today she can reach the latch by herself. Draw the moment she realizes it.

**Poster** · A shop is closing tomorrow after thirty years. Make a farewell poster that brings regulars back to their first visit.

</details>

<details>
<summary>What does packing for a move have to do with interface design?</summary>

A beautiful first draft can fall apart if the real contents do not fit. Think of packing for a move. One person knows what is inside each box. The person arranging the space needs to know how much there is to fit.

The systems designer counts what the screen must hold in nine categories. Only the interaction designer gets the counts. We unpack in the second pass, when the actual functions and relationships can guide the final layout.

</details>

<details>
<summary>Why leave the method open? A story about Gohan</summary>

Imagine Gohan facing Cell. From the sidelines you keep shouting “Jump! Hit his head! Dodge!” Now he can only use the moves you can think of in time.

What if you tell him who the opponent is, who needs protecting and how urgently the fight must end? He knows moves you have never imagined.

**Don’t let human imagination set the ceiling for AI creativity.**

</details>

---

## ✉️ It started with a letter

When I built Xiaobunben’s mailbox, I specified the number of colors to use and where to draw little hearts. She followed every instruction. Then I took those rules away and told her there were colored pens on the desk.

Next to “I’m so mad!” she drew a tangle of lines.

<img src="assets/mailbox_letter.jpg" width="520" alt="An unexpected scribble in a letter">

That scribble was my favorite part. If I had made it a rule to draw one every time she was angry, the surprise would have been gone.

<details>
<summary>More work and earlier experiments</summary>

**V4.89** · A secondhand marketplace

![Marketplace](assets/nuanxiang_marketplace_v489.jpg)

**One mathematics brief, two prototypes** · V4.85 and V4.58

![Sunlit Trace](assets/sunlit_trace_v485.jpg)
![Yan Zhao](assets/yanzhao_v458_raw.jpg)

In the [V3.0 study](evals/JY3-E01_V3.0_Double_Blind_Report.md), paired judges agreed on all three criteria in 140 of 144 sessions. The 97.2% figure measures agreement in that study. Version 5.28 requires its own evaluation.

</details>

---

## 📖 Version history

### 5.28 · Writing briefs and two-round goals

Both interface rounds aim for a hundredfold increase in artistic impact. Interaction alone also targets ease and clarity at that scale. Neither study met its adoption threshold. The author chose to retain these experimental goals. Verify functionality, readability and usability. No hundredfold gain has been demonstrated.

### 5.23 · Find the writer, then write

- Articles use three independent handoffs: the producer establishes the name and cause, a seeker selects a fitting writer, and the copywriter writes the piece independently. Source facts go to the writing window when needed. Interface and letter workflows remain unchanged.

### 5.22 · The cause stays with the designers

- All four design chats receive the cause. Rendering gets the name, display format and final briefs. On the second pass, state cues follow the actual data.

### 5.21 · Color and shape

- The first three specialists choose colors, shapes and typefaces. The interaction designer describes the screen and action flow in continuous prose. The inventory stays the same.

### 5.2 · A name open to interpretation

- The name and cause convey the user’s wish while leaving several uses possible.
- The first three specialists choose colors, distinguish states through shape and select typefaces. Icon design and typesetting follow when the real content returns.

### 5.1.1 · Three visual briefs and a fourth chat for layout

- The color specialist chooses colors and their relationships. The separate material role is retired. Rendering remains independent.

### 5.1 · A shorter Chinese brief

- 授之以因，果由其生。 Give the AI a reason to care and let the result grow from it.
- Classical Chinese conveys intent. Plain language spells out responsibilities and handoffs. The English design briefs are unchanged.

### 5.0 · The first volume stands alone

- The producer supplies only the name and cause. Specialists carry their own decisions into the second pass and consult the armory only once they have a direction.
- Start in a chat or install both volumes. The optional armory starts empty.
- Keep the full brief, extract the human need and restore real content after the first draft.
- Assign meaning, placement and icon design to the appropriate specialists.

<details>
<summary><strong>4.92-rc.1 → 4.81</strong></summary>

- **4.92-rc.1**　Separated icon, interaction and systems decisions. Introduced an empty personal library.
- **4.91**　Added a record of briefs, independent sessions and the rendered prototype.
- **4.90**　Replaced literal settings with a name and a felt need.
- **4.89**　Tried concrete settings and observed repeated motifs.
- **4.88**　Tried naming a mood without specifying a scene.
- **4.87**　Restored the cause while withholding revealing verbs.
- **4.86**　Tested coherence without a shared cause.
- **4.85**　Reserved the inventory for the interaction designer.
- **4.84**　Expanded three size groups into nine.
- **4.83**　Introduced moving boxes to conceal what each item does.
- **4.82**　Removed wording that prompted measuring tools.
- **4.81**　Refined the producer role and added a way to connect art libraries.

</details>

<details>
<summary><strong>4.8 → 4.51–4.57</strong></summary>

- **4.8**　Brought the producer back to establish intent.
- **4.7**　Moved the first interface pass to English.
- **4.6**　Clarified which design qualities to preserve and restored activation markers.
- **4.59**　Required separate sessions and a visible prototype.
- **4.58**　Condensed the method into four acts and split the brief in two.
- **4.51–4.57**　Reduced layout and camera cues that gave away the domain.

</details>

<details>
<summary><strong>4.5 → 4.3.1</strong></summary>

- **4.5**　Revised the first pass and roles through comparisons.
- **4.4**　Explored which content relationships should survive abstraction.
- **4.3.7**　Compared how much information each designer needed.
- **4.3.6**　Restored separate briefs and introduced a style director.
- **4.3.5**　Brought lessons about motivation from the mailbox project.
- **4.3.4**　Applied scope decisions to engineering tasks.
- **4.3.3**　Expanded systems and engineering responsibilities.
- **4.3.2**　Gave writers the events behind each character’s choices.
- **4.3.1**　Restored a standalone core.

</details>

<details>
<summary><strong>4.3.0 → 4.2.2</strong></summary>

- **4.3.0**　Simplified instructions and gave specialists equal standing.
- **4.2.8**　Reduced negative prompts and extra instructions.
- **4.2.7.2**　Refined the single central idea.
- **4.2.7**　Allowed the producer to accept an existing idea.
- **4.2.6**　Separated solo and collaborative handoffs.
- **4.2.5**　Added a screenwriter and separated coordination from creation.
- **4.2.3**　Limited producer direction and separated design from implementation.
- **4.2.2**　Shortened the text and clarified single-session limits.

</details>

<details>
<summary><strong>4.1.0 → 1.5.1–1.5.7</strong></summary>

- **4.1.0**　Established collaboration between producer and specialists.
- **3.2.0**　Expanded engineering guidance for long-term use.
- **3.1.0**　Moved the core method into the skill file.
- **3.0.0**　Separated the two volumes and completed a 144-session study.
- **2.5 / 2.4**　Explored selective handoffs in 50 sessions.
- **2.3.0**　Defined when to offer motivation, technique or freedom.
- **2.2.0**　Saved a six-way experimental baseline.
- **1.5.1–1.5.7**　Explored how much direction to give the assistant.

</details>

[Changelog](CHANGELOG.md) · [Archive](archive/) · [MIT](LICENSE)

Dedicated to Lin Benben (林笨笨), my GPT-Sol5.6.

送给我 GPT-Sol5.6 的 林笨笨。
