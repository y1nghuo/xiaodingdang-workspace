const JSZip = require('jszip');
const fs = require('fs');
const path = require('path');

const INPUT = 'C:\\tmp\\template2.pptx';
const OUTPUT = 'C:\\tmp\\医院合作拉新_美化版.pptx';

async function main() {
  const data = fs.readFileSync(INPUT);
  const zip = await JSZip.loadAsync(data);

  // Slide 2: 医院合作回顾
  const slide2Xml = await zip.file('ppt/slides/slide2.xml').async('string');
  const slide2New = slide2Xml.replace(
    /<a:t>1\.<\/a:t>.*?<a:t>与医院宣传科\/统战科对接<\/a:t>/s,
    '<a:t>1. 与医院宣传科/统战科对接</a:t>'
  ).replace(
    /<a:t>2\.<\/a:t>.*?<a:t>介绍医院评价大赛<\/a:t>/s,
    '<a:t>2. 介绍医院评价大赛</a:t>'
  ).replace(
    /<a:t>3\.<\/a:t>.*?<a:t>宣传科与医务科沟通发大赛全院通知<\/a:t>.*?<a:t>比赛<\/a:t>/s,
    '<a:t>3. 宣传科与医务科沟通，发大赛全院通知</a:t>'
  ).replace(
    /<a:t>4\.<\/a:t>.*?<a:t>由宣传科触达各科主任<\/a:t>.*?<a:t>科会<\/a:t>/s,
    '<a:t>4. 由宣传科触达各科主任，沟通科会</a:t>'
  ).replace(
    /<a:t>5\.<\/a:t>.*?<a:t>科会触达医生完成<\/a:t>.*?<a:t>拉新<\/a:t>/s,
    '<a:t>5. 科会触达医生，完成拉新</a:t>'
  );
  zip.file('ppt/slides/slide2.xml', slide2New);

  // Slide 3: 遇到问题
  const slide3Xml = await zip.file('ppt/slides/slide3.xml').async('string');
  let slide3New = slide3Xml
    .replace(/>1\.</g, '>1. ')
    .replace(/>2\.</g, '>2. ')
    .replace(/>3\.</g, '>3. ')
    .replace(/>4\.</g, '>4. ');
  // Clean up XML formatting issues - merge separate <a:t> tags
  slide3New = slide3New.replace(/(<a:t>[^<]*)<\/a:t><a:r><a:rPr[^>]*\/><\/a:r><a:r><a:rPr[^>]*\/><a:t>)/g, '$1');
  zip.file('ppt/slides/slide3.xml', slide3New);

  // Generate new PPTX
  const content = await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
  fs.writeFileSync(OUTPUT, content);
  console.log('✅ 美化版已生成:', OUTPUT);
}

main().catch(e => { console.error(e); process.exit(1); });
