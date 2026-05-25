import socket
import ipaddress
from tools.report_tools import save_report


def python_port_scanner():
    print("You selected: Python Port Scanner")
    print()

    target = input("Enter target IP: ").strip()
    result_text = ""

    try:
        ipaddress.ip_address(target)
    except ValueError:
        print("Invalid IP Address.")
        print()
        input("Press Enter to continue...")
        return

    ports_input = input("Enter port or ports separated by comma: ").strip()

    if ports_input == "":
        print("No port entered.")
        input("Press Enter to continue...")
        return

    ports = ports_input.split(",")

    checked_ports = set()
    open_ports = []
    closed_ports = []

    for port in ports:
        port = port.strip()

        if port == "":
            print("Empty port value found.")
            input("Press Enter to continue...")
            return

        try:
            port = int(port)
        except ValueError:
            print("Invalid Port.")
            input("Press Enter to continue...")
            return

        if port < 1 or port > 65535:
            print("Invalid Port. Port must be between 1 and 65535.")
            input("Press Enter to continue...")
            return

        if port in checked_ports:
            print(f"Port {port} already checked. Skipping.")
            continue

        checked_ports.add(port)

        scanner_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner_socket.settimeout(1)

        result = scanner_socket.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")
            result_text += f"Port {port}: OPEN\n"
            open_ports.append(port)
        else:
            print(f"Port {port}: CLOSED")
            result_text += f"Port {port}: CLOSED\n"
            closed_ports.append(port)
        scanner_socket.close()

    print("Scan finished.")
    print("Open ports:", ", ".join(map(str, open_ports)))
    print("Closed ports:", ", ".join(map(str, closed_ports)))

    result_text += "\nScan finished.\n"
    result_text += f"Open ports: {', '.join(map(str, open_ports))}\n"
    result_text += f"Closed ports: {', '.join(map(str, closed_ports))}\n"

    save_report("Python Port Scanner", target, result_text)

    input("Press Enter to continue...")
    print()
