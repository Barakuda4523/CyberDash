import os


GREEN = "\033[92m"
WHITE = "\033[97m"
RED = "\033[91m"
RESET = "\033[0m"


def show_menu():
    os.system("clear")

    print(f"{GREEN}========================================{RESET}")
    print(f"{GREEN}              CYBERDASH{RESET}")
    print(f"{GREEN}         Python Network Toolkit{RESET}")
    print(f"{GREEN}                 v1.0{RESET}")
    print(f"{GREEN}========================================{RESET}")

    print(f"\n{GREEN}[ TARGET TOOLS ]{RESET}")
    print(f"{GREEN}[1]{RESET}  {WHITE}Basic Nmap Scan{RESET}")
    print(f"{GREEN}[2]{RESET}  {WHITE}OS Detection{RESET}")
    print(f"{GREEN}[3]{RESET}  {WHITE}Service Detection{RESET}")
    print(f"{GREEN}[4]{RESET}  {WHITE}Ping Host{RESET}")
    print(f"{GREEN}[5]{RESET}  {WHITE}Traceroute{RESET}")
    print(f"{GREEN}[6]{RESET}  {WHITE}Python Port Scanner{RESET}")

    print(f"\n{GREEN}[ SYSTEM TOOLS ]{RESET}")
    print(f"{GREEN}[7]{RESET}  {WHITE}Show My IP{RESET}")
    print(f"{GREEN}[8]{RESET}  {WHITE}Show Network Interfaces{RESET}")
    print(f"{GREEN}[9]{RESET}  {WHITE}System Info{RESET}")

    print(f"\n{GREEN}[ REPORTS ]{RESET}")
    print(f"{GREEN}[10]{RESET} {WHITE}List Reports{RESET}")
    print(f"{GREEN}[11]{RESET} {WHITE}Delete Report{RESET}")

    print(f"\n{GREEN}[ DISCOVERY TOOLS ]{RESET}")
    print(f"{GREEN}[12]{RESET} {WHITE}Network Discovery{RESET}")

    print(f"\n{GREEN}[ NETWORK INFO TOOLS ]{RESET}")
    print(f"{GREEN}[13]{RESET} {WHITE}Show Routing Table{RESET}")

    print(f"\n{RED}[0]  Exit{RESET}")
    print()