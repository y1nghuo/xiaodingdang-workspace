/**
 * 医院门诊排班爬虫 - Step 1
 * 获取医院页面 HTML
 * 
 * 使用方法: node get_schedule.js
 */

const fs = require('fs');
const https = require('https');
const CONFIG = require('./config');

async function fetchWithHttps() {
  return new Promise((resolve, reject) => {
    console.log(`正在获取: ${CONFIG.url}`);
    
    const req = https.request(CONFIG.url, {
      method: 'GET',
      headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
      },
      rejectUnauthorized: false,
    }, (res) => {
      console.log('状态码:', res.statusCode);
      
      let data = '';
      res.on('data', chunk => { data += chunk; });
      res.on('end', () => {
        resolve(data);
      });
    });
    
    req.on('error', reject);
    req.setTimeout(15000, () => {
      req.destroy();
      reject(new Error('请求超时'));
    });
    req.end();
  });
}

async function main() {
  try {
    console.log(`\n========== ${CONFIG.name} 门诊排班获取 ==========\n`);
    
    if (CONFIG.useStaticFetch) {
      // 静态获取
      console.log('使用 HTTPS 直接获取...\n');
      const html = await fetchWithHttps();
      
      // 保存 HTML
      fs.writeFileSync(CONFIG.htmlFile, html);
      console.log(`\n已保存到: ${CONFIG.htmlFile}`);
      console.log(`文件大小: ${html.length} 字节`);
      
    } else {
      // Playwright 获取（SPA 网站）
      console.log('使用 Playwright 获取...\n');
      
      const { chromium } = require('playwright');
      const browser = await chromium.launch({ headless: true });
      const page = await browser.newPage();
      
      await page.goto(CONFIG.url, { 
        waitUntil: 'networkidle',
        timeout: 30000 
      });
      
      // 等待动态内容加载
      await page.waitForTimeout(3000);
      
      // 获取完整 HTML
      const html = await page.evaluate(() => document.body.innerHTML);
      
      fs.writeFileSync(CONFIG.htmlFile, html);
      console.log(`已保存到: ${CONFIG.htmlFile}`);
      console.log(`文件大小: ${html.length} 字节`);
      
      await browser.close();
    }
    
    console.log('\n========== Step 1 完成 ==========');
    console.log('\n下一步: node parse_schedule.js');
    
  } catch (e) {
    console.error('获取失败:', e.message);
    process.exit(1);
  }
}

main();
