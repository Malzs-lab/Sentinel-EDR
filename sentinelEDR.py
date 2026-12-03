import psutil
import time as t
from datetime import datetime, timezone

sus_processes = ["bypass", "-enc", "hidden"]
known_processes = set(psutil.pids())

while True:
    current_processes = set(psutil.pids())
    new_processes = current_processes - known_processes

    for pid in new_processes:
        try:
            proc = psutil.Process(pid)
            name = proc.name()
            cmd = " ".join(proc.cmdline())
            parent_pid = proc.ppid()
            if name.lower() == "powershell.exe":
             for word in sus_processes:
                 if word in cmd.lower():
                     print(f"\033[91mCritic programs have been found or are being used: {word}\033[0m")
                     Time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                     with open("alerts.log", "a", encoding="utf-8") as f:
                         f.write(f"[{Time}] | [ALERT] {name} (PID: {pid}) | Flag: {word} | Cmd: {cmd}\n")
                     proc.terminate()
                     print("\033[93m[ACTIVE RESPONSE] Suspicious process terminated!\033[0m")
                     print("Log created in alerts.log for forensic analysis")
            if cmd:
                print(f"Comando: {cmd}")
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    known_processes = current_processes
    t.sleep(0.5)

