# start.py
import multiprocessing
import subprocess
import sys
import os

# 确保工作目录是当前脚本所在目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run_flask_app():
    """运行 app.py（比如 Flask Web 服务）"""
    print("✅ 正在启动 Web 服务: python app.py")
    subprocess.run([sys.executable, "app.py"])

def run_socket_server():
    """运行 SocketServer.py（自定义 Socket 服务）"""
    print("✅ 正在启动 Socket 服务: python SocketServer.py")
    subprocess.run([sys.executable, "SocketServer.py"])

if __name__ == '__main__':
    print("🚀 开始启动两个服务...")

    # 创建两个独立进程
    p1 = multiprocessing.Process(target=run_flask_app, name="Flask-App")
    p2 = multiprocessing.Process(target=run_socket_server, name="Socket-Server")

    # 启动进程
    p1.start()
    p2.start()

    print(f"mPid: {p1.pid}, Socket PID: {p2.pid}")

    try:
        # 主进程等待子进程结束（一般不会结束，除非出错或手动停止）
        p1.join()
        p2.join()
    except KeyboardInterrupt:
        print("\n🛑 检测到 Ctrl+C，正在停止两个服务...")
        p1.terminate()
        p2.terminate()
        p1.join(1)  # 等待1秒看是否关闭
        p2.join(1)
        if p1.is_alive():
            p1.kill()  # 强制杀死
        if p2.is_alive():
            p2.kill()
        print("✅ 两个服务已安全停止。")