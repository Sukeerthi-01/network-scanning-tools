import subprocess

def arp_scan():
    print("=== ARP Scanner ===\n")

    try:
        result = subprocess.run(
            ["arp", "-a"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        lines = result.stdout.split("\n")

        count = 0

        print("IP Address        MAC Address")
        print("-----------------------------------")

        for line in lines:
            if line.strip() != "":
                print(line)
                count += 1

        print("\nTotal entries:", count)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    arp_scan()
