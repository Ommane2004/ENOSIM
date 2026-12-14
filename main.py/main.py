# ENOSIM - Enterprise Network Operations,
# Security & Infrastructure Management System

devices = []
incidents = []


def register_device():
    print("\n--- Register Network Device ---")

    name = input("Device name: ")
    ip_address = input("IP address: ")
    device_type = input("Device type: ")

    device = {
        "name": name,
        "ip_address": ip_address,
        "type": device_type
    }

    devices.append(device)
    print("Device registered successfully.")


def view_devices():
    print("\n--- Network Devices ---")

    if not devices:
        print("No devices registered.")
        return

    for device in devices:
        print(device)


def report_incident():
    print("\n--- Report IT Incident ---")

    title = input("Incident title: ")
    description = input("Description: ")
    severity = input("Severity (Low/Medium/High): ")

    incident = {
        "title": title,
        "description": description,
        "severity": severity,
        "status": "Open"
    }

    incidents.append(incident)
    print("Incident reported successfully.")


def view_incidents():
    print("\n--- Incident Records ---")

    if not incidents:
        print("No incidents reported.")
        return

    for incident in incidents:
        print(incident)


def main():
    while True:
        print("\n===== ENOSIM v1.1 MENU =====")
        print("1. Register Network Device")
        print("2. View Network Devices")
        print("3. Report IT Incident")
        print("4. View Incidents")
        print("5. Exit")
        print("6. Project Information")
        print("7. About ENOSIM")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_device()
        elif choice == "2":
            view_devices()
        elif choice == "3":
            report_incident()
        elif choice == "4":
            view_incidents()
        elif choice == "5":
            print("Exiting ENOSIM.")
            break
        elif choice == "6":
            print("\nENOSIM - Network Operations and Security Management")
            print("Version: 1.2")
            print("Project: MCA Mini Project")
        elif choice == "7":
            print("\nENOSIM - Enterprise Network Operations")
            print("Security & Infrastructure Management System")
            print("Version: 1.3")
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()