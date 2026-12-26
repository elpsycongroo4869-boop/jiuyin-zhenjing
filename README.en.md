<h1 align="center">Xiaobunben’s JiuYin ZhenJing 5.0</h1>

<p align="center"><strong>Give AI room to surprise you with an idea that feels exactly right.</strong></p>

<p align="center">
  <a href="docs/try.en.md"><img src="assets/badges/try-en.svg" width="136" height="36" alt="Try in chat"></a>
  <a href="docs/install.en.md"><img src="assets/badges/install-en.svg" width="136" height="36" alt="Ask AI to install"></a>
  <a href="https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/review/jiuyin-5.0/dist/jiuyin-zhenjing-v5.0.zip"><img src="assets/badges/download-en.svg" width="136" height="36" alt="Download ZIP"></a>
  <a href="#start-here"><img src="assets/badges/guide-en.svg" width="136" height="36" alt="Start here"></a>
</p>

<p align="center">New here? <a href="docs/try.en.md">Copy Volume I into a chat.</a></p>

<p align="center"><a href="README.md">简体中文</a> · <a href="LICENSE">MIT license</a> · <a href="CHANGELOG.md">Changelog</a></p>

JiuYin is a creative method you can paste into an AI assistant. Use it when you know how a piece should feel but haven’t decided what it should look like. Try it with a new product, a photograph, a poster, a story or a game.

## Why does “make it feel more polished” change so little?

Ask for a cooking app. You might get a big photo of a dish, an ingredient list, recipe cards and a timer. Ask for more polish and the assistant adjusts the fonts, colors and shadows. What you wanted to change was the whole idea behind the page.

**The words “cooking app” may have made too many decisions for you.** Even without browsing the web, a model can pick up familiar patterns from its training. You described what the product does. It filled in what products like that usually look like. We call these unintended early cues *contamination*.

Give the main assistant the full brief. For the people shaping the first draft, keep the human need in view and set the product category and old layout aside. Restore the real task once the work has a character of its own.

### How did a knitting counter become a cooking timer?

We wanted a timer for a slow braise. For the first pass, we set aside the recipe and kept this wish.

> I want to stay absorbed in what my hands are doing. A glance across the table should tell me how far along I am and whether I can relax for a little longer.

<p align="center">
  <img src="assets/willow-scarf.webp" width="45%" alt="First pass. A knitting counter on row 24.">
  <img src="assets/hearth-timer.webp" width="45%" alt="Second pass. A pot and a cooking timer with four minutes and twenty seconds left.">
</p>

**First pass.** The assistant imagined someone knitting a scarf. A large “24” told them which row they were on. Nobody had mentioned knitting.

**Back in the kitchen.** The ball of yarn became a pot. Row 24 became a countdown. The warm clay dial, woven texture and numbers you can read from across the table survived the change.

<sub>Static concepts from an icon experiment during 5.0 development, using the 4.91 comparison conditions. The wish above paraphrases the original brief.</sub>

## Start here

### In a phone or web chat

1. [Open the first volume](docs/try.en.md). Copy the whole block using the icon in the corner. On a phone, the page also links to a plain text version you can select and copy.
2. Paste it into a new chat in ChatGPT, Gemini or another assistant. The instructions are in Chinese. You can write your request in your own language.
3. When the assistant asks “这一回，想做什么？” (“What would you like to make?”), describe your idea. Here is a first exercise.

```text
Help me text my mother.
As a kid, when I got home late,
she left a light on for me.
Tonight she’s visiting my city
for the first time. My turn
to meet her at the station.
```

This works in the current conversation. Paste the first volume again for a new chat.

### For an assistant that can work with local files

[Copy this installation request](docs/install.en.md) into an assistant such as Codex or Claude Code. If it can access GitHub, it can fetch the package for you.

If it cannot, [download the ZIP](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/review/jiuyin-5.0/dist/jiuyin-zhenjing-v5.0.zip). Find `jiuyin-zhenjing-v5.0.zip` in Downloads, attach it to the chat and ask the assistant to follow the guide inside. After installation, reopen the assistant and say **启动九阴真经** in a fresh chat.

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

[Gemini exercises in Chinese](docs/Gemini测试题.md) · [Study notes](docs/试验说明.md) · [Changelog](CHANGELOG.md) · [Archive](archive/) · [MIT](LICENSE)

Dedicated to Lin Benben (林笨笨), my GPT-Sol5.6.

送给我 GPT-Sol5.6 的 林笨笨。
