# Smart Home Device Manager
# Module: Scripting and Programming Concepts
# Module Code: ACCA5036


# =========================================================
# DATA STORAGE
# =========================================================

# This dictionary stores all smart devices.
# The device name in lowercase is used as the dictionary key.
devices = {}


# =========================================================
# INPUT VALIDATION
# =========================================================

def get_non_empty_input(prompt):
    """
    Ask the user for input and make sure it is not empty.
    """

    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Error: Input cannot be empty. Please try again.")


# =========================================================
# MAIN MENU
# =========================================================

def display_menu():
    """Display the main menu."""

    print("\n" + "=" * 50)
    print("             SMART DEVICE MANAGER")
    print("=" * 50)
    print("1. Add New Device")
    print("2. Update Device Status")
    print("3. View All Devices")
    print("4. Search Device")
    print("5. Exit")
    print("=" * 50)


# =========================================================
# ADD DEVICE
# =========================================================

def add_device():
    """Add a new smart device to the system."""

    print("\n" + "-" * 50)
    print("ADD NEW DEVICE")
    print("-" * 50)

    # Get a valid device name
    device_name = get_non_empty_input("Enter device name: ")

    # Lowercase key allows case-insensitive searching
    # and duplicate checking.
    device_key = device_name.lower()

    # Prevent duplicate devices
    if device_key in devices:
        print("\nError: This device already exists.")
        return

    # Get a valid location
    location = get_non_empty_input(
        "Enter device location/room: "
    )

    # Every newly added device starts as Offline
    status = "Offline"

    # Store the device information
    devices[device_key] = {
        "name": device_name,
        "location": location,
        "status": status
    }

    print("\nDevice added successfully!")
    print("-" * 50)
    print(f"Device Name : {device_name}")
    print(f"Location    : {location}")
    print(f"Status      : {status}")


# =========================================================
# UPDATE DEVICE STATUS
# =========================================================

def update_device_status():
    """Update the status of an existing device."""

    print("\n" + "-" * 50)
    print("UPDATE DEVICE STATUS")
    print("-" * 50)

    # Prevent update operation if no devices exist
    if not devices:
        print("No devices are currently available to update.")
        return

    # Ask for device name
    device_name = get_non_empty_input(
        "Enter device name to update: "
    )

    device_key = device_name.lower()

    # Check whether device exists
    if device_key not in devices:
        print("\nError: Device not found.")
        return

    # Retrieve device record
    device = devices[device_key]

    print("\nDevice found.")
    print(f"Device Name    : {device['name']}")
    print(f"Location       : {device['location']}")
    print(f"Current Status : {device['status']}")

    # Keep asking until user enters a valid status
    while True:

        print("\nSelect new status:")
        print("1. Online")
        print("2. Offline")
        print("3. Under Maintenance")

        status_choice = input(
            "Enter your choice (1-3): "
        ).strip()

        if status_choice == "1":
            new_status = "Online"
            break

        elif status_choice == "2":
            new_status = "Offline"
            break

        elif status_choice == "3":
            new_status = "Under Maintenance"
            break

        else:
            print(
                "\nError: Invalid status choice. "
                "Please enter 1, 2, or 3."
            )

    # Update the stored status
    device["status"] = new_status

    print("\nDevice status updated successfully!")
    print("-" * 50)
    print(f"Device Name : {device['name']}")
    print(f"New Status  : {device['status']}")


# =========================================================
# VIEW ALL DEVICES
# =========================================================

def view_devices():
    """Display all devices stored in the system."""

    print("\n" + "-" * 50)
    print("ALL SMART DEVICES")
    print("-" * 50)

    # Check whether there are any devices
    if not devices:
        print("No devices are currently available.")
        return

    print(f"Total Devices: {len(devices)}")
    print("-" * 50)

    # Loop through all devices
    for number, device in enumerate(
        devices.values(),
        start=1
    ):

        print(f"\nDevice #{number}")
        print(f"Name     : {device['name']}")
        print(f"Location : {device['location']}")
        print(f"Status   : {device['status']}")
        print("-" * 50)


# =========================================================
# SEARCH DEVICE
# =========================================================

def search_device():
    """Search for a smart device by its name."""

    print("\n" + "-" * 50)
    print("SEARCH DEVICE")
    print("-" * 50)

    # Prevent searching an empty dictionary
    if not devices:
        print("No devices are currently available to search.")
        return

    search_name = get_non_empty_input(
        "Enter device name to search: "
    )

    # Lowercase search makes it case-insensitive
    search_key = search_name.lower()

    if search_key in devices:

        device = devices[search_key]

        print("\nDevice found!")
        print("-" * 50)
        print(f"Device Name : {device['name']}")
        print(f"Location    : {device['location']}")
        print(f"Status      : {device['status']}")
        print("-" * 50)

    else:
        print("\nDevice not found.")
        print("Please check the device name and try again.")


# =========================================================
# MAIN PROGRAM
# =========================================================

def main():
    """Control the Smart Device Manager application."""

    while True:

        display_menu()

        choice = input(
            "Enter your choice (1-5): "
        ).strip()

        if choice == "1":
            add_device()

        elif choice == "2":
            update_device_status()

        elif choice == "3":
            view_devices()

        elif choice == "4":
            search_device()

        elif choice == "5":

            print("\n" + "=" * 50)
            print("Thank you for using Smart Device Manager.")
            print("Program closed.")
            print("=" * 50)

            break

        else:
            print(
                "\nError: Invalid menu choice. "
                "Please enter a number from 1 to 5."
            )


# =========================================================
# PROGRAM START
# =========================================================

if __name__ == "__main__":
    main()