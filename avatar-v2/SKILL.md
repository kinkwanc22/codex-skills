---
name: avatar-v2
description: 用户指定“数字人 2 版”“数字人2版”“数字人二版”或明确要竖屏数字人字幕下方纵横顺笔手绘时使用。独立于普通数字人竖屏、横屏、街拍和千川。
---

# 数字人 2 版

默认制作完整独立剪映草稿“数字人 2 版｜主题｜形象”。以用户验收的《五大暗黑法则｜纵横顺笔手绘测试》为准，自动包含《三天与三个月》式纵横手绘。样片仅展示正文，正常新稿仍做完整数字人开头。保留原稿，不改其他剪辑模式。

1. 核对最新文稿，选定唯一口播，排除备选开头、批注和标题说明。复用 ../avatar-shuping-ziranliu/SKILL.md 的配音、对齐、音频截取、数字人同步与归档步骤。仙宫云生成整篇连续配音，按原文语义分行对齐中文时间轴。已有合格同稿素材先复用。
2. 默认在固定 CTA “另外说一下”首字前切，用户指定切点优先。核实原音和上下句。缺失或多义且无法判断时先确认，避免付费误生成。截取从零到切点的整段音频驱动 HeyGen，一次出镜，默认 Gary 白衬衫眼镜侧脸夜景，可指定其他竖屏形象。虚拟形象 6 专业版、720p、动作“偶尔看向镜头 手部动作”。核对形象和模型，避免重复提交。后台下载到项目，不弹保存框，核验并复制原片到 /Users/kin/工作用（同步）/数字人片段。校正口型后静音数字人视频，全程用原配音。
3. 1080×1920，60fps。切点直入正文，CTA 起到结尾用一张贴题竖图，沿用手改版暗调、顶部声明、上方居中三行主题、完整未删减版和红色秘标，核实标识符合实际内容。按下表区分开头和正文，中文单行水平居中，不加英文翻译字幕、分割页或齿轮。手绘内保留英文短词。沿用原稿配乐音量。参考样片底片已含包装与原声，新稿应按新内容重建，避免重复叠字或叠音。
4. 分开记录切图点 B 和起笔点 H。B 为“另外说一下”首字，此时数字人结束，正文单图定格，标题和中文字幕正常显示，口播连续，画笔和线条均不出现。说完“另外说一下”后，下一句开口才是 H，不等整段 CTA 结束。按实际口播对齐，若同一字幕含下句则按词切开，不固定秒数。动效轨和预览均从 H 开始，绘图分组只取 H 之后的内容，时间轴减去 H。
5. 默认调用本技能 scripts/render_flow.py。沿用 ../shouhui-ban-dongxiao/SKILL.md 的 flow2 顺笔和英文 V2 笔刷，限定在字幕下方整个区域。跟随笔尖横向连接、纵向展开分支、折返串联，边画边出现。白色英文短词、批注、人物与语义图标由连续红线串起。旧笔迹渐淡但留在画面中，镜头从 H 起持续向下推进到视频最后一帧。横向分支可以左右折返，纵向镜头不回头、不停住。中途和片尾都不拉远收图，不清屏，不从空白重新起笔。按口播重新规划节点、时码和图案，避免横向跑马灯、等距往返排列、逐句清屏或整屏同时出现。旧版横条不叠加，旧 scripts/render.py 仅供历史回溯。
6. 透明轨独立可调，900×580，60fps，预乘 HEVC 透明通道轻量版 MOV（macOS hevc_videotoolbox，BGRA，hvc1，-q:v 50，-alpha_quality 0.55）。适配画布宽度后按下表定位，实际覆盖 1080×696，从画布 y=1224 到底边，四边轻微羽化。剪映直接使用预乘素材。另做预览时先反预乘再缩放，按 H 对齐，保留原声音轨。优先保留可编辑标题和字幕；对已有手改片替换动效时，若只能用用户导出定稿做底片，原样保留标题、字幕和声音，移除旧手绘，告知文字已合并。禁止用近似背景、字体或重新绘制的替代包装冒充原片。

## 默认版式（《男女博弈的五大暗黑法则》手改定稿）

以后每条数字人 2 版均按下表制作，优先于旧样片、旧构建脚本和普通竖屏预设。坐标为剪映面板值。

|元素|字体|字号|缩放|X|Y|
|---|---|---|---|---|---|
|开头字幕（B 前）|研宋体|9|100%|0|0|
|正文字幕（含“另外说一下”，B 起）|研宋体|8|100%|0|-381|
|主标题（B 起）|俪金黑|13|116%|0|1161|
|完整未删减版（B 起）|俪金黑|15|66%|266|758|
|手绘轨（H 起）|—|—|100%|0|-1224|

中文字幕使用原生研宋体白字和柔和阴影，不套粗描边。主标题白字黑边，上方居中三行，按本篇主题和两句要点重新断行。完整未删减版在标题下方偏右，红色秘标紧贴其右侧、垂直居中。过长字幕按口播拆句，不自动缩字号。仅继承版式，不固定样本图片或文案。

构建新草稿必须在写入前调用 scripts/layout.py 或等价实现。传入剪映片段及关联文字素材，使用经核验的研宋体（7130644288047682085）与俪金黑（6740499317733200388）素材作字体来源，需本地文件可用，禁止静默回退系统字。按剪映 X/1080、Y/1920 写入 transform，勿把预览像素直接当面板值。示例变量为新稿对象，B_us 单位微秒。

```python
from layout import apply, subtitle
apply('title', title_seg, title_mat, hei_donor)
apply('edition', edition_seg, edition_mat, hei_donor)
for seg, mat in subtitle_pairs:
    subtitle(seg, mat, B_us, song_donor)
apply('drawing', drawing_seg)
```

交付前核对所有字幕段的字体资源、字号、缩放和位置，抽看开头、B、H、正文和结尾，确认三行标题与标记不重叠、正文字幕下方留出手绘空间。

## 口播配图

scripts/render_flow.py 已自动加载 scripts/scene_icons.py。新稿先按每个语义段的动作、场景、情绪挑图，结合既有图标和原生人物。相邻节点避免重复同一图形，同一主题用不同侧面推进。例如从发消息到对方迟迟未回，再到停止追问，可依次用 typing、no_reply、muted。不要机械轮播或加密原来的节点。保留主笔、红线、摄像机与字幕布局。新增图形自身按路径长度逐笔显现，红色细节轻微律动。

图案.json 每项如 `["table_talk", 12.4, 520, 300, 1.0, -4]`，依次为键名、相对 H 的秒数、画布世界坐标 X 和 Y、缩放、角度。根据相机轨迹选位，避开文字与连线，留足绘制时间。新增图标放在图案层，不写入 main。大场景和复杂手势仍用主分镜绘制。

- 聊天互动用 正在输入 `typing`、已读回执 `seen`、等回复 `no_reply`、语音消息 `voice_note`、撤回消息 `recall`、暂停联系 `muted`。
- 见面约会用 隔桌聊天 `table_talk`、咖啡约会 `coffee_date`、相约地点 `meet_pin`、并肩散步 `walk_pair`、看电影 `movie_night`、鲜花邀约 `bouquet`。
- 情绪变化用 心动 `heartbeat`、关系降温 `cooling`、怦然一瞬 `spark`、表面情绪 `mask_face`、反复内耗 `overthink`、失落 `broken_heart`。
- 关系进退用 相互吸引 `magnet`、保持距离 `space`、主动靠近 `closer`、逐渐疏远 `drift`、建立信任 `trust`、放下防备 `unlock`。
- 判断选择用 两种选择 `fork_path`、观察细节 `lens`、筛选标准 `filters`、方向感 `compass`、契合度 `puzzle`、打破预期 `surprise`。
- 成长投入用 时间投入 `invest`、消费成本 `wallet`、慢慢成长 `seedling`、能量消耗 `battery`、自我价值 `crown`、突破瓶颈 `summit`。
- 初次认识用 挥手招呼 `hello_wave`、互留联系 `exchange`、四目相对 `eye_contact`、朋友介绍 `mutual_friend`、扫码添加 `scan_code`、打破冷场 `icebreaker`。
- 约会安排用 临时改约 `reschedule`、取消见面 `missed_date`、打车赴约 `taxi_ride`、餐厅订位 `reservation`、匆忙赶来 `late_arrival`、分摊账单 `split_bill`。
- 相处细节用 共撑一把伞 `umbrella_pair`、分享耳机 `share_music`、合影留念 `photo_together`、碰杯庆祝 `toast`、一起做饭 `cook_meal`、到家报平安 `home_safe`。
- 情绪反应用 害羞脸红 `blush`、偷偷观察 `side_glance`、无奈叹气 `sigh`、突然惊讶 `surprised`、压着火气 `angry`、委屈落泪 `tears`。
- 沟通分歧用 打断对话 `interrupt`、认真倾听 `listen`、理解偏差 `misread`、先缓一缓 `cool_off`、和好如初 `make_peace`、兑现承诺 `promise`。
- 个人生活用 健身训练 `workout`、工作事业 `career`、整理形象 `self_care`、独自旅行 `travel`、好好睡觉 `sleep`、存钱规划 `save_money`。
- 线上社交用 发朋友圈 `post_photo`、给动态点赞 `like_post`、发好友申请 `add_friend`、取消关注 `unfollow`、视频通话 `video_call`、收藏备用 `save_post`。
- 肢体语言用 抱起双臂 `arms_folded`、耸肩摊手 `shrug`、击掌庆祝 `high_five`、倾身倾听 `lean_in`、转身离开 `turn_away`、并肩坐下 `sit_close`。
- 相遇地点用 书店偶遇 `library`、公园长椅 `park`、逛街购物 `shopfront`、现场演出 `concert`、电梯碰面 `office_lift`、夜市小吃 `night_market`。
- 长期相处用 异地相处 `long_distance`、纪念日 `anniversary`、一起搬家 `moving_in`、分担家务 `chores`、共同规划 `joint_plan`、确定关系 `commitment`。
- 心理变化用 理想化滤镜 `rose_glasses`、情绪起伏 `rollercoaster`、陷入循环 `loop_thought`、认知盲区 `blindspot`、心理压力 `pressure`、放下执念 `let_go`。
- 生活节奏用 清晨问候 `morning`、深夜独处 `midnight`、加班忙碌 `overtime`、专注当下 `focus_mode`、放慢节奏 `slow_down`、重新开始 `restart`。

## 验收基准与执行

- 验收工程 /Users/kin/Movies/CodexWork/avatar_v2_dark5_1224/flow_test，参照其中的 五大暗黑法则｜纵横顺笔手绘测试.mp4、draw.py、adapt.py、分镜.json、图案.json、preview.sh。不要运行原工程覆盖文件。相邻 trial_lower 是被否决的旧版。
- 字体、阴影、画面及包装对照 /Users/kin/工作用（同步）/自然流/数字人 2 版｜男女博弈的五大暗黑法则｜Gary 白衬衫｜定稿(1).mp4 的正文，勿继承其中的旧动效。新片按内容重新选图和标题。
- 新建工作目录，按验收工程结构准备 分镜.json、图案.json 及 edit.json。分镜包含连续主笔 main、辅助批注 annotations、图标 icons、镜头 camera 和禁用片内拉远的 pullback（大于全片手绘时长）。按新口播重排整条路径，保持纵横分支和连贯运镜。分镜 write 的中文占位词长度控制英文宽度。edit.json 中 total_frames 为 H 至片尾帧数，words 为按 main 中 write 顺序排列的英文短词数组，notes 为按 annotations 顺序排列的批注数组，单词不含空格。不要沿用样片帧数、词表和固定切点。
- 新稿先整理全片口播语义节点 events.json，每项为 [绝对秒数, 口播片段, 英文短词, 图标键]。第一项从 H 开始，末项覆盖最后一句。按语义约每 3～4 秒一个节点。timing.json 需要 H 和 end（全片结束秒数）。运行下方生成器一次即可。按本篇语义审图，必要时调整分支和批注，始终保持 continuous 为 true、镜头 Y 严格递增、主笔 write/link 串联，人物和图案放图案层。
- 在新目录运行以下命令。需本机 flow2、skia-python、numpy、Pillow、ffmpeg。无论时长，每条作品只生成一份全局分镜、一份图案表和一份 edit.json。长片只在编码时分段，所有区间使用同一目录的全局帧号、笔路、历史笔迹和镜头，绝不按段重建分镜、重置时间或套回样片开头。每个渲染区间左闭右开，输出文件按起始帧命名，可按帧序直接串接到同一剪映轨道，避免重新编码。

```sh
export PYTHONPATH=/Users/kin/Documents/Codex/2026-12-17/new-chat/work/lib
renderer=/Users/kin/.codex/skills/avatar-v2/scripts/render_flow.py
python3 "$(dirname "$renderer")/continuous_plan.py" events.json timing.json
python3 "$renderer" test
frames=$(python3 -c 'import json; print(json.load(open("edit.json"))["total_frames"])')
python3 "$renderer" 0 "$frames"
```

交付前核对 B 到 H 无笔迹、H 后按口播起笔，抽查纵向分支、横向连接、旧笔保留、字幕避让、每个编码接缝前后及片尾。确认主笔无间断，镜头纵坐标持续增加，旧图自然移出上缘，末句仍在向下画。核查全长音画同步、素材引用、草稿登记和解码，区分后台核查与剪映前台验收。按要求导出。

## 轻量版交付
数字人 2 版默认直接生成轻量透明 MOV，不保留 ProRes 大中间片。使用本目录 scripts/render_flow.py，避免复用旧工程的 ProRes 编码参数。缺少 VideoToolbox、Swift 或校验失败时先报告，不静默切换格式。校验采用 AVFoundation 实际解码、透明标记及帧数，不能仅看 ffprobe 的 yuv420p。合成预览也要用支持 HEVC Alpha 的解码器。首次剪映导出或升级后检查底图是否透出，区分系统解码与剪映实际验收。成片和其他剪辑模式的编码保持原样。
