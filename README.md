<p align="center"><img src="docs/cover.svg" alt="从剧本到海报：创意、构图、字标与审稿" width="100%"></p>

<h1 align="center">观影 · 海外短剧海报设计</h1>

<p align="center">让人物关系成为构图，让剧名成为设计。</p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-d4b27a?style=flat-square" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/Agent_Skill-Codex-202b39?style=flat-square" alt="Codex Agent Skill">
  <img src="https://img.shields.io/badge/Rendering-Low_Noise-677d8f?style=flat-square" alt="默认低噪点">
</p>
<p align="center">简体中文 · <a href="README.en.md">English</a></p>

一个面向海外真人短剧的海报设计 Skill。给它剧本、准确剧名与角色参考，它会从人物的处境和关系出发，构思横竖版主视觉，设计艺术字，再检查身份、文案、手部和画面质感。

它把一套实际制作中反复修正的工作方法交给 Agent：**先选有内容的画面主意，再做构图与字标；生成之后，回到真实成图审稿。**

[开始使用](#快速开始) · [能力](#它能做什么) · [用法示例](#用法示例) · [设计方法](#设计方法) · [文件说明](#仓库结构)

## 它能做什么

| 能力 | 具体表现 |
| --- | --- |
| 从剧情找视觉钩子 | 把背叛、选择、保护、隐瞒等关系落实到动作、空间与观看位置 |
| 独立设计横竖版 | 横竖可以有不同切口、人物组合和构图；同主视觉适配也可明确指定 |
| 保持人物辨识 | 核对角色、时期、服装、关键道具，以及多人之间的目光与接触 |
| 设计剧名字标 | 先定主词、断行和字块轮廓，再选择雕版、鎏金、浮雕、珐琅等工艺 |
| 控制低噪点质感 | 暗部、肤色与背景保持干净，保留自然皮肤、发丝和织物细节 |
| 审稿与交付 | 区分必须纠正的错误、需要重构的方案和局部精修；保存成图与实际提示词 |

适用于新设计、成套方向、单张重做及标题精修。数量、比例、语言和文字范围由当次任务决定，没有固定的“五套模板”。

## 快速开始

### 1. 安装

在 Codex 中直接说：

```text
使用 $skill-installer，从这个仓库安装海报设计技能：
https://github.com/XiaoWuheng/overseas-drama-poster-design
技能目录：skills/overseas-drama-poster-design
```

也可使用 [skills CLI](https://github.com/vercel-labs/skills)，按其要求准备 Node.js：

```bash
npx skills add XiaoWuheng/overseas-drama-poster-design --skill overseas-drama-poster-design -a codex
```

手动安装时，将完整的 `skills/overseas-drama-poster-design/` 目录放入项目的：

```text
.agents/skills/overseas-drama-poster-design/
```

不要只复制 `SKILL.md`；保留其 `references/`、`scripts/` 和 `agents/`。本地发现机制参见 [官方技能文档](https://developers.openai.com/codex/skills/)。

### 2. 提供项目资料

- 完整剧本，或你确认可用于设计的剧情梗概。
- 完整剧名、目标语言，以及允许出现的文字。
- 人物参考及身份对应；有不同年龄、时期、服装时说明用途。
- 所需数量和比例；有素材目录时给出位置。

已有资料会直接使用，只补问影响执行的缺项。

### 3. 开始设计

```text
使用 $overseas-drama-poster-design。

剧本和人物参考在当前项目目录。
做2张3:4竖版，保留完整英文剧名；再做1张4:3横版，无任何文字。
横竖可以用不同构图。
围绕主角的主动选择构思，避免普通合照。
字体可以尝试雕版或鎏金，但服从本张画面。
默认低噪点，保留自然皮肤和衣料细节。
```

## 使用条件

当前实际使用与验证环境为 **具备图像生成、图像编辑、本地文件读取能力的 Codex**。安装 Skill 提供工作方法，不会自动提供生图服务、模型权限或额度。

- 正式海报通过当前环境的内置图像工具生成、编辑。
- 随附 Python 脚本只负责交付整理，**不会生成海报、改字、降噪或审美评分**。
- 打包脚本使用 Python 3.10+ 标准库，无需额外 Python 包。
- 其他 Agent 可以阅读设计方法；本仓库未验证其完整生图流程。

## 用法示例

### 为同一部剧找不同主视觉

```text
使用 $overseas-drama-poster-design。
读取当前剧本与资产，做3张竖版。
分别寻找不同的剧情切口，不要只换配色、人物站位和字效。
只允许完整英文剧名，不加宣传语。
```

### 重做缺少张力的画面

```text
使用 $overseas-drama-poster-design。
这张海报人物像摆拍，故事关系看不出来。
先重新判断画面主意，再设计动作、观看位置和空间层级。
主角保持明确核心；可以采用原方案之外的构图。
```

### 只修改标题

```text
使用 $overseas-drama-poster-design。
只精修附件海报的标题。
保留人物、表情、手部、服装、场景、光线和比例。
完整剧名不变，调整断行与字形，尝试铜版雕刻质感。
不要顺带重绘整张画面。
```

### 控制颗粒与脏色

```text
使用 $overseas-drama-poster-design。
处理脸部与黑色服装暗部的彩色斑点和粗颗粒。
保留自然毛孔、发丝和织物纹理；保留标题内部已有的雕版刻线。
不要把降噪做成磨皮或过度锐化。
```

## 设计方法

**剧情与人物 → 视觉命题 → 文字选案 → 构图与字标 → 生图 → 真实成图审稿 → 归档**

### 先回答“这张画面在说什么”

主角的突出可以来自动作因果、目光、尺度、清晰度和空间。不是每张都需要最大正面脸，也不是每个冲突都需要玻璃、金光和怒容。

候选方案先比较剧情关联与可见机制；仅靠华丽形容词成立的方案继续推演。去掉标题和装饰后，核心关系仍应能被看见。

### 字形与布局一起设计

雕版、鎏金、金属浮雕、压凹、珐琅、笔刷与立体字都是可选语言。先处理完整剧名的阅读顺序、主词与字块轮廓，再决定材料和光泽。

同一种底部三行排版换五种材料，不能独自算成五种设计。

### 低噪点，同时保留真实细节

默认控制皮肤、阴影、大面积背景和渐变里的粗颗粒、彩色斑点、脏色与锐化噪边。毛孔、发丝、衣料和金属表面仍要自然可辨。

雕版刻线、纸纤维和金箔磨损限定在相应材料内。明确要求胶片颗粒的项目按用户指定范围执行；局部编辑保持原图未授权区域。

### 审稿决定修正范围

| 层级 | 关注什么 |
| --- | --- |
| 必须纠正 | 身份、时期、关系、身体与动作归属、完整剧名、文字范围、数量和比例 |
| 需要重构 | 普通合照、缺少本剧钩子、中心不清、多个方向只是换颜色与字效 |
| 局部精修 | 手部、遮挡、串区、反射、字母边界、材质、噪点与脏色 |

缩略图检查阅读路径，全尺寸检查真实细节。文件校验通过，不代表画面已经合格。

## 仓库结构

```text
skills/overseas-drama-poster-design/
├── SKILL.md                         # 工作流与审稿入口
├── agents/openai.yaml               # Codex 展示信息
├── references/
│   ├── creative-direction.md        # 构思与选案
│   ├── design-playbook.md           # 构图、光色与低噪点
│   ├── typography.md                # 字形、材料与标题精修
│   ├── prompt-patterns.md           # 提示词、编辑与交付记录
│   ├── case-library.md              # 案例文字分析与原出处
│   ├── creative-reference-study.md  # 创意机制笔记
│   ├── composition-reference-study.md # 构图机制笔记
│   └── cases/sources.json           # 第三方来源索引，不含原图
└── scripts/package_posters.py       # 尺寸核验与无损打包
```

## 交付整理

按 [清单格式](skills/overseas-drama-poster-design/references/prompt-patterns.md#文件清单与打包)填写图片、比例、数量及提示词路径，然后运行：

```bash
python skills/overseas-drama-poster-design/scripts/package_posters.py manifest.json --output-dir delivery-v01
```

脚本支持 PNG / JPEG，核对实际像素与精确比例，复制原图并生成 HTML 总览、核验记录和 ZIP。选定图片及实际提示词随项目保存；不会上传素材。

## 公开版与案例来源

公开版包含工作流、设计笔记和打包脚本。第三方海报只保留文字分析、作者及原出处链接，来源未确认的历史参考不分发图片。本地私人素材库不在仓库中。

案例用于理解方法，不是可自由使用的素材，也不是固定模板。仓库首页配图是原创工作流示意，**不是生成效果样片**。详见 [第三方说明](THIRD_PARTY_NOTICES.md)。

## 验证与限制

这套方法经过实际海报制作迭代；没有开展覆盖多种题材、多个模型的独立量化评测。不承诺出图成功率、人物像素级保真、标题一次正确或固定的投放效果。

生成后仍需逐张检查人物辨识、拼写、接触与画面质感。打包脚本不执行 OCR，也不代替设计审稿。

## 反馈与贡献

欢迎通过 [Issue](https://github.com/XiaoWuheng/overseas-drama-poster-design/issues) 提交可复现的问题或通过 PR 改进方法。

请说明目标、实际结果、值得保留的部分，以及运行环境；提交截图或剧本前先移除私人和未授权内容。改进应能迁移到新项目，避免把单张海报的服装、配色和字效变成普遍规则。

## 致谢与许可

README 的信息组织参考了 [宝玉的 Skills](https://github.com/JimLiu/baoyu-skills) 与 [Superpowers](https://github.com/obra/superpowers)：用途清楚、安装靠前、示例具体、边界明确。正文按本项目重新撰写，未复制其技能实现。

本仓库原创指令、分析、脚本与示意图采用 [MIT License](LICENSE)。外部链接作品及使用者提供的剧本、人物、字体和素材各自保留原有权利，不因本仓库许可而获得授权。

