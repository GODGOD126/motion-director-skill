---
name: motion-director
description: "完整导演并落地 HyperFrames 本地 HTML 动效。适用于把文案、文章、旁白、科普解释、PPT 式内容或视觉短片做成 HTML/video 动效；必须优先使用 imagegen 规划和生成画面主体、组件、人物、模型、图集、场景锚点和质感素材，再围绕这些图片素材设计 HTML/CSS/SVG/Canvas/GSAP/Three.js 动效、连接、遮罩、转场和因果关系，并严格规划全画面视觉分区、层级和防止无意义重叠；默认使用横版、深色电影感科技视觉、少文字中文标题、右侧语义化主视觉和隐藏式播放控制来完成最终 HTML 输出，最终调用 hyperframes 写出本地 HTML 文件。"
---

# Motion Director

## 目标

使用这个 skill 完成从文案分析、画面导演、技术实现规划，到调用 HyperFrames 写出本地 HTML 的完整流程。

核心原则是 imagegen-first 混合导演：先判断每一幕里哪些主体、组件、人物、模型、道具、场景锚点和质感层可以用 imagegen 完成；只要用生图能清楚表达，并且不会破坏可读性、准确性或交互控制，就优先生成图片素材。HTML/CSS/SVG/Canvas/GSAP/Three.js 主要负责让这些图片素材动起来、发生关系、被遮罩揭示、沿路径移动、连接、分层、转场、标注和产生因果反应；不要把能用 imagegen 生成的可见主体默认改成代码绘制。

完整 HTML/video 动效任务默认必须调用 imagegen 至少一次，并让生成素材承担明确场景工作。只有用户明确要求纯代码、不允许图片生成，或当前环境确实无法调用 imagegen 时，才能跳过；跳过时必须在交付中说明原因和替代方案。

不要先做一个泛泛的素材库，再把素材贴到页面上。要先判断每一幕是什么画面、观众应该看到什么变化、哪些可见对象应该生成成图片素材，然后再围绕这些图片素材设计动效、路径、遮罩、标签和转场。代码不是默认主角；代码服务生成素材的运动、关系和可控表达。

生成素材不是装饰图，也不是先生成再随便摆放。每个生成素材在调用 `imagegen` 之前，必须先完成“素材动作导演卡”：明确它服务哪一页、承担什么画面动作、放在哪个区域、由代码如何驱动、必须避开什么元素。`imagegen` 只负责生成素材本身；HTML/CSS/SVG/Canvas/GSAP/Three.js 负责布局、运动、连接、遮罩、转场和避让。不要把 `layout zone`、`must not overlap`、`exact relation` 这类页面实现要求直接塞进生图提示词；它们必须进入导演规划、manifest 和 HyperFrames 交接说明。

## 默认 HTML 输出风格

除非用户指定其他品牌、项目设计系统、纯代码风格或极简风格，最终 HTML 默认采用横版视觉叙事风格：`1920x1080` 舞台，按浏览器窗口等比缩放，深色电影感科技背景，少文字中文标题，右侧语义化动效主视觉，以及隐藏式播放控制。

这个风格只约束最终 HTML 的画布、布局、文字密度、视觉模块、动效语言、降噪和播放交互，不替代 `motion-director` 的分镜、imagegen 素材规划、素材动作导演卡和图片生成规则。图片提示词仍只描述素材本体；素材进入 HTML 后如何排布、驱动、连接、遮罩、分层和验收，才由这里的 HTML 输出风格约束。

默认画面语言：

- 左侧通常放少量关键文字：一个小 kicker 和 2-4 行中文大标题，文字整体偏上，为左下角口播人物或留白保留空间。
- 右侧只保留一个主要视觉系统，例如浏览器模型、手机模型、文件树、流程节点、图表、关系网络、空间粒子场或 Three.js 场景；辅助元素必须服务这个主动作。
- 每页先确定一个主视觉动作，例如渲染、接入、生成、拆解、判断、裁切、传输、写入、发布、收束，再决定图片素材、卡片、线条、粒子和标签。
- 背景使用深蓝黑、墨绿黑、暗青黑等深色科技质感，配合低透明网格、柔和氛围光和细边框；不要让背景或光效抢过标题和主体。
- 常用强调色为青色、绿色、琥珀、玫红和少量紫色；不要把页面做成单一蓝紫渐变或满屏霓虹。
- 动效必须表达内容关系，优先表现输入、输出、传输、生成、压缩、替代、连接、部署、完成等语义；不要只做无意义漂浮或循环闪烁。
- 禁止无明确语义的竖线、横线、角落块、漂浮 chip、版本号标签、fix 标签、随机光带和随机圆环。每条线、每个圆环、每个标签都必须能说明连接谁、强调谁或展示什么动作。
- 画面完成后必须做一轮降噪：压低辅助线、粒子、扫光、圆环和标签，让主体、标题和关键动作重新成为视觉中心。
- 不在画面中显示操作提示。右键、`ArrowRight`、`PageDown`、`ArrowLeft`、`PageUp` 只负责切页；如果切换前正在自动播放，切换后必须继续播放，只有 `paused=1` 或用户按 Space 主动暂停时才保持暂停。

需要完整细节时按需读取本 skill 的本地资源：

- 新建作品、做大范围视觉修改、规划精确字号/布局/页面类型/动效节奏时，读取 `references/html-output-style.md`。
- 编写 CSS/HTML/JS、浏览器模型、手机模型、图表、顺序卡片、Three.js/WebGL、播放运行时或验收片段时，读取 `references/html-code-patterns.md`。
- 用户接受单文件静态 HTML、且项目没有既有入口模板时，可以从 `assets/html-deck-template.html` 起步，再按当前分镜、素材 manifest 和 HyperFrames 时间线要求改写。不要把模板里的示例页面原样交付。

## 必须遵守的技能顺序

当任务同时涉及 `motion-director` 和 `hyperframes` 时，先使用 `motion-director`。

推荐流程：

1. `motion-director`：把文案拆成分镜，并为每一幕先写清楚画面效果、主要变化和 imagegen-first 图片生成需求评估。
2. 图片优先评估：明确哪些可见主体、组件、人物、模型、道具、状态、场景锚点和质感层可以用 imagegen 完成；能用生图清楚表达的，默认优先生成，不要默认改用代码绘制。
3. 代码与图片协同评估：围绕已规划的图片素材，明确 HTML/CSS/SVG/Canvas/GSAP/Three.js 负责哪些运动、路径、遮罩、粒子、标注、转场、状态变化和因果反应，并说明两者如何互动。
4. 素材动作导演卡：在调用 `imagegen` 前，为每个要生成的素材写清楚 `scene job`、`layout zone`、`motion`、`code interaction`、`must not overlap` 和 `acceptance check`。这一步服务 HTML 实现，不是生图提示词。
5. 全画面视觉分区和防止无意义重叠规划：在写 HTML 前，为生成图片、代码动效、文字标签、路径、粒子和卡片分配明确空间、层级和运动范围，并标注哪些重叠是有意义的、哪些必须避让。
6. `imagegen`：为完整作品生成有场景工作的素材；优先生成单素材、motion-prop、scene-backdrop 或 1:1 4x4 图集，不生成泛泛装饰。除非用户明确要求少图或纯代码，完整作品不应只生成一个象征性图片后把大部分可见主体改为代码绘制。提示词只写素材外观、姿态、风格、安全留白、不要文字等生成要求；不要把页面摆放关系当成生图任务。
7. 本地素材处理：复制到项目内、必要时裁剪/抠图/归一化，并生成 manifest；manifest 必须记录每个非 EMPTY 图集格子的唯一使用 scene/slide、场景动作、布局区域和避让对象，默认每个元素只使用一次。
8. HTML 输出风格规划：在写 HyperFrames 前，明确每一幕的左侧文字处理、右侧主视觉系统、主视觉动作、动效语言、降噪规则和隐藏式播放控制。新建作品或大范围视觉修改时读取 `references/html-output-style.md`；需要具体 CSS/HTML/JS 模式时读取 `references/html-code-patterns.md`。这个步骤只约束最终 HTML 呈现，不反向修改 imagegen 素材生成规则。
9. `hyperframes`：加载 HyperFrames skill，按照分镜、素材计划、素材动作导演卡、分区防重叠方案和 HTML 输出风格规划写 HTML、时间线、转场和必要验证。
10. 本地交付：把最终 HTML 和它引用的 assets 保存到项目目录，返回 HTML 路径和必要的打开方式。

如果用户提供了明确品牌、现有页面、项目设计系统或指定视觉风格，优先遵守用户指定风格；否则使用本 skill 的默认 HTML 输出风格。

## 核心规则

每一幕都必须先有明确的画面实现方案，而不是先有图片素材方案：

- 这幕要让观众看到什么？
- 画面里发生什么变化？
- 哪些可见主体、组件、人物、模型、道具、状态和场景锚点可以优先用 imagegen 生成？
- 哪些部分必须由代码承担运动、连接、路径、遮罩、标注或因果反应？
- 代码动效和图片素材之间如何配合？
- 整个画面的空间如何分区，哪些元素允许前后层叠，哪些元素绝不能产生无意义重叠？
- 每个运动元素的活动范围是什么，是否会遮挡标题、主体图、标签或关键路径？

imagegen 优先适合这些工作：

- 可见主体、人物、角色、产品、模型、复杂物体、复杂生物结构、复杂道具和高质感场景锚点。
- 需要统一画风的多个组件、道具、状态、人物或模型，尤其适合做成 1:1 4x4 图集。
- 代码虽然能勉强画出轮廓，但视觉会粗糙、廉价、抽象过度或缺少质感的对象。
- 每一幕中观众会直接看的主要对象，只要生成图不会影响准确性和可读性，就优先用 imagegen 承担。
- 需要图片素材参与移动、分层、遮挡、反应、前后状态变化或场景互动的对象。

代码动效适合这些工作，但默认不替代可生图的可见主体：

- CSS：卡片、光晕、遮罩、扫描线、聚光灯、进度条、仪表、设备框、空间层级。
- SVG：路径绘制、箭头、关系图、轨道、地图线、飞机/物体简化轮廓、折线图、弹孔标注、公式结构。
- Canvas：大量粒子、样本点、噪声、流体感、数据雨、动态背景。
- Three.js：空间网络、粒子场、3D 场域、旋转结构、宇宙感或需要深度的抽象场景。
- GSAP：时间线、入场、压缩、拉伸、遮罩、路径绘制、状态切换、因果反应。

每个生成素材仍然必须承担明确工作：

- 演示文案中的某个观点
- 让另一个素材移动、弯曲、变化、显现或产生反应
- 展示前后状态
- 把抽象概念变成可见空间关系
- 锚定这一幕的视觉隐喻

不要把代码和 imagegen 视为互斥选择，但优先级必须清楚：可见主体、组件、人物、模型、道具、状态和场景锚点优先 imagegen；代码负责运动、连接、路径、遮罩、标签、转场和因果反应。即使某些对象可以用代码画出简化轮廓，只要 imagegen 能提供更好的主体质感、统一画风或可运动素材，就应该优先生成图片素材。不要生成没有场景工作的装饰图；如果某个生成素材不能和代码元素形成可见关系，就改写它的用途或删除它。

禁止只写“生成几个图标”“生成一些图案”“放右边丰富画面”。这种写法没有场景工作，会导致后续 HTML 随机摆放。每个生成素材必须能回答：它在这一页让观众看到什么动作？它和代码元素发生什么关系？它不能挡住谁？

## 素材动作导演卡

素材动作导演卡是 `imagegen` 之前的导演层说明，不是图片提示词。它用于约束后续 HTML/CSS/GSAP/Three.js 实现，防止生成素材在页面里被随便摆放、距离失控或和关键元素重叠。

每个计划生成的素材必须写：

```text
asset:
scene:
scene job:
visual form:
layout zone:
z-index layer:
motion:
code interaction:
must not overlap:
safe margin:
one-time use:
reuse allowed:
acceptance check:
```

字段含义：

- `scene job`：这个素材在本页承担的画面动作或叙事工作，例如“作为生成图案能力的可见结果出现在加号右侧”，而不是“一个图标”。
- `layout zone`：它在 1920x1080 舞台里的区域、相对关系和安全距离，例如“加号右侧 8px-24px，和 HyperFrames 框保持 40px 以上间距”。
- `motion`：素材自身或 wrapper 的运动方式，例如上浮、缩放呼吸、沿路径移动、3D 旋转、被遮罩显现。
- `code interaction`：代码如何驱动它，或它如何和 CSS/SVG/Canvas/GSAP/Three.js 发生关系。
- `must not overlap`：明确不能挡住的标题、加号、标签、logo、CTA、路径或主体。
- `acceptance check`：可执行的视觉或 DOM 几何验收，例如 `plusRect.right <= assetRect.left`。

示例：

```text
asset: rich_icons_frame
scene: 2
scene job: 作为 Motion Director 生成图案能力的可见结果，紧跟在 HyperFrames 加号右侧出现。
visual form: isolated cartoon icon frame, readable silhouette, no text.
layout zone: right-side asset cluster, 8px-24px to the right of the plus sign.
z-index layer: foreground asset, above link beam, below labels.
motion: slight y float, subtle scale breath, brightness pulse.
code interaction: GSAP controls y/scale/brightness; CSS keeps the cluster compact; SVG/CSS link beam points from HyperFrames to plus.
must not overlap: plus sign, HyperFrames base frame, title text, right stage edge.
safe margin: at least 6px from plus, at least 80px from right stage edge.
one-time use: scene 2 only.
reuse allowed: false.
acceptance check: plusRect.right <= assetRect.left and visual distance remains compact.
```

把素材动作导演卡转成生图提示词时，只保留 `visual form`、姿态、风格、安全留白、透明/绿幕、不要文字等素材本体要求。不要在 prompt 里要求“放在加号右侧”，因为那是 HTML/CSS/GSAP 的布局任务。

## 全画面视觉分区和防止无意义重叠规则

整个画面必须先规划空间，再写动画。重叠不是绝对禁止；有表达目的的重叠是允许的，例如遮罩揭示、前后景景深、光束穿过主体、标签贴近锚点、粒子环绕主体、UI 卡片压住背景弱纹理。禁止的是没有叙事、没有层级、没有信息关系的无意义重叠。

- 为整个画面划分明确区域，例如标题区、主体区、轨道区、标签区、粒子/氛围区、过渡区。左文右图只是常见布局，不是防重叠规则的边界。
- 生成图片、代码动效、文字标签、箭头、路径、粒子和卡片必须有明确层级：background、midground、foreground、labels、transition。
- 允许有意义的层叠，例如光束经过主体、粒子绕主体、标签贴近锚点、遮罩揭示内部结构。
- 禁止无意义重叠，例如生成图挡住标签、代码路径穿过主体关键部位、多个 cutout 堆在同一视觉中心、粒子遮挡文字、视觉元素压到标题区或字幕区、贴图和卡片互相遮住可读信息。
- 判断重叠是否允许时，必须能用一句话说明它的表达目的。说不出目的的重叠默认要拆开、降层、移位、缩小、遮罩或降低透明度。
- 每个运动元素必须写清楚活动范围和避让对象。路径动画要有安全边距，不能在运动中穿过关键文字或主体脸部/产品/结构核心。
- 如果使用 scene-backdrop，前景代码元素要么沿着背景里的明确空间布局，要么降低背景细节和对比度；不要把复杂背景和复杂前景直接叠在一起。
- 写 HTML 前必须有 `Layout / overlap plan`。首次交付默认不做浏览器验收或截图验收，除非用户明确要求；默认只做必要硬检查，例如文件存在、语法解析、资源路径、manifest 和本地服务可访问性。若用户明确要求浏览器/视觉验收，或需要定位渲染问题，才做浏览器、截图或 DOM 检查，并在交付中说明。

## 工作流程

### 1. 先把原文拆成分镜和实现方案

按照核心观点拆场景，不要从素材列表开始。分镜必须同时包含画面设计和技术实现判断。

每一幕都写：

```text
Scene:
Core sentence:
Viewer should understand:
Visual demonstration:
Primary change:
Presentation:
HTML visual style:
Main visual action:
Left copy treatment:
Right visual system:
Motion language:
Image-first implementation:
Code/motion implementation:
Image-code collaboration:
Generated asset direction:
Image generation needed:
Image reason:
Remove / avoid:
Layout / overlap plan:
Noise reduction:
Playback requirement:
Timeline beats:
Acceptance check:
```

`Visual demonstration` 必须是一个动作，而不是名词列表。使用 accelerates、compresses、stretches、bends、orbits、blocks、compares、splits、reveals、assembles、drains、fills、connects 这类动作词。

`Presentation` 写清楚画面怎么呈现，例如左文右图、全屏关系图、数据仪表、空间粒子场、浏览器模型、手机模型、分层卡片、飞机分析板。

`HTML visual style` 写最终 HTML 的舞台、布局和质感，默认是横版 16:9、深色电影感科技背景、少文字中文标题和右侧语义化主视觉；如果用户指定其他风格，说明采用用户指定风格。

`Main visual action` 写本页最重要的可见动作，例如生成、接入、裁切、传输、写入、发布或收束。它必须和 `Visual demonstration` 对齐，不能只是“丰富画面”。

`Left copy treatment` 写左侧文字如何处理：保留 kicker、保留 2-4 行大标题、删除长段说明、是否为左下角口播人物留白。

`Right visual system` 写右侧唯一主要视觉系统，例如浏览器窗口、手机模型、文件树、卡片流程、图表、关系网络、Three.js 粒子场或空间节点。辅助元素必须服务这个系统。

`Motion language` 写动效如何表达语义，例如连接线绘制、路径传输、卡片压缩、节点生成、光束写入、图表增长、素材被遮罩显现、Three.js 节点环绕主体。

`Image-first implementation` 必须先写这一幕计划生成哪些可见主体、组件、人物、模型、道具、状态、背景锚点或图集格子；如果判断某个对象不生成，必须说明为什么它更适合代码、为什么不值得生成，或为什么应该删除。

`Code/motion implementation` 必须写具体技术思路，重点说明代码如何让生成素材动起来、连接起来、被遮罩、被标注、被转场，或产生因果反应，例如：

- CSS spotlight + GSAP stagger 让成功卡片上升，失败样本下沉。
- SVG path strokeDashoffset 绘制轨道，节点沿 motion path 移动。
- Canvas 画 400 个样本点，用 mask 显示被漏斗筛选后的少数点。
- Three.js 粒子球做知识网络，标题和数据卡片叠在前景。
- CSS clip-path 做遮罩，GSAP scaleX 做分母扩张。

`Image-code collaboration` 必须写清楚生成素材和代码动效怎么配合，例如：生成的细胞城市背景作为主画面锚点，代码粒子沿预留道路移动；生成的人物 cutout 保持在前景左下，代码图表在右侧展开，并避开人物和标题。

`Generated asset direction` 必须列出这一幕每个计划生成素材的素材动作导演卡摘要。它写给后续 HTML 实现和 HyperFrames 交接，不是直接给 `imagegen` 的提示词。必须包含素材服务哪一页、承担什么动作、放在哪个区域、由代码如何驱动、必须避开什么元素和怎么验收。

`Image generation needed` 写 `none`、`single-assets`、`cutout`、`motion-prop`、`scene-backdrop` 或 `4x4-atlas`。单幕可以是 `none`，但完整作品总计划不能全是 `none`；必须至少有一幕或一个通用视觉锚点使用 imagegen，除非用户明确禁止或环境不可用。

`Image reason` 必须说明生成素材承担什么场景工作，以及为什么它比纯代码更适合承担这个工作。理由可以是主体质感、复杂形象、统一画风、视觉锚点、真实感、一次性 cutout、motion-prop、4x4-atlas 或 scene-backdrop；不能只写“好看”或“方便”。

`Remove / avoid` 必须写清楚哪些候选素材不生成、删除或避免，原因可以是没有场景工作、会重复使用、会挡住主体/标签、只是在凑图集格子、或可以由已经生成的一次性素材覆盖。

`Layout / overlap plan` 必须说明整个画面里生成图片、代码动效、标签、路径、粒子、标题和字幕/口播预留区的空间关系，标注哪些重叠是有表达目的的，哪些元素必须避让。

`Noise reduction` 必须写哪些候选线条、标签、粒子、圆环、扫光、chip 或卡片要删掉、压暗、降层或缩小，让主视觉动作保持第一优先级。

`Playback requirement` 默认写隐藏式播放控制：不要显示快捷键提示；右键和方向键只切页；切页前如果正在自动播放，切页后继续播放。

错误写法：

```text
Visual demonstration: spaceship, clock, Earth
Image-first implementation: use images
Code/motion implementation: animate things
```

正确写法：

```text
Visual demonstration: spaceship accelerates across the frame while ship time compresses and Earth time stretches.
Presentation: split comparison panel with spaceship track on top and two time bars below.
HTML visual style: 16:9 dark cinematic tech stage with short left title and one right-side comparison system.
Main visual action: spaceship accelerates while two coded time bars diverge.
Left copy treatment: keep only a kicker and 2-line Chinese title; reserve lower-left empty space.
Right visual system: upper travel lane plus lower split time-bar comparison, no extra decorative panels.
Motion language: SVG path draw, generated spaceship wrapper moves along path, bars compress/stretch with GSAP.
Image-first implementation: generate the spaceship cutout as the main visible vehicle; do not generate clocks because simple time bars are clearer as code.
Code/motion implementation: draw the spaceship path and time bars with SVG/CSS; animate x and scaleX with GSAP; use CSS clock hands for rotation.
Image-code collaboration: generated spaceship cutout moves along the SVG path; code clocks and time bars remain in separate lower zones.
Generated asset direction: spaceship cutout appears only in the upper travel lane, moves along the SVG path wrapper, must not overlap the time bars or labels, and passes acceptance when its bounding box remains above the lower comparison panel.
Image generation needed: single-assets
Image reason: generate only the spaceship cutout because the vehicle silhouette is more readable as an illustration than a CSS shape.
Remove / avoid: do not generate decorative planets or duplicate spaceship poses that are not used in this slide.
Layout / overlap plan: spaceship stays in the upper travel lane; time bars stay below; labels sit outside the path with 80px safe margin.
Noise reduction: delete random stars, extra chips, unrelated glow rings, and labels that do not anchor to the path or bars.
Playback requirement: hidden navigation only; right-click and arrow keys switch slides without pausing active autoplay.
```

### 2. 图片优先与代码协同评估

每一幕完成分镜后，先列出图片需求，再列出代码实现清单，并说明它们如何协同。不要把 imagegen 当成最后才考虑的可选装饰；也不要因为代码能画出简化版本，就放弃生成更有质感、更像主体、更适合视频观看的图片素材。

使用这个简洁格式：

```text
Scene:
Generated image candidates:
- asset:
  needed: yes | no
  type: cutout | motion-prop | scene-backdrop | 4x4-atlas | none
  reason:
  scene job:
  one-time use scene/slide:
  motion affordance:
  layout zone:
  z-index layer:
  motion:
  code interaction:
  must not overlap:
  safe margin:
  acceptance check:
  avoids:
Code elements:
- element:
  technique: CSS | SVG | Canvas | Three.js | GSAP
  role:
  motion:
  why not imagegen:
Remove / avoid:
- asset or element:
  reason:
Collaboration:
- how generated assets and code elements interact:
```

判断标准：

- 可见主体、组件、人物、模型、道具、状态、复杂形象、统一画风角色、真实照片感、复杂材质、插画锚点、复杂道具和 scene-backdrop，优先用 imagegen。
- 抽象概念、数据关系、流程、遮罩、图表、路径、标签、粒子、连接线、状态变化和转场，优先由代码控制。
- 简单物体轮廓只有在它不是画面主体、只是功能性标记、或生成图片会降低清晰度时，才用 SVG/CSS 直接画。
- 需要大量小元素时，优先判断它们是不是一次性主体组件。如果是主体组件或模型，优先做图集；如果只是背景噪声、流体、数据点或不可辨认粒子，才用 Canvas 或 Three.js。
- 完整作品必须规划足够 imagegen 生成素材来承载主要视觉对象。若大部分场景的可见主体都被评估成 `none`，必须回到导演方案重新评估，不得只用一个象征性背景图替代所有画面主体。
- 如果生成图片只是在背景里静态摆放，必须让它和代码动效发生关系，或者改成更有用的 cutout / motion-prop / scene-backdrop。
- 每个图片候选都必须有 `scene job`、`layout zone`、`motion`、`code interaction`、`must not overlap`、`safe margin` 和 `acceptance check`，防止后续 HTML 中和代码元素、标签、标题、字幕/口播预留区或其他贴图发生无意义重叠。
- 每个非 EMPTY 图集格子必须绑定唯一 scene/slide 和唯一动作，不得在后续 slide 中反复复用同一个元素。

### 3. 决定图片生成需求

为确实需要的部分选择图片类型，并保证完整作品的主要可见对象优先由 imagegen 生成素材承担场景工作：

- `none`：本幕完全用 HTML/CSS/SVG/Canvas/Three.js/GSAP 实现。只允许用于没有主要可见主体、只有路径/标签/粒子/图表/遮罩的单幕判断；不能让完整作品所有场景都保持 `none`，也不能用 `none` 回避可生图的主体、组件、人物、模型或道具。
- `cutout`：透明背景的独立主体，用于单幕内移动、分层、遮挡和反应；默认不跨 slide 复用。
- `motion-prop`：带方向、姿态、拖尾或状态的独立主体，为动画服务。
- `scene-backdrop`：当画面需要特定插画质感、复杂场景、空间氛围或强视觉锚点时使用；前景代码动效必须有明确避让和分层。
- `4x4-atlas`：多个独立 cutout 或 motion-prop 需要统一画风时使用。

需要独立运动的图片素材，优先生成分离 cutout。页面需要表现部件之间互动时，不要生成一张合成好的整场景图。

如果素材既可以用代码画，也可以用 imagegen 提升表现力，优先使用 imagegen 承担可见主体、组件、模型、人物、道具、质感或视觉锚点，代码承担路径、变化、标签、粒子、光束、遮罩和因果反应。不要因为代码能画出轮廓，就取消 imagegen；也不要因为生成了图片，就放弃可控的代码动效。

每个图片需求必须同时写：

```text
asset:
type: cutout | motion-prop | scene-backdrop | 4x4-atlas
scene:
job in scene:
code interaction:
one-time use scene/slide:
layout zone:
z-index layer:
safe margin:
motion:
must not overlap:
acceptance check:
```

`one-time use scene/slide` 是硬约束：每个独立生成元素、图集非 EMPTY 格子、人物、模型、组件或道具默认只能绑定一个 scene/slide 使用一次。除非用户明确要求复用同一角色或同一品牌物，否则不得在后面的 slides 中反复出现同一个元素。

### 4. 制作图集规划

默认图集容量规则：

```text
1 张生成图 = 1:1 正方形 4x4 sprite atlas = 最多 16 个等尺寸格子。
最终 HTML/video 舞台可以是 16:9，但图集提示词必须明确要求图片比例是 1:1，不是 16:9 场景图。
只填充项目真正需要的格子；每个非 EMPTY 格子默认只服务一个 scene/slide 的一次性使用。
未使用的格子必须明确标记为 EMPTY。
```

图集结构是提示词里的硬约束，执行时不要把像素级输出问题变成无意义返工：

- 提示词必须明确要求图集画布比例为 `1:1`。
- 提示词必须明确要求 4 列和 4 行，共 16 个等尺寸格子。
- EMPTY 格子也必须占据完整格子位置，不能省略整行、整列或压缩布局。
- 提示词必须明确要求每个非 EMPTY 元素只占据单格内部安全框，不要贴边。默认让完整主体（包括轮廓、发光、阴影、尾迹、肢体、尖角、道具和特效）控制在单格宽高约 `68%-78%` 内，四周保留至少 `12%-16%` 纯色背景内边距。宁可主体略小，也不要让任何可见部分触碰或接近格子边界。
- 不要接受明显的 4x3、3x4、横版 16:9、缺行缺列或自由排版图集作为直接裁剪源。
- 如果模型输出是 1:1 附近、视觉上确实是 4x4，但像素不是绝对正方形或不能被 4 整除，不要反复重试。保存原图，并在本地做必要的补边、缩放或归一化后继续使用。
- 不要把“宽高是否刚好能被 4 整除”作为阻塞门槛。我们负责把比例、4x4 和 EMPTY 要求说清楚；像素级细节是生成模型输出的不稳定性，后处理解决。

不要强行规划出正好 16 个有效元素。从分镜和 imagegen-first 实现方案出发，统计真正需要的图片素材数量。如果故事只需要 7 个有用组件，就使用 7 个格子，并把 08-16 标记为空。只有当确实需要超过 16 个生成组件时，才使用多张图集。

不要为了填满图集而补弱相关装饰素材。空格子比无关素材更好。

图集元素一次性使用规则：

- 每个非 EMPTY 格子必须绑定唯一的 `usage scene/slide`，默认只在该 scene/slide 出现一次。
- 不要把同一个图集元素作为通用素材在后续 slides 中反复出现。
- 如果某个角色、主体或模型必须跨多个 slides 延续，必须为每个 slide 生成不同姿态、状态或镜头的独立格子，并在 manifest 中分别记录。
- 如果后续 slide 需要相似元素，优先生成新的格子，而不是复用旧格子。
- 只有用户明确要求固定主角、品牌物、logo 或同一主体持续出现时，才允许跨 slide 复用；复用原因必须写入 manifest。

每个有效格子都要写：

```text
cell:
id:
scene:
usage scene/slide:
role:
prompt fragment:
motion affordance:
interacts with:
reuse allowed: no
```

未使用格子使用这个简洁格式：

```text
cell:
id: EMPTY
scene: none
usage scene/slide: none
role: unused
prompt fragment: leave this cell blank, containing only the flat chroma-key background
motion affordance: none
interacts with: none
reuse allowed: no
```

图集应该优先包含每个画面里观众会直接看到的主体、组件、人物、模型、道具、状态和效果，尤其是代码绘制会粗糙、廉价或缺少质感的部分。路径、简单图表、光束、遮罩、标签、网格、仪表和关系线通常仍由代码实现，不要放进图集。

### 5. 编写图集提示词

图片提示词必须描述动画用途和可动性，而不只是描述物体身份；但不要把页面布局契约写进提示词。`scene job`、`layout zone`、`must not overlap`、`geometry check` 属于导演卡和 HyperFrames 交接；提示词只吸收素材本身需要的外观、姿态、方向、状态、安全留白、透明/绿幕和不要文字等生成要求。

这里是交给 `imagegen` 的提示词模板，保留英文是为了让出图模型更稳定理解图集、绿幕和空格子要求：

```text
Create a square 1:1 4x4 sprite atlas of simple cartoon scene-ready animation components for a 16:9 explainer video.

The final explainer video is 16:9, but this atlas image itself is a square sprite sheet. Do not create a 16:9 scene, wide poster, storyboard, collage, or 4x3 layout.

These are not generic icons. Each non-empty cell is an isolated prop designed to participate in a specific scene action or asset-to-asset interaction.
Each non-empty cell is intended for one-time use in exactly one scene/slide. Do not design reusable generic assets that will be repeated across multiple slides.

Style:
simple cartoon, clean silhouette, low detail, strong readable shape, consistent educational explainer style, no realistic portraits, no tiny details.

Grid:
square canvas, exactly 4 equal columns and exactly 4 equal rows, 16 equal cells total, row-major order from 01 to 16, generous padding, no element crossing cell boundaries.
Every cell, including EMPTY cells, must occupy its full equal cell position.
Cell safety padding: keep each non-empty object comfortably smaller than its cell. The complete object, including outline, glow, shadow, limbs, tails, props, effects, and antialiased edges, should fit inside an inner safe box occupying about 68% to 78% of the cell width and height. Leave at least 12% to 16% flat chroma-key padding on all four sides of every cell. Do not let any visible part touch or nearly touch a cell boundary. If an object is wide or tall, scale the entire object down to fit the safe box instead of cropping it or letting it cross boundaries.
For cells marked EMPTY, leave the entire cell as plain chroma-key background with no object, mark, label, texture, shadow, or placeholder.

Background:
flat solid <KEY_COLOR> chroma-key background across the whole image.

Avoid:
16:9 canvas, 4x3 layout, 3x4 layout, missing empty cells, visible grid lines, numbers, labels, captions, formulas, watermarks, text, shadows on the background, gradients in the background.

Cells:
01 <id> - <what it is>, <direction/pose/state>, used once in scene/slide <N> to <scene action>
...
08 EMPTY - leave this cell blank, only flat <KEY_COLOR> background
...
16 EMPTY - leave this cell blank, only flat <KEY_COLOR> background
```

默认选择 `#00ff00` 作为绿幕色。如果主体包含绿色、青绿色、植物、地球或绿色 UI 元素，改用 `#ff00ff`。

### 6. 调用 imagegen

在完成分镜、图片优先与代码协同评估、全画面防止无意义重叠规划和图片需求评估之后，才调用 `imagegen`。

调用目标：

- 生成单个场景所需的独立素材；或
- 生成一张 1:1 正方形 4x4 图集，其中只填充有效格子，EMPTY 格子保持纯绿幕背景。

调用后必须把最终会被项目引用的图片复制或移动到当前项目中。不要让 HTML 依赖 `$CODEX_HOME/generated_images/...` 下的临时默认输出。

图集生成后必须先验收，再裁剪：

1. 确认原图已复制到项目内。
2. 确认画面视觉上是 1:1 图集，而不是横版 16:9 场景。
3. 确认画面视觉上是 4 列 4 行，EMPTY 格子没有被省略。
4. 确认每个非 EMPTY 格子都对应唯一 scene/slide，不是为后续 slides 反复复用的通用素材。
5. 如果只是像素尺寸不标准、差几像素、不能被 4 整除，可以本地补边、缩放或归一化后裁剪。
6. 只有明显不是 1:1、明显不是 4x4、格子严重错位、素材跨格严重、EMPTY 格被填满，或非 EMPTY 格子明显是可反复复用的泛用素材时，才重试或改为单素材生成。

可用 `scripts/validate_square_atlas.py <atlas>` 做尺寸检查。这个脚本只判断是否可直接裁剪，或是否需要先归一化再裁剪；正方形或近似正方形但宽高不能被 4 整除时不应视为失败，按脚本报告的目标尺寸补边、缩放或归一化后继续。脚本不能替代肉眼检查 4x4 结构、EMPTY 格和素材跨格问题。

如果做了本地归一化或重排，在 manifest 中记录处理方式即可。不要把模型的像素级不稳定性当作任务失败。

### 7. 本地裁剪和抠图

图集生成并通过视觉结构验收后，按照 4x4 固定格子裁剪。

推荐流程：

1. 保存原始图集。
2. 如果宽高不一致或不能被 4 整除，先用本地补边或缩放得到一个适合裁剪的工作副本。
3. 计算 `cell_width = working_width / 4` 和 `cell_height = working_height / 4`，不要从 16:9 舞台尺寸推导格子大小。
4. 按 row-major 顺序裁出每个格子：
   - `row = floor((cell_index - 1) / 4)`
   - `col = (cell_index - 1) % 4`
   - `left = col * cell_width`
   - `top = row * cell_height`
   - `right = left + cell_width`
   - `bottom = top + cell_height`
5. 对非 EMPTY 格子做绿幕去除，输出透明 PNG。
6. 跳过 EMPTY 格子，或只在 manifest 中记录为空。
7. 生成 manifest，记录素材 id、来源格子、裁剪路径、用途、唯一使用 scene/slide、`reuse_allowed`、是否做过本地归一化。

manifest 必须明确：

```text
asset_id:
source_cell:
path:
usage_scene_slide:
usage_once: true
reuse_allowed: false
reuse_reason: none
scene_job:
layout_zone:
motion:
code_interaction:
must_not_overlap:
acceptance_check:
normalized: true | false
```

如果肉眼可见不是 4x4、格子严重错位或素材明显跨格，不要继续裁剪。先重试生成或切换到单素材生成。

如果使用 `imagegen` skill 的本地绿幕工具，优先使用它安装的 `remove_chroma_key.py`，并使用自动取边缘 key、soft matte 和 despill。

### 8. 为 HyperFrames 创建交接说明

写 HTML 前，先产出交接表：

```text
Scene:
Time range:
Text:
Visual demonstration:
Presentation:
HTML visual style:
Main visual action:
Left copy treatment:
Right visual system:
Motion language:
Image-first implementation:
Code/motion implementation:
Image-code collaboration:
Generated assets:
Asset placement contract:
Remove / avoid:
Timeline beats:
Layering:
Layout / overlap plan:
Noise reduction:
Playback requirement:
GSAP/SVG/Canvas/Three.js hints:
Acceptance check:
```

`HTML visual style`、`Main visual action`、`Left copy treatment`、`Right visual system`、`Motion language`、`Noise reduction` 和 `Playback requirement` 必须从分镜规划延续到 HyperFrames 交接说明中，防止最终 HTML 只实现素材运动而丢失画布、布局、文字密度、主视觉和播放控制。

`Layering` 写视觉层级，`Layout / overlap plan` 写全画面避让与允许重叠。允许重叠时必须说明表达目的；没有表达目的的重叠必须在实现前改布局。

`Asset placement contract` 把素材动作导演卡落到 HTML 实现，必须写：

```text
Asset placement contract:
- asset:
  selector:
  scene:
  exact relation:
  motion owner:
  overlap guard:
  geometry check:
```

示例：

```text
Asset placement contract:
- asset: rich_icons_frame.png
  selector: #scene2 .s2-rich
  scene: 2
  exact relation: placed to the right of #scene2 .s2-plus, compact horizontal cluster.
  motion owner: GSAP y/scale/brightness only; CSS owns layout.
  overlap guard: never overlap plus sign, HyperFrames base frame, title, or right edge.
  geometry check: plusRect.right <= richRect.left and richRect.right <= stageRect.right - 80.
```

`Timeline beats` 必须包含原因和反应：

```text
0.2s title enters
0.6s spaceship enters and accelerates
1.0s speed beam draws under spaceship
1.4s ship time bar compresses
1.6s Earth time bar stretches
2.0s explanation card enters after the visual relation is readable
```

### 9. 调用 HyperFrames 完成本地 HTML

完成素材处理和交接说明后，必须继续调用 `hyperframes` skill 完成最终 HTML，不要停在方案或素材阶段。

执行目标：

- 在当前项目目录或用户指定目录下创建一个可独立打开或可由本地静态服务访问的 HTML composition。
- 默认文件名使用 `index.html`；如果项目已有主入口或用户给了主题名，使用清晰的子目录，例如 `<topic>/index.html`。
- 如果使用了图片、cutout、manifest 等 assets，必须复制到该 HTML 目录下的本地 assets 文件夹中。
- HTML 必须按照前面设计好的分镜、图片优先与代码协同方案、全画面分区和防止无意义重叠方案执行；生成图片承担主要可见主体、组件、人物、模型、道具、场景锚点和质感层，代码动效围绕图片素材完成运动、连接、遮罩、标签、转场和因果反应。
- 最终交付时必须明确告诉用户：HTML 保存在哪里，素材保存在哪里，如果需要本地服务则给出本地 URL 或打开方式。

本环节不是“可选实现”。这个 skill 的最终产物是本地 HTML 动效文件。

### 10. HyperFrames 实现规则

使用 HyperFrames 实现时：

- 加载 `hyperframes` skill，并遵守它的时间线约定。
- 同步注册 `window.__timelines["<composition-id>"]`。
- 根 GSAP 时间线保持 `paused: true`。
- 默认使用 `1920x1080` 横版舞台，并按浏览器窗口等比缩放。除非用户指定其他尺寸，不要把最终作品做成普通网页长页面。
- 默认使用深色电影感科技背景、轻网格、柔和氛围光和细边框；避免纯黑、单一蓝紫渐变、满屏霓虹和无意义背景光效。
- 默认采用左侧少文字大标题、右侧语义化主视觉。左侧文字保持短而有力，整体偏上；右侧主视觉不要过分靠右，要足够大、清晰、居中。
- 每页右侧只保留一个主要视觉系统。浏览器、卡片、手机、图表、关系图、Three.js 场景、粒子和生成素材可以组合，但必须共同服务同一个主视觉动作。
- 优先使用 imagegen 生成画面里的主要可见主体、组件、人物、模型、道具、状态、场景锚点和质感层；不要把可生图且观众会直接看的对象默认改成 CSS/SVG/Canvas 绘制。
- 优先使用 CSS、GSAP、SVG、Canvas 或 Three.js 表达画面关系、路径、遮罩、粒子、标签、转场、状态变化和因果反应，不要把这些可控关系做成静态图片。
- 移动用父级 wrapper，图片自身只做轻微缩放或旋转，避免 transform 冲突。
- 当路径、光束、遮罩、条形或覆盖层能更清楚表达关系时，直接用 HTML/CSS/SVG 添加，但不要因此替代应该由 imagegen 承担的主体、人物、模型、组件或道具。
- 连接线、箭头、光束、扫光和圆环必须对齐明确对象，并表达输入、输出、传输、接入、裁切、发布或收束。不能说明语义的线条、chip、角落块、版本号标签和随机光带都删除。
- Three.js / WebGL / canvas 只能作为语义主视觉或受控背景层。使用生成素材时，优先让素材作为纹理、空间卡片、浮动面板、3D 节点或前景主体参与运动；不要只放空泛粒子背景。
- 画面完成后做一轮降噪，降低辅助线、粒子、扫光、圆环和标签的亮度、数量或层级，确保标题、主体和关键动作最醒目。
- 每幕不要放超过 1-2 个没有互动的装饰性 cutout。
- 每个图集非 EMPTY 元素默认只在绑定的 scene/slide 使用一次；不要在后续 slides 反复复用同一个图集元素。确需复用时，必须有用户要求或 manifest 中的明确复用原因。
- 如果某一幕的主要变化只依赖图片淡入淡出，先回到分镜实现方案，改成明确的代码动效或删除该图片。
- 不要在画面中展示快捷键提示或显眼播放器按钮。右键、方向键和 `PageUp` / `PageDown` 必须能隐藏式切页；切页前如果正在自动播放，切页后继续播放。
- 交付前确认 HTML 引用的素材路径是项目内相对路径，不要引用 `$CODEX_HOME/generated_images/...` 这类临时路径。
- 如果用户只要求保存本地 HTML，不要求渲染视频，就不要默认渲染 MP4。

### 11. QA 清单

交付前检查：

- 每一幕是否都有明确的视觉演示动作？
- 每一幕是否都有默认 HTML 输出风格规划，或明确说明采用用户指定风格？
- 最终 HTML 是否是 `1920x1080` 横版舞台并按窗口等比缩放，而不是普通长网页？
- 左侧文字是否短而有力，是否避免把长稿整段塞进页面，是否为左下角口播人物或留白保留空间？
- 右侧是否只有一个主要视觉系统，主视觉动作是否一眼能看懂？
- 背景、光晕、网格和边框是否服务主体，而不是抢过标题和主视觉？
- 每一幕是否都先做了 imagegen-first 判断，明确哪些可见主体、组件、人物、模型、道具、状态和场景锚点优先生图？
- 每一幕是否都有明确的图片优先与代码协同方案？
- 每个生成素材是否在 `imagegen` 前写了素材动作导演卡，而不是只写“生成图标/图案”？
- 完整作品是否至少调用一次 imagegen，并让生成素材承担明确场景工作？如果没有，是否有用户明确禁止或环境不可用的说明？
- 主要可见对象是否优先由 imagegen 承担，而不是默认用 CSS/SVG/Canvas 重画成简化形状？
- 代码元素是否承担了路径、关系、状态变化、遮罩、粒子、标签、转场等更适合代码控制的部分？
- 生成图片素材是否承担了主体、道具、质感、视觉锚点、复杂形象、cutout、motion-prop 或 scene-backdrop 等适合 imagegen 的部分？
- 每个生成图片素材是否都有场景工作、代码互动方式、布局区域、层级和避让对象？
- 每个生成图片素材是否都有可执行或可肉眼判断的验收点，例如相对位置、最小安全距离或不得重叠对象？
- 全画面是否检查过无意义重叠？所有允许的重叠是否都能说明表达目的？
- 不读长段文字时，观众是否也能看懂画面发生了什么变化？
- 需要独立运动的素材是否被分开生成？
- 图集是否只包含真正需要的素材，未用格子是否留空，而不是用泛泛素材填充？
- 图集每个非 EMPTY 格子是否绑定唯一 scene/slide，且默认只使用一次？
- 是否避免在后续 slides 反复复用同一个图集元素？如有复用，manifest 是否写明用户要求或必要原因？
- 图集提示词是否明确写了 1:1、4x4、16 个格子和 EMPTY 格子？
- 图集提示词是否明确写了每个非 EMPTY 元素的安全内边距和主体大小限制，要求完整主体含发光/阴影/边缘都留在单格内部安全框内？
- 生成图是否视觉上是 4 列 4 行，而不是 16:9、4x3、3x4 或自由排版？
- 如果做了本地补边、缩放、归一化、裁剪或抠图，manifest 是否记录处理方式？
- 图集是否包含真正有场景工作的主体、组件、人物、模型、状态、道具和效果，而不是为了凑数或复用而生成泛用素材？
- 路径、光束、图表、遮罩等更适合代码控制的元素是否仍由代码承担？
- HyperFrames 时间线是否表现了原因和反应，而不是只有淡入或漂浮？
- 是否删除或压低了无明确语义的竖线、横线、chip、角落块、版本号标签、随机圆环、随机扫光和随机光带？
- 动效是否表达生成、接入、传输、拆解、发布、收束等内容语义，而不是只有漂浮、闪烁或淡入淡出？
- 如果使用 Three.js / WebGL / canvas，是否服务内容表达，是否不会遮挡标题、标签、生成素材或关键路径？
- 隐藏式播放控制是否可用：右键、`ArrowRight` / `PageDown`、`ArrowLeft` / `PageUp`、`Home` / `End`；切页前若正在自动播放，切页后是否继续播放？
- 最终 HTML 是否已经保存到本地项目目录？
- HTML 引用的 assets 是否都在本地项目目录中？如果跳过图片素材，是否说明了合法跳过原因，并确认没有残留无用 assets 引用？
- 需要视觉验收时，是否检查关键 DOM 几何关系，例如 `plusAssetsOverlap=false`、`plusLeftOfAssets=true`、`logoTextOverlap=false`、流程箭头不穿过文字、Three.js canvas 不遮挡前景？
- 首次交付默认不做浏览器验收、Playwright 截图或人工看图；只有用户明确要求浏览器/视觉验收，或当前问题必须通过浏览器定位时才做。默认只做必要硬检查，例如文件存在、语法解析、资源路径、manifest、本地服务可访问性、lint 或 validate。

## 输出产物

非简单项目中，在项目里写这些文件：

```text
.motion-director/director-plan.md
.motion-director/imagegen-plan.md（完整作品默认需要；只有用户明确禁止或环境不可用时可省略并说明）
.motion-director/hyperframes-handoff.md
<topic>/index.html 或 index.html
<topic>/assets/ 或 assets/（仅当有本地素材）
```

`director-plan.md` 必须包含分镜、画面效果、默认 HTML 输出风格规划、imagegen-first 图片需求评估、素材动作导演卡、图片优先与代码协同方案、删除/避免项、全画面防止无意义重叠方案、降噪方案、隐藏式播放控制和验收点。不要再把素材角色和互动关系拆成独立必需文件；它们应当融入每一幕的实现方案里。

## 资源地图

- `references/html-output-style.md`：完整默认 HTML 输出风格指南，包含定位、画布、文字、布局、右侧视觉、颜色、动效、logo/截图、常见页面类型、播放交互和验收标准。
- `references/html-code-patterns.md`：完整 HTML/CSS/JS 代码模式，包含基础骨架、舞台背景、标准布局、浏览器/手机/图表/卡片/Three.js 模块、隐藏式播放运行时和验收片段。
- `assets/html-deck-template.html`：可改写的单文件 HTML 起始模板。只在当前任务适合单文件静态 HTML 且没有项目既有入口时使用；使用前必须替换示例内容、素材路径和时间线。
- `scripts/validate_square_atlas.py`：检查生成图集尺寸，区分“可直接裁剪”和“需要先归一化再裁剪”。它不因宽高不能被 4 整除而阻塞正方形或近似正方形图集，也不替代视觉结构验收。

## 小例子

对于这句话：

```text
The sun curves spacetime, and Earth moves along that curved path.
```

不要只生成太阳和地球图标。

导演方案：

```text
Scene: curved spacetime
Core sentence: The sun curves spacetime, and Earth moves along that curved path.
Viewer should understand: gravity is shown as a visible bend and path, not as a magic pull.
Visual demonstration: sun presses into the spacetime grid, curved path appears, Earth follows that path.
Primary change: flat grid becomes curved, then Earth follows the revealed curve.
Presentation: right-side spacetime grid with a generated sun cutout as the visual anchor, curved orbit path, and small Earth node.
HTML visual style: 16:9 dark cinematic tech stage with short left title and one right-side spacetime visual system.
Main visual action: sun presses down, grid bends, orbit path appears, Earth follows.
Left copy treatment: keep one kicker and a 2-3 line Chinese title; reserve lower-left blank space.
Right visual system: single spacetime grid and orbit system, no extra browser, cards, chips, or unrelated labels.
Motion language: generated sun wrapper drops; SVG grid bends and orbit path draws; Earth follows the coded path.
Image-first implementation: generate the sun cutout as the main visible anchor; generate an Earth motion-prop if Earth is visually prominent in this slide; do not generate the grid, path, arrows, or labels because they need precise code control.
Code/motion implementation: draw the grid depression, orbit path, arrows, labels, and path reveal in SVG/CSS; use GSAP to move the generated sun wrapper down, bend the grid, draw the path, and move Earth around a transform-origin or SVG motion path.
Image-code collaboration: generated sun cutout presses into the coded grid; SVG depression and orbit path react to the sun; Earth follows the coded path.
Generated asset direction: sun cutout sits in the gravity-well zone, moves downward only through a wrapper, intentionally overlaps the grid depression, must not cover labels or the orbit path, and passes acceptance when the path remains readable outside the sun body.
Image generation needed: cutout
Image reason: the sun cutout provides a warmer, more readable visual anchor and surface texture than a flat CSS circle, while the causal relationship remains code-controlled.
Remove / avoid: do not generate duplicate sun poses or generic decorative planets for later slides; each generated motion-prop is used only in this scene unless explicitly required.
Layout / overlap plan: sun sits in the upper-left gravity well zone and intentionally overlaps only the grid depression; orbit path stays outside the sun body; labels sit outside the orbit with 80px safe margin; no particle or label crosses the title area.
Noise reduction: remove decorative stars, extra rings, unanchored particles, and labels that do not explain the gravity relation.
Playback requirement: hidden navigation only; right-click and arrow keys switch slides without pausing active autoplay.
Timeline beats: 0.2s title enters; 0.7s flat grid draws; 1.2s sun drops; 1.6s grid bends; 2.0s path reveals; 2.5s Earth starts following the curve.
Acceptance check: without reading the text, the viewer sees cause and reaction: sun bends grid, path appears, Earth follows.
```
