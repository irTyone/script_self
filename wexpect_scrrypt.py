# coding=gbk
import wexpect
import sys
import getpass

def main():
    """
    使用 wexpect 自动执行 scp 命令并自动输入密码
    """
    if len(sys.argv) < 2:
        print("用法: python script.py <scp命令>")
        print("示例: python script.py \"scp -r I:/downloads_client figure@120.46.150.36:/mnt/figure/image/pic\"")
        sys.exit(1)

    scp_cmd = sys.argv[1]
    password = "figurecheck"

    try:
        child = wexpect.spawn(scp_cmd, timeout=60)

        i = child.expect([r'password:', r'yes/no', wexpect.EOF, wexpect.TIMEOUT])

        if i == 1:
            # 第一次连接，提示 yes/no
            child.sendline('yes')
            child.expect('password:')
            child.sendline(password)
        elif i == 0:
            # 直接提示输入密码
            child.sendline(password)
        elif i in (2, 3):
            print("scp 进程意外结束或超时")
            sys.exit(1)

        child.expect(wexpect.EOF)
        print("文件传输完成")
    except Exception as e:
        print(f"传输过程中出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()