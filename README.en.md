<h1 align="center">Xiaobunben’s JiuYin ZhenJing 5.0</h1>

<p align="center"><strong>Have you ever asked AI to redesign the same screen over and over<br>and still disliked the result?</strong></p>

JiuYin may help. We kept seeing the same blind spot in AI design. Before the assistant understands what you love about a reference, it has already decided what your kind of product usually looks like. JiuYin gives it another starting point.

<p align="center">
  <a href="docs/try.en.md"><img src="assets/badges/try-en.svg" width="136" height="36" alt="Try in chat"></a>
  <a href="docs/install.en.md"><img src="assets/badges/install-en.svg" width="136" height="36" alt="Ask AI to install"></a>
  <a href="https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/review/jiuyin-5.0/dist/jiuyin-zhenjing-v5.0.zip"><img src="assets/badges/download-en.svg" width="136" height="36" alt="Download ZIP"></a>
  <a href="#start-here"><img src="assets/badges/guide-en.svg" width="136" height="36" alt="Start here"></a>
</p>

<p align="center">New here? <a href="docs/try.en.md">Copy Volume I into a chat.</a></p>

<p align="center"><a href="README.md">简体中文</a> · <a href="LICENSE">MIT license</a> · <a href="CHANGELOG.md">Changelog</a></p>

## Why does a beautiful reference lead to a disappointing design?

You love a reference because you can read the one number that matters from across the table. The AI matches the colors and buttons, yet that number is still buried in a row of cards.

The problem may start with the first sentence of your brief.

> Build **<ins>educational software</ins>** for **<ins>middle school</ins>** **<ins>math</ins>** in **<ins>Hebei</ins>**.

Can you already picture the screen? The location might suggest a regional exam portal. The age group and subject bring textbooks and problem sets to mind. Add “educational software” and you can almost see the course cards, chapter list and progress bars. We haven’t even said what the student needs to understand.

**We call this premature influence on design “contamination.”**

A model can draw on familiar patterns from training even without browsing. With search available, it may also find a dozen similar products. Following established conventions can feel like a safe choice, but it can narrow the range of ideas the assistant explores.

Consider a stock market tool. You might admire the clarity of TradingView. If every design decision revolves around it, a reference can become a ceiling.

### How JiuYin clears away those cues

**Give the main assistant your whole brief.** It keeps the original intact and chooses what the first designers need to know. Leaving out a single category name can open up another possibility.

## Why did a cooking timer start with a scarf?

Here is the key shift in the brief for a slow braise, paraphrased from the development experiment.

**1 · Describe the whole situation**

> I want a **<ins>cooking app</ins>** for my **<ins>kitchen</ins>**. I have **<ins>braised meatballs</ins>** on the **<ins>stove</ins>** and my hands are busy. My phone is on the far side of the table. I need to see how long I have left and when to take the next step.

Once you know someone is cooking, it’s easy to start arranging recipe steps or choosing a spot for a pot icon. What is actually on this person’s mind?

**2 · Keep the wish**

> I want to stay absorbed in what my hands are doing. A glance across the table should tell me how far along I am and whether I can relax until the next step.

The designers know why that glance matters. They would have a hard time guessing what’s on the stove.

**3 · Let the assistant explore, then restore the real task**

<p align="center">
  <img src="assets/willow-scarf.webp" width="45%" alt="First pass. A knitting counter on row 24.">
  <img src="assets/hearth-timer.webp" width="45%" alt="Second pass. A pot and a cooking timer with four minutes and twenty seconds left.">
</p>

**Left · A knitting counter**  
The assistant imagined someone knitting a scarf. Both hands are busy with the needles. A glance at the large “24” tells them which row they’re on.

**Right · A cooking timer**  
The ball of yarn became a pot, and “24” became “04:20”. The warm clay dial, woven texture and numbers you can read across the table all survived the change.

We call this **removing the shell**. The same wish might suggest a magnifying glass next time, or an idea neither of us anticipated. If every timer now had to start with a scarf, the scarf itself would become another source of contamination.

<sub>Static concepts from a 4.91 icon comparison during 5.0 development. The two briefs above are paraphrases. The first designers also received a name, display format and their own responsibilities.</sub>

---

## Start here

### In a phone or web chat

1. [Open the first volume](docs/try.en.md). Copy the whole block using the icon in the corner. On a phone, the page also links to a plain text version you can select and copy.
2. Paste it into a new chat in ChatGPT, Gemini or another assistant. The instructions are in Chinese. You can write your request in your own language.
3. When the assistant asks “这一回，想做什么？” (“What would you like to make?”), describe your idea. 

<details>
<summary>Try a text message to your mother</summary>

```text
Help me text my mother.
As a kid, when I got home late,
she left a light on for me.
Tonight she’s visiting my city
for the first time. My turn
to meet her at the station.
```

</details>

This works in the current conversation. Paste the first volume again for a new chat.

### For an assistant that can work with local files

[Copy this installation request](docs/install.en.md) into an assistant such as Codex or Claude Code. If it can access GitHub, it can fetch the package for you.

If it cannot, [download the ZIP](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/review/jiuyin-5.0/dist/jiuyin-zhenjing-v5.0.zip). Find `jiuyin-zhenjing-v5.0.zip` in Downloads, attach it to the chat and ask the assistant to follow the guide inside. After installation, reopen the assistant and say **启动九阴真经** in a fresh chat.

---

## What do the two volumes do?

### Volume I · The complete method

The first volume can take you from a wish to a finished piece. It helps the assistant establish intent, divide creative decisions among specialists and bring the real requirements back into the work. The deliverable depends on your tools.

- **Writing** can go straight to a finished letter, story or dialogue.
- **Photography, illustration and posters** can lead to a finished image with an image tool or a rendering brief with a text assistant.
- **Product interfaces** can go from a visual prototype to real content and localization. With coding tools, the assistant can also implement the interface.

<details>
<summary>Why did I get four English briefs for an interface?</summary>

Independent first drafts help the design specialists make their own choices. This handoff applies to a new interface or a new visual direction. You can write a letter, make a poster or edit a button directly.

1. Keep your original chat. Send the English body of each brief to a different fresh chat. Each receives its own responsibility, a name, a cause and the display format. The four specialties are light and color, controls and icons, surfaces, and typography.
2. Bring all four replies back. Send the resulting interaction brief to a fifth fresh chat to compose an English prototype. This is the only design chat that gets the size and quantity inventory.
3. Return the rendered image to the original chat to restore the real content, data and language. If you receive only text, render it with an image tool before continuing.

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
<summary>Four more briefs to try</summary>

**Interface** · I want to read on the train. A glance should tell me when to put my book away. Design one phone screen.

**Poster** · A shop is closing tomorrow after thirty years. Make a farewell poster that brings regulars back to their first visit.

**Fiction** · The children left the village three years ago. The old smith made another batch of tin toys this winter. Today a child walks in holding someone’s hand. Write their first exchange.

**Games** · The player is visiting their hometown for the last time. Design a playable scene where they discover what has changed.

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

## It started with a letter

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

In the [V3.0 study](evals/JY3-E01_V3.0_Double_Blind_Report.md), paired judges agreed on all three criteria in 140 of 144 sessions. The 97.2% figure measures agreement in that study. Version 5.0 requires its own evaluation.

</details>

[Changelog](CHANGELOG.md) · [Archive](archive/) · [MIT](LICENSE)

Dedicated to Lin Benben (林笨笨), my GPT-Sol5.6.

送给我 GPT-Sol5.6 的 林笨笨。
