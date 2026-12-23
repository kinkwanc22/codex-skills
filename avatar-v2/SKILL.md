---
name: avatar-v2
description: 用户指定“数字人 2 版”“数字人2版”“数字人二版”或明确要竖屏数字人微留白一笔到底手绘时使用。独立于普通数字人竖屏、横屏、街拍和千川。
---

# 数字人 2 版

以《突破女生预期》手改正文和用户认可的“一笔到底测试｜恒速手绘_微留白轻律动｜3分钟”为验收参考。未指定时做完整独立剪映草稿，命名“数字人 2 版｜主题｜形象”。保留源稿和其他模式。样片只展示正文，开头沿用该篇数字人流程。

1. 核对最新文稿，选定唯一口播，排除备选开头、批注和标题说明。复用 ../avatar-shuping-ziranliu/SKILL.md 的配音、对齐、音频截取、数字人同步与归档步骤。仙宫云生成整篇连续配音，按原文语义分行对齐中文时间轴。已有合格同稿素材先复用。
2. 默认在固定 CTA “另外说一下”首字前切，用户指定切点优先。核实原音和上下句。缺失或多义且无法判断时先确认，避免付费误生成。截取从零到切点的整段音频驱动 HeyGen，一次出镜，默认 Gary 白衬衫眼镜侧脸夜景，可指定其他竖屏形象。虚拟形象 6 专业版、720p、动作“偶尔看向镜头 手部动作”。核对形象和模型，避免重复提交。后台下载到项目，不弹保存框，核验并复制原片到 /Users/kin/工作用（同步）/数字人片段。校正口型后静音数字人视频，全程用原配音。
3. 1080×1920，30fps。切点直入正文，CTA 起到结尾用一张贴题竖图，沿用手改版暗调、顶部声明、左上两行主题、完整未删减版和红色秘标，核实标识符合实际内容。中文单行居中约 y960，无英文、分割页或齿轮。沿用原稿配乐音量。参考样片底片已含包装与原声，新稿应按新内容重建，避免重复叠字或叠音。
4. 手绘从正文开始，时间轴减去正文起点。按连续语义合并短字幕，关键词处起画，按新文案轮换人物、对话、动作、物件和关系图。参考每组约 2–4 秒，过短合并、过长拆分。白线红色笔尖，一支笔不断笔，画布平滑左移，左右约 120px 羽化。按弧长每秒 260px，两组间短线 54px，约 0.21 秒，保持微留白。已画好的轮廓轻微呼吸，局部点跳、心跳或指针动。避免密集贴纸、长空线、按句清屏。
5. 独立透明动效轨 860×430，左上角 (110,1010)。预览合成用直通透明度，剪映用预乘 ProRes 4444。核对切点音画、字幕避让、图意、匀速、淡边、首中尾及全长无断层，长稿注意坐标精度和磁盘空间。检查草稿登记、引用及实际预览，分清后台检查和前台验收。按要求导出。

## 重用绘制程序

在技能目录运行。Python 需要 skia-python、numpy、Pillow，另需 ffmpeg。样机 Python 3.9 可设 PYTHONPATH=/Users/kin/Documents/Codex/2026-12-17/new-chat/work/lib。用新项目绝对路径代替下列文件名。groups.json 是连续数组，每项如 {"start":0,"end":2.6,"symbol":"think"}，单位秒，零起点，末尾等于正文时长，symbol 取 scripts/render.py 的 D 键。scripts/sample.json 仅供复核旧样片，勿套用其图序或时长。

```sh
python3 scripts/render.py groups.json output --check
python3 scripts/render.py groups.json output
ffmpeg -nostdin -n -i output/steady_spaced_alpha.mov -vf 'format=gbrap,premultiply=inplace=1,format=yuva444p10le' -c:v prores_ks -profile:v 4 -threads 4 output/steady_spaced_premultiplied.mov
```

本机样片目录 /Users/kin/Movies/CodexWork/avatar_vertical_expectations_2_1/motion_test_3min，参考 突破预期_恒速手绘微留白_3分钟测试.mp4 和 steady_spaced.py。父目录 build_direct_cut.cjs 可参考开头衔接。测试构建脚本绑定旧稿、三分钟和烘焙底片，只参考轨道结构。新建项目按需改写副本。
