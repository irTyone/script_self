# coding=gbk
import os
import shutil

def delete_folders_before(base_path, target_num):
    """
    删除 base_path 下所有名字为数字的文件夹，
    删除 target_num 及之前的所有文件夹。
    
    :param base_path: 根目录
    :param target_num: 指定编号（int 或 str 都行）
    """
    target_num = int(target_num)
    
    for folder in os.listdir(base_path):
        folder_path = os.path.join(base_path, folder)
        if os.path.isdir(folder_path) and folder.isdigit():
            folder_num = int(folder)
            if folder_num <= target_num:
                print(f"Deleting folder: {folder_path}")
                shutil.rmtree(folder_path)  # 递归删除整个文件夹
    print("Done.")

# 使用示例
if __name__ == "__main__":
    base_dir = "J:/pmc2"   # 修改为你的目录
    target =2011065656
    delete_folders_before(base_dir, target)
##缺少2010196748

