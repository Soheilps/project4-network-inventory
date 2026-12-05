# Network Inventory Manager

A Python-based application for managing network devices through both a Command-Line Interface (CLI) and a Graphical User Interface (GUI).

## Features

### CLI
- Add network devices
- View all registered devices
- Search devices by name or IP
- Edit device information
- Delete devices
- Display network statistics

### GUI
- User-friendly graphical interface
- Add, view, search, edit, and delete devices
- IP address validation
- Duplicate device prevention
- Automatic CSV data storage
- Automatic form clearing after successful registration

## Supported Device Types
- PC
- Router
- Switch
- Server

## Technologies
- Python
- CustomTkinter
- CSV
- ipaddress
- pathlib
- Git & GitHub

## Requirements
- Python 3.11 or newer
- CustomTkinter

Install the GUI dependency:

```bash
python -m pip install customtkinter
```

## How to Run

### Command-Line Version
```bash
python network_inventory.py
```

### Graphical Version
```bash
python gui.py
```

## Data Storage

Device information is stored locally in `devices.csv`.

CSV fields:
- name
- ip
- type
- category

## Project Structure

```text
Project_04_Network_Inventory/
├── network_inventory.py
├── gui.py
├── devices.csv
├── README.md
└── network_inventory_backup.py
```

## Disclaimer

This project is developed for educational purposes and basic network inventory management.

## Author
Soheil