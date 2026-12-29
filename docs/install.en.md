# Ask an AI assistant to install JiuYin 5.28

[Both volumes in one file](../九阴真经-上下卷-V5.28.md)

**Using a phone or a chat website?** [Try the first volume in a new chat](try.en.md). No installation is required.

## If your assistant can manage files

Copy this message into a local assistant such as Google Antigravity, Codex, or Claude Code.

```text
Install JiuYin 5.28 from GitHub.
Owner elpsycongroo4869-boop
Repo jiuyin-zhenjing
Branch main

Follow 请AI帮我安装.md here.
Keep old versions and my data.
Tell me how to start.
If you cannot install it,
help me use Volume I in chat.
```

Reopen the assistant. In a fresh chat, send **启动九阴真经**. You should see “这一回，想做什么？” (“What would you like to make?”). To verify the version, ask which file the assistant loaded.

## If the assistant cannot reach GitHub

1. [Download the 5.28 ZIP directly](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v5.28.zip). You can skip the green Code menu.
2. Look in Downloads for `jiuyin-zhenjing-v5.28.zip`. Attach the file in chat and ask the assistant to follow the installation guide inside.
3. If the assistant cannot take a ZIP, choose **Extract All** on Windows or double-click on macOS. Open the extracted folder in the assistant.

## If you prefer to install manually

Copy the folder named `xiaobunben-jiuyin-zhenjing` directly into the skills directory. For a single project, use the project’s `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. To use the skill across projects, use the corresponding directory under your home folder, or `.gemini/config/skills/` under your home folder for Google Antigravity / Gemini CLI. Check the documentation for other assistants.

Open the copied folder. [SKILL.md](../SKILL.md) should be immediately inside, with version 5.28 at the top. Preserve older versions and personal collections outside the active skill directory before switching. Restart the assistant, open the right project and try the activation phrase above.

The core file alone is sufficient. For the full package keep the folder structure intact. Scripts and personal collections are optional. The [second volume](../references/lower/index.md) starts empty.

After approval, back up the old folder outside the skills directory and install a clean copy. Reconnect personal libraries. Copying over the old folder can leave retired role files behind.
