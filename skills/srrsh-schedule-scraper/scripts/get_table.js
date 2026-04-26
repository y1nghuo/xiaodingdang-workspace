const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
    const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
    const page = await browser.newPage();
    await page.goto('https://www.srrsh.com/scheduling/A001', { waitUntil: 'networkidle', timeout: 20000 });
    await page.waitForTimeout(3000);

    const text = await page.evaluate(() => {
        const table = document.querySelector('table');
        if (!table) return 'NO_TABLE';
        const rows = table.querySelectorAll('tr');
        const result = [];
        for (const row of rows) {
            const cells = row.querySelectorAll('th, td');
            const rowData = [];
            for (const cell of cells) {
                rowData.push(cell.innerText.trim().replace(/\s+/g, ' '));
            }
            result.push(rowData.join('|CEL|'));
        }
        return result.join('|ROW|');
    });

    // innerText is UTF-16 in JS, save as UTF-8 for Python
    const bufUtf8 = Buffer.from(text, 'utf8');
    fs.writeFileSync('C:/Users/Administrator/.openclaw/workspace/scripts/srrsh_table_utf8.txt', bufUtf8);
    console.log('OK:' + bufUtf8.length + ' bytes');
    await browser.close();
})().catch(e => { console.error('ERR:' + e.message); process.exit(1); });
