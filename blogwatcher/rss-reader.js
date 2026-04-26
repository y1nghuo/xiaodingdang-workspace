#!/usr/bin/env node
/**
 * RSS Reader - 轻量级 RSS/Atom 订阅监控
 * 用法: node rss-reader.js <rss_url> [state_file]
 */

const https = require('https');
const http = require('http');
const { SocksProxyAgent } = require('socks-proxy-agent');
const fs = require('fs');
const path = require('path');
const { DOMParser } = require('linkedom');

const RSS_FEEDS = [
  { name: 'Reuters Health Tech',    url: 'https://feeds.reuters.com/reuters/healthtechnology',   category: 'AI医疗政策' },
  { name: 'FierceHealthcare',         url: 'https://www.fiercehealthcare.com/rss/xml',            category: '行业动态' },
  { name: 'STAT News AI',             url: 'https://www.statnews.com/category/artificial-intelligence/feed/', category: 'AI医疗前沿' },
  { name: 'TechCrunch Healthcare',    url: 'https://techcrunch.com/category/healthcare/feed/',     category: '科技医疗' },
  { name: 'Healthcare IT News',       url: 'https://www.healthcareitnews.com/rss',                 category: 'HIT' },
];

const STATE_FILE = path.join(__dirname, 'state.json');

function fetchUrl(url) {
  return new Promise((resolve, reject) => {
    const agent = new SocksProxyAgent('socks5://127.0.0.1:10809');
    const req = https.get(url, { agent, headers: { 'User-Agent': 'RSS-Reader/1.0' } }, res => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return fetchUrl(res.headers.location).then(resolve).catch(reject);
      }
      if (res.statusCode !== 200) return reject(new Error(`HTTP ${res.statusCode}`));
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve(data));
    });
    req.on('error', reject);
    req.setTimeout(15000, () => { req.destroy(); reject(new Error('Timeout')); });
  });
}

async function parseFeed(xml, feedInfo) {
  const parser = new DOMParser();
  const doc = parser.parseFromString(xml, 'application/xml');
  const items = doc.querySelectorAll('item');
  const results = [];
  items.forEach(item => {
    const title = item.querySelector('title')?.textContent?.trim() || '';
    const link = item.querySelector('link')?.textContent?.trim() || '';
    const pubDate = item.querySelector('pubDate')?.textContent?.trim() ||
                    item.querySelector('date')?.textContent?.trim() || '';
    const description = item.querySelector('description')?.textContent?.trim() ||
                        item.querySelector('summary')?.textContent?.trim() || '';
    if (title && link) {
      results.push({ title, link, pubDate, description: description.slice(0, 200) });
    }
  });
  return results;
}

function loadState() {
  try {
    if (fs.existsSync(STATE_FILE)) {
      return JSON.parse(fs.readFileSync(STATE_FILE, 'utf8'));
    }
  } catch {}
  return {};
}

function saveState(state) {
  fs.writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
}

async function main() {
  const args = process.argv.slice(2);
  const targetUrl = args[0];
  const state = loadState();
  const newItems = [];
  const timestamp = new Date().toISOString();

  if (targetUrl) {
    // 单个 URL 模式
    const feed = { name: targetUrl, url: targetUrl, category: 'direct' };
    try {
      const xml = await fetchUrl(targetUrl);
      const items = await parseFeed(xml, feed);
      const known = state[targetUrl] || [];
      const knownLinks = new Set(known.map(i => i.link));
      const fresh = items.filter(i => !knownLinks.has(i.link));
      if (fresh.length > 0) {
        state[targetUrl] = fresh;
        console.log(`\n📰 ${feed.name} — ${fresh.length} 条新内容：\n`);
        fresh.slice(0, 10).forEach((item, idx) => {
          console.log(`${idx + 1}. ${item.title}`);
          console.log(`   ${item.link}`);
          if (item.pubDate) console.log(`   📅 ${item.pubDate}`);
          console.log('');
        });
        saveState(state);
      } else {
        console.log(`✅ ${feed.name} — 无新内容`);
      }
    } catch (err) {
      console.error(`❌ ${feed.name} 获取失败: ${err.message}`);
    }
  } else {
    // 全量监控模式
    for (const feed of RSS_FEEDS) {
      try {
        const xml = await fetchUrl(feed.url);
        const items = await parseFeed(xml, feed);
        const known = state[feed.url] || [];
        const knownLinks = new Set(known.map(i => i.link));
        const fresh = items.filter(i => !knownLinks.has(i.link));
        if (fresh.length > 0) {
          newItems.push({ feed, items: fresh });
          state[feed.url] = fresh;
          console.log(`📰 ${feed.name}: ${fresh.length} 条新`);
        } else {
          console.log(`✅ ${feed.name}: 无新`);
        }
      } catch (err) {
        console.log(`❌ ${feed.name}: ${err.message}`);
      }
    }
    saveState(state);

    if (newItems.length > 0) {
      console.log('\n=== 新内容详情 ===\n');
      for (const { feed, items } of newItems) {
        console.log(`\n【${feed.name}】(${feed.category})`);
        items.slice(0, 5).forEach((item, idx) => {
          console.log(`  ${idx + 1}. ${item.title}`);
          console.log(`     🔗 ${item.link}`);
        });
      }
    } else {
      console.log('\n📭 所有源暂无新内容');
    }
  }
}

main().catch(console.error);
