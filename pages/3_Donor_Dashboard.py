import streamlit as st
from database.config import SessionLocal
from database import crud, models

st.title("❤️ Donor Dashboard")
st.write("Explore campaigns and make a difference through donations.")

st.markdown("---")

tab1, tab2 = st.tabs(["Browse Campaigns", "Donation History"])

with tab1:
    st.subheader("Featured Campaigns")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Community Teaching Program")
        st.write("Help children from underprivileged backgrounds get quality education.")
        st.progress(0.65)
        st.write("$6,500 of $10,000 raised")
        donor_name = st.text_input("Your Name", key="donor1")
        donation_amount = st.number_input("Donation Amount ($)", min_value=1.0, step=1.0, key="camp1")
        if st.button("Donate Now", key="donate1"):
            if donor_name and donation_amount > 0:
                try:
                    db = SessionLocal()
                    crud.create_donation(db, 1, donor_name, donation_amount)  # campaign_id=1
                    db.close()
                    st.success(f"✅ Thank you {donor_name} for your donation of ${donation_amount}!")
                except Exception as e:
                    st.error(f"❌ Error processing donation: {str(e)}")
            else:
                st.error("⚠️ Please enter your name and a valid amount.")
    
    with col2:
        st.subheader("Health Camp Organization")
        st.write("Provide free healthcare services to remote villages.")
        st.progress(0.42)
        st.write("$4,200 of $10,000 raised")
        donation_amount = st.number_input("Donation Amount ($)", min_value=1.0, step=1.0, key="camp2")
        if st.button("Donate Now", key="donate2"):
            st.success(f"✅ Thank you for your donation of ${donation_amount}!")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("School Construction Project")
        st.write("Build a new school in rural areas to promote education.")
        st.progress(0.81)
        st.write("$8,100 of $10,000 raised")
        donation_amount = st.number_input("Donation Amount ($)", min_value=1.0, step=1.0, key="camp3")
        if st.button("Donate Now", key="donate3"):
            st.success(f"✅ Thank you for your donation of ${donation_amount}!")
    
    with col2:
        st.subheader("Environmental Conservation")
        st.write("Plant trees and restore natural habitats.")
        st.progress(0.33)
        st.write("$3,300 of $10,000 raised")
        donation_amount = st.number_input("Donation Amount ($)", min_value=1.0, step=1.0, key="camp4")
        if st.button("Donate Now", key="donate4"):
            st.success(f"✅ Thank you for your donation of ${donation_amount}!")

with tab2:
    st.subheader("Your Donation History")
    donation_data = {
        "Date": ["2024-01-15", "2024-02-10", "2024-03-05"],
        "Campaign": ["Community Teaching", "Health Camp", "School Construction"],
        "Amount": ["$50", "$100", "$75"]
    }
    st.table(donation_data)
    st.write("**Total Donations**: $225")
