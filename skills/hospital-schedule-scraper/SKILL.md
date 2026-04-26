---
name: hospital-schedule-scraper
description: 爬取医院官网医生出诊时间表，输出医生姓名、职称、科室、周一上午~周日下午（有门诊打勾）。当用户需要获取医院门诊排班表时使用。
---

# 医院门诊排班爬虫

通用医院门诊排班爬虫，支持分上午/下午显示门诊时间。

## 快速使用

```bash
# 1. 配置目标医院信息（修改 config.js 中的 url）
# 2. 获取页面
node <skill>/scripts/get_schedule.js

# 3. 解析并生成 CSV
node <skill>/scripts/parse_schedule.js
```

输出文件：`桌面/XX医院_门诊排班_XX院区.csv`

## 输出格式

| 列名 | 说明 |
|------|------|
| 医生姓名 | 医生全名 |
| 职称 | 如名医、专家、精英、停诊 |
| 科室 | 科室名称 |
| 周一上午 | 有门诊打`✓`，无则留空 |
| 周一下午 | 有门诊打`✓`，无则留空 |
| 周二上午 | 有门诊打`✓`，无则留空 |
| 周二下午 | 有门诊打`✓`，无则留空 |
| 周三上午 | 有门诊打`✓`，无则留空 |
| 周三下午 | 有门诊打`✓`，无则留空 |
| 周四上午 | 有门诊打`✓`，无则留空 |
| 周四下午 | 有门诊打`✓`，无则留空 |
| 周五上午 | 有门诊打`✓`，无则留空 |
| 周五下午 | 有门诊打`✓`，无则留空 |
| 周六上午 | 有门诊打`✓`，无则留空 |
| 周六下午 | 有门诊打`✓`，无则留空 |
| 周日上午 | 有门诊打`✓`，无则留空 |
| 周日下午 | 有门诊打`✓`，无则留空 |

**注意：** 周一~周日是固定列名，对应的是爬取时那一周的实际日期排班。

## 配置说明

编辑 `scripts/config.js`：

```javascript
const CONFIG = {
  name: '医院名称',           // 用于输出文件名
  url: '排班页面URL',         // 医院排班页面地址
  branch: '院区名称',         // 用于输出文件名
  outputPath: 'C:/Users/Administrator/Desktop/',
  htmlFile: 'C:/tmp/hospital_schedule.html',
  
  // 以下根据目标网站调整
  selectors: {
    table: 'table',          // 表格选择器
    dateRow: 'thead th',     // 日期行（需包含日期如 2026-04-14）
  },
  
  // 星期映射
  dayMap: {
    '一': '周一', '二': '周二', '三': '周三', '四': '周四',
    '五': '周五', '六': '周六', '日': '周日'
  },
  
  // 门诊类型映射
  typeMap: {
    '名': '名医', '专': '专家', '精': '精英', '停': '停诊'
  }
};
```

## 工作流程

### Step 1：获取页面

```bash
node scripts/get_schedule.js
```

- **静态 HTML 网站**（如浙江省立同德医院）：直接 HTTPS 获取
- **SPA 网站**（如邵逸夫医院）：使用 Playwright 浏览器获取

### Step 2：解析生成 CSV

```bash
node scripts/parse_schedule.js
```

解析 HTML，提取医生信息，输出 CSV 文件。

## 技术要点

### 常见医院网站类型

1. **静态 HTML**：直接 requests/curl → 正则解析
2. **SPA（Vue/React）**：必须用 Playwright，requests/fetch 返回 HTML shell
3. **编码陷阱**：医院网站常声明 charset=UTF-8 但实际发 GBK，Playwright 自动处理

### 选择器调试

如果默认选择器不工作：
1. 打开浏览器开发者工具（F12）
2. 找到表格所在元素
3. 检查 HTML 结构
4. 调整 config.js 中的选择器

## 示例：浙江省立同德医院

URL: `https://www.zjtongde.com/index.php/scheduling`

特点：
- 静态 HTML，直接 Node.js HTTPS 可获取
- CSS 类名：`table` → `tbody tr` → `td`
- 科室：`div.tit`
- 医生：`a[href*="expertInfo"]` 或纯文本

配置已预设，直接运行即可。

## 已知局限

- 一个脚本配置只能爬一个院区
- 多院区需分别运行后合并 CSV
- 职称识别依赖网站是否有相关信息
