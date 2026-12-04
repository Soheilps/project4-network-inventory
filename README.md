# Network Inventory Manager

A Python-based network inventory management tool that helps organize and manage network devices using a CSV file.

## Features

- Register new network devices
- Display all registered devices
- Search for devices by name
- Delete devices
- Edit device information
- Display network statistics
- Validate IP addresses
- Prevent duplicate device names and IP addresses
- Save device information in a CSV file
- Load and manage device records

## Supported Device Types

- PC
- Router
- Switch
- Server

## Technologies Used

- Python
- CSV
- ipaddress
- pathlib

## Project Structure

```text
Project_04_Network_Inventory/
│
├── network_inventory.py
├── devices.csv
├── network_inventory_backup.py
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Clone or download this repository.
3. Open the project folder.
4. Run the following command:

```bash
python network_inventory.py
```

5. Follow the interactive menu.

## Data Storage

Device information is stored in `devices.csv`.

## Project Purpose

This project was created to practice Python programming, file handling, data validation, and basic network inventory management.

## Author

Created as a Python and IT learning project.