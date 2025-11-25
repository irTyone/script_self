# coding=gbk
import os
import shutil

def organize_folders(base_path):
    for folder_name in os.listdir(base_path):
        folder_path = os.path.join(base_path, folder_name)

        # 跳过非文件夹
        if not os.path.isdir(folder_path):
            continue

        # 跳过非纯数字
        if not folder_name.isdigit():
            continue

        # 如果文件夹名长度 <= 6，说明它可能就是已经整理好的前缀目录，跳过
        if len(folder_name) <= 6:
            continue

        # 计算前缀（去掉倒数4位）
        prefix = folder_name[:-4]

        # 目标目录
        target_dir = os.path.join(base_path, prefix)
        os.makedirs(target_dir, exist_ok=True)

        # 移动
        target_path = os.path.join(target_dir, folder_name)
        if not os.path.exists(target_path):
            shutil.move(folder_path, target_path)
            print(f"移动: {folder_name} -> {prefix}/")
        else:
            print(f"跳过已存在: {folder_name}")

    print("? 整理完成")


if __name__ == "__main__":
    base_path = "h:/work/20211117/datatest"
    organize_folders(base_path)

# if __name__ == "__main__":
#     base_path = "h:/work/20211117/datatest"  # 替换为你的路径
#     organize_folders(base_path)