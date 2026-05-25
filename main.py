from tools.menu import show_menu
from tools.nmap_tools import basic_nmap_scan, os_detection, service_detection
from tools.ping_tools import ping_host, traceroute
from tools.port_scanner import python_port_scanner
from tools.system_info import show_my_ip, show_network_interfaces, show_system_info
from tools.report_tools import list_reports, delete_reports
from tools.network_discovery import discover_devices
from tools.routing_table import show_routing_table

while True:
    show_menu()
    option = input("Choose from the options: ").strip()

    if option == "0":
        print("Exiting CyberDash...")
        break

    elif option == "1":
        basic_nmap_scan()

    elif option == "2":
        os_detection()

    elif option == "3":
        service_detection()

    elif option == "4":
        ping_host()

    elif option == "5":
        traceroute()

    elif option == "6":
        python_port_scanner()

    elif option == "7":
        show_my_ip()

    elif option == "8":
        show_network_interfaces()

    elif option == "9":
        show_system_info()

    elif option == "10":
        list_reports()

    elif option == "11":
        delete_reports()

    elif option == "12":
        discover_devices()

    elif option == "13":
        show_routing_table()

    else:
        print("Invalid option")
        input("Press Enter to continue...")

