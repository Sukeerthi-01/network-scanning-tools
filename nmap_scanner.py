import subprocess

def check_nmap():
    try:
        subprocess.run(["nmap", "-v"], stdout=subprocess.PIPE)
        return True
    except:
        return False

def run_nmap():
    target = input("Enter target IP: ")

    print("\nSelect scan type:")
    print("1. Host Discovery")
    print("2. Port Scan")
    print("3. Service Version")

    choice = input("Enter choice: ")

    if choice == "1":
        command = ["nmap", "-sn", target]
    elif choice == "2":
        command = ["nmap", target]
    elif choice == "3":
        command = ["nmap", "-sV", target]
    else:
        print("Invalid choice")
        return

    result = subprocess.run(command, stdout=subprocess.PIPE, text=True)
    print("\nScan Results:\n")
    print(result.stdout)

if __name__ == "__main__":
    print("=== Nmap Scanner ===")

    if check_nmap():
        print("Nmap is installed ✅")
        run_nmap()
    else:
        print("Nmap not installed ❌")
