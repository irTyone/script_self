# coding=gbk
import os
import pandas as pd

# ----------------- 请在这里修改您的路径 -----------------

# 包含您刚刚生成的八个CSV文件的目录
processed_csv_path = r'H:\work\imagedetection测试文档\csv\data_csv\processed_csv'

# 处理后文件保存的新目录，将在processed_csv_path下创建
output_dir_name = 'filtered_csv'
output_dir = os.path.join(processed_csv_path, output_dir_name)


def filter_csv_by_file_extension():
    """
    筛选CSV文件中的行，只保留文件名后缀为图片格式的行。
    """
    print("--- 脚本开始执行 ---")
    print(f"待处理CSV文件根目录: {processed_csv_path}")
    print(f"筛选后文件输出目录: {output_dir}\n")

    # 检查根目录是否存在
    if not os.path.exists(processed_csv_path):
        print(f"错误：未找到指定的待处理CSV文件目录: {processed_csv_path}")
        return

    # 如果输出目录不存在，则创建
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"已创建新目录: {output_dir}")
    except OSError as e:
        print(f"错误：无法创建输出目录 {output_dir}。请检查权限。")
        return

    # 获取所有需要处理的 CSV 文件
    csv_files = [f for f in os.listdir(processed_csv_path) if f.endswith('.csv')]

    if not csv_files:
        print(f"警告：在目录 {processed_csv_path} 中未找到任何 .csv 文件。")
        return

    print(f"找到 {len(csv_files)} 个 .csv 文件进行处理。")

    # 定义要保留的文件扩展名
    allowed_extensions = ('.png', '.jpg', '.jpeg', '.bmp')

    for csv_file in csv_files:
        print(f"\n--- 正在处理文件: {csv_file} ---")

        try:
            # 读取 CSV 文件
            file_path = os.path.join(processed_csv_path, csv_file)
            df = pd.read_csv(file_path)

            # 筛选DataFrame，只保留文件名后缀在允许列表中的行
            # .str.lower() 用于忽略后缀名大小写
            filtered_df = df[df['文件名'].str.lower().str.endswith(allowed_extensions)]
            
            print(f"原始文件行数: {len(df)}")
            print(f"筛选后文件行数: {len(filtered_df)}")

            # 构造新的保存路径
            output_file_path = os.path.join(output_dir, csv_file)

            # 保存筛选后的 DataFrame 到新的 CSV 文件
            filtered_df.to_csv(output_file_path, index=False)

            print(f"已成功筛选并保存文件到: {output_file_path}")

        except KeyError:
            print(f"错误：文件 {csv_file} 中未找到名为 '文件名' 的列，跳过处理。")
            continue
        except Exception as e:
            print(f"处理文件 {csv_file} 时发生错误: {e}")

    print("\n--- 所有文件处理完成 ---")

# 运行主函数
if __name__ == "__main__":
    filter_csv_by_file_extension()