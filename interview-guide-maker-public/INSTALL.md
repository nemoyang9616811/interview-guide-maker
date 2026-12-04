# 安装指南

## 最简方式（推荐）

把仓库网址发给你的 Agent，加一句「装一下」即可：

> 帮我装一下这个 skill：https://github.com/<你的GitHub用户名>/interview-guide-maker

本仓库**根目录即一个完整 skill**（`SKILL.md` + `scripts/` + `references/`），符合 [Agent Skills 开放规范](https://agentskills.io/specification)，Agent 会自行拉取并放进它自己的 skills 目录，通常不需要你指定路径或写任何步骤。实测 `npx skills add . --list` 可识别为 `interview-guide-maker` 一个 skill。

WorkBuddy 用户也可以在「技能管理」面板选「通过 URL 导入」，粘贴仓库地址完成。

> 发布后请把本文档与 README 中的 `<你的GitHub用户名>/interview-guide-maker` 替换为实际地址；建议把 GitHub 仓库命名为 `interview-guide-maker`（与 frontmatter 的 `name` 一致）。

## 命令行（可选）

需 Node.js 18+：

```bash
npx skills add <你的GitHub用户名>/interview-guide-maker --skill interview-guide-maker -g -y
```

- `-g` 装到用户级（所有项目可用）；`-y` 跳过确认
- 查看已装：`npx skills ls -g`；更新：`npx skills update interview-guide-maker`；卸载：`npx skills remove interview-guide-maker -g`

## 验证

- 新开会话输入 `/` 或 `/skills`，应能看到 `interview-guide-maker`
- 或直接说「帮我做一份 XX 公司法务岗的面试攻略 Word 文档」，看 Agent 是否按五部分结构与 4 万字上限执行
- 手动安装的更新：在 skill 目录里 `git pull`；卸载：删除对应 skills 目录

## 附录：遇到不会自动识别的 Agent 时

多数 Agent 发链接就能装。若某个 Agent 不认识该仓库，把下面这段发给它即可（只比一句话多三行）：

```text
请从这个仓库把 skill 装到你的用户级 skills 目录：
https://github.com/<你的GitHub用户名>/interview-guide-maker
仓库根目录就是 skill 本体，把 SKILL.md、scripts/、references/ 复制到
<你的 skills 目录>/interview-guide-maker/ 下，装完告诉我路径。
```

各平台用户级目录：WorkBuddy `~/.workbuddy/skills/`、Claude Code `~/.claude/skills/`、Cursor `~/.cursor/skills/`、Codex CLI `~/.codex/skills/` 或 `~/.agents/skills/`（Windows 下 `~` 为 `C:\Users\<你的用户名>\`）。

手动兜底：`git clone https://github.com/<你的GitHub用户名>/interview-guide-maker.git ~/.workbuddy/skills/interview-guide-maker`，之后重启或新开会话。

## 安全提示

安装第三方 skill 等于让 Agent 遵循一份外部指令。本仓库不含安装期自动执行的脚本、hook 或外部服务配置；运行时仅依赖 `python-docx`，由 Agent 按 `SKILL.md` 生成临时 Python 脚本产出 `.docx`；不要求向外发送本地文件内容。建议安装前通读 `SKILL.md`。
