#!/usr/bin/env node
/**
 * General AI News Fetcher via Playwright
 */

const { chromium } = require('playwright');

const SOURCES = [
  { name: 'TechCrunch AI', url: 'https://techcrunch.com/category/artificial-intelligence/', category: 'AI科技' },
  { name: 'VentureBeat AI', url: 'https://venturebeat.com/category/ai/', category: 'AI行业' },
  { name: 'MIT Technology Review', url: 'https://www.technologyreview.com/topic/artificial-intelligence/', category: 'AI深度' },
];

async function fetchSource(source) {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  try {
    await page.goto(source.url, { timeout: 20000, waitUntil: 'domcontentloaded' });
    const articles = await page.$$eval('article, .post, .story, [class*="article"], [class*="post"]', items =>
      items.slice(0, 5).map(item => {
        const a = item.querySelector('a');
        const h = item.querySelector('h1,h2,h3,h4');
        const p = item.querySelector('p, .excerpt, .summary');
        const time = item.querySelector('time, .date');
        return {
          title: (h || item).textContent?.trim().slice(0, 100) || '',
          link: a?.href || '',
          desc: p?.textContent?.trim().slice(0, 150) || '',
          time: time?.textContent?.trim() || ''
        };
      }).filter(i => i.title && i.title.length > 15)
    );
    await browser.close();
    return { source, articles, success: true };
  } catch (err) {
    await browser.close();
    return { source, error: err.message, success: false };
  }
}

async function main() {
  console.log('🔍 抓取综合AI新闻...\n');
  const results = [];
  for (const source of SOURCES) {
    process.stdout.write(`抓取 ${source.name}... `);
    const result = await fetchSource(source);
    if (result.success) {
      console.log(`✅ ${result.articles.length} 条`);
      results.push(result);
    } else {
      console.log(`❌ ${result.error.slice(0, 60)}`);
    }
  }

  console.log('\n=== 结果 ===\n');
  for (const r of results) {
    console.log(`\n【${r.source.name}】`);
    r.articles.forEach((a, i) => {
      console.log(`  ${i+1}. ${a.title}`);
      if (a.time) console.log(`     🕐 ${a.time}`);
      if (a.link) console.log(`     ${a.link}`);
    });
  }
}

main().catch(console.error);
