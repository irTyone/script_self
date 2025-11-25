# coding=gbk
import os
from PyPDF2 import PdfReader, PdfWriter

def merge_first_pages(input_folder, output_file):
    """
    提取文件夹下所有PDF的第一页并合并成一个新的PDF。
    :param input_folder: 包含PDF文件的文件夹路径
    :param output_file: 输出的新PDF文件路径
    """
    writer = PdfWriter()
    pdf_files = [f for f in os.listdir(input_folder) if f.lower().endswith(".pdf")]
    pdf_files.sort()  # 按文件名排序，可根据需要修改

    for pdf_name in pdf_files:
        pdf_path = os.path.join(input_folder, pdf_name)
        try:
            reader = PdfReader(pdf_path)
            if len(reader.pages) > 0:
                first_page = reader.pages[0]
                writer.add_page(first_page)
                print(f"已添加第一页: {pdf_name}")
            else:
                print(f"?? 跳过空文件: {pdf_name}")
        except Exception as e:
            print(f"? 处理文件失败: {pdf_name}，错误: {e}")

    # 写入输出文件
    if len(writer.pages) > 0:
        with open(output_file, "wb") as f_out:
            writer.write(f_out)
        print(f"\n? 已生成合并PDF：{output_file}")
    else:
        print("?? 没有成功提取任何页面。")

if __name__ == "__main__":
    input_folder = r"d:/马飞"
    output_file = r"论文封面.pdf"
    merge_first_pages(input_folder, output_file)