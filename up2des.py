# coding=gbk
import paramiko
import os
from scp import SCPClient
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

def transfer_files(scp_client, local_path, remote_path):
    """传输文件"""
    try:
        if os.path.isdir(local_path):
            print("传输中")
            scp_client.put(local_path, recursive=True, remote_path=remote_path)
            print(f"成功传输目录: {local_path} 到 {remote_path}")
        else:
            # 传输单个文件
            scp_client.put(local_path, remote_path=remote_path)
            print(f"成功传输文件: {local_path} 到 {remote_path}")
    except Exception as e:
        print(f"传输错误: {str(e)}")
        sys.exit(1)

def main():
    # 硬编码的连接参数
    host_des = "120.46.150.36"
    port_des = 22  # SSH默认端口
    username_des = "figure"
    password_des = "figurecheck"#安全起见没有写密码 
    local_path = 'I:/downloads_client/'
    # 文件路径
  
    remote_path_des = "/mnt/figure/image/pic"
    
    # 创建SSH客户端
    ssh_client = create_ssh_client(host_des, port_des, username_des, password_des)
    conn=ssh_client.invoke_shell()
    conn.keep_this=ssh_client
    # 使用SCP客户端传输文件
 
    try:
        with SCPClient(ssh_client.get_transport()) as scp:
            scp.put(local_path, recursive=True, remote_path=remote_path_des)
           #transfer_files(scp, local_path, remote_path_des)
    finally:
        # 关闭连接
        ssh_client.close()

if __name__ == "__main__":
    main()