# coding=gbk
import paramiko
import os

# --- 配置信息 ---
# 远程服务器的SSH密码 (!!!请注意安全风险!!!)
SERVER_PASSWORD = "ljh@wanfangdata2022" # <-- 将此替换为实际的服务器密码

# 远程服务器连接信息
REMOTE_USER = "root"
REMOTE_HOST = "122.115.55.3"
REMOTE_PORT = 35388 # SSH端口号，Paramiko需要整数类型
REMOTE_DIR = "/root/ImageDetection/multi_check_formal/app/service/stamysql/pic_liuyuan"

# 本地目标路径

LOCAL_DEST_DIR = "I:/downloads_client/" # <-- 根据你的Windows环境调整此路径

try:
    # 1. 创建 SSH 客户端实例
    client = paramiko.SSHClient()
    # 自动添加远程服务器的 host key。
    # 在生产环境中，更安全的做法是手动添加或验证 host key。
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    # 2. 连接到远程服务器
    print(f"连接到 {REMOTE_USER}@{REMOTE_HOST}:{REMOTE_PORT}...")
    client.connect(hostname=REMOTE_HOST, port=REMOTE_PORT, username=REMOTE_USER, password=SERVER_PASSWORD)
    print("SSH 连接成功！")

    # 3. 创建 SFTP 客户端实例
    sftp = client.open_sftp()
    print("SFTP 客户端已准备就绪。")

    # 4. 获取远程目录中的文件列表（可选，用于调试或确认）
    remote_files = sftp.listdir(REMOTE_DIR)
    print(f"远程目录 '{REMOTE_DIR}' 中的文件/目录：{remote_files}")

    # 5. 确保本地目标目录存在
    os.makedirs(LOCAL_DEST_DIR, exist_ok=True)
    print(f"本地目标目录 '{LOCAL_DEST_DIR}' 已就绪。")

    # 6. 递归下载目录中的所有内容
    # paramiko 没有直接的递归下载目录功能，需要手动遍历并下载
    # 这里我们模拟scp -r的功能
    def download_recursive(sftp_client, remote_path, local_path):
        for item in sftp_client.listdir(remote_path):
            remote_item_path = os.path.join(remote_path, item).replace('\\', '/')
            local_item_path = os.path.join(local_path, item)

            try:
                # 尝试获取文件属性
                sftp_stat = sftp_client.stat(remote_item_path)
            except IOError:
                # 如果文件不存在，则跳过
                print(f"警告：远程文件/目录 '{remote_item_path}' 不存在，跳过。")
                continue

            if paramiko.SFTPAttributes.isdir(sftp_stat):
                # 如果是目录，则创建本地目录并递归下载
                os.makedirs(local_item_path, exist_ok=True)
                print(f"下载目录: {remote_item_path} -> {local_item_path}")
                download_recursive(sftp_client, remote_item_path, local_item_path)
            else:
                # 如果是文件，则下载
                print(f"下载文件: {remote_item_path} -> {local_item_path}")
                sftp_client.get(remote_item_path, local_item_path)

    # 开始递归下载
    # 注意：SCP下载远程目录时，会把远程目录本身也下载下来，所以会在LOCAL_DEST_DIR里创建 REMOTE_DIR的最后一个文件夹名
    # 例如：如果远程是/a/b/c，本地是/local/path，会下载到/local/path/c
    # 我们这里需要处理一下，获取远程路径的最后一个组件名
    remote_folder_name = os.path.basename(REMOTE_DIR.rstrip('/'))
    local_target_folder = os.path.join(LOCAL_DEST_DIR, remote_folder_name)
    os.makedirs(local_target_folder, exist_ok=True) # 确保本地目标文件夹已创建

    download_recursive(sftp, REMOTE_DIR, local_target_folder)

    print("\nSCP 命令执行成功！文件传输完成。")

except paramiko.AuthenticationException:
    print("错误：认证失败。请检查用户名和密码是否正确。")
except paramiko.SSHException as e:
    print(f"错误：SSH 连接或操作失败: {e}")
except FileNotFoundError:
    print(f"错误：本地目标路径 '{LOCAL_DEST_DIR}' 不存在或无法创建。请检查路径。")
except Exception as e:
    print(f"发生未知错误: {e}")
finally:
    # 7. 关闭 SFTP 和 SSH 连接
    if 'sftp' in locals() and sftp:
        sftp.close()
    if 'client' in locals() and client:
        client.close()
    print("连接已关闭。")