# coding=gbk
import os
import pandas as pd
import glob

# ----------------- 请在这里修改您的路径 -----------------

# 包含所有 org_*.csv 和 new_*.csv 文件的目录
input_csv_path = r'h:\work\imagedetection测试文档\csv\data_csv\processed_csv\filtered_csv\with_metrics'

# 合并后文件保存的新目录
output_dir_name = 'merged_csv'
output_dir = os.path.join(input_csv_path, output_dir_name)

# --------------------------------------------------------

def merge_csv_by_date():
    """
    根据日期将 org_* 和 new_* CSV 文件合并。
    """
    print("--- 脚本开始执行 ---")
    print(f"待处理文件根目录: {input_csv_path}")
    print(f"合并后文件输出目录: {output_dir}\n")

    # 检查根目录是否存在
    if not os.path.exists(input_csv_path):
        print(f"错误：未找到指定的输入目录: {input_csv_path}")
        return

    # 如果输出目录不存在，则创建
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"已创建新目录: {output_dir}")
    except OSError as e:
        print(f"错误：无法创建输出目录 {output_dir}。请检查权限。")
        return

    # 获取所有 CSV 文件并按日期进行分组
    all_files = glob.glob(os.path.join(input_csv_path, '*.csv'))
    
    file_groups = {}
    for file_path in all_files:
        filename = os.path.basename(file_path)
        try:
            # 从文件名中提取日期部分
            date_part = filename.split('_')[-1].split('.')[0]
            if date_part not in file_groups:
                file_groups[date_part] = {'org': None, 'new': None}
            
            if 'org' in filename:
                file_groups[date_part]['org'] = file_path
            elif 'new' in filename:
                file_groups[date_part]['new'] = file_path
        except IndexError:
            print(f"警告：无法解析文件名格式，跳过文件: {filename}")
            continue

    if not file_groups:
        print("警告：未找到任何可以合并的匹配文件（例如 org_日期.csv 和 new_日期.csv）。")
        return

    print(f"找到 {len(file_groups)} 组文件进行合并。")

    for date_part, files in file_groups.items():
        org_file = files.get('org')
        new_file = files.get('new')

        if not org_file or not new_file:
            print(f"警告：未找到日期 {date_part} 的完整匹配文件组（缺少 org 或 new 文件），跳过合并。")
            continue
        
        print(f"\n--- 正在合并日期为 {date_part} 的文件 ---")

        try:
            # 尝试使用 UTF-8 编码读取，失败则尝试 GBK
            try:
                df_org = pd.read_csv(org_file, encoding='utf-8')
                df_new = pd.read_csv(new_file, encoding='utf-8')
            except UnicodeDecodeError:
                print("尝试 UTF-8 编码失败，正在尝试 GBK 编码...")
                df_org = pd.read_csv(org_file, encoding='GBK')
                df_new = pd.read_csv(new_file, encoding='GBK')
            
            # 确保列名不重复，对 new 表的列名进行重命名
            new_cols = df_new.columns.tolist()
            if '文件名' in new_cols and len(new_cols) > 1:
                new_cols_renamed = ['文件名_new' if col == '文件名' else col for col in new_cols]
                # 对除 '文件名' 以外的列名进行重命名
                new_cols_final = [col if col == '文件名_new' or col.startswith('预测_') else f'new_{col}' for col in new_cols_renamed]
                df_new.columns = new_cols_final
                
            # 使用 `文件名` 列作为合并键，如果存在的话
            if '文件名' in df_org.columns and '文件名_new' in df_new.columns:
                merged_df = pd.merge(df_org, df_new, left_on='文件名', right_on='文件名_new', how='left')
                # 删除多余的 '文件名_new' 列
                merged_df = merged_df.drop(columns=['文件名_new'])
            else:
                # 如果没有共同的列，则根据索引进行合并
                merged_df = pd.merge(df_org, df_new, left_index=True, right_index=True, how='left')
            
            # 构造合并后的新文件名
            merged_filename = f'merged_{date_part}.csv'
            merged_file_path = os.path.join(output_dir, merged_filename)

            # 保存合并后的文件
            merged_df.to_csv(merged_file_path, index=False)
            
            print(f"已成功合并并保存文件: {merged_file_path}")

        except Exception as e:
            print(f"合并日期为 {date_part} 的文件时发生错误: {e}")

    print("\n--- 所有文件处理完成 ---")

# 运行主函数
if __name__ == "__main__":
    merge_csv_by_date()