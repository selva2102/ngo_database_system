import streamlit as st
from database.config import SessionLocal
from database import models, crud

st.set_page_config(page_title="NGO Database System", layout="wide", initial_sidebar_state="expanded")

st.title("🏠 Welcome to the NGO Portal")
st.write("""
This is a centralized platform connecting NGOs, Volunteers, and Donors.

**Use the navigation menu on the left to:**
- **NGO Portal**: Register your NGO and post campaigns
- **Volunteer Hub**: Find volunteer opportunities and get matched
- **Donor Dashboard**: View campaigns and make donations
- **Admin Verify**: Verify NGO digital certificates
""")

st.markdown("---")

if st.button("View Sample Stats"):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total NGOs", "42")
    with col2:
        st.metric("Active Volunteers", "158")
    with col3:
        st.metric("Total Donations", "$12,450")
