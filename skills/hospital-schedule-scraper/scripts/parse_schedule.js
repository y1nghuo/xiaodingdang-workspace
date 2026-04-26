const fs = require('fs');
const CONFIG = require('./config');

function parseScheduleStatic() {
  console.log('\n========== ' + CONFIG.name + ' 门诊排班解析 ==========\n');
  
  if (!fs.existsSync(CONFIG.htmlFile)) {
    console.error('错误: 找不到 ' + CONFIG.htmlFile);
    console.error('请先运行: node get_schedule.js');
    process.exit(1);
  }
  
  const html = fs.readFileSync(CONFIG.htmlFile, 'utf-8');
  console.log('读取文件: ' + CONFIG.htmlFile + ' (' + html.length + ' 字节)');
  
  // 提取日期
  const dateRowMatch = html.match(/<tr>\s*<th[^>]*>科室<\/th>[\s\S]*?<\/tr>/);
  if (!dateRowMatch) {
    console.error('未找到日期行，请检查选择器配置');
    process.exit(1);
  }
  
  const dateRow = dateRowMatch[0];
  const dateRegex = /<th[^>]*>\s*(\d{4}-\d{2}-\d{2})<\/br\/?>\s*([^<]+)<\/th>/g;
  const dates = [];
  const dayNames = [];
  
  let match;
  while ((match = dateRegex.exec(dateRow)) !== null) {
    dates.push(match[1]);
    dayNames.push(match[2].trim());
  }
  
  console.log('\n找到 ' + dates.length + ' 天排班');
  console.log('日期: ' + dates.join(', '));
  console.log('星期: ' + dayNames.join(', '));
  
  // 提取表格
  const tbodyStart = html.indexOf('<tbody>', html.indexOf('class="table01"'));
  const tbodyEnd = html.indexOf('</tbody>', tbodyStart) + 8;
  const tbody = html.substring(tbodyStart, tbodyEnd);
  
  const rowRegex = /<tr>([\s\S]*?)<\/tr>/g;
  const rows = [];
  while ((match = rowRegex.exec(tbody)) !== null) {
    rows.push(match[1]);
  }
  
  console.log('找到 ' + rows.length + ' 行');
  
  let currentDept = '';
  let currentTimeSlot = '';
  const doctorMap = new Map();
  
  for (const row of rows) {
    // 提取科室
    const deptMatch = row.match(/<div class="tit">([^<]+)<\/div>/);
    if (deptMatch) {
      currentDept = deptMatch[1];
    }
    
    // 提取时段
    if (row.includes('<td>上午</td>')) {
      currentTimeSlot = '上午';
    } else if (row.includes('<td>下午</td>')) {
      currentTimeSlot = '下午';
    }
    
    // 提取单元格
    const cellRegex = /<td[^>]*>([\s\S]*?)<\/td>/g;
    const cellMatches = [...row.matchAll(cellRegex)];
    
    let cellIndex = 0;
    for (const cellMatch of cellMatches) {
      const cellContent = cellMatch[1];
      
      // cellIndex=0 是科室列，跳过
      if (cellIndex === 0) {
        cellIndex++;
        continue;
      }
      
      // cellIndex=1 是时段列
      if (cellIndex === 1) {
        if (cellContent.includes('上午')) currentTimeSlot = '上午';
        else if (cellContent.includes('下午')) currentTimeSlot = '下午';
        cellIndex++;
        continue;
      }
      
      // cellIndex>=2 是日期列 (cellIndex=2 对应 dayNames[0])
      const dayIndex = cellIndex - 2;
      if (dayIndex >= 0 && dayIndex < dates.length) {
        // 提取医生 - 支持带链接的和纯文本的
        // 格式1: <a href="/expertInfo/ID">姓名</a>
        // 格式2: 姓名（纯文本）
        const doctorRegex = /<div class="item i[1234]"><em>([名专精停])<\/em>\s*(?:<a href="[^>]*>([^<]+)<\/a>|([^\s<]+))/g;
        let docMatch;
        while ((docMatch = doctorRegex.exec(cellContent)) !== null) {
          const type = docMatch[1];
          const name = docMatch[2] || docMatch[3];
          const title = CONFIG.typeMap[type] || type;
          
          // 医生唯一标识：姓名+科室
          const key = name + '|' + title + '|' + currentDept;
          
          if (!doctorMap.has(key)) {
            doctorMap.set(key, {
              name: name,
              title: title,
              dept: currentDept,
              '周一上午': '', '周一下午': '',
              '周二上午': '', '周二下午': '',
              '周三上午': '', '周三下午': '',
              '周四上午': '', '周四下午': '',
              '周五上午': '', '周五下午': '',
              '周六上午': '', '周六下午': '',
              '周日上午': '', '周日下午': ''
            });
          }
          
          const entry = doctorMap.get(key);
          const dayName = dayNames[dayIndex];  // 如 "星期三"
          const dayKey = dayName.charAt(dayName.length - 1);  // 如 "三"
          const fullDayName = CONFIG.dayMap[dayKey] || dayName;  // 如 "周三"
          const timeKey = fullDayName + currentTimeSlot;  // 如 "周三上午"
          
          entry[timeKey] = '✓';
        }
      }
      cellIndex++;
    }
  }
  
  const result = Array.from(doctorMap.values());
  result.sort((a, b) => {
    if (a.dept !== b.dept) return a.dept.localeCompare(b.dept);
    return a.name.localeCompare(b.name);
  });
  
  console.log('\n共 ' + result.length + ' 位医生');
  
  // 生成 CSV
  const header = '医生姓名,职称,科室,周一上午,周一下午,周二上午,周二下午,周三上午,周三下午,周四上午,周四下午,周五上午,周五下午,周六上午,周六下午,周日上午,周日下午';
  let csv = header + '\n';
  
  for (const r of result) {
    csv += r.name + ',' + r.title + ',' + r.dept + ',';
    csv += (r['周一上午'] || '') + ',' + (r['周一下午'] || '') + ',';
    csv += (r['周二上午'] || '') + ',' + (r['周二下午'] || '') + ',';
    csv += (r['周三上午'] || '') + ',' + (r['周三下午'] || '') + ',';
    csv += (r['周四上午'] || '') + ',' + (r['周四下午'] || '') + ',';
    csv += (r['周五上午'] || '') + ',' + (r['周五下午'] || '') + ',';
    csv += (r['周六上午'] || '') + ',' + (r['周六下午'] || '') + ',';
    csv += (r['周日上午'] || '') + ',' + (r['周日下午'] || '') + '\n';
  }
  
  const outputFile = CONFIG.outputPath + CONFIG.name + '_门诊排班_' + CONFIG.branch + '.csv';
  fs.writeFileSync(outputFile, csv, 'utf-8');
  console.log('\n已保存到: ' + outputFile);
  
  console.log('\n前10行预览:');
  console.log(csv.split('\n').slice(0, 11).join('\n'));
  
  console.log('\n========== 完成 ==========');
}

parseScheduleStatic();
