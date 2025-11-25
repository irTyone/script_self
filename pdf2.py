# coding=gbk
import os
from PIL import Image

def compress_image(input_path, output_path, target_size_kb=500, step=5, min_quality=10):
    """
    压缩单张图片到指定大小以下（KB），保存为 JPG 格式
    """
    img = Image.open(input_path)
    img = img.convert("RGB")  # 确保输出为JPEG支持的RGB模式

    quality = 95
    while True:
        # 临时保存
        img.save(output_path, "JPEG", quality=quality)
        size_kb = os.path.getsize(output_path) / 1024

        if size_kb <= target_size_kb or quality <= min_quality:
            break
        quality -= step

def batch_compress_images(input_folder, output_folder, target_size_kb=500):
    """
    批量压缩文件夹下的所有图片
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    supported_exts = ('.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tiff')

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(supported_exts):
            input_path = os.path.join(input_folder, filename)
            output_name = os.path.splitext(filename)[0] + ".jpg"
            output_path = os.path.join(output_folder, output_name)

            try:
                compress_image(input_path, output_path, target_size_kb)
                print(f"? 已压缩: {filename} → {output_name}")
            except Exception as e:
                print(f"? 压缩失败: {filename}, 错误: {e}")

if __name__ == "__main__":
    input_folder = r"h:\xwechat_files\wxid_qc09nnpfsf4u22_fc49\msg\file\2025-10\专利整理\专利整理"      # 输入文件夹路径
    output_folder = r"H:\images\output_image"    # 输出文件夹路径
    batch_compress_images(input_folder, output_folder, target_size_kb=500)