import os
import subprocess
from datetime import datetime

def update_github_log(duration_minutes, topic):
    # 1. 获取当前日期和时间
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"| {now} | {duration_minutes} mins | {topic} |\n"

    # 2. 检查 progress.md 是否存在，不存在则创建表头
    file_name = "progress.md"
    if not os.path.exists(file_name):
        with open(file_name, "w", encoding="utf-8") as f:
            f.write("# 📈 My English Learning Progress\n\n")
            f.write("| Date & Time | Duration | Topic/Key Note |\n")
            f.write("| :--- | :--- | :--- |\n")

    # 3. 追加记录到文件
    with open(file_name, "a", encoding="utf-8") as f:
        f.write(log_entry)

    # 4. 自动执行 Git 命令
    try:
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", f"Study Log: {topic} ({duration_minutes} mins)"], check=True)
        subprocess.run(["git", "push"], check=True)
        print(f"✅ Success! Logged {duration_minutes} mins on '{topic}' to GitHub.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during git operations: {e}")

if __name__ == "__main__":
    # 你可以手动输入，也可以修改这里
    minutes = input("How many minutes did you study? ")
    content = input("What did you learn today? ")
    update_github_log(minutes, content)