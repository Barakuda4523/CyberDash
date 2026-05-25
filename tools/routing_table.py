import subprocess

def show_routing_table():
    print("You selected: Show Routing Table")
    print()

    try:
        result = subprocess.run(["ip", "route"], capture_output=True, text=True)

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Could not get routing table.")

    except FileNotFoundError:
        print("The 'ip' command was not found.")

    input("Press Enter to continue...")
    print()
