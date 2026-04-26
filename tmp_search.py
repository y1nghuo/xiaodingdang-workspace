# -*- coding: utf-8 -*-
import urllib.request, urllib.parse, re, time, json

def search(query, num=8):
    url = 'https://www.google.com/search?q=' + urllib.parse.quote(query) + '&num=' + str(num)
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    try:
        resp = urllib.request.urlopen(req, timeout=15)
        html = resp.read().decode('utf-8', errors='ignore')
        # Extract visible text snippets
        results = re.findall(r'<span class="aCOpRe">(.*?)</span>', html, re.DOTALL)
        snippets = []
        for item in results:
            clean = re.sub(r'<[^>]+>', '', item).strip()
            clean = clean.replace('&amp;', '&').replace('&quot;', '"').replace('&#39;', "'")
            if len(clean) > 40:
                snippets.append(clean)
        return snippets[:num]
    except Exception as e:
        return [str(e)]

queries = [
    '互联网医院 医保支付 国家政策 2024 2025',
    '互联网医院 医保接入 准入标准 定点资格',
    '北京 上海 浙江 广东 互联网医院 医保结算 试点',
    '互联网诊疗 医保报销 范围 项目 2025',
    '国家医保局 互联网医院 定点 支付 办法',
    '互联网医院 医保统筹 个人账户 结算规则',
]

for q in queries:
    print(f'\n=== {q} ===')
    results = search(q, 6)
    for r in results:
        print(r[:400])
    time.sleep(3)
