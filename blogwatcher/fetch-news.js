#!/usr/bin/env node
/**
 * News Fetcher using Playwright - bypasses proxy issues
 * Fetches healthcare/AI news from accessible sources
 */

const { chromium } = require('playwright');

const SOURCES = [
  {
    name: 'Reuters Health Technology',
    url: 'https://www.reutersbusinesshealthcare.com/',
    category: 'AI医疗政策'
  },
  {
    name: 'FierceHealthcare',
    url: 'https://www.fiercehealthcare.com/',
    category: '行业动态'
  },
  {
    name: 'STAT News AI',
    url: 'https://www.statnews.com/topic/artificial-intelligence/',
    category: 'AI医疗前沿'
  }
];

async function fetchWithPlaywright(source) {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  try {
    await page.goto(source.url, { timeout: 20000, waitUntil: 'domcontentloaded' });
    const title = await page.title();
    const articles = await page.$$eval('article, .article, [class*="article"], [class*="story"]', items =>
      items.slice(0, 5).map(item => {
        const a = item.querySelector('a');
        const h = item.querySelector('h1,h2,h3,h4');
        const p = item.querySelector('p');
        return {
          title: (h || item).textContent?.trim().slice(0, 80) || '',
          link: a?.href || '',
          desc: p?.textContent?.trim().slice(0, 120) || ''
        };
      }).filter(i => i.title && i.title.length > 10)
    );
    await browser.close();
    return { source, title, articles, success: true };
  } catch (err) {
    await browser.close();
    return { source, error: err.message, success: false };
  }
}

async function main() {
  console.log('🔍 开始抓取医疗AI新闻...\n');
  const results = [];
  for (const source of SOURCES) {
    process.stdout.write(`抓取 ${source.name}... `);
    const result = await fetchWithPlaywright(source);
    if (result.success) {
      console.log(`✅`);
      results.push(result);
    } else {
      console.log(`❌ ${result.error}`);
    }
  }

  console.log('\n=== 抓取结果 ===\n');
  for (const r of results) {
    console.log(`\n【${r.source.name}】(${r.source.category})`);
    if (r.articles && r.articles.length > 0) {
      r.articles.forEach((a, i) => {
        console.log(`  ${i+1}. ${a.title}`);
        if (a.link) console.log(`     ${a.link}`);
      });
    } else {
      console.log('  暂无文章');
    }
  }
}

main().catch(console.error);
