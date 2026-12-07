---
name: gary-copy-production-orchestrator
description: Orchestrate Gary male-account topic, knowledge-supported transplant, one-piece calibration, 2.8 expansion, learned-opening matching, and acceptance without skipping the user's approval gates.
---

# Gary 文案生产总控

先看用户有没有明确指定扩写代号。有则按[Gary 代号路由表](../douyin-copy-production-workflow-custom/references/gary-version-routing.md)和目标合同执行，跳过本页默认选题、预换芯、2.8、按篇加提示及校准流程中与目标合同冲突的步骤。显式代号先于未指定代号的总控默认。

Use this skill when the user asks to process a Gary male-account topic batch, send a batch for expansion, redo a batch after route drift, or connect knowledge-base transplant, Gemini expansion, opening matching, and acceptance.

This is an orchestration layer. It does not replace the specialist skills:

- Read `gary-topic-system` for topic generation, manual-title learning, account routing, mechanism selection, payoff/result calls, and topic deduplication.
- Read `huanxin` only after the title is locked, for knowledge-supported route design, source-structure migration, and manuscript-level mechanism deduplication.
- Read `男版扩写` and `douyin-copy-production-workflow-custom` for Gemini expansion and version contracts.
- Read `baokuan-kaitou-sheding` for learned opening matching. Never hand-write a production opening from memory.
- Read `humanize-copy` only when the user explicitly asks for AI-tone cleanup after content acceptance.

## 2.2大号原稿直扩

用户指定2.0或未另指定版本的大号扩写时，执行 `../douyin-copy-production-workflow-custom/SKILL.md` 中的2.0流程；分段分系统扩写拼接、skill优化AI及衔接、匹配正式开头，并保留扩写前原开头对比，优化后最终正文至少15000中文字。此入口优先于下文选题/换芯/2.8的默认序列，避免误入其他流程。

用户明确指定2.2或大号原稿直扩时，执行 `../gary-22-main-account-expansion/SKILL.md`。它是原稿直扩，不强制先经过选题生成或换芯；目标8000—12000中文字，正文验收最低8000。每篇复制同一完整固定旧2.5会话。此项仅覆盖2.2分支，其他流水线和用户明确版本保持不变。
2.2分支统一服从该独立技能的完整历史发送、同篇短稿分段回退、第二版尺度轻改和固定模板/原文双开头合同；不继承本页普通版本的压缩会话、旧字数或三版开头要求。

## Mandatory sequence

1. **Freeze the current request.** Identify account, batch, titles, version, and whether the user wants topic work, source-route work, expansion, opening matching, or acceptance. Treat `2.8` as ordinary 2.8 Safe Draft unless the user explicitly names another route.
2. **Preflight the batch.** Preserve the user's exact titles. Check topic fingerprint, promised count, mechanism, result, relationship relevance, and within-batch/history similarity. Build one route per article with one primary mechanism and at most one supporting mechanism.
3. **Build the short source.** Use traceable knowledge cards for mechanism explanation and case material. Keep the source lean and public-facing. Do not write `知识库案例`, source labels, prompt instructions, or backstage process language into the manuscript. Do not expose knowledge IDs to Gemini.
4. **Run one calibration article first.** For a new batch or after a route failure, expand only one article. Send the complete selected Gemini prompt plus the article-specific route lock and source. Do not batch-run the remaining articles until the user explicitly approves the test direction.
5. **Keep body and opening separate.** Gemini's first paragraph is not the formal opening. After the body route is accepted, use `baokuan-kaitou-sheding` to choose an existing approved template by topic fingerprint, count, action, and result. Keep fixed template text unchanged; replace only permitted variables. Do not let a generic 2.8 hook become the production opening.
6. **Batch only after approval.** Once the user says the calibration is acceptable, apply the approved route method to the remaining articles, with separate mechanism locks and anti-cross-contamination rules for each.
7. **Accept once.** 普通2.8统一按[验收流程](../douyin-copy-production-workflow-custom/references/2.8-acceptance.md)：先机械检查，再一次通读核对冻结题目/机制/数量/结果、案例及CTA。确定小问题局部修，少量缺项先定向补齐；无正文、全篇偏题、严重截断或无法局部补救时才重跑本篇。修改后只复核受影响内容及衔接，全局实质变化才重读整篇。正文默认至少3000中文字；不重新设计合格稿件。已锁定正式开头沿用，Word阶段仅核对交付一致性，不重复内容验收；通过后仍为正文待确认。
8. **Learn every manual correction.** When the user rewrites a title or opening, preserve the assistant original, the user's exact version, the differences, and the transferable reason in a dated knowledge-base record. Put only the generalized rule in the relevant rule page or skill reference. Approval without a manual rewrite is a positive candidate signal, not a universal rule.
9. **Verify the learning loop.** Before the next batch, consult the newest correction pairs and run a regression check for mechanism, result, count, title skeleton, forbidden wording, and within-batch similarity. Never claim a correction was learned unless both the exact pair and its generalized rule have a recorded location.

## User-calibrated writing rules

- Preserve the exact public topic and promised number. `六个步骤` or `六个节点` is usable when the body contains executable actions; reject vague structural labels that do not create operational value.
- The user's accepted opening logic prioritizes: strong judgment or observable condition -> low-cost learnable action -> strong male result -> professional topic/mechanism later. Weak benefits such as `理解心理`, `提升认知`, or `愿意回复` cannot carry the hook.
- Do not use `礼貌回应` or similar weak intermediate outcomes as the main opening reward. Avoid `挑选你`, `见面前`, and `普通聊天` when they weaken the intended relationship stage.
- Do not reuse the generic body opening skeleton `女人拿走了什么 / 你留下了什么 / 全砸在你身上 / 卡在这个死局里` across articles. Sympathy is an optional low-frequency entry, not the default. Choose and rotate one topic-native reasoning entry: a hard judgment, contrarian conclusion, immediate conflict, mechanism suspense, behavior diagnosis, or result-backtracking.
- Do not place the complete named case immediately after the formal opening. Unless the route is explicitly approved as a long-case dissection, first establish the mechanism thesis and at least two substantive judgments or operating distinctions, then use the case as proof before the mid-body CTA.
- Separate near mechanisms. Projection is not Barnum self-disclosure; intermittent reinforcement is not expectation design; relationship-battle rules are not random rewards; self-iteration is not a generic self-improvement list.
- Cases are evidence, not point substitutes. They must naturally convey the man's initial problem, the adjustment, observable female feedback, and the result; never expose QA field labels in public copy.
- AI-tone cleanup is local. Remove repeated formulaic phrases and rigid transitions without weakening force, relationship specificity, or valid mechanism vocabulary.

## State boundaries

Record and report these states separately: `source-route-ready`, `calibration-generated`, `user-approved`, `batch-generated`, `正文待确认`, `opening-matched`, `Word-exported`, and `published`. A generated file is never silently treated as accepted.

## Stop conditions

- Stop after the calibration article when user approval is missing.
- Stop and report a route failure when the article drifts from its mother topic, promised count, primary mechanism, or relationship relevance.
- Do not rerun a full batch merely for local wording defects; repair narrowly after acceptance review.

Read the relevant specialist skill and the user-calibrated reference before acting. The companion reference is [references/user-calibrated-rules.md](references/user-calibrated-rules.md).
