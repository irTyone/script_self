# coding=gbk
import os
import pandas as pd

# ----------------- 请在这里修改您的路径 -----------------

# CSV 文件所在的根目录
csv_root_path = r'H:\work\imagedetection测试文档\csv\data_csv'

# 图像文件所在的根目录
images_root_path = r'H:\work\imagedetection测试文档\fake_positive'

# 处理后文件保存的新目录，将在csv_root_path下创建
output_dir_name = 'processed_csv'
output_dir = os.path.join(csv_root_path, output_dir_name)

# --------------------------------------------------------

def process_csv_and_add_filenames():
    """
    处理 CSV 文件，将对应图片文件夹中的文件名添加为新的一列，并保存到新的目录。
    """
    print("--- 脚本开始执行 ---")
    print(f"CSV文件根目录: {csv_root_path}")
    print(f"图片文件夹根目录: {images_root_path}")
    print(f"输出目录: {output_dir}\n")
    
    # 检查根目录是否存在
    if not os.path.exists(csv_root_path):
        print(f"错误：未找到指定的 CSV 文件根目录: {csv_root_path}")
        return
    if not os.path.exists(images_root_path):
        print(f"错误：未找到指定的图片文件夹根目录: {images_root_path}")
        return

    # 如果输出目录不存在，则创建
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"已创建新目录: {output_dir}")
    except OSError as e:
        print(f"错误：无法创建输出目录 {output_dir}。请检查权限。")
        print(f"系统错误信息: {e}")
        return

    # 获取所有需要处理的 CSV 文件
    csv_files = [f for f in os.listdir(csv_root_path) if f.endswith('.csv')]
    
    if not csv_files:
        print(f"警告：在目录 {csv_root_path} 中未找到任何 .csv 文件。")
        print("请检查文件扩展名是否正确。")
        return

    print(f"找到 {len(csv_files)} 个 .csv 文件进行处理。")

    for csv_file in csv_files:
        print(f"\n--- 正在处理文件: {csv_file} ---")

        # 提取文件中的日期部分，用于匹配对应的图片文件夹
        try:
            base_name = os.path.splitext(csv_file)[0]
            date_part = base_name.split('_')[-1]
            print(f"从文件名中提取的日期部分为: {date_part}")
        except IndexError:
            print(f"错误：文件名格式不符合预期，跳过文件: {csv_file}")
            continue

        # 构造图片文件夹的完整路径
        image_folder_path = os.path.join(images_root_path, date_part)

        # 检查图片文件夹是否存在
        if not os.path.exists(image_folder_path):
            print(f"错误：未找到对应的图片文件夹: {image_folder_path}，跳过文件。")
            continue
        
        print(f"找到对应的图片文件夹: {image_folder_path}")

        try:
            # 读取 CSV 文件，header=0 表示第一行是表头
            df = pd.read_csv(os.path.join(csv_root_path, csv_file), header=0)
            
            # 获取图片文件夹中的所有文件，并按名称排序以确保顺序一致
            image_filenames = sorted([f for f in os.listdir(image_folder_path) if not f.startswith('.')])
            
            print(f"CSV文件行数: {len(df)}")
            print(f"图片文件夹中文件数量: {len(image_filenames)}")

            # 确保行数匹配
            if len(image_filenames) != len(df):
                print(f"警告: 文件 {csv_file} 的行数与图片数量不匹配，可能导致数据不对应。")
                print(f"CSV行数: {len(df)}, 图片文件数: {len(image_filenames)}")

            # 将文件名列表作为新的一列插入到 DataFrame 的第一列
            df.insert(0, '文件名', image_filenames[:len(df)])

            # 构造新的保存路径
            output_file_path = os.path.join(output_dir, csv_file)

            # 保存为新的 CSV 文件
            df.to_csv(output_file_path, index=False)

            print(f"已成功处理并保存文件到: {output_file_path}")

        except Exception as e:
            print(f"处理文件 {csv_file} 时发生错误: {e}")
            
    print("\n--- 所有文件处理完成 ---")

# 运行主函数
if __name__ == "__main__":
    process_csv_and_add_filenames()