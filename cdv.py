# coding=gbk
import csv


def read_csv_rows(filepath, start_row, n):
    """
    从CSV文件的第 start_row 行开始，连续读取 n 行数据（整行返回）
    
    :param filepath: CSV文件路径
    :param start_row: 开始行号（从0开始计数）
    :param n: 需要读取的行数
    :return: 一个列表，包含读取的 n 行，每行是一个列表
    """
    results = []
    with open(filepath, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i < start_row:  
                continue  # 跳过开始行之前的行
            if len(results) < n:
                if row:  # 确保不是空行
                    results.append(row)  # 整行数据
            else:
                break
    return results

# 使用示例
if __name__ == "__main__":
    data = read_csv_rows("h:/work/test/periodicals_export_20250827_232524.csv", start_row=2750, n=10)

    print(data[1][18])