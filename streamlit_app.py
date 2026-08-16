# Smart Home Device Manager - Streamlit UI
# Module: Scripting and Programming Concepts
# Module Code: ACCA5036

import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Device Manager",
    page_icon="🏠",
    layout="wide"
)


# =========================================================
# SESSION STORAGE
# =========================================================

# Streamlit reruns the script whenever the user interacts
# with a widget. Session state keeps device data available
# during the current application session.

if "devices" not in st.session_state:
    st.session_state.devices = {}

devices = st.session_state.devices


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def add_device(device_name, location):
    """Add a new smart device to the system."""

    device_name = device_name.strip()
    location = location.strip()

    # Validate device name
    if device_name == "":
        return False, "Device name cannot be empty."

    # Validate location
    if location == "":
        return False, "Location cannot be empty."

    # Lowercase key allows case-insensitive operations
    device_key = device_name.lower()

    # Prevent duplicate devices
    if device_key in devices:
        return False, "This device already exists."

    # Store new device
    devices[device_key] = {
        "name": device_name,
        "location": location,
        "status": "Offline"
    }

    return True, "Device added successfully."


def update_device_status(device_key, new_status):
    """Update the status of an existing smart device."""

    if device_key not in devices:
        return False, "Device not found."

    devices[device_key]["status"] = new_status

    return True, "Device status updated successfully."


def search_device(device_name):
    """Search for a device by its name."""

    device_name = device_name.strip()

    if device_name == "":
        return None

    device_key = device_name.lower()

    return devices.get(device_key)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🏠 Smart Device Manager")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Device",
        "Update Status",
        "View Devices",
        "Search Device"
    ]
)

st.sidebar.divider()

st.sidebar.write("**Bright Minds Academy**")

st.sidebar.caption(
    "Smart Classroom Device Management System"
)


# =========================================================
# MAIN HEADER
# =========================================================

st.title("🏠 Smart Device Manager")

st.caption(
    "Manage smart classroom devices, locations and connectivity status."
)

st.divider()


# =========================================================
# DASHBOARD
# =========================================================

if page == "Dashboard":

    st.subheader("📊 System Overview")

    # Count total devices
    total_devices = len(devices)

    # Count online devices
    online_devices = sum(
        1
        for device in devices.values()
        if device["status"] == "Online"
    )

    # Count offline devices
    offline_devices = sum(
        1
        for device in devices.values()
        if device["status"] == "Offline"
    )

    # Count devices under maintenance
    maintenance_devices = sum(
        1
        for device in devices.values()
        if device["status"] == "Under Maintenance"
    )

    # Dashboard metric cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Devices",
            total_devices
        )

    with col2:
        st.metric(
            "Online",
            online_devices
        )

    with col3:
        st.metric(
            "Offline",
            offline_devices
        )

    with col4:
        st.metric(
            "Under Maintenance",
            maintenance_devices
        )

    st.divider()

    st.subheader("Welcome")

    st.write(
        "Use the navigation menu on the left to add, update, "
        "view or search smart classroom devices."
    )

    if not devices:
        st.info(
            "No devices have been added yet. "
            "Select 'Add Device' from the sidebar to begin."
        )

    else:
        st.success(
            f"The system currently contains {len(devices)} device(s)."
        )


# =========================================================
# ADD DEVICE
# =========================================================

elif page == "Add Device":

    st.subheader("➕ Add New Device")

    st.write(
        "Enter the device name and the classroom or room "
        "where the smart device is located."
    )

    with st.form("add_device_form"):

        device_name = st.text_input(
            "Device Name",
            placeholder="e.g. Smart Light A1"
        )

        location = st.text_input(
            "Location / Room",
            placeholder="e.g. Classroom 1"
        )

        submitted = st.form_submit_button(
            "Add Device"
        )

    if submitted:

        success, message = add_device(
            device_name,
            location
        )

        if success:

            st.success(message)

            st.subheader("Device Details")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.write("**Device Name**")
                st.write(device_name.strip())

            with col2:
                st.write("**Location**")
                st.write(location.strip())

            with col3:
                st.write("**Initial Status**")
                st.write("Offline")

        else:
            st.error(message)


# =========================================================
# UPDATE DEVICE STATUS
# =========================================================

elif page == "Update Status":

    st.subheader("🔄 Update Device Status")

    if not devices:

        st.warning(
            "No devices are available. "
            "Please add a device first."
        )

    else:

        # Map displayed device names to dictionary keys
        device_options = {
            device["name"]: key
            for key, device in devices.items()
        }

        selected_name = st.selectbox(
            "Select Device",
            list(device_options.keys())
        )

        selected_key = device_options[selected_name]

        current_device = devices[selected_key]

        st.write("### Current Device Information")

        info_col1, info_col2, info_col3 = st.columns(3)

        with info_col1:
            st.write("**Device Name**")
            st.write(current_device["name"])

        with info_col2:
            st.write("**Location**")
            st.write(current_device["location"])

        with info_col3:
            st.write("**Current Status**")
            st.write(current_device["status"])

        st.divider()

        new_status = st.selectbox(
            "Select New Status",
            [
                "Online",
                "Offline",
                "Under Maintenance"
            ]
        )

        if st.button("Update Status"):

            success, message = update_device_status(
                selected_key,
                new_status
            )

            if success:

                st.success(message)

                st.write(
                    f"**{selected_name}** is now "
                    f"**{new_status}**."
                )

            else:
                st.error(message)


# =========================================================
# VIEW ALL DEVICES
# =========================================================

elif page == "View Devices":

    st.subheader("📋 All Smart Devices")

    if not devices:

        st.info(
            "No devices are currently available."
        )

    else:

        st.write(
            f"**Total Devices: {len(devices)}**"
        )

        rows = []

        for number, device in enumerate(
            devices.values(),
            start=1
        ):

            rows.append(
                {
                    "No.": number,
                    "Device Name": device["name"],
                    "Location": device["location"],
                    "Status": device["status"]
                }
            )

        # Compatible dataframe display
        # width="stretch" has intentionally not been used
        st.dataframe(
            rows,
            hide_index=True
        )


# =========================================================
# SEARCH DEVICE
# =========================================================

elif page == "Search Device":

    st.subheader("🔎 Search Device")

    if not devices:

        st.warning(
            "No devices are currently available to search."
        )

    else:

        search_name = st.text_input(
            "Enter Device Name",
            placeholder="e.g. Projector B2"
        )

        if st.button("Search"):

            # Validate blank input
            if search_name.strip() == "":

                st.error(
                    "Device name cannot be empty."
                )

            else:

                device = search_device(search_name)

                if device:

                    st.success("Device found!")

                    st.subheader("Device Information")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write("**Device Name**")
                        st.write(device["name"])

                    with col2:
                        st.write("**Location**")
                        st.write(device["location"])

                    with col3:
                        st.write("**Status**")
                        st.write(device["status"])

                else:

                    st.error(
                        "Device not found. "
                        "Please check the device name and try again."
                    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Smart Device Manager | Bright Minds Academy"
)