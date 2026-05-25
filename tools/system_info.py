import subprocess


def show_my_ip():
    print("You selected: Show My IP")


    try:
        result = subprocess.run(["ip", "a"], capture_output=True, text=True)

        for line in result.stdout.splitlines():
            if "inet " in line and "127.0.0.1" not in line:
                ip_with_mask = line.split()[1]
                ip_address = ip_with_mask.split("/")[0]
                print()
                print("Your IP Address:", ip_address)
                print()
                break

    except FileNotFoundError:
        print("The 'ip' command was not found.")

    input("Press Enter to continue...")
    print()

def show_network_interfaces():
    print("You selected: Show Network Interfaces")
    print()

    try:
        result = subprocess.run(["ip", "a"], capture_output=True, text=True)

        for line in result.stdout.splitlines():
            if ":" in line and not line.startswith(" "):
                current_interface = line.split(":")[1].strip()
                print("Interface:", current_interface)

            if "inet " in line:
                ip_with_mask = line.split()[1]
                ip_address = ip_with_mask.split("/")[0]
                print("Your IP Address:", ip_address)
                print()

    except FileNotFoundError:
        print("The 'ip' command was not found.")

    input("Press Enter to continue...")
    print()

def show_system_info():
    print("You selected: Show System Info")
    print()
    hostname_result = subprocess.run(["hostname"], capture_output=True, text=True)
    user_result = subprocess.run(["whoami"], capture_output=True, text=True)
    kernel_result = subprocess.run(["uname", "-r"], capture_output=True, text=True)
    uptime_result = subprocess.run(["uptime", "-p"], capture_output=True, text=True)
    ram_result = subprocess.run(["free", "-h"], capture_output=True, text=True)
    disk_result = subprocess.run(["df", "-h", "/"], capture_output=True, text=True)

    print("Hostname:", hostname_result.stdout.strip())
    print("Username:", user_result.stdout.strip())
    print("Kernel Version:", kernel_result.stdout.strip())
    print("Uptime:", uptime_result.stdout.strip())
    print("RAM:", ram_result.stdout.strip())
    print("Disk:", disk_result.stdout.strip())
    print()
    input("Press Enter to continue...")
    print()