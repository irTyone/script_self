import time
import os
import subprocess
import psutil

# 定义阈值 (百分比)
CPU_THRESHOLD = 70
BW_THRESHOLD_PERCENT = 68 # 宽带阈值，以百分比表示

# 假设服务器总宽带为 1000 Mbps
TOTAL_BW_MBPS = 1000  
BW_THRESHOLD_KBPS = int((TOTAL_BW_MBPS * (BW_THRESHOLD_PERCENT / 100)) * 125)

# 传输配置
SOURCE_DIR = "/path/to/source/"  # 源目录，包含多个子目录
DESTINATION_DIR = "/path/to/destination/" # 目标目录
REMOTE_USER = "user"
REMOTE_HOST = "remote_host"

def get_network_usage(interface):
    """获取指定网络接口的当前流量."""
    net_io = psutil.net_io_counters(pernic=True)
    return net_io.get(interface, None)

def monitor_and_transfer():
    """主监控和传输函数."""
    
    # 获取需要传输的子目录列表
    subdirs = [d for d in os.listdir(SOURCE_DIR) if os.path.isdir(os.path.join(SOURCE_DIR, d))]
    
    for subdir in subdirs:
        source_path = os.path.join(SOURCE_DIR, subdir)
        destination_path = os.path.join(DESTINATION_DIR, subdir)
        
        print(f"开始传输批次: {subdir}")

        while True:
            transfer_process = None
            last_io = get_network_usage("eth0") # 替换为你的网卡名称

            try:
                current_cpu = psutil.cpu_percent(interval=1)
                current_io = get_network_usage("eth0")

                if last_io and current_io:
                    upload_speed_mb_s = (current_io.bytes_sent - last_io.bytes_sent) / (1024 * 1024)
                    
                    print(f"当前 CPU 使用率: {current_cpu:.2f}%")
                    print(f"当前上传速度: {upload_speed_mb_s:.2f} MB/s")

                    if current_cpu > CPU_THRESHOLD:
                        print("!!! CPU 阈值超限，暂停传输。")
                        if transfer_process and transfer_process.poll() is None:
                            transfer_process.terminate()
                            transfer_process = None
                        time.sleep(300) # 暂停5分钟
                        continue
                
                # 构建 tar 和 ssh 命令
                tar_command = ["tar", "-czf", "-", source_path]
                pv_command = ["pv", "-L", f"{BW_THRESHOLD_KBPS}k"]
                ssh_command = ["ssh", f"{REMOTE_USER}@{REMOTE_HOST}", f"mkdir -p {destination_path} && cd {DESTINATION_DIR} && tar -xzf -"]

                # 组合命令: tar | pv | ssh
                tar_proc = subprocess.Popen(tar_command, stdout=subprocess.PIPE)
                pv_proc = subprocess.Popen(pv_command, stdin=tar_proc.stdout, stdout=subprocess.PIPE)
                ssh_proc = subprocess.Popen(ssh_command, stdin=pv_proc.stdout)
                
                transfer_process = ssh_proc

                # 等待当前批次传输完成
                return_code = transfer_process.wait()
                
                # 检查传输是否成功
                if return_code == 0:
                    print(f"批次 {subdir} 传输成功！")
                    break # 成功，退出内层while循环，开始下一个批次
                else:
                    print(f"批次 {subdir} 传输失败，返回码: {return_code}。5分钟后重试...")
                    time.sleep(300) # 失败，等待后重试当前批次

            except KeyboardInterrupt:
                print("\n脚本已停止。")
                if transfer_process and transfer_process.poll() is None:
                    transfer_process.terminate()
                return # 终止整个脚本
            except Exception as e:
                print(f"发生错误: {e}")
                time.sleep(60)
        

if __name__ == "__main__":
    try:
        subprocess.run(["pv", "--version"], check=True, capture_output=True)
    except FileNotFoundError:
        print("错误：未找到 pv 工具。请先安装它。")
        print("在 Debian/Ubuntu 上: sudo apt install pv")
        print("在 CentOS/RHEL 上: sudo yum install pv")
        exit(1)
        
    monitor_and_transfer()