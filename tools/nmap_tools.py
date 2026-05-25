import subprocess
from tools.report_tools import save_report
from tools.validation_tools import is_valid_target


def basic_nmap_scan():
    print("You selected: Basic Nmap Scan")
    print()

    target = input("Enter IP or host: ").strip()

    if not is_valid_target(target):
        print("Invalid target.")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["nmap", target], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
            save_report("Basic Nmap Scan", target, result.stdout)
        else:
            print("Invalid or unreachable host.")

    except FileNotFoundError:
        print("Nmap is not installed.")

    input("Press Enter to continue...")
    print()

def os_detection():
    print("You selected: OS Detection")
    print()

    target = input("Enter IP or host: ").strip()

    if not is_valid_target(target):
        print("Invalid target.")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["nmap", "-O", target], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
            save_report("OS Detection", target, result.stdout)
        else:
            print(result.stderr)


    except FileNotFoundError:
        print("Nmap is not installed.")

    input("Press Enter to continue...")
    print()

def service_detection():
    print("You selected: Service Detection")
    print()

    target = input("Enter IP or host: ").strip()

    if not is_valid_target(target):
        print("Invalid target.")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["nmap", "-sV", target], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
            save_report("Service Detection", target, result.stdout)
        else:
            print(result.stderr)

    except FileNotFoundError:
        print("Nmap is not installed.")

    input("Press Enter to continue...")
    print()

