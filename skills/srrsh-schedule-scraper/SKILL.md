---
name: srrsh-schedule-scraper
description: 爬取邵逸夫医院官网（srrsh.com）门诊排班数据，输出医生姓名、职称、科室、周一~周日出诊情况的CSV文件。当用户需要获取邵逸夫医院医生的出诊时间表时使用。
---

# 邵逸夫医院门诊排班爬虫

## 快速使用

```bash
# 1. 用 Playwright 提取表格数据
node <skill>/scripts/get_table.js

# 2. 用 Python 解析并生成 CSV
python <skill>/scripts/parse_table.py
```

输出文件：`桌面/邵逸夫医院门诊排班_庆春院区.csv`

## 输出格式

| 列名 | 说明 |
|------|------|
| 医生姓名 | 医生全名（不含"专/"名"标记） |
| 职称 | 主任医师/副主任医师/主治医师（仅限已知医生） |
| 科室 | 科室名称 |
| 周一~周日 | 有出诊则显示`✓`，无出诊则留空 |

## 工作流程

### Step 1：提取表格（Playwright）

`scripts/get_table.js` - 用 Playwright 打开医院页面，通过 `innerText` 获取表格文本（绕过编码问题），保存为 UTF-8 文件。

```bash
node <skill>/scripts/get_table.js
```

关键：页面 HTTP 编码声明与实际不符，浏览器（Chromium）能正确处理，但 Python/Node.js HTTP 客户端会乱码。Playwright 的 `innerText` 是最可靠方案。

### Step 2：解析写入 CSV

`scripts/parse_table.py` - 读取 UTF-8 文件，解析医生名字和出诊信息，合并同名医生，输出 CSV。

```bash
python <skill>/scripts/parse_table.py
```

## 技术要点

### 编码问题
- 页面 HTTP 响应头声明 `charset=utf-8`，但实际内容是 GBK
- `requests.get()` + 任何解码方式都会乱码
- 解决：Playwright 的 `element.innerText`（Chromium 自动检测编码）

### 医生名字解析
- 原始格式：`专 王遂函 专 陈国俊 名 冯旭`
- 分割正则：`\s+(?=[专名]\s)` — 按"专 "或"名 "前面空格分割
- 去掉标记：re.sub(r'^(专|名)\s+', '', name)

### URL
- 庆春院区：`https://www.srrsh.com/scheduling/A001`
- 下沙院区：`https://www.srrsh.com/scheduling/A002`（需验证）

## 已知局限

- 职称依赖手动维护的字典，不在字典中的医生职称为空
- 只爬取庆春院区
- 只能爬取最近一周的排班
