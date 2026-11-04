# 提示词与交付清单

## 生图前的信息核对

先按 SKILL.md 的启动流程询问并整理本次输入：剧本或获准使用的梗概、完整剧名、角色图与对应关系、数量、比例及文字范围。记录可选参考、重点桥段和输出要求。

把已收到的内容与仍缺少的内容分开表述，只向用户索取所需的缺项。标题编辑按该次修改的相关资料执行。

## 成图骨架

先完成 [独立构思与方案区分](creative-direction.md)，再填写实际设计决策。括号内为提示词字段说明，使用时替换为本次内容；不把字段表当成生成创意的替代品。

~~~text
Use case: ads-marketing.
Deliver one finished cinematic short-drama poster with photographic character fidelity, full bleed; preserve the supplied character medium when specified.
Canvas: exact [width:height], [portrait/landscape].
Core protagonist: [identity; absolute visual and emotional focus, regardless of gender].
Personality and attitude: [dominant trait, inner contradiction and visible expression of this side].
Visual concept: [one memorable image idea that transforms the relationship, theme or emotion].
Story invariants and transformation: [facts to preserve; literal scene / symbolic staging / surreal metaphor as chosen].
Art direction: [coherent image-making language, spatial logic, photographic / graphic treatment].
Selected cast: [names, relationships, periods, outfits, age where relevant].
Visible anatomy invariants: [reference-specific body, hand/foot shape and materials where relevant].
Reference roles: [identity / composition / palette / lighting / typography / edit target].
Action and eye lines: [gestures and attention that express this personality and concept].
Composition: [primary structure, viewpoint, attention path and scale hierarchy].
Depth and regions: [foreground / middle / background; region-to-character mapping when needed].
Palette: [color method, dominant and supporting hues, focal accent].
Lighting: [key light direction, softness, fill and environment].
Surface quality: clean low-noise photographic rendering; natural skin, hair and fabric microdetail; smooth tonal transitions; no coarse grain, chroma speckles, blotchy shadows or oversharpening halos. Confine intentional print/engraving texture to specified material regions.
Focus: [which faces, gestures and story clues must remain clear].
Layout: [alignment anchors, image/text relationship, space and safety margins].
Title, if permitted: [reading order, family, weight, size, spacing and treatment].
Integrated effects, if relevant: [material, boundary direction, overlap order and readable areas].
Exact text: "[complete confirmed text]" OR zero text anywhere, as agreed.
Preserve: [identity, relationships, age, period, required continuity].
~~~

将参考图逐一标明用途。画面只采用本次允许的文字：仅剧名时只保留完整剧名；无字时连纸张、屏幕、招牌和服装也纳入检查。

只引用本张选定人物所需的身份图，不因用户提供了多个人物便全部安排出场。必要的手足特写可作为局部形态参考；描述实际可见的比例、轮廓、材质与指端，不用泛泛的“正确手部”代替，也不凭物种标签另造参考中没有的结构。

只上传为当前概念所需的设计参考，逐图标明仅借何种机制；没有需要就不上传案例库图片。成套方案先比较各张的主导概念和视觉语言，再分别写提示词，不能复制同一段提示词只替换站位、动作和背景色。象征环境与装置写清其视觉关系，不需要向模型补造一段“剧情里真的发生过”的解释。

只保留影响本张的字段，写出具体决策；不把资料索引、理论解释、整套验收清单或固定字数要求塞入生图请求。下列写法演示结构，不预设本剧人物、道具或情节。

低噪点是默认视觉要求，写入实际生成提示词，不虚构工具未提供的降噪数值参数。用户明确指定颗粒／版画风格时写明范围和强度；只在字标、纸面或其他选定材质保留工艺纹理，避免全图叠加噪点。光滑背景与低噪点不等于抹除皮肤纹理。局部编辑按改动范围保持质感协调。

## 关系、群像与镜面分区的写法

- **双人／三人**：逐人写“参考身份＋区域＋姿态＋视线对象＋手部接触”，先确定谁是本张主角。动作可为主题设计，但不能暗示相反的人物关系；写清搭肩、俯视或对峙的归属与态度。不要只写 romantic chemistry 或 love triangle。
- **群像**：先写主角尺度、位置与光线，再逐个分配配角区域、朝向、表情与环境；最后规定遮挡关系与标题区。若用窗格、文件碎片或门框分组，说明空间载体与本剧的关系。未阅读实际案例图片时，不声称已经复刻其结构。
- **镜面分割**：指定这是图形化镜裂分区还是实际镜中反射。把每区的人物及背景分别写清，再描述主裂缝方向、碎片尺度、光线和完整脸部区域。可让主角位于连续前景，左右背景按本剧情境分区；标题放在连续可读区域。实际反射应符合镜面朝向，不自动生成额外人物。
- **浮雕／金属字效**：在完整标题、断行和位置之后，补充适量厚度、倒角、受光方向、亮暗面与背景对比；检查高光、描边与阴影是否破坏拼写。前期直接生成效果，失真后按区域修正，不承诺精确复现作者的后期参数。

## 按缺陷编辑

先判断问题属于人物身份、关系动作、空间结构、色光还是文字，再限定改动范围。身份编辑明确目标人物与身份参考，保留其他角色及布局；关系错误写清动作归属；标题问题使用下方骨架。视觉中心或整个空间结构不成立时，可重新构图，不将所有问题都当成微小修补。

如果问题是“普通、套版、没有性格或张力”，先重审视觉概念与图像机制。改站位、加动作、加碎片、换色或加金属字，不能自动解决概念薄弱。

每次编辑都查看真实结果，复查改动邻域及整体：人物身份、接触位置、手部、遮挡、光线和文字可能互相影响。多次结果仍不改善时重新判断原因，再选择修改描述、参考或构图，避免无目标重复抽卡。保持身份相似不等于像素原样保留，不作未经核验的保真承诺。

## 标题局部编辑骨架

~~~text
Image 1 is the edit target. Edit its title design within the agreed scope.
Preserve faces, expressions, pose, hands, clothing, props, background, lighting and ratio.
Additional reference images provide only their stated typography or layout guidance.
Restore the photograph beneath the title being replaced.
Exact text, once only: "[full confirmed title, punctuation and spelling]".
Title region and alignment: [actual space, anchor and safety margins].
Reading hierarchy: [primary words, supporting words and meaningful line breaks].
Lettering: [family, weight, optical spacing, proportions and selected treatment].
Keep [specific face, expression or narrative gesture] fully readable.
~~~

## 多轮制作记录

保存本张实际使用的生成提示词、参考图用途与版本标识。发生重要编辑时记录编辑目标、对应指令及结果文件，让最终成图能够追溯到生成和修正过程。单条最终提示词不一定复现多工具、多轮编辑的成品，不将参考作者的工具名称写成当前任务已经使用的制作方式。

下例为记录格式，使用本次真实文件和内容，不要求每个任务都有全部阶段：

~~~json
{
  "poster_id": "本次方案标识",
  "reference_roles": [{"file": "本次人物参考文件", "use": "角色身份与时期"}],
  "steps": [
    {"stage": "generate", "prompt_file": "实际初次提示词文件", "output": "初次结果文件"},
    {"stage": "edit", "target": "初次结果文件", "prompt_file": "实际编辑指令文件", "output": "选定成图文件"}
  ],
  "selected_output": "选定成图文件"
}
~~~

## 文件清单与打包

scripts/package_posters.py 读取 PNG/JPEG 尺寸、核对数量和精确比例、无损复制所选原文件，并生成 HTML 总览、尺寸报告和 ZIP。视觉与文字审阅在整理文件前完成，脚本只报告其实际执行的文件检查。

路径相对清单文件解析，也接受绝对路径。每张 id 为唯一正整数，aspect 为本次要求的正整数比例。text_policy 用于记录约定，不代表脚本执行过 OCR。以下仅展示清单格式，数量与字段内容均使用本次任务值。

~~~json
{
  "project_title": "完整剧名",
  "expected_count": 2,
  "prompt_files": ["最终提示词.json"],
  "posters": [
    {
      "id": 1,
      "name": "方案A",
      "path": "已选成图/方案A.png",
      "aspect": "3:4",
      "text_policy": "title_only",
      "hook": "该方案对应的剧情看点"
    },
    {
      "id": 2,
      "name": "方案B",
      "path": "已选成图/方案B.png",
      "aspect": "4:3",
      "text_policy": "none",
      "hook": "该方案对应的剧情看点"
    }
  ]
}
~~~

运行：

~~~text
<可用的 Python> scripts/package_posters.py <清单.json> --output-dir <新的交付目录>
~~~

使用当前环境提供的可用运行时。交付目录采用新的版本名；脚本遇到同名目标文件会停止，以保护已有内容。

生成“海报总览.html”“交付清单.json”“尺寸核验.json”“海报完整包.zip”，原图按比例和文字约定归组，提示词随包保存。总览中的文字说明独立于图片本身。

脚本支持 PNG 和 JPEG；其他格式用可用的只读元数据工具核验。报告真实文件尺寸，并把文件检查与视觉评价分别说明。
