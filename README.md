# 📊 Telecom Customer Churn Prediction System

## 📌 Project Overview

The Telecom Customer Churn Prediction System is a Machine Learning-based project developed to predict whether a telecom customer is likely to leave (churn) or stay with the company.

This project helps telecom businesses identify high-risk customers and take preventive actions to improve customer retention.

The system includes:
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Machine Learning Prediction Model
- FastAPI Backend API
- Streamlit Interactive Dashboard
- SQLite Database Integration

---

# 🚀 Technologies Used

## Programming Language
- Python

## Libraries & Frameworks
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- FastAPI
- SQLite3
- Joblib

---

# 📂 Project Structure

```bash
tele_churn_project/
│
├── app.py                     # FastAPI backend
├── dashboard.py               # Streamlit dashboard
├── frontend.py                # Prediction frontend
├── database.py                # Database operations
├── models.py                  # ML model handling
├── eda.ipynb                  # Exploratory Data Analysis
│
├── final_churn_pipeline.pkl   # Trained ML pipeline
├── churn_model.pkl            # Saved ML model
│
├── cleaned_telco_dataset.csv  # Cleaned dataset
├── Telco_Churn_dataset.csv    # Original dataset
│
├── requirements.txt           # Required libraries
├── README.md                  # Project documentation
├── .gitignore                 # Git ignored files
```

---

# 🔍 Features

✅ Telecom customer churn prediction  
✅ Interactive Streamlit dashboard  
✅ FastAPI backend integration  
✅ Real-time prediction system  
✅ Data visualization and analytics  
✅ Customer segmentation analysis  
✅ Feature importance analysis  

---

# ⚙️ Machine Learning Workflow

1. Data Collection  
2. Data Cleaning  
3. Handling Missing Values  
4. Feature Encoding  
5. Feature Scaling  
6. Model Training  
7. Prediction Pipeline Creation  
8. Model Deployment  

---

# ▶️ How to Run the Project

## Step 1 — Clone Repository

```bash
git clone <your-github-repo-link>
```

---

## Step 2 — Open Project Folder

```bash
cd telecom-churn-prediction
```

---

## Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🚀 Run FastAPI Backend

```bash
uvicorn app:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

---

# 📊 Run Streamlit Dashboard

```bash
streamlit run dashboard.py
```

Dashboard opens in browser automatically.

---

# 📈 Dashboard Functionalities

- Churn distribution analysis
- Customer segmentation
- Contract type visualization
- Payment method analysis
- Feature importance charts
- Real-time customer prediction

---

# 💾 Database Integration

SQLite database is used to:
- Store prediction history
- Save customer records
- Maintain prediction logs

---

# 🔮 Future Improvements

- Cloud deployment
- User authentication
- Advanced analytics dashboard
- Model accuracy optimization
- Live API hosting

---

# 👨‍💻 Author

## Mohd Ali
B.Tech Computer Science Engineering

---

# ⭐ Project Status

✅ Completed and Working