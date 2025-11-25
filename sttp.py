# coding=gbk
import paramiko
import os
import sys

def create_ssh_client(server, port, username, password):
    """创建SSH客户端连接"""
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(server, port=port, username=username, password=password)
        return client
    except Exception as e:
        print(f"连接错误: {str(e)}")
        sys.exit(1)

def sftp_mkdirs(sftp, remote_directory):
    """递归创建远程目录"""
    dirs = []
    while len(remote_directory) > 1:
        dirs.append(remote_directory)
        remote_directory, _ = os.path.split(remote_directory)
    dirs = dirs[::-1]
    for directory in dirs:
        try:
            sftp.stat(directory)
        except FileNotFoundError:
            try:
                sftp.mkdir(directory)
            except Exception as e:
                print(f"创建目录失败: {directory} 错误: {e}")

def transfer_files_sftp(sftp, local_path, remote_path):
    """使用SFTP传输文件/目录"""
    if os.path.isdir(local_path):
        for root, dirs, files in os.walk(local_path):
            rel_path = os.path.relpath(root, local_path).replace("\\", "/")
            remote_root = os.path.join(remote_path, rel_path).replace("\\", "/")
            sftp_mkdirs(sftp, remote_root)
            for file in files:
                local_file = os.path.join(root, file)
                remote_file = os.path.join(remote_root, file).replace("\\", "/")
                try:
                    sftp.put(local_file, remote_file)
                    print(f"已传输文件: {local_file} -> {remote_file}")
                except Exception as e:
                    print(f"传输错误: {local_file} -> {remote_file} 错误: {e}")
    else:
        # 单文件上传
        sftp_mkdirs(sftp, os.path.dirname(remote_path))
        try:
            sftp.put(local_path, remote_path)
            print(f"已传输文件: {local_path} -> {remote_path}")
        except Exception as e:
            print(f"传输错误: {local_path} -> {remote_path} 错误: {e}")

def main():
    host_des = "120.46.150.36"
    port_des = 22
    username_des = "figure"
    password_des = "figurecheck"
    local_path = 'I:/downloads_client/'
    remote_path_des = "/mnt/figure/image/pic"

    # 创建SSH客户端
    ssh_client = create_ssh_client(host_des, port_des, username_des, password_des)

    try:
        # 使用SFTP客户端
        sftp = ssh_client.open_sftp()
        transfer_files_sftp(sftp, local_path, remote_path_des)
        sftp.close()
    finally:
        ssh_client.close()

# if __name__ == "__main__":
#     main()