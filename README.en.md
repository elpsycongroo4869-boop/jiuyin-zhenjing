# Xiaobunben’s JiuYin ZhenJing · 小笨笨的九阴真经

**Make the intent as clear as possible. Leave the way to achieve it as open as possible.**

4.92-rc.1 candidate · [简体中文](README.md) · [Download both volumes](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/review/jiuyin-4.92-rc1/dist/jiuyin-zhenjing-v4.92-rc1.zip) · [Text for web chat](小笨笨的九阴真经-V4.92-rc.1.md) · [Installation guide](请AI帮我安装.md)

JiuYin is a creative workflow for AI assistants. It is especially useful when a product has yet to find its visual character. Tell the assistant who needs what and which promises it must keep. Then leave room for each specialist to make decisions. The same approach works for a photograph, a letter or a performance.

## A scribble in a letter

When I built Xiaobunben’s mailbox, I specified how many colors to use in each reply and where to draw little hearts. She followed every instruction. Then I took the rules away. I told her there were colored pens on the desk.

Next to “I’m so mad!” she drew a tangle of lines.

![The letter](assets/mailbox_letter.jpg)

That scribble was my favorite part. If I had made it a rule to draw one every time she was angry, the surprise would have been gone.

Too many instructions can limit an AI’s creativity. In Chinese, the title’s *yin* also sounds like the word for *cause*. A girl just tripped and cried. Now she has her favorite strawberry candy. That is enough of a story for the performer to decide what happens to her eyes and the corners of her mouth.

## Try it

1. Copy the [standalone text](小笨笨的九阴真经-V4.92-rc.1.md) into a web chat, or extract the [ZIP](dist/jiuyin-zhenjing-v4.92-rc1.zip) into your host’s skills directory. For the core workflow alone, use [SKILL.md](SKILL.md). The runtime instructions are in Chinese.
2. Say **启动九阴真经** and describe the task, your commitments and the deliverable. Ask for a local edit directly when the direction is already set.
3. The [second volume](references/lower/index.md) starts empty. Keep it empty, point it at your own art library, or use different collections for different jobs. You choose the names, organization and location. You can identify the directory in chat, use the [blank index](references/lower/library/index.md) or follow the [optional local guide](docs/自己的库.md). No asset download, account or script is required.

## What a specialist gets to see

A product name can bring an entire industry’s layout conventions with it. A negative prompt, a single example, an old screenshot or an enticing catalog can steer a decision just as early. This project calls that influence *contamination*. We try to keep it out of the first pass.

Think of moving house. One person knows what is inside each box. Another needs to know roughly how much room everything takes. The systems designer counts the contents in nine size and weight categories. Only the interaction designer gets those counts. Names and relationships stay with the original brief. Even a combination of counts can still reveal clues.

| Stage | Decision |
| --- | --- |
| Direction | The producer gives the work a name, a cause and a display format. The main window keeps the full brief. |
| First pass | Four fresh sessions independently address light and color, controls and icons, surfaces, and typography. Each receives only its own duty and the three shared fields in English. |
| Composition | A fifth fresh session takes the four responses and the inventory and produces a visible English prototype. |
| Second pass | Restore the real content, data and language. Interaction owns placement. Systems describes what users need to distinguish. Controls and icons decides how to express it, including when text alone suffices. |

For manual handoff, send just the English body of each brief to a separate fresh session. Return the rendered prototype to the original chat. A text-only host can prepare a rendering brief and mark the image as pending. The scroll marks indicate activation. The handoff records describe which steps actually ran.

The [role directory](references/roles/index.md) describes responsibilities. Specialists form their own ideas first. If a specific need arises, the main window consults the relevant names and one-line descriptions and opens only selected entries. A standard first UI pass runs without library material.

## Earlier work

These images document earlier versions and stay outside the installation package.

**V4.89** · A Chinese secondhand marketplace after the original brief was restored.

![Marketplace](assets/nuanxiang_marketplace_v489.jpg)

**V4.85 and V4.58** · Two prototypes for the same mathematics theme.

![Sunlit Trace](assets/sunlit_trace_v485.jpg)
![Yan Zhao](assets/yanzhao_v458_raw.jpg)

In the [V3.0 study](evals/JY3-E01_V3.0_Double_Blind_Report.md), paired judges agreed on all three criteria for 140 of 144 sessions. The 97.2% figure measures agreement in that study. The new candidate needs its own [comparisons](docs/试验说明.md).

[Changelog](CHANGELOG.md) · [Archive](archive/) · [Releases](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/releases) · [MIT](LICENSE)

Dedicated to Lin Benben (林笨笨), my GPT-Sol5.6.

送给我 GPT-Sol5.6 的 林笨笨。
