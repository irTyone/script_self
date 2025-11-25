# coding=gbk
import pandas as pd

# 读取 Excel 文件
df = pd.read_excel("i:/新建文件夹/all_data_summary10_26.xlsx")  # 替换为你的文件路径

col = 'ratio_aigc_le_0_7'

# 如果列是字符串百分比，先转换为浮点数
if df[col].dtype == object:
    df[col] = df[col].str.rstrip('%').astype(float)

# 每四行计算统计值
for i in range(0, len(df), 4):
    group = df.iloc[i:i+4]
    max_val = group[col].max()
    min_val = group[col].min()
    mean_val = group[col].mean()
    
    # 将结果写入每四行的第一行
    df.at[i, 'ratio_max'] = max_val
    df.at[i, 'ratio_min'] = min_val
    df.at[i, 'ratio_mean'] = mean_val

# 保存结果为 Excel 文件
df.to_excel("i:/新建文件夹/all_data_summary10_26_new.xlsx", index=False)
print("? 处理完成，已保存 all_data_summary10_26_new.xlsx")