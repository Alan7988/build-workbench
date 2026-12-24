# 用一句话安装易造工作台构建师

复制下方文字发给自己的 AI。无需把账号、密码或令牌发到对话里。

```text
请帮我安装 https://github.com/Alan7988/build-workbench 的 build-workbench。读取仓库根目录 INSTALL.md，按当前客户端的实际能力选择安装方式，保留已有修改，安装后验证能否调用。如果只能读取 GitHub，就加载 portable/workbench.txt 在本次对话使用。请明确告诉我是否已永久安装、是否已识别。
```

## 给执行安装的 AI

只为当前客户端安装一份。先判断执行环境在用户设备、项目目录还是临时云端。仅有 GitHub 读取权不能更改本机。不要把临时沙箱里的文件说成用户设备上的安装。

1. **识别已有环境。** 查看当前客户端的技能列表和配置，优先沿用已确认的自定义目录。已存在同名技能时先检查来源和内容，一致则复用，有差异就保留并报告。不要强制覆盖或在另一目录重复安装。根据实际支持选择下面一种方式。
2. **获取公开源。** 用当前客户端的仓库导入功能指向 https://github.com/Alan7988/build-workbench ，或者把 main 分支浅克隆到新的临时目录。没有 Git 时可用 [GitHub 源码包](https://github.com/Alan7988/build-workbench/archive/refs/heads/main.zip)。记录可取得的提交号。只需读取仓库，不需要推送权限。检查来源和脚本再执行，不将下载内容直接管道到 shell。
3. **按能力安装。** 有受支持的本地技能目录时用下方安装器或手动复制。只支持技能上传时使用[独立 ZIP](https://github.com/Alan7988/build-workbench/raw/refs/heads/main/portable/build-workbench.zip)，内含单个 build-workbench 目录。WorkBuddy 可参考[官方上传说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。若操作需本人确认，给出文件和准确入口，标记待导入。
4. **验证与反馈。** 确认目标目录的 SKILL.md 声明 name 为 build-workbench，references、assets、agents 均完整。优先用安装命令加 --check。刷新技能列表，核对匹配的名称和来源。可在新会话测试「使用 build-workbench，只说明修改按钮文案应该选哪种模式，不改文件」。预期是快速修改。只有正确回答不足以证明安装，要有客户端加载记录或列表。报告范围、路径、版本和证据，区分文件已安装待识别、已识别、待手动导入、本轮临时使用、未能访问。

## 可写本地目录

从解压后的仓库根目录执行。使用已有 Python 3.9+，按环境选择 python、python3 或 py -3。安装器离线工作，无需安装其他依赖。下面只选一行。

```sh
python scripts/install.py --client codex
python scripts/install.py --client claude
python scripts/install.py --skills-dir "/absolute/path/to/skills"
```

最后一行需换成已核实的技能父目录，程序会追加 build-workbench。项目级目录只在该项目内生效。默认位置参考 [Codex](https://developers.openai.com/codex/skills/) 和 [Claude Code](https://code.claude.com/docs/en/skills)。无 Python 时从独立 ZIP 复制整个 build-workbench 目录到已确认的位置。确保只有一层 build-workbench，且 SKILL.md 直接位于其中。不要改动全局指令或其他技能。

## 只读对话

DeepSeek、豆包、WorkBuddy 或其他客户端如只能读文件，直接读取[完整通用文本](https://raw.githubusercontent.com/Alan7988/build-workbench/main/portable/workbench.txt)，也可通过连接器按仓库路径取文件。上下文不足时读[精简提示词](portable/quick-start.txt)。无法访问时请用户上传文本。只有客户端明确支持并获准保存时，才将材料保存为项目知识，说明适用范围。无需为此申请整个账号的写权限。
