# coding=gbk
from sttp import create_ssh_client, transfer_files_sftp
import shutil
import sys
import paramiko
import os
from scp import SCPClient  
host = '122.115.55.3'
port = 35388
username = 'root'
password = 'ljh@wanfangdata2022'  
remote_path = '/root/ImageDetection/multi_check_formal/app/service/stamysql/data_pp'
local_path = 'F:/downloads_client/'
path_down="F:/downloads_client/data_pp"
remote_script_path='/root/ImageDetection/multi_check_formal/app/service/upload_to_remote_json.py'
venv_path = ' /root/anaconda3/envs/clip_copy'
host_des = "120.46.150.36"
port_des = 22  # SSH默认端口
username_des = "figure"
password_des = "figurecheck"  
remote_path_des = "/mnt/figure/image/data_pp"
local_save_path='F:/data_pp/'

def transfer_files(scp_client, local_path, remote_path):
    """传输文件"""
    try:
        if os.path.isdir(local_path):
            # 递归传输整个目录
            scp_client.put(local_path, recursive=True, remote_path=remote_path)
            print(f"成功传输目录: {local_path} 到 {remote_path}")
        else:
            # 传输单个文件
            scp_client.put(local_path, remote_path=remote_path)
            print(f"成功传输文件: {local_path} 到 {remote_path}")
    except Exception as e:
            print(f"上传错误: {str(e)}")
            sys.exit(1)
def delete_local_file(directory_path):
    try:
      for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            
            # 如果是文件，直接删除
            if os.path.isfile(item_path):
                os.remove(item_path)
                print(f"已删除文件: {item_path}")
            elif os.path.isdir(item_path):
                shutil.rmtree(item_path)
      print(f"成功清空目录")
      return True
        
    except Exception as e:
        print(f"删除过程中发生错误: {str(e)}")
        return False

def scp_transfer():


    ssh_source = paramiko.SSHClient()
    ssh_source.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_des = paramiko.SSHClient()
    ssh_des.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    
    
    try:
        # 连接服务器
        ssh_source.connect(hostname=host, port=port, username=username, password=password)
        ssh_des.connect(hostname=host_des,  port=port_des, username=username_des, password=password_des)
        ssh_source.get_transport().set_keepalive(20)
        ssh_des.get_transport().set_keepalive(20)

        stdin, stdout, stderr = ssh_source.exec_command(f'ls -la {venv_path}')
        venv_exists = stdout.read().decode('utf-8').strip()
        error = stderr.read().decode('utf-8').strip()
        if error:
            print(f"检查虚拟环境时出错: {error}")
        if not venv_exists:
            print(f"错误: 虚拟环境 {venv_path} 不存在")
            return
        else:
            print(f"虚拟环境存在: {venv_exists}")
        
        # 检查脚本是否存在
        stdin, stdout, stderr = ssh_source.exec_command(f'ls -la {remote_script_path}')
        script_exists = stdout.read().decode('utf-8').strip()
        error = stderr.read().decode('utf-8').strip()
        if error:
            print(f"检查脚本时出错: {error}")
        if not script_exists:
            print(f"错误: 脚本 {remote_script_path} 不存在")
            return
        else:
            print(f"脚本存在: {script_exists}")
        
        for i in range(210):
            print(f"开始处理第{i}批")
            command = f"{venv_path}/bin/python {remote_script_path}"
            stdin, stdout, stderr = ssh_source.exec_command(command)
            # 等待命令执行完成
            exit_status = stdout.channel.recv_exit_status()
            # 获取输出结果
            output = stdout.read().decode().strip()
            errors = stderr.read().decode().strip()
            if(output):
                print("标准输出:")
                for line in stdout:
                    print(line.strip())
            if(errors):
                print("\n错误输出:")
                for line in stderr:
                    print(line.strip())
            exit_status = stdout.channel.recv_exit_status()
            print(f"\n退出状态: {exit_status}")
            # 使用SCP客户端进行递归传输
            with SCPClient(ssh_source.get_transport()) as scp:
                scp.get(remote_path, local_path, recursive=True)
                print("文件传输成功！")
            # with SCPClient(ssh_source.get_transport()) as scp:
            #     scp.get(remote_path, local_save_path, recursive=True)
            #     print("文件传输成功！")    
            print(f"准备上传第{i}批")
            # with SCPClient(ssh_des.get_transport()) as scp:
            #     print(f"第{i}批开始上传")
            #     transfer_files(scp, local_path, remote_path_des)
            #     print(f"第{i}批文件上传至目标服务器")
            try:
                sftp=ssh_des.open_sftp()
                transfer_files_sftp(sftp,local_path,remote_path_des)
                sftp.close()
            except Exception as e:
                print(f"传输过程存在错误{str(e)}")
            #dst = os.path.join(local_save_path,f"pp_{i}")
            delete_local_file(local_path)
            #save_path_path = shutil.move(path_down, dst)
            rm_cmd = f"rm -rf {remote_path}/* {remote_path}/.[!.]* {remote_path}/..?*"
            stdin, stdout, stderr = ssh_source.exec_command(rm_cmd)
            exit_code = stdout.channel.recv_exit_status()
            if exit_code == 0:
                print(f"已删除 {remote_path} 下所有内容（保留目录本身）")
            else:
                print(f"删除失败: {stderr.read().decode()}")
            print(f"第{i}批处理结束")
    except Exception as e:
        print(f"传输过程中出现错误: {str(e)}")
    finally:
          ssh_source.close()
          ssh_des.close()

if __name__ == '__main__':
    scp_transfer()