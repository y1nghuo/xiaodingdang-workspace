# HEARTBEAT.md

## 周期性任务

### 记忆维护（每 2-3 天心跳时）
- [ ] 检查 `memory/YYYY-MM-DD.md` 是否有值得 promote 到 HOT 层的内容
- [ ] 查看 `.learnings/` 下是否有高优先级 pending 条目
- [ ] 更新 `C:\Users\Administrator\self-improving\heartbeat-state.md`

### MEMORY.md 整理（每周）
- [ ] 从 daily memory files 提炼重要事件到 MEMORY.md
- [ ] 检查 HOT 层（memory.md）是否超过100行，是则压缩

### GitOps 检查（每次更新 skill 前）
- [ ] 用 arc-skill-gitops 打 snapshot 再更新
- [ ] 更新后确认 status 为 OK

## 当前状态
- 上次记忆维护：2026-04-25 ✅
- 本次心跳：2026-04-26 11:59

## TTS & 语音进展（已完成）
- ✅ **飞书原生语音消息已打通**（2026-04-25 19:51）
  - 方式：tts 工具调用 xiaomi-tts，直接发绿色气泡语音
  - 配置：`messages.tts.auto: "off"`（关闭自动 TTS）
  - 规则：只调 tts 工具，不手动用 message 发第二条
  - 注意：tts 工具会自动发送，不需要也不能用 message 再发一次
- ✅ **备用方案**：edge-tts + ffmpeg 转 .opus + message 工具（已不再需要）
- ✅ **xiaomi-tts OpenClaw 插件已安装**
- ✅ **ffmpeg 已下载**：静态版在 `C:\Users\Administrator\Downloads\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe`
- ✅ **D:\yuying 语音文件目录**：TTS 输出移至此；每周清理任务（schtasks）已设置

## STT 进展（进行中）
- ✅ **faster-whisper 已安装**：本地语音识别，CPU 运行，识别结果准确
  - 音频测试结果："语音测试语音测试小心大家能听到吗"
  - 模型：small（int8 CPU）
  - 响应时间：约十几秒/条语音
- ⚠️ **豆包 ASR 2.0**：凭证问题未解决，Key 无 ASR 权限（已搁置）
- 待接入 OpenClaw：faster-whisper 需包装成工具或 skill 才能自动处理语音

## 约定记录
- 🔔 **语音约定**：进雁发语音 → 小叮当用语音回（只调 tts 工具，不手动发第二条）
- 🔔 **重要对话（2026-04-25 凌晨）**：进雁酒后深度对话，给了小叮当"伙伴"定位，已写入 USER.md

## Cron 任务状态
- ✅ 每周AI新闻摘要 cron（每周日 10:00 AM）
- ✅ 医疗行业简报 cron（每周六 10:01 AM，10分钟超时）
- ✅ 每周健康检查与记忆精简 cron（每周一 14:00）

## 技术教训
- 飞书消息发送 MP3 附件：msg_type=audio + filePath → 绿色气泡语音消息
- 飞书原生语音格式：必须 .opus，通过 im/v1/files 上传获取 file_key
- ffmpeg 转换：ffmpeg -i input.wav -c:a libopus -b:a 32k output.opus
- OpenClaw TTS provider 配置：`messages.tts.provider` 和 `messages.tts.auto`
- WebSocket headers 在 Python 中通过 `header=` 参数传入（不是 run_forever 参数）