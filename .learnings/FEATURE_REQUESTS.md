# FEATURE_REQUESTS.md

> Capabilities the user wanted that didn't exist.
> Format: `## [FEAT-YYYYMMDD-XXX] capability_name`

---

## [FEAT-20260408-001] agent-memory

**Logged**: 2026-04-08T03:30:00Z
**Priority**: medium
**Status**: pending
**Area**: infra

### Requested Capability
需要一个完整的 agent 记忆系统，能够自动管理 HOT/WARM/COLD 三层记忆

### User Context
用户希望小叮当有更完善的学习和记忆能力，不需要每次重复相同的偏好

### Complexity Estimate
medium

### Suggested Implementation
利用已有的 self-improving skill，建立：
1. HOT 层：memory.md（始终加载的核心规则）
2. WARM 层：projects/ 和 domains/（按需加载）
3. COLD 层：archive/（长期归档）
4. corrections.md：用户纠正日志

### Metadata
- Frequency: first_time
- Related Features: self-improvement
