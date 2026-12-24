# build-workbench · 易造工作台构建师（Ezao Builder）

> **不懂代码、就图省事方便？和 AI 聊需求，把你的重复活变成双击即开的本地桌面 Workbench。**
>
> An open-source Agent Skill that turns repetitive manual workflows, scripts, or CLI skills into clean, reusable, local desktop **Workbenches** — just by talking to AI.

[![License: MIT](https://img.shields.io/badge/License-MIT-F0B828.svg)](LICENSE)
[![Skill Only](https://img.shields.io/badge/Scope-Skill%20Only-111827.svg)](#开源范围说明)
[![Douyin nAI](https://img.shields.io/badge/Douyin-%40nAI-111827.svg)](#一起交流--晒出你的-workbench)

---

## 开源范围说明

> **本仓库目前仅开源 `build-workbench` 这一个工作台搭建母 Skill**（不含具体业务工作台源码）。
>
> **DeepSeek、豆包、WorkBuddy 以及其他 AI 客户端都可以按自己的能力使用这套方法。** 纯聊天可以直接粘贴文字，支持本地技能的工具可以使用完整目录。

## 选择入口

| 场景 | 用法 |
|---|---|
| DeepSeek、豆包或任意纯聊天 | 复制[精简提示词](portable/quick-start.txt)，把最后一行换成真实需求。无需安装。 |
| 支持读取附件的对话 | 上传[完整单文件 TXT](portable/workbench.txt)，发送「请按附件里的工作台构建方法处理下面的需求」。上下文有限时改用精简版。 |
| WorkBuddy | 下载[独立技能包](https://github.com/Alan7988/build-workbench/raw/refs/heads/main/portable/build-workbench.zip)，按[官方技能指南](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)使用「上传技能」。若当前版本只接收目录，先解压选中含 SKILL.md 的目录。无法导入时使用上面的文字入口。 |
| Codex、Claude Code、Antigravity、Cursor 等开发工具 | 支持本地 Skill 时按下方安装，或者让能读项目的助手读取 SKILL.md 和相关章节。 |

**试一句**　“把一批表格合成月报。保留原文件，重复行单列，缺列时提示我。先用两份小样验证。” 只有聊天权限时应得到步骤或代码。能执行时检查真实输出，再换一份数据复测。具体工具权限由客户端和用户授权决定。文档兼容不代表已在每款客户端上完成安装测试。

### 本次更新

- 按快速修改、功能迭代、产品开发和发布验收选择流程。小改按影响范围验证。
- 增加产品调研、模块设计、AI 通道隔离、启动诊断、回归用例和发布核对。详见[工程检查](references/engineering.md)。
- 增加界面检查、九阶段交付和流程卡。已有项目可继续沿用原结构。更新前保存旧版，回退时恢复原 Skill 目录。

---

## 为什么做这个 Skill？

很多人买了 AI 会员，收藏夹里攒了一堆 Prompt、工作流、Skill 和 Agent 教程，但真正干活时还是每天对着聊天框一条条重问、来回复制粘贴：

- **纯聊天框**：关掉网页，下次还得从头解释背景和审美规矩；
- **固定工作流**：跑死规则还行，中途想微调一步整条链就卡死；
- **黑框命令行 Skill**：能力很强，但普通人对着黑框和英文文档根本下不去手；
- **全自动黑盒 Agent**：一觉醒来风格跑偏、预算烧穿。

**`build-workbench` 的核心思想是「工作流产品化」**：

1. **只聊需求，不学代码**：不用懂前端框架、不用先选技术栈，先还原你上一次怎么干活、哪一步最烦、哪一步必须自己拍板；
2. **实机压测防翻车**：做完界面不能盲交，要求 AI 打开真软件截实机图、缩窄窗口与改缩放压测，中文不挤、按钮不裁才过关；
3. **真桌面软件封装**：自带专属图标、双击静默打开不弹黑框、关窗安全收后台、内置静默更新与失败回滚，优先复用本机已登录订阅/CLI 与预算封顶；
4. **先查开源、改版不动旧档**：遇到非平凡模块先查 GitHub 现成开源方案；以后改版先拿副本验证，换一份新素材跑通第二遍才准交付。

---

## 快速安装

### 方式一：一键安装（支持 `skills` CLI 的客户端）

```bash
npx skills add Alan7988/build-workbench
```

### 方式二：Git 克隆到本地 Skills 目录

按终端和客户端选择一组命令运行即可。项目级安装请先进入目标项目的根目录。

#### Windows PowerShell 5.1 和 PowerShell 7

Windows PowerShell 5.1 可能把 `~` 当成普通文件夹名，导致下载成功后客户端仍找不到 Skill。下面的命令会优先使用你配置的目录，未配置时使用当前用户的默认目录。

**Codex**

```powershell
$codexDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { "$env:USERPROFILE\.codex" }
git clone https://github.com/Alan7988/build-workbench.git "$codexDir\skills\build-workbench"
```

**Claude Code**

```powershell
$claudeDir = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { "$env:USERPROFILE\.claude" }
git clone https://github.com/Alan7988/build-workbench.git "$claudeDir\skills\build-workbench"
```

**Antigravity / 通用项目级安装**

```powershell
git clone https://github.com/Alan7988/build-workbench.git .agents/skills/build-workbench
```

#### Git Bash、macOS 和 Linux（默认目录）

```bash
# 1. Codex
git clone https://github.com/Alan7988/build-workbench.git ~/.codex/skills/build-workbench

# 2. Claude Code
git clone https://github.com/Alan7988/build-workbench.git ~/.claude/skills/build-workbench

# 3. Antigravity / 通用项目级 .agents 规范
git clone https://github.com/Alan7988/build-workbench.git .agents/skills/build-workbench
```

---

## 怎么开始用？（直接复制开聊）

装好之后，打开你的 AI 客户端，用大白话开聊就行——**不需要懂代码**：

```text
用 build-workbench 帮我把这件事搭成一个本地桌面工作台：
我平时经常要做【填你最烦的重复活，比如：清理电脑大文件并防误删 / 批量整理图文素材 / 口播视频剪辑加动效】。
上一次我是这样做的：【随便说说你上次开了几个网页、最烦哪一步】。
先帮我理清最短流程，保留必须我亲自确认的步骤，别一上来乱改我的旧文件。
```

**后续想改功能？** 直接接着发大白话：

```text
刚才那个工作台很好用，但帮我原地改一个小地方：
【比如：把结果导出前加一个预览确认 / 删掉按量付费的接口只用我本机登录的账号 / 把按钮挪顺手一点】
只改这一块，别动我之前存好的素材和配置，改完截张实机图给我看。
```

**开聊场景参考（直接复制改括号就行）：**
- **磁盘/素材清理台**：`帮我做一个本地 C 盘大文件安全清理工作台，能扫描大文件、可视化预览、支持移入回收站和一键撤回，绝不直接永久删除。`
- **图文/视频审片台**：`帮我做一个本地素材审片和整理工作台，支持批量看图/播片、打标筛选、写修改意见，并一键导出选中文件，不破坏原文件夹。`
- **日常数据/脚本一键台**：`我平时每天都要跑【某段脚本或重复整理步骤】，帮我做成双击即开的本地桌面工作台，留出关键确认步，以后换一份新文件就能直接重跑。`

> **关于可选审美扩展**：`references/interface.md` 支持按需联动 `design-taste-frontend`、`ui-ux-pro-max`、`impeccable` 等设计 Skill；**不安装也完全不影响使用**，AI 会直接按内置的界面规范与实机截图压测流程独立完成。

---

## 仓库结构

```text
build-workbench/
├── SKILL.md                   # 主技能说明书（5 步工作流产品化与软件落地总纲）
├── portable/                  # 可复制提示词、完整 TXT 与独立 ZIP
├── scripts/package.py         # 维护者生成与校验通用版
├── agents/
│   └── openai.yaml            # Codex / Agent 元信息与默认触发提示
├── assets/
│   └── workflow-card.md       # 工作台流程卡与软件交付验收记录模板
├── references/
│   ├── engineering.md         # 模块设计、回归、自检与版本检查
│   ├── interface.md           # 工作台界面设计、构图与实机截图压测指南
│   ├── software.md            # 从界面原型到可交付桌面软件的 9 阶段落地规范
│   ├── delivery.md            # 桌面图标、静默启停、开源复用、Git 同步与内置自动更新
│   ├── examples.md            # 三类脱敏工作台迁移范例
│   └── learn.md               # 从真实返工里反向训练与迭代 Skill 的方法
├── LICENSE                    # MIT License
└── README.md
```

---

## 一起交流 · 晒出你的 Workbench！

如果你用这个 Skill 给自己造出了顺手的本地 Workbench（哪怕是很小的日常工具，比如清理磁盘、整理笔记、审图、剪片、抓数据），非常欢迎你来和大家一起交流：

- **GitHub**：直接在 [Discussions](https://github.com/Alan7988/build-workbench/discussions) 或 [Issues](https://github.com/Alan7988/build-workbench/issues) 里发截图、聊你踩过的坑、分享你的魔改思路，也欢迎提 PR 一起打磨这套方法。
- **抖音**：搜索 **`nAI`**（抖音号 `nAI_yilan0729`），在视频评论区晒出你的作品，或留言点单你平时最烦的重复活！

如果这个 Skill 帮你省下了哪怕半小时的重复折腾，欢迎点一颗 **Star** 支持一下。

---

## License

[MIT License](LICENSE)
