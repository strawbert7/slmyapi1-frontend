import streamlit as st
import requests
import json

# Page configuration
st.set_page_config(page_title="My API Frontend", layout="wide")

# Title
st.title("🚀 My RESTful API Frontend")
st.write("This app demonstrates SCRUD operations")

# Sidebar with navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Choose an operation:", 
    ["Home", "Search/View All", "Create New", "Update", "Delete"])

# Backend configuration
BACKEND_URL = "https://student-api-backend-hqe2.onrender.com"  # CHANGE THIS
RESOURCE = "students"  # CHANGE THIS to your resource name

# ============================================
# PAGE: HOME
# ============================================
if page == "Home":
    st.header("Welcome!")
    st.write("""
    This frontend allows you to:
    - **Search**: View all items or search for specific ones
    - **Create**: Add new items
    - **Update**: Modify existing items
    - **Delete**: Remove items
    
    Use the sidebar to navigate between operations.
    """)
    
    # Display API status
    try:
        response = requests.get(f"{BACKEND_URL}/api/{RESOURCE}", timeout=5)
        if response.status_code == 200:
            st.success("✅ Backend API is online")
        else:
            st.error(f"⚠️ Backend returned status {response.status_code}")
    except:
        st.error("❌ Cannot connect to backend. Check your API URL.")

# ============================================
# PAGE: SEARCH / VIEW ALL
# ============================================
elif page == "Search/View All":
    st.header("📋 Search & View Items")
    
    try:
        # Fetch all items
        response = requests.get(f"{BACKEND_URL}/api/{RESOURCE}")
        response.raise_for_status()
        items = response.json()
        
        if isinstance(items, dict):
            items = items.get("data", [])
        
        if items:
            st.success(f"Found {len(items)} items")
            
            # Display as table
            st.dataframe(items, use_container_width=True)
            
            # Option to view details
            st.subheader("View Details")
            item_names = [f"ID: {item.get('id')} - {item}" for item in items]
            selected = st.selectbox("Select an item:", item_names)
            
            if selected:
                st.json(selected)
        else:
            st.warning("No items found")
            
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to backend: {e}")

# ============================================
# PAGE: CREATE NEW
# ============================================
elif page == "Create New":
    st.header("➕ Create New Item")
    
    st.write("Fill in the form below to create a new item")
    
    # Form fields - CUSTOMIZE THESE for your resource
    with st.form("create_form"):
        id = st.number_input("ID")
        student_id = st.text_input("Student ID")
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        email = st.text_input("Email")
        major = st.text_input("Major")
        gpa = st.text_input("GPA")
        enrollment_date = st.text_input("Enrollment Date")
        status = st.text_input("Status")
        phone = st.text_input("Phone")
              
        submitted = st.form_submit_button("Create Item")
        
        if submitted:
            if id and student_id and first_name and last_name and email and major and gpa and enrollment_date and status and phone:
                # Prepare data - CUSTOMIZE THIS for your resource
                new_item = {
                    "id" : id,
                    "student_id" : student_id,
                    "first_name" : first_name,
                    "last_name" : last_name,
                    "email" : email, 
                    "major" : major,
                    "gpa" : gpa,
                    "enrollment_date" : enrollment_date,
                    "status" : status,
                    "phone" : phone
                }
                
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/api/{RESOURCE}",
                        json=new_item
                    )
                    response.raise_for_status()
                    st.success("✅ Item created successfully!")
                    st.json(response.json())
                except requests.exceptions.RequestException as e:
                    st.error(f"❌ Error creating item: {e}")
            else:
                st.warning("Please fill in all required fields")

# ============================================
# PAGE: UPDATE
# ============================================
elif page == "Update":
    st.header("✏️ Update Item")
    
    # First, fetch items to select from
    try:
        response = requests.get(f"{BACKEND_URL}/api/{RESOURCE}")
        response.raise_for_status()
        items = response.json()
        
        if isinstance(items, dict):
            items = items.get("data", [])
        
        if items:
            # Select which item to update
            item_options = [f"ID: {item.get('id')}" for item in items]
            selected_item = st.selectbox("Select item to update:", item_options)
            
            # Get the selected item's ID
            selected_id = int(selected_item.split(": ")[1])
            current_item = next(i for i in items if i.get('id') == selected_id)
            
            st.write("Current item data:")
            st.json(current_item)
            
            # Update form - CUSTOMIZE THESE for your resource
            with st.form("update_form"):
                name = st.text_input("Name", value=current_item.get("name", ""))
                species = st.text_input("Species", 
value=current_item.get("species", ""))
                age = st.number_input("Age", value=current_item.get("age", 0))
                owner = st.text_input("Owner", value=current_item.get("owner", 
""))
                
                submitted = st.form_submit_button("Update Item")
                
                if submitted:
                    updated_item = {
                        "name": name,
                        "species": species,
                        "age": age,
                        "owner": owner
                    }
                    
                    try:
                        response = requests.put(
                            f"{BACKEND_URL}/api/{RESOURCE}/{selected_id}",
                            json=updated_item
                        )
                        response.raise_for_status()
                        st.success("✅ Item updated successfully!")
                        st.json(response.json())
                    except requests.exceptions.RequestException as e:
                        st.error(f"❌ Error updating item: {e}")
        else:
            st.warning("No items available to update")
            
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching items: {e}")

# ============================================
# PAGE: DELETE
# ============================================
elif page == "Delete":
    st.header("🗑️ Delete Item")
    
    try:
        response = requests.get(f"{BACKEND_URL}/api/{RESOURCE}")
        response.raise_for_status()
        items = response.json()
        
        if isinstance(items, dict):
            items = items.get("data", [])
        
        if items:
            # Select item to delete
            item_options = [f"ID: {item.get('id')} - {item}" for item in items]
            selected_item = st.selectbox("Select item to delete:", item_options)
            selected_id = int(selected_item.split()[1])
            
            st.warning("⚠️ This action cannot be undone!")
            
            if st.button("🗑️ Delete This Item", type="primary"):
                try:
                    response = requests.delete(
                        f"{BACKEND_URL}/api/{RESOURCE}/{selected_id}"
                    )
                    response.raise_for_status()
                    st.success("✅ Item deleted successfully!")
                except requests.exceptions.RequestException as e:
                    st.error(f"❌ Error deleting item: {e}")
        else:
            st.warning("No items available to delete")
            
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching items: {e}")
