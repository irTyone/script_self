# coding=gbk
import subprocess
import shlex

def scp_with_password(local_file, remote_path, host, username, password, port=22):
 
    # 构建 expect 脚本
    expect_script = f"""
    spawn scp -r {local_file} {username}@{host}:{remote_path}
    expect "*password:"
    send "{password}\\r"
    expect eof
    """
    
    try:
        # 使用 expect 执行 SCP 命令
        process = subprocess.Popen(
            ['expect', '-c', expect_script],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            print("文件传输成功")
            return True
        else:
            print(f"文件传输失败: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"执行过程中出错: {str(e)}")
        return False

# 使用示例
if __name__ == "__main__":
    success = scp_with_password(
        local_file="I:/downloads_client/",
        remote_path="/mnt/figure/image/pic",
        host="120.46.150.36",
        username="figure",
        password="figurecheck",  # 硬编码密码
        port=22
    )