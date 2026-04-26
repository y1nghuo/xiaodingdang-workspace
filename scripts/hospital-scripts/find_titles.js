const https = require('https');
const fs = require('fs');

function httpGet(url) {
    return new Promise((resolve, reject) => {
        https.get(url, (res) => {
            let data = '';
            res.on('data', chunk => data += chunk);
            res.on('end', () => resolve(data));
        }, reject).on('error', reject);
    });
}

(async () => {
    // Try to find doctor detail API
    const patterns = [
        '/hospital/v1/front/doctor/get-doctor?docId=4581',
        '/hospital/v1/front/doctor/query-doctor?docId=4581',
        '/hospital/v1/front/doctor/detail?docId=4581',
        '/hospital/v1/front/doctor/info?docId=4581',
        '/hospital/v1/front/doctor?docId=4581',
    ];
    
    console.log('Trying doctor detail APIs:');
    for (const pattern of patterns) {
        const url = 'https://www.hospitalstar.com' + pattern;
        try {
            const response = await httpGet(url);
            const json = JSON.parse(response);
            if (json.retCode === 1 && json.obj) {
                console.log(`FOUND: ${pattern}`);
                console.log(JSON.stringify(json.obj).substring(0, 500));
            } else {
                console.log(`FAIL (${json.retCode}): ${pattern}`);
            }
        } catch(e) {
            console.log(`ERROR: ${pattern} - ${e.message.substring(0, 50)}`);
        }
    }
})().catch(e => { console.error('ERR:', e.message); process.exit(1); });
