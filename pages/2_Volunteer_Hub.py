import streamlit as st
from database.config import SessionLocal
from database import crud, models
from utils.algorithm import match_volunteer_to_campaign
from utils.security import hash_password

st.title("🙋 Volunteer Hub")
st.write("Register as a volunteer and find campaigns that match your skills.")

st.markdown("---")

tab1, tab2 = st.tabs(["Register as Volunteer", "Find Campaigns"])

with tab1:
    st.subheader("Volunteer Registration")
    with st.form("volunteer_registration"):
        vol_name = st.text_input("Full Name")
        vol_email = st.text_input("Email Address")
        vol_phone = st.text_input("Phone Number")
        vol_age = st.number_input("Age", min_value=18, max_value=100)
        vol_skills = st.multiselect("Your Skills", ["Teaching", "Healthcare", "Construction", "IT", "Counseling", "Cooking"])
        vol_availability = st.select_slider("Hours Available per Week", options=list(range(0, 41, 5)))
        vol_password = st.text_input("Password", type="password")
        
        submitted = st.form_submit_button("Register as Volunteer")
        if submitted:
            if vol_name and vol_email and vol_skills and vol_password:
                try:
                    db = SessionLocal()
                    skills_str = ", ".join(vol_skills)
                    crud.create_volunteer(db, vol_name, vol_email, vol_phone, vol_age, skills_str, vol_availability, vol_password)
                    db.close()
                    st.success(f"✅ Welcome {vol_name}! You're registered as a volunteer.")
                    st.balloons()
                except Exception as e:
                    st.error(f"❌ Error registering volunteer: {str(e)}")
            else:
                st.error("⚠️ Please fill in all fields and select at least one skill.")

with tab2:
    st.subheader("Available Campaigns")
    filter_skill = st.selectbox("Filter by Skill", ["All", "Teaching", "Healthcare", "Construction", "IT", "Counseling"])
    
    campaigns = [
        {"title": "Community Teaching Program", "skills": ["Teaching"], "volunteers": 5, "location": "Downtown"},
        {"title": "Health Camp Organization", "skills": ["Healthcare", "IT"], "volunteers": 10, "location": "North District"},
        {"title": "School Construction Project", "skills": ["Construction"], "volunteers": 15, "location": "Rural Area"},
    ]
    
    for campaign in campaigns:
        with st.expander(f"📋 {campaign['title']}"):
            st.write(f"**Location**: {campaign['location']}")
            st.write(f"**Skills Needed**: {', '.join(campaign['skills'])}")
            st.write(f"**Volunteers Needed**: {campaign['volunteers']}")
            if st.button(f"Join Campaign", key=campaign['title']):
                st.success(f"✅ You've joined {campaign['title']}!")
