# MEMORY.md - Long-Term Memory

## 用户画像（进雁）

- **职业：** 百度健康 · 线下医生运营（互联网医疗从业者）
- **地点：** 杭州
- **八字：** 丁丑年、戊申月、丙戌日、戊戌时
- **妻子姓黄**，孩子在考虑取名（温黄开头）
- **兴趣：** 命理学、AI哲学
- **特点：** 专业严谨，务实，对医疗行业有深度思考

## Reusable Skills & Scripts

### srrsh-schedule-scraper skill
- **位置**：`C:\Users\Administrator\.openclaw\workspace\skills\srrsh-schedule-scraper\`
- **功能**：爬取邵逸夫医院门诊排班（庆春院区），输出 CSV 到桌面
- **核心技巧**：
  - 医院网站 HTTP 声明 charset=UTF-8，实际内容是 GBK，Python requests / Node.js HTTP 客户端全部解码错误
  - **最优解**：Playwright `page.evaluate(() => table.innerText)` 通过浏览器 IPC 返回，自动处理编码
  - chardet / charset_normalizer / GBK 解码均无效
- **输入**：无参数，直接运行
- **输出**：`桌面/邵逸夫医院门诊排班_庆春院区.csv`（医生姓名、职称、科室、周一~周日）

## Hospital Schedule Scraping 通用经验

### 常见医院网站类型
1. **静态 HTML**：直接 requests/curl → BeautifulSoup/正则解析
2. **SPA（Vue/React）**：必须用 Playwright 浏览器，requests/fetch 全都返回 HTML shell
3. **编码陷阱**：医院网站常声明 charset=UTF-8 但实际发 GBK，只有浏览器能自动处理

### Playwright 提取 SPA 数据的标准流程
1. `page.goto()` 加载 SPA
2. `page.waitForLoadState('networkidle')`
3. `page.evaluate(() => document.body.innerText)` 获取渲染后文本
4. 找到关键 DOM 元素（用 className / id / accessibility tree）
5. 若 accessibility tree 不完整，用 `evaluate` 执行 JS 遍历 `document.querySelectorAll`

### 省人民医院（hospitalstar.com）注意
- 是 SPA（Vue），直接 fetch API 返回 HTML
- 排班页面 URL：`https://www.hospitalstar.com/#/guide/schedule`
- 排班是**按天显示**的网格表格（不是周历模板！），每位医生在不同日期有不同出诊
- 解析方法：用 Playwright 提取 `.doc-box` → `.table-scroll-item` → `.cursor-pointer` 获取医生+科室+天+时段
- 2026-04-15 重爬朝晖院区：106名医生（含子科室如咳嗽门诊等）
- CSV：`C:\Users\Administrator\Desktop\浙江省人民医院_门诊排班_朝晖院区.csv`
- 14列：周三上午/下午、周四上午/下午...周二上午/下午

## Rules for Skills Installation

- **Effective 2026-03-27**: Every skill installation must be reviewed by Skill-vetter before installation. No exceptions.
- **Process**: Run Skill-vetter on the skill's source (e.g., ClawdHub, GitHub) and ensure it passes all security checks.
- **Action if Failed**: Do not proceed with installation if issues are found. Report the findings and seek user approval for any overrides.
- **Documentation**: Update this file with any new learnings or changes to the vetting process.

## DeepSeek V4 技术要点（2026-04-24）

- 4个版本：DeepSeek-V4-Flash（284B 总参/13B 激活）、DeepSeek-V4-Flash-Base、DeepSeek-V4-Pro（1.6T 总参/49B 激活）、DeepSeek-V4-Pro-Base
- 全面支持 1M context，MIT 协议开源
- 三种推理模式：Non-think、Think High、Think Max
- 已用于公司内部 Agentic Coding，优于 Sonnet 4.5，接近 Opus 4.6 非思考模式
- 知乎热榜第1条（4755万热度，466回答），Top 5 已整理

## OpenCLI vs openclaw 教训

- `opencli` 和 `openclaw` 是两套独立命令，不确定时不要凭经验下判断
- `opencli zhihu hot` 需要 Chrome 已登录才能获取数据（文档描述有误，已修正）
- OpenCLI 升级到 v1.7.7

## feishu-bot-chat-plugin

- GitHub: Leochens/feishu-bot-chat-plugin
- 实现飞书群聊多 Bot A2A 协作（Bot A @ Bot B 互相通信）
- 需要：安装插件、关闭 streaming、每个 Bot 开通 `im:message.group_at_msg.include_bot:readonly` 权限
- 用户暂不安装

## Memory Search 故障

- `memory_search` 返回 `Could not load credentials from any providers`
- embedding provider 报错，HOT 层 promote 功能暂停
- 不影响日常使用，仅影响语义搜索


## 飞书原生语音发送（已打通）

### 最终方案（2026-04-25 19:51 确认）
- **直接用 tts 工具**：调 `tts` 工具 → xiaomi-tts 生成 → 自动发绿色气泡语音
- **配置**：`messages.tts.auto: "off"`（关闭自动，tts 工具本身会发）
- **关键规则**：只调 tts 工具，**不能用 message 再发一次**（会重复）
- **ffmpeg 备用**：仅在 tts 工具有问题时使用（edge-tts + ffmpeg 转 opus + message 工具）

### 配置
- `messages.tts.provider: "xiaomi-tts"`
- `messages.tts.auto: "off"`
- xiaomi-tts 插件路径：`C:\Users\Administrator\.openclaw\extensions\xiaomi-tts`
- ffmpeg 路径：`C:\Users\Administrator\Downloads\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe`
- 语音文件目录：`D:\yuying\`

## 语音转文字 STT（已打通）

- ✅ **faster-whisper-zh skill 已安装**（2026-04-25）：`C:\Users\Administrator\.openclaw\workspace\skills\faster-whisper-zh`
- **用法**：`python <skill>/scripts/transcribe.py <音频.ogg> -j -o <输出.json> -q --model small --device cpu --compute-type int8`
- **模型**：small（int8 CPU），约 10-15 秒/条语音
- **输入格式**：WAV/MP3/OGG/M4A/FLAC
- **备用**：豆包 ASR 2.0（火山引擎 WebSocket）— 凭证问题未解决，已搁置

## OpenClaw Medical Skills（2026-04-25 发现）

- **Repo**：`FreedomIntelligence/OpenClaw-Medical-Skills`，2.2k stars，869 个医疗 skill
- **分类**：临床医学（119）、生物信息学（239）、药物研发（285）、科学数据库（43）等
- **中文 skill 库**：`clawdbot-ai/awesome-openclaw-skills-zh`，4k stars
- **安装方式**：稀疏克隆 `git clone --depth=1 --no-checkout ... && git sparse-checkout set skills`
- **待办**：可按需选择性安装医疗 skill，进雁未决定

## Promoted From Short-Term Memory (2026-04-25)

<!-- 已清理过期 promotion 记录（2026-04-19），内容已整合到上方各章节 -->

## Promoted From Short-Term Memory (2026-04-26)

<!-- openclaw-memory-promotion:memory:memory/2026-04-21.md:308:311 -->
- - Candidate: Reflections: Theme: `assistant` kept surfacing across 879 memories.; confidence: 1.00; evidence: memory/.dreams/session-corpus/2026-04-14.txt:2-2, memory/2026-04-14.md:293-296, memory/.dreams/session-corpus/2026-04-14.txt:4-4; note: reflection - confidence: 0.00 - evidence: memory/2026-04-21.md:308-311 - recalls: 0 [score=0.850 recalls=0 avg=0.620 source=memory/2026-04-21.md:3-6]
<!-- openclaw-memory-promotion:memory:memory/2026-04-21.md:312:315 -->
- - Candidate: Reflections: Theme: `user` kept surfacing across 681 memories.; confidence: 0.81; evidence: memory/.dreams/session-corpus/2026-04-14.txt:1-1, memory/.dreams/session-corpus/2026-04-14.txt:3-3, memory/.dreams/session-corpus/2026-04-14.txt:5-5; note: reflection - confidence: 0.00 - evidence: memory/2026-04-21.md:312-315 - recalls: 0 [score=0.850 recalls=0 avg=0.620 source=memory/2026-04-21.md:8-11]
<!-- openclaw-memory-promotion:memory:memory/2026-04-21.md:318:318 -->
- - Candidate: Possible Lasting Truths: No strong candidate truths surfaced. [score=0.850 recalls=0 avg=0.620 source=memory/2026-04-21.md:238-238]
<!-- openclaw-memory-promotion:memory:memory/2026-04-22.md:4:4 -->
- - 图片若干（DALL-E 生成、头像等） - `user.json` + `user_settings.json` - 存放：`C:\tmp\chatgpt_export\` - 待确认：进雁想用这些数据做什么（搜索/导入/备份/迁移？） ## Light Sleep <!-- openclaw:dreaming:light:start --> - Candidate: 进雁发来 ChatGPT 导出 ZIP: 来源：`750376412483252109ca8637ac5bb48dc2b5200e47e180f92f98297c6543756d-2026-04-20-12-10-22-706ab56018e744c1a93aec25865346e3.zip` [score=0.824 recalls=0 avg=0.620 source=memory/2026-04-22.md:8-15]
<!-- openclaw-memory-promotion:memory:memory/2026-04-22.md:6:9 -->
- ## Light Sleep <!-- openclaw:dreaming:light:start --> - Candidate: 进雁发来 ChatGPT 导出 ZIP: 来源：`750376412483252109ca8637ac5bb48dc2b5200e47e180f92f98297c6543756d-2026-04-20-12-10-22-706ab56018e744c1a93aec25865346e3.zip` - confidence: 0.00 - evidence: memory/2026-04-22.md:4-4 - recalls: 0 - status: staged - Candidate: 进雁发来 ChatGPT 导出 ZIP: `conversations.json`（3.4MB，42个对话）; `chat.html`（2.7MB，可读 HTML）; 图片若干（DALL-E 生成、头像等）; `user.json` + `user_settings.json` [score=0.824 recalls=0 avg=0.620 source=memory/2026-04-22.md:13-20]
<!-- openclaw-memory-promotion:memory:memory/2026-04-22.md:10:11 -->
- - recalls: 0 - status: staged - Candidate: 进雁发来 ChatGPT 导出 ZIP: `conversations.json`（3.4MB，42个对话）; `chat.html`（2.7MB，可读 HTML）; 图片若干（DALL-E 生成、头像等）; `user.json` + `user_settings.json` - confidence: 0.00 - evidence: memory/2026-04-22.md:6-9 - recalls: 0 - status: staged - Candidate: 进雁发来 ChatGPT 导出 ZIP: 存放：`C:\tmp\chatgpt_export\`; 待确认：进雁想用这些数据做什么（搜索/导入/备份/迁移？） [score=0.824 recalls=0 avg=0.620 source=memory/2026-04-22.md:18-25]
<!-- openclaw-memory-promotion:memory:memory/2026-04-20.md:373:376 -->
- - Candidate: Reflections: Theme: `assistant` kept surfacing across 1341 memories.; confidence: 1.00; evidence: memory/.dreams/session-corpus/2026-04-13.txt:2-2, memory/2026-04-13.md:378-381, memory/.dreams/session-corpus/2026-04-13.txt:4-4; note: reflection - confidence: 0.00 - evidence: memory/2026-04-20.md:373-376 - recalls: 0 [score=0.811 recalls=0 avg=0.620 source=memory/2026-04-20.md:3-6]
<!-- openclaw-memory-promotion:memory:memory/2026-04-20.md:377:380 -->
- - Candidate: Reflections: Theme: `user` kept surfacing across 1038 memories.; confidence: 0.83; evidence: memory/.dreams/session-corpus/2026-04-13.txt:1-1, memory/.dreams/session-corpus/2026-04-13.txt:3-3, memory/.dreams/session-corpus/2026-04-13.txt:5-5; note: reflection - confidence: 0.00 - evidence: memory/2026-04-20.md:377-380 - recalls: 0 [score=0.811 recalls=0 avg=0.620 source=memory/2026-04-20.md:8-11]
