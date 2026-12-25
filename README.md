# build-workbench · 易造工作台构建师（Ezao Builder）

> **不懂代码、就图省事方便？和 AI 聊需求，把你的重复活变成双击即开的本地桌面 Workbench。**
>
> An open-source Agent Skill that turns repetitive manual workflows, scripts, or CLI skills into clean, reusable, local desktop **Workbenches** — just by talking to AI.

[![License: MIT](https://img.shields.io/badge/License-MIT-F0B828.svg)](LICENSE)
[![Skill Only](https://img.shields.io/badge/Scope-Skill%20Only-111827.svg)](#开源范围说明)
[![Douyin nAI](https://img.shields.io/badge/Douyin-%40nAI-111827.svg)](#一起交流--晒出你的-workbench)

---

## 复制这一段发给你的 AI

```text
请帮我安装 https://github.com/Alan7988/build-workbench 的 build-workbench。先读 INSTALL.md，按当前客户端的能力安装并验证，保留已有修改。只能读仓库时，在本次对话使用 portable/workbench.txt，读不全就用 portable/quick-start.txt。请说明装到了哪里、客户端是否识别，或是否仅本次有效。
```

[复制短提示词](https://raw.githubusercontent.com/Alan7988/build-workbench/main/portable/quick-start.txt) · [完整 TXT](https://raw.githubusercontent.com/Alan7988/build-workbench/main/portable/workbench.txt) · [下载独立 ZIP](https://github.com/Alan7988/build-workbench/raw/refs/heads/main/portable/build-workbench.zip) · [安装与验证](INSTALL.md)

能读写本机技能目录的客户端可以安装。只能聊天时，复制短提示词，把最后一行换成你平常会说的一句话。只读 GitHub 或上传附件通常只对当前对话生效。

## 开源范围说明

> **本仓库目前仅开源 `build-workbench` 这一个工作台搭建母 Skill**（不含具体业务工作台源码）。
>
> 按客户端能读取的材料选择入口。短提示词、完整 TXT 和安装版开头共用四个界面设计步骤。具体效果受模型、可输出长度和执行权限影响。

## 选择入口

| 场景 | 用法 |
|---|---|
| DeepSeek、豆包或任意纯聊天 | 复制[精简提示词](portable/quick-start.txt)，把最后一行换成真实需求。无需安装。 |
| 支持读取附件的对话 | 上传[完整单文件 TXT](portable/workbench.txt)，发送「请按附件里的工作台构建方法处理下面的需求」。上下文有限时改用精简版。 |
| WorkBuddy | 下载[独立技能包](https://github.com/Alan7988/build-workbench/raw/refs/heads/main/portable/build-workbench.zip)，按[官方技能指南](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)使用「上传技能」。若当前版本只接收目录，先解压选中含 SKILL.md 的目录。无法导入时使用上面的文字入口。 |
| Codex、Claude Code、Antigravity、Cursor 等开发工具 | 支持本地 Skill 时按下方安装，或者让能读项目的助手读取 SKILL.md 和相关章节。 |

**试一句**　“把一批表格合成月报。保留原文件，重复行单列，缺列时提示我。先用两份小样验证。” 只有聊天权限时应得到步骤或代码。能执行时检查真实输出，再换一份数据复测。具体工具权限由客户端和用户授权决定。文档兼容不代表已在每款客户端上完成安装测试。

### 第一次交付能看到什么

把同一份普通数据放进工具，先看工作中的样子，再改一个值并打开导出文件。

1. **一眼找到要改的东西。** 直接从日常操作画面开始。主操作放在工作对象旁边，少走一层页面。
2. **看得出数据怎么影响画面。** 例如在对账表改变一笔金额，差额的方向、长度和明细一起更新。换一批数据仍能用。
3. **静置几秒再动手。** 适合时让物件本身有一处自然微动，间歇停下。文字、按钮和导出内容保持稳定。输入、精读或系统要求减少动态时让画面安静。
4. **试一次第二批输入。** 换长名字、缩窄窗口、重新打开成品。能运行的客户端要核对实际结果，只能返回文本时给出完整实现和待测项。

已有产品沿用认可的风格。只改文案时走快速修改。更多检查见[界面设计与实机检查](references/interface.md)。

### 两种界面，同一种做法

| 画布上找同一块裁片 | 六笔交易中找差额 |
| --- | --- |
| [![鞋样排布，选中裁片与侧栏联动](assets/pattern.png)](assets/pattern.png) | [![账款明细沿同一条零线比较差额](assets/ledger.png)](assets/ledger.png) |
| 点选裁片，拖动缝份。画布和右栏同步变化。 | 只看有差额的记录，点选一笔核对原值和算式。 |

下载并打开[离线交互样例](assets/visual-studies.html)，可体验画布和报表。新项目会从自己的工作内容决定布局与配色。

**先看静置时的细节。** 解压 ZIP，打开 [assets/motion-study.html](assets/motion-study.html)。不用点任何地方，看看日光、叶影、帆船和灯塔。画面会自行停歇，动手拖动时也会停下。软件跟随系统的减少动态设置。

**试试拖动的手感。** 把《午后》拖到最后一页。松手前看相邻纸页让位，拖出底板取消。也能用方向键调序。请把同目录的[动效模块](assets/interaction-physics.js)一起保留。模块离线运行，编程助手可按项目需要复用。安装不会运行示例。

### 本次更新

- 只读文字的对话也能拿到完整的四步要求。短版可直接粘贴，完整 TXT 末尾附有独立的网页微动函数。
- 独立 ZIP 包含两张工作画面、可离线操作的样例和交互模块。新项目按自己的业务重新构图。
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
3. **桌面交付**。按需求提供图标和双击入口，核对关闭、重开和数据恢复。需要接入 AI、后台运行或在线更新时，先确认平台、权限与费用。
4. **保护旧档**。在允许联网时可调研成熟的开源方案。改版先在副本上验证，再换一份新素材复测。

---

## 快速安装

### 方式一：一键安装（支持 `skills` CLI 的客户端）

```bash
npx skills add Alan7988/build-workbench
```

### 方式二：由 AI 自动选择安装路径

将顶部提示词交给 AI，或按 [INSTALL.md](INSTALL.md) 执行。已有同名技能会先检查，安装器不会覆盖现有文件。安装后请确认客户端能识别该技能。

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
├── SKILL.md                   # 界面设计四步与工作流产品化总纲
├── portable/                  # 可复制提示词、完整 TXT 与独立 ZIP
├── INSTALL.md                 # 通用安装与验证指南
├── scripts/install.py         # 本地安装及只读核验
├── scripts/package.py         # 维护者生成与校验通用版
├── scripts/check_install.py   # 在临时目录核对首次安装、重复安装与已有改动保护
├── scripts/check_motion.cjs   # 离线检验微动、弹簧响应与吸附边界
├── agents/
│   └── openai.yaml            # Codex / Agent 元信息与默认触发提示
├── assets/
│   ├── visual-studies.html     # 画布和数据表两种离线交互样例
│   ├── pattern.png             # 画布示例工作画面
│   ├── ledger.png              # 表格示例工作画面
│   ├── motion-study.html      # 排页、插入预览、取消与撤销
│   ├── interaction-physics.js # 静置微动、弹簧与候选落点计算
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
