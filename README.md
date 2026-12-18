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
> 你可以直接把它装进 **Codex / Claude Code / Antigravity / Cursor** 等支持 Agent Skill 的工具里，用大白话告诉 AI 你的痛点，让它一步步帮你造出属于你自己的本地桌面软件。

---

## 为什么做这个 Skill？

很多人买了 AI 会员，收藏夹里攒了一堆 Prompt、工作流、Skill 和 Agent 教程，但真正干活时还是每天对着聊天框一条条重问、来回复制粘贴：

- **纯聊天框**：关掉网页，下次还得从头解释背景和审美规矩；
- **固定工作流**：跑死规则还行，中途想微调一步整条链就卡死；
- **黑框命令行 Skill**：能力很强，但普通人对着黑框和英文文档根本下不去手；
- **全自动黑盒 Agent**：一觉醒来风格跑偏、预算烧穿。

**`build-workbench` 的核心思想是「工作流产品化」**：

1. **只聊需求，不学代码**：不用懂前端框架、不用先选技术栈，先还原你上一次怎么干活、哪一步最烦、哪一步必须自己拍板；
2. **把黑框能力可视化**：把开源引擎和常用 Skill 变成顺手的桌面按钮，双击就开、关闭自动安全收尾；
3. **人在回路、随时局部返工**：每一步半成品落本地硬盘，关键节点人工把关与预算拦截，哪步不满意只重做哪步，发句人话原地热改不崩旧档；
4. **用第二遍验收**：不交付一次性玩具——换一份全新输入跑第二遍，不用重新解释流程、不串素材，才算合格。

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

---

## 仓库结构

```text
build-workbench/
├── SKILL.md                   # 主技能说明书（5 步工作流产品化核心规范）
├── agents/
│   └── openai.yaml            # Codex / Agent 元信息与默认触发提示
├── assets/
│   └── workflow-card.md       # 工作台流程卡模板（把真实操作落到纸面）
├── references/
│   ├── delivery.md            # 桌面静默启动、退出清理、开源复用与分发验收清单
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
