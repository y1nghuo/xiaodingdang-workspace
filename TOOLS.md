# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## File Cleanup Rule

**每次生成临时文件后自动清理 C:\tmp 目录**（pptx、zip、中间脚本等）。保留最终交付文件。

---

## Gateway 管理

**⚠️ 重要规则：不要擅自重启 Gateway，必须先告知用户**
- `openclaw gateway restart` 在 Windows 上不可靠（Node.js 不支持分离式进程重生）
- exec 调用重启容易卡住被 SIGKILL
- **以后需要重启时，直接告诉用户"请帮我重启 Gateway"，由用户在本地操作**

**当前 Gateway 进程**：
- PID: 11236
- 端口: 18789
- 状态：运行中

## RedNote-MCP 使用规范

**已安装**：`rednote-mcp@0.2.3`（全局 npm）
**Cookies 位置**：`C:\Users\Administrator\.mcp\rednote\cookies.json`

**⚠️ 每次搜索后必须清理浏览器窗口**：
使用 Playwright 浏览器，每次搜索结束后必须确保 `tools.cleanup()` 被调用，或者手动 kill 所有 chrome 进程：
```powershell
Get-Process | Where-Object { $_.ProcessName -like "*chrome*" } | Stop-Process -Force
```
**重要**：rednote-mcp 的 node 进程被 SIGKILL 终止时不会自动关闭浏览器，必须手动清理。

## 文件清理规则

**临时文件**：每次生成临时文件后自动清理 `C:\tmp` 目录（pptx、zip、中间脚本等）。保留最终交付文件。

---

Add whatever helps you do your job. This is your cheat sheet.
