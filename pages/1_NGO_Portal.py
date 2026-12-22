import streamlit as st
from database.config import SessionLocal
from database import crud, models
from utils.security import hash_password

st.title("🏢 NGO Portal")
st.write("Register your NGO and post campaigns for volunteers and donors.")

st.markdown("---")

tab1, tab2 = st.tabs(["Register NGO", "View Campaigns"])

with tab1:
    st.subheader("NGO Registration Form")
    with st.form("ngo_registration"):
        ngo_name = st.text_input("Organization Name")
        ngo_email = st.text_input("Email Address")
        ngo_phone = st.text_input("Phone Number")
        ngo_description = st.text_area("Organization Description")
        ngo_address = st.text_input("Address")
        ngo_password = st.text_input("Password", type="password")
        
        submitted = st.form_submit_button("Register NGO")
        if submitted:
            if ngo_name and ngo_email and ngo_password:
                try:
                    db = SessionLocal()
                    crud.create_ngo(db, ngo_name, ngo_email, ngo_phone, ngo_description, ngo_address, ngo_password)
                    db.close()
                    st.success(f"✅ NGO '{ngo_name}' registered successfully!")
                    st.balloons()
                except Exception as e:
                    st.error(f"❌ Error registering NGO: {str(e)}")
            else:
                st.error("⚠️ Please fill in all required fields.")

with tab2:
    st.subheader("Create a Campaign")
    with st.form("campaign_form"):
        campaign_title = st.text_input("Campaign Title")
        campaign_desc = st.text_area("Campaign Description")
        skills_needed = st.multiselect("Required Skills", ["Teaching", "Healthcare", "Construction", "IT", "Counseling"])
        volunteers_needed = st.number_input("Volunteers Needed", min_value=1)
        deadline = st.date_input("Campaign Deadline")
        budget = st.number_input("Budget ($)", min_value=0.0)
        
        submitted = st.form_submit_button("Post Campaign")
        if submitted:
            if campaign_title and campaign_desc:
                try:
                    db = SessionLocal()
                    skills_str = ", ".join(skills_needed)
                    crud.create_campaign(db, 1, campaign_title, campaign_desc, skills_str, volunteers_needed, deadline, budget)  # ngo_id=1 for demo
                    db.close()
                    st.success(f"✅ Campaign '{campaign_title}' posted successfully!")
                except Exception as e:
                    st.error(f"❌ Error posting campaign: {str(e)}")
            else:
                st.error("⚠️ Please fill in required fields.")
