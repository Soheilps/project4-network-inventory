
import ipaddress
import csv
from pathlib import Path

devices = []
device_categories = {
    "PC": "Computer",
    "Router": "Network Device",
    "Switch": "Network Device",
    "Server": "Server"
}
def save_devices():
    with open(Path(__file__).parent / "devices.csv" , "w", newline="")as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "ip", "type", "category"]
        )
        writer.writeheader()
        writer.writerows(devices)

    print("Devices saved to CSV!")
def register_device():
    name = input("\nEnter device name: ").strip()

    if not name:
        print("Device name cannot be empty!")
        return

    for device in devices:
        if device["name"].lower() == name.lower():
            print("Device name already exists!")
            return

    ip = input("Enter IP address: ").strip()

    try:
        ipaddress.ip_address(ip)
    except ValueError:
        print("Invalid IP address!")
        return

    for device in devices:
        if device["ip"] == ip:
            print("This IP address already exists!")
            return

    device_type = input("Enter device type: ").strip()
    device_type = device_type.upper() if device_type.lower() == "pc" else device_type.capitalize()

    if device_type not in device_categories:
        print("Invalid device type!")
        return

    device = {
        "name": name,
        "ip": ip,
        "type": device_type,
        "category": device_categories[device_type]
    }

    devices.append(device)

    print("Device added successfully!")
    save_devices()

def show_devices():
    if not devices:
        print("\nNO devices registered yet!")
        return
    
    print("\nAll Devices:")

    for device in devices:
        print("____________________")
        print("Name:", device["name"])
        print("IP:", device["ip"])
        print("Type:", device["type"])
        print("Category:", device["category"])

def search_devices():
    search_ip = input("\nEnter IP address to search:").strip()

    found = False

    for device in devices:
        if device["ip"] == search_ip:
            print("\nDevice Found!")
            print("Name:", device["name"])
            print("IP:", device ["ip"])
            print("Type:", device["type"])
            print("Category:", device["category"])
            found = True
            break
    
    if not found:
        print("Device not found")

def delete_device():
    delete_ip = input("\nEnter IP address to delete: ").strip()

    for device in devices:
        if device["ip"] == delete_ip:
            devices.remove(device)
            print("Device deleted successfully!")
            save_devices()
            return

    print("Device not found!")

def edit_device():
    edit_ip = input("\nEnter IP address to edit:").strip()

    for device in devices:
        if device["ip"] == edit_ip:
            print("\nDevice Found!")
            print("Name:", device["name"])
            print("IP", device["ip"])

            new_name = input("Enter new device name: ").strip()

            if not new_name:
                print("Device name cannot be empty!")
                return

            for existing_device in devices:
                if existing_device["name"].lower() == new_name.lower() and existing_device != device:
                    print("Device name already exists!")
                    return

            new_ip = input("Enter new IP address: ").strip()

            try:
                ipaddress.ip_address(new_ip)
            except ValueError:
                print("Invalid IP address!")
                return

            for existing_device in devices:
                if existing_device["ip"] == new_ip and existing_device != device:
                    print("This IP address already exists!")
                    return
            
            device["name"] = new_name
            device["ip"] = new_ip

            print("Device updated successfully!")
            save_devices()
            return

    print("Device not found!")

def show_statistics():
    print("\nNetwork Statistics")
    print("_________________")

    print("Total devices:", len (devices))

    for device_type in ["PC", "Router", "Switch", "Server"]:
        count = 0

        for device in devices:
            if device["type"] == device_type:
                count += 1
        
        print(device_type + ":", count)

def main():
    print("\nNetwork Inventory Manager")

    while True:
        print("\n1. Register New Device")
        print("2. Show All Device")
        print("3. Search Device")
        print("4. Delete Device")
        print("5. Edit Device")
        print("6. Network Statistics")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            register_device()

        elif choice == "2":
            show_devices()

        elif choice == "3":
            search_devices()

        elif choice == "4":
            delete_device()

        elif choice == "5":
            edit_device()

        elif choice == "6":
            show_statistics()

        elif choice == "7":
            print("Exiting Network Inventory Manager . Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 7. ")


if __name__ == "__main__":
    main()
