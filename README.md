# interview-guide-maker

一个用于生成**面试攻略 Word 文档**的 AI Skill。面向法学背景求职者，把「公司研究 + 行业法规 + 可背诵问答」整理成一份能在一小时内通读完的备考材料。

> 本项目是一个 **Skill（提示词 / 工作流规范）**，不是可直接运行的软件。把它交给支持 Skill 的 AI Agent，Agent 会按 `SKILL.md` 的规范检索资料、编写 python-docx 脚本并生成 `.docx`。Agent 需要具备：联网检索、读写本地文件、运行 Python 脚本的能力。

## 一句话安装

**把仓库网址发给你的 Agent，加一句「装一下」就行**（WorkBuddy、Claude Code、Cursor、Codex 等支持 Skill 的 Agent 均可）：

> 帮我装一下这个 skill：https://github.com/nemoyang9616811/interview-guide-maker

本仓库**根目录就是一个符合 [Agent Skills 规范](https://agentskills.io/specification) 的完整 skill**（`SKILL.md` + `scripts/` + `references/`），Agent 会自己拉取并放进它的 skills 目录；实测 `npx skills add . --list` 可识别为 `interview-guide-maker` 一个 skill。

命令行方式（可选，需 Node.js 18+）：

```bash
npx skills add <你的GitHub用户名>/interview-guide-maker --skill interview-guide-maker -g -y
```

> **发布前请把 `<你的GitHub用户名>/interview-guide-maker` 替换为实际地址**，并建议把 GitHub 仓库命名为 `interview-guide-maker`（与 frontmatter 的 `name` 一致）。
>
> 各平台目录、手动兜底、验证与卸载见 [INSTALL.md](INSTALL.md)。

## 它能做什么

| 模式 | 输入 | 产出 |
|---|---|---|
| 模式一：完整攻略 | 公司名 + 岗位 JD | 五部分结构的完整面试攻略（第四部分仅在非法务岗时生成） |
| 模式二：背诵版问答 | 题目清单 / 主题清单 / 新闻清单 | 逐题「答题逻辑 + 分点答案 + 追问预判」+ 文末速查卡 |

模式一固定五部分：

1. **公司与岗位深度解析**（含近期重大事件与行业动态、行业新规解读、错配质疑型压力问题预设）
2. **行业与企业常见法律风险**（「背景—问—答」背诵单元，答案分「法条原文 — 分点法律分析 — 域外规则对比 / 追问预判」三步）
3. **核心法律法规索引**（具体到条号）
4. **岗位说明：与法务岗的异同**（**仅目标岗位非法务岗时生成**）
5. **面试注意事项**（现实预期、反问话术库、雷区、速查卡）

## 核心约束

- **全文 ≤ 4 万字**（建议 2.5 万—3.5 万字），保证一小时通读；超限须按「篇幅预算与压减规则」压缩后重跑。
- 封面后设**静态目录**（不含页码），目录字数不计入总字数。
- 法条必须全称 + 条号 + 核心原文，并核验原文；禁止「根据相关规定」式表述。
- 答案分点、点间有逻辑，每点以加粗结论句起头，便于背诵。
- 动态信息核到当前日期，标注效力状态（已施行 / 已公布未生效 / 征求意见中）。
- 含英文内容时提供中英对照。
- 目标岗位非法务岗时，自动切换为「本岗位视角的近期重大事件与行业动态」「与本岗位相关的政策与监管动态」（详见 `SKILL.md` 跨模式一般要求第 14 条）。

## 目录结构

```
interview-guide-maker/
├── SKILL.md                       # Skill 主规范（Agent 读取的入口）
├── README.md
├── INSTALL.md                     # 一句话安装指南（含可复制给 Agent 的提示词）
├── LICENSE                        # MIT
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .gitignore
├── scripts/
│   └── gen_guide_skeleton.py      # python-docx 生成脚本骨架（含静态目录与字数校验）
├── references/
│   └── docx_style.md              # 排版规范与 qa_block() 等辅助函数
└── examples/
    └── example-prompts.md         # 可直接改用的示例指令
```

> 本仓库**根目录即一个完整 skill**（`SKILL.md` 在根），符合 Agent Skills 规范的「单 skill 仓库」形态；因此 `npx skills` 与手动 clone 都能直接识别。

## 快速开始

1. 按 [INSTALL.md](INSTALL.md) 安装，或把仓库作为 Skill 提供给你的 AI Agent。
2. 安装依赖：`pip install python-docx`（Python 3.10+）。
3. 给一句指令，例如：

   > 帮我做一份「XX公司 法务专员」的面试攻略 Word 文档，输出到 ./output/。

   或（模式二）：

   > 按下面这份题目清单，逐题生成背诵版问答攻略，输出到 ./output/xx.docx：（粘贴清单）

4. Agent 会检索资料、按 `scripts/gen_guide_skeleton.py` 生成脚本、产出 docx，并读回校验字数与结构。

更多示例见 `examples/example-prompts.md`。

> **关于示例**：`SKILL.md` 中出现的公募基金、EDA 软件、物业、智能硬件、制造企业等均为**匿名化的教学示例**，只用于说明颗粒度与格式，不代表任何真实企业，也不含任何个人信息；每次生成须重新检索并核到当前日期。

## 关于 Claude Code 插件市场

本仓库**没有**提供 `.claude-plugin/marketplace.json`，这是有意的取舍：marketplace 适用于批量分发带 hooks / agents / 服务配置的 plugin，且要求 skill 放在 `<plugin>/skills/<name>/` 下，会与「根目录即一个 skill」的布局产生重复文件；而 Claude Code 用户用上面的 `npx skills add` 一条命令即可装到 `~/.claude/skills/`，效果相同，还省去两条斜杠命令。

若以后确需上架 marketplace：新增 `.claude-plugin/marketplace.json` 与 `plugin/.claude-plugin/plugin.json`，把 skill 本体移到 `plugin/skills/interview-guide-maker/`，再让用户依次执行 `/plugin marketplace add <owner>/<repo>` 与 `/plugin install`。

## 隐私说明

本仓库为**通用化公开发布版**：

- 不包含任何真实姓名、学校、证书、实习经历、投递记录或家庭信息；
- 不包含任何指向具体个人的本地路径，也不绑定特定平台的内部工具调用；
- 示例企业均已去标识化；
- 若 fork 后用于个人求职，请勿把个人简历、经历素材等敏感文件提交到公开仓库（`.gitignore` 已排除常见产物与备份）。

## 免责声明

- 攻略内容由 AI 检索生成，**法条、案例、日期、数字可能存在过时或错误**，正式使用前请自行核验官方原文。
- 本项目不提供法律意见，也不保证面试结果。
- 生成文档仅供个人备考使用，请遵守目标企业的保密与诚信要求。

## 许可证

MIT，见 [LICENSE](LICENSE)。
