from Btree import B_tree
import streamlit as st 
from PIL import Image
import os

st.set_page_config(layout='wide')
st.markdown("<h1 style='text-align: center;'>B-tree Visualization App</h1>", unsafe_allow_html=True)

# Sidebar for user input
st.sidebar.header("User input section")
order = st.sidebar.number_input("Set B-tree order", min_value=3, max_value=10, value=5, step=1)

# Initialize or update B-tree in session state if order changes
if 'btree_order' not in st.session_state or st.session_state.btree_order != order:
    st.session_state.btree = B_tree(order)
    st.session_state.btree_order = order

with st.sidebar:
    insertion = st.text_input("Insertion item")
    insert_button = st.button("Insert")
    
    deletion = st.text_input("Deletion item")
    delete_button = st.button("Delete")

# Handle insertion
if insert_button and insertion:
    try:
        key = int(insertion)
        st.session_state.btree.insert(key)
        st.success(f"Inserted {key} into B-tree!")
        st.session_state.btree.display()
        st.session_state.btree.render('btree')  # ensure render uses view=False
    except ValueError:
        st.error("Please enter a valid integer for insertion.")

# Handle deletion
if delete_button and deletion:
    try:
        key = int(deletion)  # fix: use deletion input, not insertion
        st.session_state.btree.delete(key)
        st.success(f"Deleted {key} from B-tree!")
        st.session_state.btree.display()
        st.session_state.btree.render('btree')  # ensure render uses view=False
    except ValueError:
        st.error("Please enter a valid integer for deletion.")

# Display the B-tree image in the center
col1, col2, col3 = st.columns([1, 1, 1])  # middle column wider for centering
if os.path.exists("btree.png") and len(st.session_state.btree.root.keys) > 0:
    image = Image.open("btree.png")
    with col2:
        st.image(image, caption="Current B-tree")
        os.remove('btree.png')
else:
    with col2:
        st.info("Image will be displayed here after insertion or deletion.")
