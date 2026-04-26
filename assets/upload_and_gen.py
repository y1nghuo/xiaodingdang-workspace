#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess, sys, os, time

# Upload template
print('=== Uploading template ===')
env = os.environ.copy()
env['SKYWORK_API_KEY'] = 'sk-skywork-au8bpbo1etaaa42ij2kql2su4tria7cr'

upload_script = r'C:\Users\Administrator\.openclaw\workspace\skills\skywork-ppt\scripts\upload_files.py'
result = subprocess.run(
    [sys.executable, upload_script, r'C:\Users\Administrator\.openclaw\workspace\assets\医院合作拉新模板.pptx'],
    capture_output=True, text=True, env=env
)
print(result.stdout)
print(result.stderr)

# Extract URL
lines = result.stdout.split('\n')
template_url = None
for line in lines:
    if 'https://' in line and 'pptx' in line:
        template_url = line.split('->')[1].strip() if '->' in line else None
        if template_url and 'http' in template_url:
            break

if not template_url:
    print('ERROR: Could not find template URL')
    sys.exit(1)
print(f'Template URL: {template_url}')

# Run Layer 2 generate
print('\n=== Running Layer 2 generation ===')
gen_script = r'C:\Users\Administrator\.openclaw\workspace\skills\skywork-ppt\scripts\run_ppt_write.py'
log_path = r'C:\tmp\ppt_gen2.log'
output_path = r'C:\tmp\医院合作拉新_skywork_gen.pptx'

query = """医院合作拉新分享PPT，包含以下5页内容：

第1页-封面：标题"医院合作拉新"，副标题"汇报人：温进雁"

第2页-医院合作回顾（5点）：
1. 与医院宣传科/统战科建立对接
2. 介绍医院评价大赛机制
3. 宣传科与医务科协同，发送大赛全院通知
4. 宣传科触达各科室主任，沟通科会安排
5. 科会现场触达医生，完成拉新

第3页-遇到的问题（4点）：
1. 自上而下的推动方式，导致基层医生对平台认知不足
2. 医院行政体系复杂，医务科对医生入驻支持力度有限
3. 科主任将任务视为行政摊派，缺乏主动执行动力
4. 主治/住院医职称证明获取困难，部分医生无法完成入驻

第4页-诉求与建议（2点）：
1. 简化入驻流程：医生扫脸认证即可完成入驻，资质材料可后续补全
2. 科会经费支持：提供科会餐饮，让医生有充分时间了解平台价值

第5页-下一步：Q2重点突破2-3家医院，每个医院先找一个科室做试点，申请科会经费支持，每月复盘"""

proc = subprocess.Popen(
    [sys.executable, gen_script, query,
     '--language', 'Chinese',
     '--template_urls', template_url,
     '--log_path', log_path,
     '-o', output_path],
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    env=env
)

with open(log_path, 'w') as f:
    f.write('[PID] {}\n'.format(proc.pid))

print('PID:', proc.pid)
for line in proc.stdout:
    decoded = line.decode('utf-8', errors='replace').strip()
    print(decoded)

exit_code = proc.wait()
print('EXIT:', exit_code)
