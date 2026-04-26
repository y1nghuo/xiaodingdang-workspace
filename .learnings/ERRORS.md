# ERRORS.md

> Command failures, exceptions, unexpected behavior.
> Format: `## [ERR-YYYYMMDD-XXX] skill_or_command_name`

---

## [ERR-20260408-001] arc-skill-gitops - DATA_DIR undefined

**Logged**: 2026-04-08T03:18:00Z
**Priority**: high
**Status**: resolved
**Area**: config

### Summary
arc-skill-gitops 脚本中 `DATA_DIR` 和 `MANIFEST_PATH` 未定义

### Error
```
NameError: name 'DATA_DIR' is not defined
```

### Context
- 从 GitHub 下载 gitops.py 后直接运行
- 脚本本身从原始仓库拿的，缺少常量定义
- 原仓库脚本在 `import re` 后没有初始化 `DATA_DIR` 常量

### Suggested Fix
在脚本顶部 `import re` 之后添加：
```python
DATA_DIR = os.path.expanduser("~/.openclaw/gitops")
MANIFEST_PATH = os.path.join(DATA_DIR, "manifest.json")
```

### Resolution
- **Resolved**: 2026-04-08
- **Fix**: 手动补充了 DATA_DIR 和 MANIFEST_PATH 定义
- **Notes**: 这是源仓库的 bug，已修复本地副本

---

## [ERR-20260408-002] OpenClaw Gateway SIGKILL - Node.js 24 incompatible

**Logged**: 2026-04-08T11:30:00Z
**Priority**: critical
**Status**: resolved
**Area**: infra

### Summary
OpenClaw Gateway 频繁被 SIGKILL 终止，根因是 Node.js 24.14.1 与 OpenClaw 核心依赖（AJV/typebox）不兼容

### Error
`
Maximum call stack size exceeded
`

### Context
- Node.js 24.14.1 运行，OpenClaw v2026.4.5
- 每次启动都崩溃，gateway status 显示 SIGKILL
- 日志：Failed to read config + Maximum call stack size exceeded

### Resolution
- **Resolved**: 2026-04-08
- **Fix**: 安装 Node.js 22.14.0 LTS，修改 gateway.cmd 指向 D:\Program Files\nodejs\node.exe，卸载旧版
- **Notes**: OpenClaw 要求 Node.js 20.x 或 22.x LTS，24.x 不支持

### Related Files
- C:\Users\Administrator\.openclaw\gateway.cmd — 需确认 Node 路径正确

---
