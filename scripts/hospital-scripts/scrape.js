const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
    const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
    const context = await browser.newContext({ viewport: { width: 1280, height: 2000 } });
    const page = await context.newPage();
    
    await page.route('**/*.{jpg,png,gif,webp,svg,woff,woff2}', route => route.abort());
    
    await page.goto('https://www.hospitalstar.com/#/guide/doctor?cid=415&fnav=4', { waitUntil: 'domcontentloaded', timeout: 20000 });
    await page.waitForTimeout(6000);
    
    // Click 查看更多 as fast as possible - just one pass
    await page.evaluate(() => {
        window.scrollTo(0, 0);
        for (let i = 0; i < 5; i++) {
            window.scrollBy(0, 500);
        }
        document.querySelectorAll('.dept-specialties-text-more').forEach(el => {
            if (el.innerText?.trim() === '查看更多') el.click();
        });
    });
    await page.waitForTimeout(1000);
    
    const text = await page.evaluate(() => document.body.innerText);
    const lines = text.split('\n');
    const result = [];
    for (let i = 0; i < lines.length - 1; i++) {
        const name = lines[i]?.trim();
        const next = lines[i + 1]?.trim();
        if (name && name.length >= 2 && name.length <= 6 && 
            !name.includes('·') && !name.includes('：') && !name.includes('。') &&
            !name.includes('查看更多') && !name.includes('专业优势') &&
            (next === '主任医师' || next === '副主任医师' || next === '主治医师')) {
            result.push({name, title: next});
        }
    }
    
    const unique = Array.from(new Map(result.map(d => [d.name, d])).values());
    console.log('Doctors:', unique.length);
    fs.writeFileSync('C:/Users/Administrator/.openclaw/workspace/scripts/doctor_titles.json', JSON.stringify(unique, null, 2), 'utf8');
    
    await browser.close();
})().catch(e => { console.error('ERR:', e.message); process.exit(1); });
