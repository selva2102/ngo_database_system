import streamlit as st
from database.config import SessionLocal
from database import crud, models

st.title("🔐 Admin Verification")
st.write("Verify NGO digital certificates and credentials.")

st.markdown("---")

# Admin Login
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if not st.session_state.admin_logged_in:
    st.subheader("Admin Login")
    with st.form("admin_login"):
        admin_username = st.text_input("Username")
        admin_password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Login")
        
        if login_submitted:
            if admin_username == "admin" and admin_password == "admin123":
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("❌ Invalid credentials.")
else:
    st.success("✅ Admin logged in")
    
    if st.button("Logout"):
        st.session_state.admin_logged_in = False
        st.rerun()
    
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["Pending Verifications", "Verified NGOs", "Rejected NGOs"])
    
    with tab1:
        st.subheader("Pending NGO Verifications")
        pending_ngos = [
            {"name": "Hope Foundation", "registration_date": "2024-01-10", "documents": "Uploaded"},
            {"name": "Education First NGO", "registration_date": "2024-01-15", "documents": "Uploaded"},
            {"name": "Green Earth Initiative", "registration_date": "2024-02-01", "documents": "Uploaded"},
        ]
        
        for ngo in pending_ngos:
            with st.expander(f"📋 {ngo['name']}"):
                st.write(f"**Registration Date**: {ngo['registration_date']}")
                st.write(f"**Documents**: {ngo['documents']}")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button(f"Approve", key=f"approve_{ngo['name']}"):
                        st.success(f"✅ {ngo['name']} has been verified!")
                with col2:
                    if st.button(f"Reject", key=f"reject_{ngo['name']}"):
                        st.error(f"❌ {ngo['name']} has been rejected.")
    
    with tab2:
        st.subheader("Verified NGOs")
        verified_ngos = [
            {"name": "Children's Care Foundation", "verified_date": "2023-12-01", "certificate_id": "CERT-001"},
            {"name": "Health for All", "verified_date": "2023-11-15", "certificate_id": "CERT-002"},
        ]
        
        for ngo in verified_ngos:
            with st.expander(f"✅ {ngo['name']}"):
                st.write(f"**Verification Date**: {ngo['verified_date']}")
                st.write(f"**Certificate ID**: {ngo['certificate_id']}")
                if st.button(f"View Certificate", key=f"cert_{ngo['name']}"):
                    st.info(f"Certificate details for {ngo['name']}")
    
    with tab3:
        st.subheader("Rejected NGOs")
        rejected_ngos = [
            {"name": "Unknown Foundation", "rejected_date": "2023-10-20", "reason": "Incomplete documents"},
        ]
        
        for ngo in rejected_ngos:
            with st.expander(f"❌ {ngo['name']}"):
                st.write(f"**Rejection Date**: {ngo['rejected_date']}")
                st.write(f"**Reason**: {ngo['reason']}")
