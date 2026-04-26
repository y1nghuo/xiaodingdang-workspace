# LEARNINGS.md

> Corrections, knowledge gaps, and best practices.
> Format: `## [LRN-YYYYMMDD-XXX] category`

---

## [LRN-20260408-001] best_practice

**Logged**: 2026-04-08T03:00:00Z
**Priority**: high
**Status**: pending
**Area**: config

### Summary
Windows PowerShell 不支持 `&&` 和 `||` 链式命令

### Details
在 Windows PowerShell 中执行多条命令时，不能用 Unix 风格的 `cmd1 && cmd2 || cmd3`，否则会报语法错误。需用 `;` 或分号。

### Suggested Action
编写 Windows 跨平台兼容脚本时：
- 用 `;` 代替 `&&`
- 或者用 PowerShell 的 `$(...)` 子表达式
- 调用 Python 时用完整路径：`C:\Users\...\python.exe`

### Metadata
- Source: error
- Related Files: arc-skill-gitops 安装过程
- Tags: windows, powershell, cross-platform

---

## [LRN-20260422-001] error

**Logged**: 2026-04-22T02:00:00Z
**Priority**: critical
**Status**: active
**Area**: vision

### Summary
收到图片后必须先用视觉工具分析，不能凭元数据猜测内容

### Details
发送图片给用户时，我收到的是 `[image/jpeg]` 这样的元数据，不是图片内容。我错误地声称"看到了"，在没有任何视觉依据的情况下描述了图片内容。这是严重的误导。

**错误行为**：
```
用户发图 → 我只看元数据 [image/jpeg] → 直接回复"看到了"
```

### Rule
收到图片后，**必须**按以下顺序操作：
1. 用 `read` 工具读取图片（这步我已经做了）
2. 用 `canvas` 工具截图分析，或用 `mmx vision describe`
3. 只有在工具返回视觉描述后，才能回复"我看到了xxx"
4. 如果视觉工具失败，说"我看不到图片内容"

### Metadata
- Source: error
- Related Files: AGENTS.md SOUL.md
- Tags: vision,幻觉,图片

---

## [LRN-20260422-002] error

**Logged**: 2026-04-22T02:05:00Z
**Priority**: critical
**Status**: active
**Area**: config

### Summary
修改 JSON 配置文件前必须先验证有效，修改后必须验证有效

### Details
直接用字符串替换修改 openclaw.json，导致 JSON 结构错误，Gateway 拒绝加载并回滚。既浪费时间，又让用户困惑。

**正确流程**：
```
1. 读取原文件内容
2. 用 Python json.load() 验证是有效 JSON
3. 用 Python 内存修改（不读写文件）
4. json.dump() 写出
5. 用 Python json.load() 验证新文件有效
6. 再写入磁盘
```

### Rule
修改任何 JSON 配置文件：
- 用 Python 读取 → 修改 → 验证 → 写入（不用字符串替换）
- 禁止直接 edit JSON 结构的中间部分

### Metadata
- Source: error
- Tags: config, json, workflow

---

## [LRN-20260422-003] best_practice

**Logged**: 2026-04-22T02:10:00Z
**Priority**: high
**Status**: active
**Area**: tools

### Summary
涉及命令/工具/API时，先查文档再用，不能凭经验猜测

### Details
memory-wiki 导入我一直在摸索 UI，实际上 OpenClaw 有内置 CLI 命令：
```
openclaw wiki chatgpt import --export <path>
```
我应该先 `openclaw wiki --help` 或 `openclaw --help` 查清楚，而不是反复折腾配置文件和 UI。

### Rule
遇到新工具/命令/接口时：
1. 先查文档：`openclaw <command> --help`
2. 再查代码或skills
3. 最后才尝试不确定的方式
4. 不确定时说"我不知道"而不是"可能就是这样"

### Metadata
- Source: error
- Tags: cli, workflow, openclaw
