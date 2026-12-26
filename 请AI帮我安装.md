# 请 AI 帮我安装

**只想在手机或网页里试一次？** 打开[免安装试用页](https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing/blob/main/docs/上卷一键复制.md)，复制上卷发到新对话就行。已解压的用户可以直接复制包内的[上卷全文](小笨笨的九阴真经-V5.0.md)。

## 复制这段话给助手

点下方灰框右上角的复制图标。把整段话发给能操作电脑文件的助手，例如 Google Antigravity、Codex 或 Claude Code。

```text
请从 GitHub 安装九阴真经 5.0。
作者 elpsycongroo4869-boop
仓库 jiuyin-zhenjing
分支 main

请按《请AI帮我安装.md》操作，
保留旧版和我的个人资料。
装好后告诉我怎么启用。
如果装不了，教我直接用上卷。
```

**让助手来做后面的文件操作。** 它确认安装后，重新打开助手，在新对话里发送「启动九阴真经」。正常情况下，它会问「这一回，想做什么？」。想核实版本时，还可以请助手告诉你实际加载的文件位置和版本号。

## 助手打不开 GitHub 怎么办？

1. 在这里直接点 **[一键下载 5.0 安装包](https://raw.githubusercontent.com/elpsycongroo4869-boop/jiuyin-zhenjing/main/dist/jiuyin-zhenjing-v5.0.zip)**。无需找网站上的绿色 Code 按钮。
2. 打开浏览器的下载列表，找到 `jiuyin-zhenjing-v5.0.zip`。文件名以 `.zip` 结尾，是一个压缩包。
3. 把它拖到助手对话框里，或者点附件按钮选择它。发一句「请按这个包里的《请AI帮我安装.md》帮我安装，保留旧版和个人资料」。
4. 如果助手收不了 ZIP，电脑上右键选择「全部解压」，Mac 上双击即可。把解压后的文件夹交给助手，或在助手里打开它所在的目录。

**助手说它不能写入本机文件？** 复制[上卷全文](小笨笨的九阴真经-V5.0.md)到新对话就能继续。这种用法在当前对话内生效。

## 给安装助手和手动安装者

### 1. 选目录

使用已经收到的 5.0 压缩包，或通过本页下载。解压后，找到直接包含 `SKILL.md` 的文件夹 `xiaobunben-jiuyin-zhenjing`。根据应用和使用范围把这个文件夹完整放入技能目录。

| 使用范围 | 放置位置 |
| --- | --- |
| Google Antigravity / Gemini CLI | 个人主目录下的 `.gemini/config/skills/` |
| Codex 当前项目 | 项目里的 `.agents/skills/` |
| Codex 当前用户 | 个人主目录下的 `.agents/skills/` |
| Claude Code 当前项目 | 项目里的 `.claude/skills/` |
| Claude Code 当前用户 | 个人主目录下的 `.claude/skills/` |

其他助手使用其文档指定的技能目录。在已有同名版本时，先保留旧版、个人入口、资料与账本。未经用户同意替换时，先将新版本解压到技能目录之外，说明现状。避免同时加载两个同名技能。

### 2. 选内容

- **只装上卷**可以在上述技能目录里建 `xiaobunben-jiuyin-zhenjing` 文件夹，只放 [SKILL.md](SKILL.md)。
- **完整安装**保留包内文件及层级。安装不需要运行脚本、安装 Python 或下载素材。下卷的[个人入口](references/lower/index.md)可以一直留空。详见[自己的库](docs/自己的库.md)。

### 3. 核对

确认技能目录下只有一层 `xiaobunben-jiuyin-zhenjing`，打开后就能看见 `SKILL.md`。文件开头应写着 5.0。

重新加载技能或重启助手，在新对话中说「启动九阴真经」。如果仍找不到，请检查是否打开了安装所在的项目、路径是否多套了一层、应用是否支持加载本地技能。只完成文件复制时，说明「已放置，待加载」。实际加载后再告知用户版本、所在位置、启用方法和可用范围。
