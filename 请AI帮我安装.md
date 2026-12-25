# 请 AI 帮我安装《小笨笨的九阴真经》V4.91

> 你不用懂电脑操作，也不用自己折腾文件夹。直接把下面这句话发给你正在用的 AI 就行：
>
> **「请帮我下载并安装《小笨笨的九阴真经》（https://github.com/elpsycongroo4869-boop/jiuyin-zhenjing），按里面的《请AI帮我安装.md》装好！」**
>
> （如果已经下载并解压了压缩包，也可以直接把整个文件夹丢给 AI，请它按本说明装好。装完后你还可以**给这个技能起一个自己喜欢的名字**，以后喊那个名字就能启动。）

---

## 给 AI 的安装说明

用户希望把本文件夹里的《小笨笨的九阴真经（`xiaobunben-jiuyin-zhenjing`）V4.91 开源版》安装到他当前使用的 AI 环境中。V4.91 为纯净单文件版本，请先识别用户正在使用的平台，再按对应方式完成：

### 1. 需要安装的唯一核心文件

请将以下文件复制到目标技能目录中即可：

- `SKILL.md`（完整《小笨笨的九阴真经》V4.91 心法，单文件零外部依赖）

> 可选文件说明：
> - `小笨笨的九阴真经-V4.91.md` 是给网页版 AI 一键复制使用的纯文本版，本地 Agent 技能目录只需放 `SKILL.md`；
> - `README.md`、`README.en.md`、`CHANGELOG.md`、`LICENSE` 不需要放进技能目录。

### 2. 各常见平台安装位置

- **Google Antigravity / Gemini CLI**：`~/.gemini/config/skills/xiaobunben-jiuyin-zhenjing/SKILL.md`（Windows 为 `%USERPROFILE%\.gemini\config\skills\xiaobunben-jiuyin-zhenjing\SKILL.md`）
- **Claude Code**：`~/.claude/skills/xiaobunben-jiuyin-zhenjing/SKILL.md`
- **Codex**：`~/.codex/skills/xiaobunben-jiuyin-zhenjing/SKILL.md`（或当前平台指定的 Skills 目录）
- **Cursor / 其他支持 Agent Skills 的工具**：放入该工具对应的 Skills 目录下的 `xiaobunben-jiuyin-zhenjing/SKILL.md`。
- **网页版 ChatGPT / Claude / Gemini（无法写本地文件）**：
  - 直接请用户打开本包里的 **`小笨笨的九阴真经-V4.91.md`**，完整复制到自定义 GPT / Project 指令或新对话开头即可开箱即用。

### 3. 安装后必做核对

1. 确认目标技能目录内存在 `SKILL.md`。
2. 用简短大白话告诉用户**已经装好了、怎么用、怎么确认生效**：
   - 平时简单问答和小改动照常聊，不打扰节奏；
   - 如果用户想**给技能起一个自己的名字**（自定义触发别名/目录名），帮他按偏好配置并告知以后怎么喊它；
   - 做重要创作、故事叙事、产品界面、画面表演或复杂工程时，说一句「**启动九阴真经**」（或用户自定的名字）就会启动完整流程；
   - **启动验真与防偷懒终审**：启动成功后，AI 回复的**首行与末行**都会亮出古卷轴标志 **`📜 九阴真经`**；走完全流程后，末尾还会附 4 行以内的**留痕核验单**，全部真做完亮 **`✅ 执行合规`**，任何偷懒跳过、漏脱壳或主窗代演都会亮 **`⚠️ 偷懒：写明具体偷懒项`**；
   - 常规委托与具备子智能体工具的软件两回合任务自动执行「纯英文创作袋双层盲窗出原胚图 → 第二回合拆箱归位与按需中文化落地」；单窗环境或需跨窗交接时交出纯英文创作袋或【九阴真经·施工任务单】供整段回传施工。
3. **不要**私自修改或删除用户原有的其他无关技能；若检测到旧版《九阴真经》，先询问用户是否归档或替换后再处理。
