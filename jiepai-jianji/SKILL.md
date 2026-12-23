---
name: jiepai-jianji
description: Local street-shot and 自然流千川 editing workflow for Chinese narration videos and Jianying drafts. Use when the user asks for 街拍混剪动效版, 街拍剪辑, 自然流千川, 街拍素材随机剪辑, 口播音频配素材, 按句尾切换素材, 静音点切换素材, 逐字对齐剪视频, 剪映街拍草稿, or wants to turn a video-material folder plus narration audio plus script/docx into a 16:9 horizontal 30fps video.
---

# 街拍剪辑

明确要求「街拍意识流混剪」或「意识流街拍混剪」时，优先执行[街拍意识流混剪](../jiepai-yishiliu-hunjian/SKILL.md)。首镜开头库特写，随后每 5～8 个街拍插 1 个开头库片段。其余普通街拍与动效流程不变。

## 男性千川街拍混剪动效版（2026-12-20 用户定稿）

仅在制作男性千川「街拍混剪动效版」时优先执行本节，覆盖下文普通街拍的片头、包装、水印和帧率默认值。普通街拍、横屏自然流和女客流程各自保持原规则。

1. 按本条实际口播和片头确定动效首帧 F（从 0 计）。有同稿横屏自然流动效版时，与其定格起笔帧同步。首镜时长、镜头数和 F 均随稿确定。
2. 第 0 至 F−1 帧全部用去水印开头库，单段不足就接其他合适片段。库内可叠化，禁止提前混入街拍。优先近期入库、衣着保守、视角自然且贴合文案情绪的镜头，避开露胸、敏感特写和低角度跟拍。
3. 从 F 帧切入街拍，同时开始动效。街拍持续播放、正常换镜，不定格、不切静图。动效连续至片尾，不能中途消失再回到底片。
4. 沿用 1920×1080、60 fps、口播配乐和 4 秒一轮呼吸暗角。先拼好无字幕、无标题、无品牌包装及浮动水印的底片，再走「动效 1 千川用」顺笔版。回传后只做一次 0.9 秒柔和入场，最后加白色研宋字幕。
5. 核对成片前 F 帧均来自开头库，首个街拍画面与动效起笔同帧，余下动态背景和动效覆盖至尾帧。确认音画同步、字幕完整及 60 帧输出。

对照《颜值天花板与情绪波动》04，工程 wave6_1220 的 T/final_plan.json 和 04_boundary.json。样片前三段共 524 帧（约 8.73 秒），仅作对照，勿固定套用。


## 横屏完整包装统一（用户2026-12-02）

制作横屏时先读取 [1202横屏固定包装](../hengping-fixed-packaging/SKILL.md)，以用户手改的「03_原爆款开头与约会精简｜CTA2｜1202融合试稿」完整包装覆盖旧默认；所有横屏模式统一，竖屏不自动套用。该母版已含水印56，只保留一套；不要把目录内较旧的10轨plaintext当成最新母版。原有内容流程与本次文案、配音、CTA要求继续执行。


## 横屏统一水印（2026-11-23）

凡交付横屏视频，制作结束前读取并应用 [横屏固定水印56](../hengping-watermark/SKILL.md)，保留“我的预设56”两层文字、透明度和移动关键帧，覆盖完整视频；只加一套。该要求同样适用于风险版与旧包装，水印与原有包装并存，不改文案音频，不自动套到竖屏，也不追溯覆盖已交付稿。


## 开头混剪独立路由（2026-11-10命名）

用户指定“开头混剪”“开头库混剪”或“开头库非街拍混剪版”时，优先读取 [开头混剪](../kaitou-hunjian/SKILL.md)：开头、正文和CTA全程从去水印开头库选非街拍视频，不回普通街拍正文、不接单图。沿用该分支已保存的字幕/声音/滤镜/叠化与原生登记规则。普通“街拍混剪”仍按本技能原流程，不因新名称改变其默认素材源。


## 千川用途统一尺度（2026-11-05）

版本先行：用户可调用“过审版”或“风险版”；先按共享标准的版本路由选择。以下新增保守尺度仅约束过审版；风险版读取其保存的旧流程快照，不自动改成过审版。

用于千川广告或接千川CTA时，先完整读取[千川文案统一尺度](../qianchuan-copy-standard/SKILL.md)。热门原开头能留就留，必要时只改有问题的词组，不更换钩子；正文、CTA、音频、字幕、品牌包装与画面整体复核，不承诺课程效果，不以旧固定版本为豁免。正常街拍可继续用，但开头库、CTA和所有附加层同样保守筛选；历史“开头无限制”不再作为默认。单次获准跳过开头库不成为全批永久授权。普通非千川任务不自动套用广告改稿；旧文件和已交付稿不追溯覆盖。

## Goal

Create a 16:9 horizontal MP4 from:

- a folder of street-shot/B-roll video clips
- one narration audio file
- one narration script, usually `.docx`, `.txt`, or `.md`

Prefer cuts at real sentence endings. Use word timestamps from Whisper/faster-whisper when available, then choose cut points every 5-10 seconds near sentence endings and nearby silence points. Keep 30fps, 1920x1080, H.264, and AAC audio for rendered MP4 output. For Jianying drafts, follow the subtitle, mute, transition, and visual-safety rules below.

## Capabilities

- Resolve input directories into one audio file, one script file, and a pool of B-roll clips.
- Filter source clips by duration and bitrate before rendering.
- Detect narration silence points with FFmpeg.
- Read `.docx`, `.txt`, and `.md` narration scripts.
- Split scripts into sentence candidates.
- Optionally transcribe narration with faster-whisper word timestamps.
- Align script sentence endings to ASR word timestamps when `--timed-json` is available.
- Cut clips every 5-10 seconds near sentence endings and silence points.
- Randomize B-roll source clips while avoiding repeated adjacent source files when possible.
- Render 1920x1080 30fps H.264/AAC MP4 output.
- Write a `.manifest.json` with cut points, source clips, segment durations, and alignment stats.

## Resources

- `scripts/make_street_cut_video.py`: Main renderer. Selects source clips, calculates cut points, renders silent segments, concatenates them, adds narration audio, and writes a manifest.
- `scripts/transcribe_words.py`: Optional faster-whisper transcription helper. Generates word-level timestamp JSON for tighter sentence-end alignment.
- `agents/openai.yaml`: UI metadata for display name, short description, and default prompt.

## Default Paths

- Default Windows street-shot/B-roll material directory: `E:\工作用\视频素材\街拍片段`.
- 新增并用街拍库（用户2026-11-05更新）：`/Users/kin/男性素材库/00_待分类/太古里_可用片段`。与旧街拍库共同参与正文和CTA的语义/情绪选材，不替换旧库、不设机械配比；不因同名就与 `/Users/kin/Downloads/太古里_可用片段` 视为相同内容或全部已审，按实际路径及源文件哈希核对审查记录与同源去重。
- 新增库必须注意审核：优先已筛选且记录可核验的文件，仍复查实际剪入区间和文案组合；普通短裙、露肩、正常贴身及少量自然露腰不单独淘汰，仍排除浴袍、明显露胸、深露背至腰、刻意胸臀腹局部构图、挑逗/性暗示动作。检查黑帧、跳切和停顿，不能因目录叫“可用”直接放行；水印/原字幕不作为本次衣着筛选淘汰依据，成片中的去除/遮挡处理另行检查。记录本地视觉检查与平台审核为不同状态，不保证通过。
- Preferred first-segment material directory (用户2026-11-05最新更新): `/Users/kin/男性素材库/00_待分类/可用开头库_去水印/`。街拍开头改用此去水印库；原本机未处理库及旧 Windows `E:\工作用\视频素材\街拍片段\可用` 仅保留，不静默回退。去水印同源文件沿用原画面组和使用历史，不因哈希变化重置轮回；按画面与原文件对应关系复核实际区间。
- When the user provides only narration audio and script, use this directory as `--videos` unless they name another material folder.
- 每次制作显式传入本批实际开头库；首选本机库，若不可访问、轮回组数或合适区间不足，先记录具体原因再考虑旧库备用，不静默回退。此更新仅改变街拍开头素材源优先级，不更换正文/CTA库、包装、画幅或审核版本；目录名“可用”不等于使用区间免检。
- Keep outputs in the current thread's `outputs/` folder unless the user asks for another destination.

## 街拍开头跨批轮回（用户确认）

街拍开头必须轮回使用：**按画面组用完一轮，再进入下一轮**，不得每批重建一份七条小池，也不能只换文件名、裁切或同场景动作就声称换新。执行普通街拍开头选材前，读取 [references/opening-rotation.md](references/opening-rotation.md)，使用其中的持久台账及计划/提交流程。它只管理街拍开头，不改变正文、CTA、自然流女主台账或已交付草稿。

## AI混剪：仅换素材源与跨视频冷却（用户确认）

要求「竖屏 AI 预设混剪」或「竖屏 AI 混剪预设版」时，进入 [竖屏 AI 预设混剪](../shuping-ai-yushe-hunjian/SKILL.md)。

AI混剪沿用当前街拍混剪的剪辑、字幕、声音、特效和转场，只把普通街拍视频换成AI视频，不套自然流单图包装或独立AI换镜节奏。可加入156女主目录中的视频；语义匹配是参考，不强求逐句直译，但相邻镜头必须在场景、动作或构图类型上交错，不能仅把同场景换女主当作多样化。

普通AI视频执行**三条视频冷却**：在第N条使用后，第N+1、N+2条禁止使用，最早第N+3条（第1条用过，最早第4条）恢复候选；本条仍不能重复同源。所有连贯试剪、批量制作和跨批次共用持久记录，不得每次重置。执行前读取 [references/ai-source-cooldown.md](references/ai-source-cooldown.md)，用 `scripts/ai_source_cooldown.py` 检查选材并在正式交付时提交记录。它只约束AI混剪普通视频源，不改变Windows街拍开头轮回、自然流女主台账或固定品牌包装。

## Requirements

- Use Python 3.
- Use FFmpeg and ffprobe, either on `PATH` or passed explicitly through `--ffmpeg` and `--ffprobe`.
- Use `faster-whisper` only when generating word timestamps with `scripts/transcribe_words.py`.
- On Windows, run validation or Chinese-output Python commands with `python -X utf8` if default GBK decoding causes Unicode errors.

## Workflow

1. Resolve inputs.
   - If the user provides a directory for audio, choose the most relevant audio file inside it.
   - If the user provides a directory for script, choose the most relevant `.docx`/`.txt`/`.md` inside it.
   - Use `rg --files`, `Get-ChildItem`, `ffprobe`, and short metadata checks before rendering.
   - Apply a strict platform-vulgarity gate to every candidate, not merely a nudity check. Reject visible cleavage, deep low-cut/exposed-chest shots, lingerie/bikini-style framing, and shots that deliberately emphasize the chest. Always hard-reject bathrobes, sleep robes, hotel robes, towel robes, bath-towel wraps, and equivalent bathing attire, even when broader clothing or vulgarity screening has been disabled for the candidate pool. Also reject sexually suggestive framing or behavior even when everyone is fully clothed: beds/bedrooms or reclining intimate poses, shower/bath/towel scenes, clothing-removal implications, massage or body-care intimacy, kissing or pressed-body contact, teasing or seductive gestures, suggestive boyfriend-POV touching, and fetish-like close-ups of feet, legs, waist, buttocks, chest, lips, or neck.
   - Treat private-room, nightclub/bar, and night-car scenes conservatively when alcohol, touching, camera proximity, gaze, posture, or body emphasis creates sexual tension. Neutral conversation in those locations is acceptable only when the exact selected range is clearly nonsexual.
   - Prefer public, neutral, everyday alternatives: streets, parks, cafés, restaurants, offices, shopping, travel, ordinary driving, work/life actions, and conversation at a normal interpersonal distance.
   - Sample at least opening, 25%, middle, 75%, and ending frames for AI or unfamiliar footage, then inspect the exact source range that will appear in the timeline. A safe opening/middle/ending does not clear unsafe action between samples. If uncertain, reject the source.
   - Apply the same screening to the `可用` opening-material folder. Maintain a rejected-source list so an excluded source cannot be drawn again in later batches.
   - Apply the same gate to CTA footage, CTA emphasis overlays, and every later-added visual layer. A CTA section is not exempt from visual-safety review.
   - After a platform rejection for `低俗`, mark every source used in the rejected draft as `needs re-review`; do not automatically reuse it merely because it passed an earlier local review.
   - Build a content profile for every accepted source: scene, people, action, mood, relationship state, and useful semantic tags. For each narration segment, select footage by matching the actual copy meaning to those profiles; do not assign sources by simple filename order, round-robin rotation, or pure random concatenation.
   - Detect identical or highly similar opening frames across candidate videos. Within one finished draft, each opening-frame group may be used at most once, even when the underlying files or later motion differ. Also avoid placing several clips from the same scene family consecutively when a semantically suitable alternative exists.
   - For a multi-draft batch, plan footage globally before writing any draft. Maintain a batch-wide usage ledger for source files, opening-frame groups, scene families, and CTA packs. Do not independently run the same greedy selector for every manuscript and then describe the reordered result as varied or semantically matched.
   - Prefer one use per source across the whole batch. When the reviewed pool is too small, distribute reuse evenly at the lowest mathematically feasible ceiling; no small group of high-scoring clips may appear in every draft. Expand and review the pool when the resulting overlap would still be visibly repetitive.
   - Give each draft a distinct visual fingerprint based on its topic, such as observation/analysis, messaging/decision, shared activity, relationship progression, conflict/boundary, business/value, or emotional conversation. Scene quotas and emotional progression should differ between drafts instead of merely changing clip order.
   - For AI-mixed drafts, choose AI versus real footage from the meaning and emotional need of each segment. Fixed AI/real alternation, fixed ratios applied to every manuscript, and category-first assignment are prohibited. Every mixed draft must still contain both types unless the user requests pure AI.
   - Treat the CTA as part of batch diversity rather than an exempt fixed tail. Use at least three visually distinct CTA packs for a batch, never repeat the same complete CTA sequence, and do not give neighboring drafts the same pack. CTA footage remains subject to semantic matching, safety review, muting, and the batch-wide reuse ledger.
   - If a source must be reused in another draft, use a meaningfully different safe source range when duration permits. Reusing the same opening frames with a different order does not count as diversity.

2. Locate FFmpeg.
   - Prefer an explicit local FFmpeg path if already known in the thread.
   - Otherwise use `ffmpeg`/`ffprobe` on `PATH`.
   - On this Windows setup, a known working pair may be under `ffmpeg-bin\...\bin\ffmpeg.exe` and `ffprobe.exe`.

3. Generate word timestamps when the user asks for real alignment or when quality matters.
   - Run `scripts/transcribe_words.py` with a faster-whisper runtime.
   - Start with `base` for a quick test.
   - Use `medium` or `large-v3` for a more accurate final pass if the user accepts the slower runtime.

4. Render with `scripts/make_street_cut_video.py`.
   - 本机执行显式传入 `--opening-videos "/Users/kin/男性素材库/00_待分类/可用开头库_去水印/"`。Windows 执行先将所选本机开头安全暂存到可访问路径并记录原路径/哈希，不把 Mac 路径直接传给 Windows，也不因执行端不同恢复旧库优先级；库不可用时记录缺口，不自动回退未去水印版。
   - If `--opening-videos` is omitted, the renderer automatically uses a `可用` subfolder under `--videos` when it exists.
   - Use `--cut-mode timed-sentence-silence` when a timed JSON exists.
   - Use `--cut-mode sentence-silence` when no timed JSON exists but the script should still influence cut points.
   - Use `--cut-mode silence` when only audio pauses should drive cuts.
   - Use `--min-source-duration 8` and `--min-source-bitrate 5000000` for cleaner material selection.
   - For direct MP4 renders, keep `--fade-duration 0` unless the user explicitly asks for crossfade. Jianying draft transitions are handled separately under the rules below.

5. Verify before reporting done.
   - `ffprobe` the output video stream: width, height, frame rate, duration.
   - `ffprobe` the audio stream and format duration.
   - Inspect the generated `.manifest.json`.
   - Extract one preview frame and inspect it if visual verification is useful.
   - For street-shot batches, record the number of screened sources, the number rejected for revealing or sexually suggestive imagery, and confirm that both sampled frames and every exact selected source range passed.
   - For semantic B-roll or AI-material drafts, record the narration text covered by every video segment, the chosen source profile, and the matched semantic tags or editorial reason. Verify per draft that source-file duplicates are zero, opening-frame-group duplicates are zero, and consecutive same-scene runs are zero unless a deliberately continuous action requires an exception documented in QA.
   - For every multi-draft batch, also report total placements, unique source count, reuse-frequency distribution, sources appearing in every draft, average pairwise source-set Jaccard overlap, same-position reuse rate, dominant-scene share, and CTA pack/sequence identity. A reordered sequence of substantially the same source set is a QA failure even when each individual draft has no internal duplicates.
   - Default batch diversity gates: no source may appear in every draft; average pairwise source-set Jaccard overlap should be at most `0.35`; same-position reuse should be at most `0.10`; and one scene family should not exceed `35%` of placements unless the manuscript clearly requires it and QA records the reason. If the reviewed pool cannot satisfy these gates, expand/review the pool or report the shortfall before delivery instead of silently recycling it.
   - Report the output path, duration, segment count, and whether word-timestamp alignment was used.
   - Distinguish `local visual QA passed` from `platform approved`. Never describe a draft as platform-safe, approved, or passed review until the platform has actually accepted it.

## Jianying Draft Rules

### 草稿命名

- 所有街拍、自然流千川和本地素材混剪草稿标题必须包含实际使用女主的三位稳定编号，例如 `134`。
- 固定格式：`版本类型｜女主134｜主题｜日期`。不得只写服装描述、单个素材文件名或不带编号的女主名称。
- 单条草稿内标题编号必须与视频、图片及 CTA 的实际女主一致；批量 QA 记录 `female_lead_id` 和最终标题。

- The official name of the calibrated Qianchuan short-form paradigm below is `自然流千川`. Treat that exact phrase as a request to use this full rule set. It is distinct from the ordinary street-shot version, pure-AI version, and the separate `横版自然流` workflow.
- Body and fixed Qianchuan CTA subtitles in `千川短版` drafts use Jianying `研宋`, size `7`, with shadow enabled and stroke/outline disabled. If stroke is already on, turn it off. Keep fixed brand-packaging text in its template style. This size-7 rule applies to the new Qianchuan-short paradigm and supersedes earlier size-6 Qianchuan-short settings; do not retroactively alter unrelated or already accepted non-short drafts unless requested.
- For Qianchuan short-version drafts with the fixed conversion CTA, keep the confirmed CTA text, audio, subtitle content, and structure unchanged. The expanded body must not contain another CTA. Measure the merged audio rather than estimating from character count: body narration plus fixed CTA must be at most `298` seconds so the finished video remains safely under five minutes. If it exceeds the gate, compress and regenerate only the body; never speed up, trim, or rewrite the fixed CTA.
- Set every video-type segment volume to `0`, including body footage, CTA footage, CTA emphasis overlays, brand video layers, and video overlays added later. Keep sound only on explicitly designated narration or music tracks.
- In the new `千川短版` paradigm, keep the main video track empty. Put every visual material on overlay/PIP tracks (`flag: 2` in plaintext Jianying draft JSON), including ordinary video, still images, CTA visuals, emphasis clips, brand images, and decorative visual layers. Text, subtitles, narration, and music remain on their own track types. Verify that no populated video track is marked as the main track.
- In the new `千川短版` paradigm, determine the opening/body boundary from copy meaning, never from a fixed timestamp. The opening includes the result promise (`能拿到什么样的结果`), inventory/setup phrasing (`盘点`), `这个感觉`-style setup, and all continuation before formal instruction begins. The body begins only at the first real teaching unit, commonly `第一…`, `一、…`, or an equivalent reviewed transition. The decomposed preset body-packaging texts (for example `完整未删减版`, `2026年最新社交技巧`, the topic-analysis line, and the explanatory line) must all start exactly at that semantic body boundary and must not appear during the opening. Keep the opening title and full-duration disclaimer governed by their own template timings. Record the detected marker text and timestamp in QA; if no reliable boundary is found, require manual review instead of guessing.
- Use that same semantic boundary for the visual mode switch. All dynamic opening videos must end exactly at the body boundary; from the first body frame through the end, the main visual must be a still image rather than video. The small icon/sticker on the yellow preset track must start at the same body boundary as the four body-packaging text layers. Verify `dynamic_video_end == body_start == still_image_start == yellow_icon_start`, with no dynamic video leaking into the body.
- In this new Qianchuan-short paradigm, the body uses exactly one still image from the locked female folder; do not rotate multiple body images. The opening may use multiple horizontal videos from that same female folder. Keep every opening clip at normal playback speed, never stretch a shorter source to fill time, and trim before any generated-video tail hold. Place opening cuts roughly every `3-5s` at subtitle boundaries or nearby genuine silence whenever possible.
- The semi-transparent title in the upper-left is opening-only. It must begin at the start of the timeline and extend through the complete opening, ending exactly at the same semantic body boundary. Its text box is left-aligned and placed flush to the left canvas edge; do not preserve the template's inset margin. Verify both the horizontal transform and `opening_title_end == dynamic_video_end == body_start == still_image_start == body_packaging_start == yellow_icon_start`.
- For the 56-female-lead material paradigm, lock exactly one top-level female folder before selecting visuals for a finished video. Every opening horizontal video and every body horizontal still in that finished video must come from that same female folder; never mix female identities within one timeline. Reject `错误版` assets, verify actual horizontal dimensions rather than trusting file names, and record `female_lead_folder`, source paths, and a `same_female_lead` assertion in QA. A later finished video may use a different female folder, but it must independently satisfy the same one-lead rule.
- For `自然流千川`, female-lead selection is globally consumptive across delivered drafts and batches. Before planning a batch, read `/Users/kin/工作用（同步）/图/长视频用图/2026-08-27_56位女主_Lovart五套竖屏/.records/natural_flow_used_female_leads.json` and exclude every recorded lead ID. Compare by the stable three-digit lead ID, not the descriptive folder suffix, because `(带视频)` and renamed aliases can refer to the same woman. Assign a different unused lead to every draft in the new batch; once a draft has been created and exposed to the user for review, append that lead to the ledger even if the draft is later deleted or replaced. Never treat deletion, renaming, a different clip order, or a different folder alias as making the lead unused again.
- If the remaining unused leads do not provide enough horizontal, visually safe video-and-still sets for the whole batch, stop before writing or replacing drafts and report the exact shortage. Do not silently recycle a used lead, repeat one new lead across several drafts, substitute revealing/unsafe footage, crop vertical footage into the horizontal lane, or synthesize new paid footage without explicit user direction.
- Use Jianying's native `叠化` at every visual-material boundary in this new paradigm, including video-to-video and the final opening-video-to-body-image boundary. Use another native transition only when a clear change in action, scene, time, meaning, or the move into CTA materially benefits from it; record the exception and its reason in QA. Do not rotate effects merely for variety.
- Verify that transitions create no black frames, gaps, abnormal overlap, subtitle obstruction, or offline media.

## Commands

Example word timestamp pass:

```powershell
& "E:\path\to\python.exe" ".\scripts\transcribe_words.py" `
  --audio "E:\path\to\narration.wav" `
  --output ".\work\narration_words.json" `
  --model-size base `
  --language zh
```

Example final render:

```powershell
python ".\scripts\make_street_cut_video.py" `
  --videos "E:\工作用\视频素材\街拍片段" `
  --opening-videos "E:\工作用\视频素材\街拍片段\可用" `
  --audio "E:\path\to\narration.wav" `
  --script "E:\path\to\script.docx" `
  --output ".\outputs\final_16x9_30fps.mp4" `
  --ffmpeg "C:\path\to\ffmpeg.exe" `
  --ffprobe "C:\path\to\ffprobe.exe" `
  --timed-json ".\work\narration_words.json" `
  --cut-mode timed-sentence-silence `
  --fps 30 `
  --width 1920 `
  --height 1080 `
  --min-source-duration 8 `
  --min-source-bitrate 5000000 `
  --fade-duration 0
```

## Quality Defaults

- Output: `1920x1080`, `30fps`, `libx264`, `yuv420p`, AAC.
- Segment cadence: choose cuts roughly every `5-10s`.
- Preferred cut target: true sentence end from word timestamps; fallback to nearby silence; fallback to regular timing.
- Direct MP4 render: no crossfade by default. Jianying draft: default to native `叠化`, with other transitions only for justified exceptions.
- Add a small audio-duration cushion on the last segment so FFmpeg does not truncate narration.
- Use a random seed for reproducibility when iterating.
- First segment: 使用本机 `可用开头库_去水印`，按原画面组轮回选材，不因去水印副本重新计为未用。后续按原正文/CTA素材库和语义匹配规则执行。
- Candidate safety: strict platform-vulgarity review of sampled frames and exact selected ranges is mandatory; clothing coverage, file names, and folder placement are not sufficient evidence that a clip is acceptable.
- Material selection: narration-to-picture semantic matching is mandatory. Pure rotation, random stacking, or repeatedly using different videos generated from the same opening image is not acceptable.
- Batch diversity: passing single-draft duplicate checks is insufficient. Optimize assignments across the entire batch, enforce the overlap gates above, and preserve distinct visual identities for separate manuscripts.
- Qianchuan duration gate: when a fixed conversion CTA is used, reject any draft whose actual merged audio or timeline exceeds `298` seconds; character-count compliance alone is not acceptance.

## Troubleshooting

- If no video clips pass the filters, lower `--min-source-duration` or `--min-source-bitrate`.
- If FFmpeg is not found, pass explicit `--ffmpeg` and `--ffprobe` paths.
- If sentence alignment quality is low, rerun transcription with `medium` or `large-v3`, or fall back to `--cut-mode sentence-silence`.
- If the output seems clipped, compare `audio_duration` and `output_duration` in the manifest.
- If validation fails with a UnicodeDecodeError on Windows, rerun with `python -X utf8`.

## Notes

- Whisper output for Chinese may use Traditional characters. Normalize Simplified/Traditional enough to map script characters to ASR characters before taking sentence-end timestamps.
- A high match ratio is helpful but not mandatory. For rough production, `base` may be acceptable; for tighter sentence endings, rerun transcription with `medium` or `large-v3`.
- Keep deliverables in the current thread's `outputs/` folder unless the user asks for another destination.
- Keep generated caches such as `__pycache__` out of the skill package when preparing a clean version.

## 竖屏 AI 字幕居中（2026-12-10 用户标准）

所有竖屏 AI 混剪，包括普通版和预设字幕版，字幕整体默认置于画面中央，同时水平居中；1080×1920 以 (540,960) 附近为整组中心。双语字幕作为一组居中排列，英文紧随中文下方。预设保留字体、颜色、内部相对排版和动画，调整整组位置，不再继承靠底字幕坐标。横屏及其他真人模式不因这项规则自动调整。
