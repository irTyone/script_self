# coding=gbk
import os
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import numpy as np

# ----------------- 请在这里修改您的路径 -----------------

# 包含您需要处理的CSV文件的目录
processed_csv_path = r'H:\work\imagedetection测试文档\csv\data_csv\processed_csv\filtered_csv'

# 处理后文件保存的新目录，将在processed_csv_path下创建
output_dir_name = 'with_metrics'
output_dir = os.path.join(processed_csv_path, output_dir_name)

# --------------------------------------------------------

def add_metrics_to_csv():
    """
    为每个CSV文件添加阈值列和性能指标行。
    """
    print("--- 脚本开始执行 ---")
    print(f"待处理CSV文件根目录: {processed_csv_path}")
    print(f"输出目录: {output_dir}\n")

    # 检查根目录是否存在
    if not os.path.exists(processed_csv_path):
        print(f"错误：未找到指定的CSV文件目录: {processed_csv_path}")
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

    # 定义要测试的阈值
    thresholds = [0.50, 0.45, 0.40, 0.35, 0.30]

    for csv_file in csv_files:
        print(f"\n--- 正在处理文件: {csv_file} ---")
        try:
            # 读取 CSV 文件
            file_path = os.path.join(processed_csv_path, csv_file)
            df = pd.read_csv(file_path)

            # 获取第三列，即置信度
            confidence_column = df.columns[2]
            confidence_scores = df[confidence_column].values

            # --- 关键步骤：根据文件名确定真实标签 ---
            # 我假设：文件夹名为 'fake' 的图片对应真实标签 1，'real' 对应 0
            # 您需要根据您的实际情况修改这部分逻辑
            if "fake" in csv_file:
                true_labels = np.ones(len(df))
            elif "real" in csv_file:
                true_labels = np.zeros(len(df))
            else:
                # 如果文件名中没有 'fake' 或 'real'，则无法确定真实标签
                # 这里我假设根据文件夹名来判断，您可能需要调整
                folder_name = os.path.basename(os.path.dirname(os.path.abspath(file_path)))
                if "fake" in folder_name:
                    true_labels = np.ones(len(df))
                else:
                    true_labels = np.zeros(len(df))
            
            # 检查真实标签是否有效
            if true_labels is None:
                print(f"错误：无法从文件名或路径 {csv_file} 中推断真实标签，跳过。")
                continue

            # 为每个阈值添加新列并计算指标
            metrics_data = {}
            for threshold in thresholds:
                new_column_name = f'预测_{threshold}'
                # 超过阈值的填1，未超过的填0
                df[new_column_name] = (confidence_scores >= threshold).astype(int)

                # 计算指标
                predicted_labels = df[new_column_name].values
                acc = accuracy_score(true_labels, predicted_labels)
                precision = precision_score(true_labels, predicted_labels, zero_division=0)
                recall = recall_score(true_labels, predicted_labels, zero_division=0)
                f1 = f1_score(true_labels, predicted_labels, zero_division=0)
                # FNR (False Negative Rate) = FN / (FN + TP) = 1 - Recall
                fnr = 1 - recall

                metrics_data[threshold] = {
                    'Accuracy': acc,
                    'Precision': precision,
                    'Recall': recall,
                    'F1-Score': f1,
                    'FNR': fnr
                }

            # 计算 AUC
            try:
                auc_score = roc_auc_score(true_labels, confidence_scores)
            except ValueError as e:
                auc_score = np.nan
                print(f"警告：无法计算 AUC 指标: {e}")

            # 将指标添加到 DataFrame 的最后一行
            # 创建一个与 df 列数相同的空行
            metrics_row = pd.Series([np.nan] * len(df.columns), index=df.columns)
            
            # 填充指标数据
            metrics_row['文件名'] = '指标'
            metrics_row[confidence_column] = 'AUC'
            metrics_row[df.columns[3]] = auc_score  # 假设第三列是置信度，第四列可以用来存放AUC
            
            # 添加其他阈值指标
            for threshold, metrics in metrics_data.items():
                metrics_row[f'预测_{threshold}'] = (
                    f"Acc:{metrics['Accuracy']:.4f}, "
                    f"Prec:{metrics['Precision']:.4f}, "
                    f"Rec:{metrics['Recall']:.4f}, "
                    f"F1:{metrics['F1-Score']:.4f}, "
                    f"FNR:{metrics['FNR']:.4f}"
                )

            # 将指标行添加到 DataFrame 末尾
            df = pd.concat([df, pd.DataFrame([metrics_row])], ignore_index=True)

            # 构造新的保存路径
            output_file_path = os.path.join(output_dir, csv_file)

            # 保存为新的 CSV 文件
            df.to_csv(output_file_path, index=False)

            print(f"已成功添加指标并保存文件到: {output_file_path}")

        except Exception as e:
            print(f"处理文件 {csv_file} 时发生错误: {e}")

    print("\n--- 所有文件处理完成 ---")

# 运行主函数
if __name__ == "__main__":
    add_metrics_to_csv()