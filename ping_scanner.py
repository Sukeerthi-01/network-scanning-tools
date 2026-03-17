import subprocess
import platform
import re

def ping_host(host):
    os_type = platform.system().lower()

    if os_type == "windows":
        param = "-n"
    else:
        param = "-c"

    try:
        result = subprocess.run(
            ["ping", param, "4", host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode == 0:
            print("\nHost is reachable ✅")
        else:
            print("\nHost not reachable ❌")

        match = re.search(r'time[=<]\s*(\d+)', result.stdout)
        if match:
            print("Response time:", match.group(1), "ms")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    print("=== Ping Scanner ===")
    host = input("Enter IP or hostname: ")
    ping_host(host)
