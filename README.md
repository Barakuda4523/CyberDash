# CyberDash

CyberDash is a beginner-friendly Python Network Toolkit.

This project was created for learning basic networking, Linux command-line tools, and Python scripting.

## Features

- Basic Nmap scan
- OS detection
- Service detection
- Ping host
- Traceroute
- Python port scanner
- Show local IP address
- Show network interfaces
- Show system information
- Discover devices on a local network
- Show routing table
- Save scan reports
- List saved reports
- Delete saved reports

## Project Structure

```text
CyberDash/
├── main.py
├── README.md
├── scan_reports/
└── tools/
    ├── menu.py
    ├── validation_tools.py
    ├── nmap_tools.py
    ├── ping_tools.py
    ├── port_scanner.py
    ├── report_tools.py
    ├── system_info.py
    ├── network_discovery.py
    └── routing_table.py
```

## Requirements

This project requires:

- Python 3
- Nmap
- Traceroute
- Linux terminal

On Arch Linux, install the required tools with:

```bash
sudo pacman -S nmap traceroute
```

## How to Run

Go into the project folder:

```bash
cd CyberDash
```

Run the program:

```bash
python main.py
```

## Reports

CyberDash can save scan results into a reports folder.

Each report contains:

- tool name
- target
- timestamp
- scan result

## Project Status

This project is still under development.

New tools and features will be added later.

## Legal Notice

This project is for educational and ethical use only.

Only use CyberDash on:

- your own devices
- your own local network
- lab machines
- systems where you have permission

Do not scan public IP addresses, other people's devices, or networks without permission.

## Author

Created by Barakuda as a beginner Python cybersecurity learning project.