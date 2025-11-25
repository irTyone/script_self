# coding=gbk
import csv
import mysql.connector

# ========== 数据库连接配置 ==========
DB_CONFIG = {
    'host': '120.46.150.36',        # MySQL 服务器地址
    'port': 33306,               # 端口号（默认3306）
    'user': 'rimysql',             # 用户名
    'password': 'ripassword',# 密码
    'database': 'imagedetection',# 数据库名
    'charset': 'utf8mb4'        # 防止中文乱码
}

# ========== 导出配置 ==========
OUTPUT_CSV = 'Periodical_pmc.csv'
CHUNK_SIZE = 10000  # 每次提取的行数，避免一次性加载全部数据

def export_pmc_records():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)

# 获取列名
    cursor.execute("SHOW COLUMNS FROM periodical")
    columns = [col['Field'] for col in cursor.fetchall()]

    # 打开 CSV 文件写入
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()

        # 分批读取数据
        offset = 0
        while True:
            query = f"""
                SELECT * FROM periodical
                WHERE ResourceType = 'pmc'
                LIMIT {CHUNK_SIZE} OFFSET {offset};
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            if not rows:
                break  # 没有更多数据

            writer.writerows(rows)
            offset += CHUNK_SIZE
            print(f"已导出 {offset} 行...")

    cursor.close()
    conn.close()
    print(f"\n? 数据导出完成！共导出到文件：{OUTPUT_CSV}")

if __name__ == "__main__":
    export_pmc_records()