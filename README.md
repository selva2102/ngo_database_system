# NGO Database System

This repository contains a Streamlit application for managing NGOs, volunteers, donors, and administrators. It connects to a PostgreSQL/MySQL database using SQLAlchemy and includes utilities for security and matching algorithms.

## Setup

1. Copy `.env.example` to `.env` and fill in your database credentials.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Structure

The project follows a simple modular layout:

```
ngo_database_system/
│
├── .env                        # Stores secret variables (database password, API keys) - NEVER commit to GitHub
├── requirements.txt            # List of all Python libraries needed (streamlit, sqlalchemy, psycopg2, etc.)
├── README.md                   # Project description and setup instructions
│
├── app.py                      # The main entry point/home page for your Streamlit application
│
├── pages/                      # Streamlit automatically creates navigation for files in this folder
│   ├── 1_🏢_NGO_Portal.py       # Form for NGOs to register and post campaigns
│   ├── 2_🙋_Volunteer_Hub.py    # Dashboard for volunteers to register and find matches
│   ├── 3_❤️_Donor_Dashboard.py   # Page for donors to view campaigns and make donations
│   └── 4_🔐_Admin_Verify.py     # Admin page to verify NGO digital certificates
│
├── database/                   # All your database connection and structure logic
│   ├── __init__.py             # Makes this folder a Python module
│   ├── config.py               # Connects Python to your PostgreSQL/MySQL database using credentials from .env
│   ├── models.py               # Contains your ER Diagram entities written as Python classes (SQLAlchemy)
│   └── crud.py                 # "Create, Read, Update, Delete" functions (e.g., create_user(), get_campaigns())
│
├── utils/                      # Helper scripts to keep your main app files clean
│   ├── __init__.py
│   ├── security.py             # Password hashing and authentication logic (using bcrypt)
│   └── algorithm.py            # The logic to match volunteer skills to NGO campaign needs
│
└── assets/                     # Static files for your frontend
    ├── style.css               # Custom CSS to make your Streamlit app look unique
    └── logo.png                # Your centralized platform's logo 
```
