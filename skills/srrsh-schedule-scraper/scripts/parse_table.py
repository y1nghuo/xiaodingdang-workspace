"""
邵逸夫医院门诊排班解析脚本
输入: scripts/srrsh_table_utf8.txt (Playwright innerText 提取的表格数据)
输出: 桌面/邵逸夫医院门诊排班_庆春院区.csv
"""
import re
import csv
import os

INPUT_FILE = r'C:\Users\Administrator\.openclaw\workspace\scripts\srrsh_table_utf8.txt'
DESKTOP = os.path.join(os.path.expanduser('~'), 'Desktop')
OUTPUT_FILE = os.path.join(DESKTOP, '邵逸夫医院门诊排班_庆春院区.csv')

# 已知职称映射（已手动核实）
CONFIRMED_TITLES = {
    "谢磊": "主任医师", "章德广": "主任医师", "高力": "主任医师",
    "蒋金伟": "主任医师", "蒋贤锋": "副主任医师", "周亮": "副主任医师",
    "褚俊杰": "副主任医师", "楼婷婷": "副主任医师",
    "肖贵洲": "副主任医师", "宋春轶": "副主任医师", "王建彪": "副主任医师",
    "陈剑": "副主任医师", "方亮": "副主任医师",
    "蔡秀军": "主任医师", "彭淑牖": "主任医师", "虞洪": "主任医师",
    "曹利平": "主任医师", "王观宇": "主任医师",
    "李立波": "主任医师", "陈国俊": "副主任医师", "严加费": "副主任医师",
    "冯旭": "主任医师", "潘军海": "副主任医师", "陈江": "副主任医师",
    "洪德飞": "主任医师", "郑雪咏": "主任医师", "吴峥嵘": "主任医师",
    "梁岳龙": "副主任医师", "方海星": "主任医师", "陈文超": "副主任医师",
    "沈吉良": "副主任医师", "史亮": "副主任医师", "梁霄": "主任医师",
    "陈灵华": "主任医师", "林辉": "主任医师",
    "王一帆": "主任医师", "蔡柳新": "主任医师", "许斌": "主任医师", "沈波": "主任医师",
    "程浩": "主任医师", "朱凌翔": "主任医师", "朱健健": "副主任医师",
    "陈海蓉": "主任医师", "蒋小玲": "副主任医师", "周海燕": "副主任医师", "叶俊": "副主任医师",
    "周玉玲": "主任医师", "林京梅": "主任医师", "傅青": "副主任医师",
    "朱明利": "主任医师", "李永涛": "主任医师",
    "张志伟": "主任医师", "陈跃东": "主任医师", "陈建和": "主任医师",
    "赵忞": "主任医师", "周酉枫": "副主任医师", "郑浩": "副主任医师",
    "王博": "副主任医师", "胡志林": "副主任医师", "朱凌": "副主任医师",
    "张翀": "主任医师", "吴挺": "主任医师", "田宝才": "主任医师",
    "陈修远": "副主任医师", "冯棋佳": "副主任医师", "董林": "副主任医师", "祝嘉侃": "副主任医师",
    "斯子林": "主任医师", "王冰鸿": "主任医师", "朱琳": "主任医师",
    "张晓楼": "主任医师", "许靖": "副主任医师", "郑晓": "副主任医师",
    "吴苗": "副主任医师", "沈丽萍": "副主任医师",
    "肖宽": "主任医师", "陈嘉": "副主任医师", "戚星": "副主任医师",
    "王艳娣": "副主任医师", "王婷婷": "副主任医师",
    "吴加专": "主任医师", "仇学文": "主任医师", "赵晶": "主任医师",
    "赵渊文": "副主任医师", "陈文果": "副主任医师", "方海静": "副主任医师",
    "韩虹": "副主任医师", "李爱清": "副主任医师", "郑霞": "副主任医师",
    "叶月娜": "副主任医师", "龚锦特": "主任医师", "张艳": "主任医师",
    "朱一欣": "副主任医师", "朱斐": "副主任医师", "金怡": "副主任医师",
    "周伟": "主治医师", "俞图南": "主治医师", "李伟": "主治医师",
    "朱一平": "副主任医师", "汪勇": "主任医师", "刘威": "副主任医师",
    "陈钶": "副主任医师", "林天宇": "主治医师", "王先法": "主任医师",
    "朱玲华": "副主任医师", "钱浩然": "副主任医师", "钟欣": "主治医师",
    "陈定伟": "副主任医师", "戴益": "副主任医师",
    "蒋桂星": "副主任医师", "俞一尘": "副主任医师", "杨瑾": "副主任医师",
    "蒋智军": "副主任医师", "丁国平": "主任医师", "方益锋": "副主任医师",
    "黄迪宇": "主任医师", "石钊琪": "副主任医师", "陈其龙": "副主任医师",
    "蔡小燕": "主任医师", "杨晓燕": "副主任医师",
    "梅劲桦": "副主任医师", "胡国华": "主任医师", "张翔宇": "副主任医师",
    "杨进": "主任医师", "朱越锋": "主任医师", "沈海刚": "主任医师",
    "刘楠": "副主任医师", "许颖华": "副主任医师",
    "金仁安": "副主任医师", "徐俊杰": "副主任医师",
    "季珊": "主治医师", "郑爱媚": "主治医师",
}

def parse_doctors(cell_text):
    """从格子文本提取医生名。格式: '专 王遂函 专 陈国俊 名 冯旭'"""
    cell_text = cell_text.strip()
    if not cell_text:
        return []
    # 按"专 "或"名 "前面空格分割
    parts = re.split(r'\s+(?=[专名]\s)', cell_text)
    doctors = []
    for part in parts:
        name = re.sub(r'^(专|名)\s+', '', part.strip()).strip()
        if name and len(name) >= 2:
            doctors.append(name)
    return doctors

def main():
    # 读取表格数据
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()

    rows_data = content.split('|ROW|')
    print(f'共 {len(rows_data)} 行')

    # 找表头行（第0行就是）
    header = rows_data[0].split('|CEL|')
    print(f'表头: {header[:5]}')

    # 解析数据行
    records = []
    for i in range(1, len(rows_data)):
        cells = rows_data[i].split('|CEL|')
        if len(cells) < 3:
            continue

        dept = cells[0].strip()
        slot = cells[1].strip()

        if slot not in ('上午', '下午'):
            continue
        if not dept or len(dept) > 40:
            continue

        is_mingyi = '名医' in dept
        dept_clean = re.sub(r'[（(]名医[）)]', '', dept).strip()

        # 列: 2=周四, 3=周五, 4=周六, 5=周日, 6=周一, 7=周二, 8=周三
        day_map = {2: '周四', 3: '周五', 4: '周六', 5: '周日', 6: '周一', 7: '周二', 8: '周三'}

        for col_idx, day_name in day_map.items():
            if col_idx < len(cells):
                cell_text = cells[col_idx].strip()
                for doctor in parse_doctors(cell_text):
                    records.append({
                        '医生姓名': doctor,
                        '科室': dept_clean,
                        '门诊类型': '名医' if is_mingyi else '专家',
                        '星期': day_name,
                        '时段': slot
                    })

    print(f'共 {len(records)} 条记录')

    # 合并同一医生
    merged = {}
    for r in records:
        key = (r['医生姓名'], r['科室'], r['门诊类型'])
        if key not in merged:
            merged[key] = {
                '医生姓名': r['医生姓名'],
                '职称': CONFIRMED_TITLES.get(r['医生姓名'], ''),
                '科室': r['科室'],
                '周一': '', '周二': '', '周三': '',
                '周四': '', '周五': '', '周六': '', '周日': ''
            }
        slot_key = f"{r['星期']}{r['时段']}"
        if slot_key in merged[key]:
            merged[key][slot_key] = '✓'

    output = list(merged.values())
    print(f'合并后: {len(output)} 名医生')

    with_title = sum(1 for r in output if r['职称'])
    print(f'有职称: {with_title} ({100*with_title//len(output) if output else 0}%)')

    # 保存 CSV
    fieldnames = ['医生姓名', '职称', '科室', '周一', '周二', '周三', '周四', '周五', '周六', '周日']
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output)

    print(f'\n已保存: {OUTPUT_FILE}')

if __name__ == '__main__':
    main()
