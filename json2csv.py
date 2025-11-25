# coding=gbk
import json
import pandas as pd

# === 配置部分 ===
json_path = "H:/py_script/data_10_14.xlsx/20250912.json"       # JSON 文件路径
output_xlsx = "output20250912.xlsx"   # 输出 Excel 文件路径

# === 读取 JSON 数据 ===
# 如果你的 JSON 是一个数组形式，如：[ {...}, {...}, {...} ]
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# === 提取字段 ===
records = []
for item in data:
    records.append({
        "file_name": item.get("file_name"),
        "image_path": item.get("image_path"),
        "aigc_probability": item.get("aigc_probability")
    })

# === 转为 DataFrame 并写入 Excel ===
df = pd.DataFrame(records)
df.to_excel(output_xlsx, index=False)

print(f"? 已成功将 {len(df)} 条数据写入 {output_xlsx}")