# coding=gbk
import pandas as pd
from tqdm import tqdm  # 进度条库

input_excel = r"i:/新建文件夹/all_data_merged10_26.xlsx"
output_excel = r"i:/新建文件夹/all_data_summary10_26.xlsx"

# 打开 Excel 文件
xls = pd.ExcelFile(input_excel)
summary_rows = []

# 外层：sheet 进度
for sheet_name in tqdm(xls.sheet_names, desc="Processing sheets"):
    df = pd.read_excel(xls, sheet_name=sheet_name)
    
    if 'aigc_probability' not in df.columns:
        print(f"?? Sheet {sheet_name} 没有 'aigc_probability' 列，跳过")
        continue
    
    total = len(df)
    count_gt_0_7 = 0
    count_le_0_7 = 0
    
    # 内层：行处理进度
    for val in tqdm(df['aigc_probability'], desc=f"Processing rows in {sheet_name}", leave=False):
        if val > 0.7:
            count_gt_0_7 += 1
        else:
            count_le_0_7 += 1
    
    ratio_gt_0_7 = count_gt_0_7 / total if total > 0 else 0
    ratio_le_0_7 = count_le_0_7 / total if total > 0 else 0
    
    summary_rows.append({
        'sheet_name': sheet_name,
        'total_rows': total,
        'count_aigc_gt_0_7': count_gt_0_7,
        'count_aigc_le_0_7': count_le_0_7,
        'ratio_aigc_gt_0_7': ratio_gt_0_7,
        'ratio_aigc_le_0_7': ratio_le_0_7
    })

# 汇总保存
summary_df = pd.DataFrame(summary_rows)
summary_df.to_excel(output_excel, index=False)

print(f"? 统计完成，结果保存在: {output_excel}")