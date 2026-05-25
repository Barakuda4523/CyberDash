import subprocess
from tools.report_tools import save_report
from tools.validation_tools import is_valid_target


def discover_devices():
    print("You selected: Discover Devices on Network")
    print()

    network = input("Enter network range (example: 192.168.1.0/24): ").strip()

    if not is_valid_target(network):
        print("Invalid network range")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["nmap", "-sn", network], capture_output=True, text=True)

        if result.returncode == 0:
            devices = []

            for line in result.stdout.splitlines():
                if "Nmap scan report for" in line:
                    ip = line.split()[-1]
                    devices.append(ip)

            if len(devices) == 0:
                print("No devices found.")
            else:
                print("Devices found:")

                for index, ip in enumerate(devices):
                    print(f"[{index + 1}] {ip}")

            save_report("Network Discovery", network, result.stdout)

        else:
            print("Invalid network range.")

    except FileNotFoundError:
        print("Nmap is not installed.")

    print()
    input("Press Enter to continue...")
    print()