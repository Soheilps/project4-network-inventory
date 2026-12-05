import customtkinter as ctk
from tkinter import messagebox
import csv
import os
import ipaddress


# Appearance settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Main window
app = ctk.CTk()
app.title("Network Inventory Manager")
app.geometry("900x600")
app.resizable(False, False)

# Main title
title = ctk.CTkLabel(
    app,
    text="Network Inventory Manager",
    font=("Arial", 28, "bold")
)
title.pack(pady=30)

#Welcome mwssage
Welcome = ctk.CTkLabel(
    app,
    text="Manage Your Network Devices",
    font=("Arial", 18)
)
Welcome.pack(pady=10)

#start button
# Device Manager window
def open_device_manager():
    manager = ctk.CTkToplevel(app)
    csv_file = "devices.csv"

    manager.title("Device Manager")
    manager.geometry("750x850")
    manager.resizable(False, False)

    heading = ctk.CTkLabel(
        manager,
        text="Device Manager",
        font=("Arial", 24, "bold")
    )
    heading.pack(pady=30)
    device_name_label = ctk.CTkLabel(
    manager,
    text="Device Name:",
    font=("Arial", 14)
)
    device_name_label.pack(pady=10)

    device_name_entry = ctk.CTkEntry(
    manager,
    width=250,
    placeholder_text="Enter device name"
)
    device_name_entry.pack(pady=5)
    ip_label = ctk.CTkLabel(
    manager,
    text="IP Address:",
    font=("Arial", 14)
)
    ip_label.pack(pady=10)

    ip_entry = ctk.CTkEntry(
    manager,
    width=250,
    placeholder_text="Enter IP address"
)
    ip_entry.pack(pady=5)
    device_type_label = ctk.CTkLabel(
    manager,
    text="Device Type:",
    font=("Arial", 14)
)
    device_type_label.pack(pady=10)

    device_type_menu = ctk.CTkOptionMenu(
    manager,
    values=["PC", "Router", "Switch", "Server"]
)
    device_type_menu.pack(pady=5)
    category_label = ctk.CTkLabel(
    manager,
    text="Category:",
    font=("Arial", 14)
)
    category_label.pack(pady=10)

    category_entry = ctk.CTkEntry(
    manager,
    width=250,
    placeholder_text="Enter category"
)
    category_entry.pack(pady=5)

    def add_device():
        device_name = device_name_entry.get()
        ip_address = ip_entry.get()
        device_type = device_type_menu.get()
        category = category_entry.get()

        if not device_name or not ip_address or not category:
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
           
            return
        
        try:
            ipaddress.ip_address(ip_address)
        except ValueError:
            messagebox.showwarning(
                "Invalid IP",
                "Please enter a valid IP address."
            )
            return
        
        if os.path.exists(csv_file):
            with open(csv_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for device in reader:
                    if (
                        device["name"].lower() == device_name.lower()
                        or device["ip"] == ip_address
                    ):
                        messagebox.showwarning(
                            "Duplicate Device",
                            "Name or IP already exists."
                        )
                        return

        file_exists = os.path.exists(csv_file)

        with open(csv_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:

                writer.writerow(["name", "ip", "type", "category"])

            writer.writerow([
                device_name,
                ip_address,
                device_type,
                category
            ])
        
        messagebox.showinfo(
            "Success",
            f"Device: {device_name}\nIP: {ip_address}\nType: {device_type}\nCategory: {category}"
        )
        device_name_entry.delete(0, "end")
        ip_entry.delete(0, "end")
        category_entry.delete(0, "end")
        
    add_button = ctk.CTkButton(
        manager,
        text="Add Device",
        width=180,
        height=40,
        command=add_device
    )
    add_button.pack(pady=25)
    

    def view_devices():
        devices_window = ctk.CTkToplevel(manager)
        devices_window.title("Registered Devices")
        devices_window.geometry("650x400")

        title_label = ctk.CTkLabel(
            devices_window,
            text="Registered Devices",
            font=("Arial", 22, "bold")
        )
        title_label.pack(pady=20)
        with open(csv_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for device in reader:
                device_info = (
                    f"Name: {device['name']} | "
                    f"IP: {device['ip']} | "
                    f"Type: {device['type']} | "
                    f"Category: {device['category']}"
                )

                device_label = ctk.CTkLabel(
                    devices_window,
                    text=device_info,
                    font=("Arial", 13)
                )
                device_label.pack(pady=5)

    def search_device():
        search_window = ctk.CTkToplevel(manager)
        search_window.title("Search Device")
        search_window.geometry("500x400")

        search_label = ctk.CTkLabel(
            search_window,
            text="Enter Device Name or IP:",
            font=("Arial", 16)
        )
        search_label.pack(pady=20)

        search_entry = ctk.CTkEntry(
            search_window,
            width=250,
            placeholder_text="Name or IP address"
        )
        search_entry.pack(pady=10)
    def delete_device():
        delete_window = ctk.CTkToplevel(manager)
        delete_window.title("Delete Device")
        delete_window.geometry("450x300")

        delete_label = ctk.CTkLabel(
            delete_window,
            text="Enter Device Name or IP:",
            font=("Arial", 16)
        )
        delete_label.pack(pady=20)

        delete_entry = ctk.CTkEntry(
            delete_window,
            width=250,
            placeholder_text="Name or IP address"
        )
        delete_entry.pack(pady=10)

        def confirm_delete():
            search_value = delete_entry.get().strip()

            if not search_value:
                messagebox.showwarning(
                    "Missing Information",
                    "Please enter a name or IP address."
                )
                return

            if not os.path.exists(csv_file):
                messagebox.showwarning(
                    "No Data",
                    "Device file does not exist."
                )
                return

            devices = []

            with open(csv_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                fieldnames = reader.fieldnames
                devices = list(reader)

            matching_device = None

            for device in devices:
                if (
                    device["name"].lower() == search_value.lower()
                    or device["ip"] == search_value
                ):
                    matching_device = device
                    break

            if matching_device is None:
                messagebox.showinfo(
                    "Not Found",
                    "No matching device found."
                )
                return

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Delete device {matching_device['name']}?"
            )

            if not confirm:
                return

            devices.remove(matching_device)

            with open(csv_file, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(devices)

            messagebox.showinfo(
                "Success",
                "Device deleted successfully."
            )
           
            delete_window.destroy()

        delete_button = ctk.CTkButton(
            delete_window,
            text="Delete Device",
            command=confirm_delete
        )
        delete_button.pack(pady=20)

        def find_device():
            search_value = search_entry.get().strip()

            if not search_value:
                messagebox.showwarning(
                    "Missing Information",
                    "Please enter a name or IP address."
                )
                return

            found = False

            if not os.path.exists(csv_file):
                messagebox.showwarning(
                    "No Data",
                    "Device file does not exist."
                )
                return

            with open(csv_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for device in reader:
                    if (
                        device["name"].lower() == search_value.lower()
                        or device["ip"] == search_value
                    ):
                        messagebox.showinfo(
                            "Device Found",
                            f"Name: {device['name']}\n"
                            f"IP: {device['ip']}\n"
                            f"Type: {device['type']}\n"
                            f"Category: {device['category']}"
                        )
                        found = True
                        break

            if not found:
                messagebox.showinfo(
                    "Not Found",
                    "No matching device found."
                )

        search_button = ctk.CTkButton(
            search_window,
            text="Search",
            command=find_device
        )
        search_button.pack(pady=20)

    view_button = ctk.CTkButton(
        manager,
        text="View Devices",
        width=180,
        height=40,
        command=view_devices
    )
    view_button.pack(pady=10)

    search_button_main = ctk.CTkButton(
        manager,
        text="Search Device",
        width=180,
        height=40,
        command=search_device
    )
    search_button_main.pack(pady=10)

    delete_button_main = ctk.CTkButton(
        manager,
        text="Delete Device",
        width=180,
        height=40,
        command=delete_device
    )
    delete_button_main.pack(pady=10)

    def edit_device():
        edit_window = ctk.CTkToplevel(manager)
        edit_window.title("Edit Device")
        edit_window.geometry("450x550")

        edit_label = ctk.CTkLabel(
            edit_window,
            text="Enter Device Name or IP:",
            font=("Arial", 16)
        )
        edit_label.pack(pady=15)

        search_entry = ctk.CTkEntry(
            edit_window,
            width=250,
            placeholder_text="Name or IP address"
        )
        search_entry.pack(pady=10)

        def find_for_edit():
            search_value = search_entry.get().strip()

            if not search_value:
                messagebox.showwarning(
                    "Missing Information",
                    "Please enter a name or IP."
                )
                return

            if not os.path.exists(csv_file):
                messagebox.showwarning(
                    "No Data",
                    "Device file does not exist."
                )
                return

            with open(csv_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                devices = list(reader)

            for index, device in enumerate(devices):
                if (
                    device["name"].lower() == search_value.lower()
                    or device["ip"] == search_value
                ):
                    show_edit_fields(devices, index)
                    return

            messagebox.showinfo(
                "Not Found",
                "No matching device found."
            )

        def show_edit_fields(devices, index):
            device = devices[index]

            name_label = ctk.CTkLabel(
                edit_window,
                text="Device Name:"
            )
            name_label.pack(pady=5)

            name_entry = ctk.CTkEntry(edit_window, width=250)
            name_entry.pack(pady=5)
            name_entry.insert(0, device["name"])

            ip_label = ctk.CTkLabel(
                edit_window,
                text="IP Address:"
            )
            ip_label.pack(pady=5)

            ip_edit_entry = ctk.CTkEntry(edit_window, width=250)
            ip_edit_entry.pack(pady=5)
            ip_edit_entry.insert(0, device["ip"])

            type_label = ctk.CTkLabel(
                edit_window,
                text="Device Type:"
            )
            type_label.pack(pady=5)

            type_menu = ctk.CTkOptionMenu(
                edit_window,
                values=["PC", "Router", "Switch", "Server"]
            )
            type_menu.pack(pady=5)
            type_menu.set(device["type"])

            category_label = ctk.CTkLabel(
                edit_window,
                text="Category:"
            )
            category_label.pack(pady=5)

            category_entry = ctk.CTkEntry(
                edit_window,
                width=250
            )
            category_entry.pack(pady=5)
            category_entry.insert(0, device["category"])
        
            def save_changes():
                print("SAVE BUTTON CLICKED")

                new_name = name_entry.get().strip()
                new_ip = ip_edit_entry.get().strip()
                new_type = type_menu.get()
                new_category = category_entry.get().strip()

                if not new_name or not new_ip or not new_category:
                    messagebox.showwarning(
                        "Missing Information",
                        "Please fill in all fields."
                    )
                    return
                
                try:
                    ipaddress.ip_address(new_ip)
                except ValueError:
                    messagebox.showwarning(
                        "Invalid IP",
                        "Please enter a valid IP address."
                    )
                    return       

                for i, other_device in enumerate(devices):
                    if i != index and (
                        other_device["name"].lower() == new_name.lower()
                        or other_device["ip"] == new_ip
                    ):
                        messagebox.showwarning(
                            "Duplicate Device",
                            "Name or IP already exists."
                        )
                        return

                devices[index] = {
                    "name": new_name,
                    "ip": new_ip,
                    "type": new_type,
                    "category": new_category
                }

                with open(csv_file, "w", newline="", encoding="utf-8") as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=["name", "ip", "type", "category"]
                    )
                    writer.writeheader()
                    writer.writerows(devices)

                messagebox.showinfo(
                    "Success",
                    "Device updated successfully."
                )
                edit_window.destroy()

            save_button = ctk.CTkButton(
                edit_window,
                text="Save Changes",
                command=save_changes
            )
            save_button.pack(pady=20)

        find_button = ctk.CTkButton(
            edit_window,
            text="Find Device",
            command=find_for_edit
        )
        find_button.pack(pady=20)
    edit_button_main = ctk.CTkButton(
        manager,
        text="Edit Device",
        width=180,
        height=40,
        command=edit_device
    )
    edit_button_main.pack(pady=10)

start_button = ctk.CTkButton(
    app,
    text="Open Device Manager",
    width=220,
    height=45,
    font=("Arial", 16),
    command=open_device_manager
)
start_button.pack(pady=30)

#Run application
app.mainloop()

