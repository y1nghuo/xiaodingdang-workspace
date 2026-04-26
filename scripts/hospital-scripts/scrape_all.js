const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
    const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
    const context = await browser.newContext({ viewport: { width: 1920, height: 3000 } });
    const page = await context.newPage();
    
    // ========== PART 1: Get schedule data ==========
    const allSchedules = {};
    
    page.on('response', async res => {
        if (res.url().includes('query-dept-schedule')) {
            const body = await res.text();
            if (body.length > 100) {
                allSchedules[page._currentArea || '朝晖院区'] = body;
            }
        }
    });
    
    await page.goto('https://www.hospitalstar.com/#/guide/schedule', { waitUntil: 'networkidle', timeout: 20000 });
    await page.waitForTimeout(5000);
    page._currentArea = '朝晖院区';
    await page.waitForTimeout(2000);
    
    for (const area of ['望江山院区', '越城院区']) {
        const clicked = await page.evaluate((name) => {
            const tabs = Array.from(document.querySelectorAll('div[class*="area-tab"]'));
            for (const tab of tabs) {
                if (tab.innerText.trim() === name) { tab.click(); return true; }
            }
            return false;
        }, area);
        if (clicked) {
            page._currentArea = area;
            await page.waitForTimeout(5000);
        }
    }
    
    console.log('Schedules captured:', Object.keys(allSchedules));
    
    // Merge
    const mergedObj = [];
    for (const [area, data] of Object.entries(allSchedules)) {
        const parsed = JSON.parse(data);
        parsed.obj.forEach(dept => {
            dept.deptName = `[${area}] ${dept.deptName}`;
            mergedObj.push(dept);
        });
    }
    console.log('Total depts:', mergedObj.length);
    fs.writeFileSync('C:/Users/Administrator/.openclaw/workspace/scripts/schedule_all.json', JSON.stringify({obj: mergedObj}), 'utf8');
    
    // ========== PART 2: Get doctor titles ==========
    page.removeAllListeners('response');
    
    await page.goto('https://www.hospitalstar.com/#/guide/doctor?cid=415&fnav=4', { waitUntil: 'networkidle', timeout: 20000 });
    await page.waitForTimeout(3000);
    
    // Scroll and click 查看更多 in batches
    for (let scroll = 0; scroll < 20; scroll++) {
        await page.evaluate(() => window.scrollBy(0, 800));
        await page.waitForTimeout(300);
        const count = await page.evaluate(() => {
            let clicked = 0;
            const els = document.querySelectorAll('.dept-specialties-text-more');
            els.forEach(el => {
                if (el.innerText?.trim() === '查看更多') { el.click(); clicked++; }
            });
            return clicked;
        });
        if (count > 0) console.log(`Scroll ${scroll}: clicked ${count} 查看更多`);
    }
    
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
    console.log(`Doctors with titles: ${unique.length}`);
    fs.writeFileSync('C:/Users/Administrator/.openclaw/workspace/scripts/doctor_titles.json', JSON.stringify(unique, null, 2), 'utf8');
    
    await browser.close();
})().catch(e => { console.error('ERR:', e.message); process.exit(1); });
