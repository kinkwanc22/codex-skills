# Gemini 后台交接

本模式文字工作默认优先 Mac；只有确需 Windows 资源/runner 时再走对应环境。使用当前实际存在且配置可用的 runner，不凭历史假装成功。

## 本次校准的已有入口

- Runner：`/Users/kin/Documents/Codex/2026-07-02/gemini/scripts/run_gemini_chat.py`
- 旧2.5独立文风会话准备器：`/Users/kin/.codex/skills/douyin-copy-production-workflow-custom/scripts/prepare_25_legacy_session.py`
- 固定母本：`/Users/kin/Documents/Codex/2026-07-02/gemini/work/4.0_legacy_baseline/session.json`
- 原样成功批次：`/Users/kin/Documents/Codex/2026-09-11/new-chat/outputs/baokuan_cat_framework_direct_1205/`

每次使用新的工作目录，先运行准备器 `--work-dir /absolute/batch/conversation` 创建副本，再将本轮完整请求存为 UTF-8 文本，通过 runner 的 `--prompt-file`、`--session-file`、`--output-file` 参数执行。不要在前台打开终端对话，不要把多行文稿拆成多轮。

“旧2.5会话”指文风上下文副本，不代表调用模型就是 Gemini 2.5。本轮校准的 runner 配置为 `gemini-3.1-pro-preview`，以后读取实际当前配置，用户指定模型则用其指定。凭据由既有 runner 读取，不显示、不复制到文稿或日志。

Runner 可能压缩历史。本次完整母本复制后，实际发出的消息是14条；不能把“复制了完整母本”说成“请求发送了全部历史”。需要记录时，参考成功批次 `run.py` 对 `compact_messages` 的只读计数包装，不擅自修改全局 runner 行为。

保留原始返回，不在同一路径覆盖去风险稿。等待正在运行的请求完成，不因等待时间长重复发送。技术失败如实报告实际状态，不用本地稿顶替；服务能继续恢复时先完成已授权调用。正文收到后默认原样交付，不自动内容验收、二改或多轮优化。
