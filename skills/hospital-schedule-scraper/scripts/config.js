/**
 * 医院门诊排班爬虫配置
 * 
 * 使用前请根据目标医院网站调整以下配置
 */

const CONFIG = {
  // 医院名称（用于输出文件名）
  name: '浙江省立同德医院',
  
  // 排班页面URL
  url: 'https://www.zjtongde.com/index.php/scheduling',
  
  // 院区名称（用于输出文件名）
  branch: '翠苑院区',
  
  // 输出文件路径
  outputPath: 'C:/Users/Administrator/Desktop/',
  
  // CSS 选择器（根据目标网站调整）
  selectors: {
    // 表格选择器
    table: 'table',
    
    // 日期行选择器（需要匹配包含日期的 th/td）
    dateRow: 'thead th',
    
    // 表格行选择器（tr）
    row: 'tbody tr',
    
    // 科室列选择器（td 内的 div.tit）
    department: 'div.tit',
    
    // 医生链接选择器（a 标签）
    doctorLink: 'a[href*="expertInfo"]',
    
    // 类型标签选择器（em 标签）
    typeTag: 'em',
    
    // 时段选择器（td 内的文本）
    timeSlot: 'td',
  },
  
  // 日期行包含的关键字（用于识别日期列）
  dateKeywords: ['2026', '2025'],
  
  // 星期映射（一~日 对应 周一~周日）
  dayMap: {
    '一': '周一',
    '二': '周二',
    '三': '周三',
    '四': '周四',
    '五': '周五',
    '六': '周六',
    '日': '周日'
  },
  
  // 门诊类型映射
  typeMap: {
    '名': '名医',
    '专': '专家',
    '精': '精英',
    '停': '停诊'
  },
  
  // 静态HTML获取（省立同德医院支持直接HTTPS获取，不需要Playwright）
  useStaticFetch: true,
  
  // 静态HTML路径（get_schedule.js 保存后，parse_schedule.js 读取）
  htmlFile: 'C:/tmp/hospital_schedule.html',
};

module.exports = CONFIG;
