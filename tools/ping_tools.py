import subprocess
from tools.report_tools import save_report
from tools.validation_tools import is_valid_target


def ping_host():
    print("You selected: Ping Host")
    print()

    target = input("Enter host or IP: ").strip()

    if not is_valid_target(target):
        print("Invalid target.")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["ping", "-c", "4", target], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
            save_report("Ping Host", target, result.stdout)
        else:
            print("Invalid or unreachable host.")

    except FileNotFoundError:
        print("Ping command was not found.")

    input("Press Enter to continue...")
    print()

def traceroute():
    print("You selected: Traceroute")
    print()

    target = input("Enter host or IP: ").strip()

    if not is_valid_target(target):
        print("Invalid target.")
        input("Press Enter to continue...")
        return

    try:
        result = subprocess.run(["traceroute", target], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
            save_report("Traceroute", target, result.stdout)
        else:
            print("Invalid or unreachable host.")

    except FileNotFoundError:
        print("Traceroute command was not found.")

    input("Press Enter to continue...")
    print()