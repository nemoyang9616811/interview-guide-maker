# 更新日志

## [1.0.0] - 2026-11-20

首个公开发布版本，由个人使用的内部 Skill 通用化重构而来。

### 新增

- `SKILL.md`：面试攻略生成主规范，支持两种产出形态（完整攻略 / 背诵版问答攻略）。
- 五部分固定框架（第四部分仅在目标岗位非法务岗时生成），含篇幅预算与压减规则、行业新规解读板块规范、中英双语呈现规则、质量校验清单。
- `scripts/gen_guide_skeleton.py`：通用 python-docx 生成脚本骨架，内置静态目录与 4 万字校验。
- `references/docx_style.md`：排版规范与 `qa_block()` 等辅助函数。
- `examples/example-prompts.md`：公开示例指令。
- `INSTALL.md`：一句话安装指南（发链接 + 一句「装一下」即可）。
- `README.md` / `LICENSE`(MIT) / `CONTRIBUTING.md` / `.gitignore`。

### 通用化改造

- 移除原有的个人化匹配板块，以及对应的配额、流程步骤与校验项；原六部分框架重构为五部分。
- 移除真实姓名、学校、证书、投递记录、家庭背景等个人信息。
- 移除私人对话痕迹（历史追加日期、口语化引用等）。
- 移除本地绝对路径与特定 AI 平台 / 内部工具的调用方式。
- 示例企业去标识化为匿名行业示例，并注明时效口径须重新核验。

### 分发适配（供「发网址给 Agent 自动安装」）

- frontmatter 按 [Agent Skills 开放规范](https://agentskills.io/specification) 收敛：`version` 归入 `metadata.version`，新增 `compatibility` 声明运行环境（Python 3.10+ / python-docx / 联网检索 / 文件读写）。
- 保持「仓库根目录即一个完整 skill」的布局；实测 `npx skills add . --list` 可识别为 `interview-guide-maker` 一个 skill。
- `INSTALL.md` 与 README 顶部「一句话安装」区块：主推「发链接 + 一句『装一下』」；`npx skills add` 作为可选命令；长提示词降级为「遇到不会自动识别的 Agent」时的 3 行附录。
- 明确 GitHub 仓库应命名为 `interview-guide-maker`，与 frontmatter 的 `name` 一致。
- 明确不做 Claude Code 插件市场 manifest 的取舍理由（单 skill、无 hooks / 服务配置、避免重复目录）。

### 更正（2026-12-04）

- 初版把安装写成需要 6 步提示词，并断言「Agent 不会仅凭网址就把外部指令写入 skills 目录」。用户反馈其真实体验是「发几个 GitHub 链接给 WorkBuddy 就直接装好了」。
- 核实：本机 `~/.workbuddy/skills/` 有 33 个 skill，含 `find-skills`（明确支持从 GitHub 等来源一键安装）与 `skill-vetter`（安装前审查），确认该环境具备「发链接 + 一句话」的安装通道。
- 结论：门槛不在用户话术长短，而在仓库是否符合 Agent Skills 规范；上述绝对化措辞已删除，安装文档大幅简化但规范合规部分保留。
