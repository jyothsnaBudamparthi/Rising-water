# 🌊 Rising Waters: A Machine Learning Approach to Flood Prediction

## 📌 Overview

Floods are among the most destructive natural disasters, causing significant loss of life, property damage, and economic disruption worldwide. Traditional flood forecasting methods often struggle to provide timely and accurate predictions.

**Rising Waters** is a Machine Learning-based Flood Prediction System that analyzes historical weather and rainfall data to predict the likelihood of flood occurrence. The project integrates multiple machine learning algorithms with a Flask web application, providing an easy-to-use interface for real-time flood prediction.

---

## 🎯 Objectives

- Predict flood occurrence using historical weather data.
- Compare multiple Machine Learning classification algorithms.
- Select the best-performing model automatically.
- Deploy the trained model using Flask.
- Provide a user-friendly web interface for prediction.
- Enable future deployment on cloud platforms such as IBM Cloud.

---

# 🏗 Project Architecture

```
                    User
                      │
                      ▼
             HTML • CSS • JavaScript
                      │
                      ▼
                 Flask Backend
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
 StandardScaler              Trained ML Model
(transform.save)              (floods.save)
        │                           │
        └─────────────┬─────────────┘
                      ▼
             Flood Prediction
```

---

# 📂 Project Structure

```
Rising-Waters/
│
├── app.py
├── train_model.py
├── Flood Prediction.ipynb
├── flood dataset.xlsx
├── floods.save
├── transform.save
├── requirements.txt
├── README.md
│
├── templates/
│   ├── home.html
│   ├── about.html
│   ├── predict.html
│   ├── chance.html
│   ├── no_chance.html
│   └── contact.html
│
├── static/
│   ├── style.css
│   ├── script.js
│   └── images/
│
└── screenshots/
```

---

# 📊 Dataset

The project uses a historical flood prediction dataset containing weather and rainfall information.

### Features

- Temperature
- Humidity
- Cloud Cover
- Annual Rainfall
- Jan-Feb Rainfall
- Mar-May Rainfall
- Jun-Sep Rainfall
- Oct-Dec Rainfall
- Average June Rainfall
- Subdivision

### Target

- Flood
  - 0 → No Flood
  - 1 → Flood

---

# ⚙ Machine Learning Workflow

1. Import Libraries
2. Load Dataset
3. Data Exploration
4. Data Cleaning
5. Missing Value Handling
6. Outlier Detection
7. Feature Engineering
8. Feature Scaling
9. Train-Test Split
10. Model Training
11. Model Evaluation
12. Model Comparison
13. Best Model Selection
14. Save Model & Scaler
15. Flask Deployment

---

# 🤖 Machine Learning Models

The project compares multiple classification algorithms.

- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- XGBoost

Each model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- Classification Report

The model with the highest accuracy is automatically selected and saved for deployment.

---

# 📈 Data Analysis

The notebook includes:

### Descriptive Analysis

- head()
- info()
- describe()

### Univariate Analysis

- Distribution Plot
- Histogram
- Box Plot

### Multivariate Analysis

- Correlation Heatmap

### Data Preprocessing

- Missing Values
- Outlier Handling
- Feature Scaling
- Label Encoding (if categorical data exists)

---

# 🌐 Web Application

The frontend is developed using

- HTML5
- CSS3
- JavaScript
- Bootstrap

Backend

- Flask

Features

- Home Page
- About Project
- Flood Prediction Form
- Flood Alert Page
- Safe Prediction Page
- Contact Page

---

# 💻 Technologies Used

### Programming Language

- Python 3.10+

### Libraries

- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Joblib
- Flask

### Frontend

- HTML
- CSS
- JavaScript
- Bootstrap

### IDE

- Jupyter Notebook
- VS Code
- Anaconda

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Rising-Waters.git
```

Go to project folder

```bash
cd Rising-Waters
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the training script

```bash
python train_model.py
```

Run Flask

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 📊 Model Evaluation

The notebook automatically compares all trained models.

Example output

| Model | Accuracy |
|---------|----------|
| Decision Tree | Automatically Calculated |
| Random Forest | Automatically Calculated |
| KNN | Automatically Calculated |
| XGBoost | Automatically Calculated |

The highest-performing model is automatically saved as:

```
floods.save
```

The scaler is saved as

```
transform.save
```

---

# 🚀 Future Enhancements

- Live Weather API Integration
- GIS Map Visualization
- SMS Alert System
- Email Notifications
- IoT Sensor Integration
- Mobile Application
- Cloud Deployment
- Deep Learning Models
- Real-time Flood Monitoring Dashboard

---

# 📸 Screenshots

### Home Page

Add screenshot here.

---

### Prediction Page

Add screenshot here.

---

### Flood Alert Page

Add screenshot here.

---

### Safe Prediction Page

Add screenshot here.

---

# 🎓 Learning Outcomes

This project demonstrates

- Data Analysis
- Data Visualization
- Feature Engineering
- Machine Learning
- Model Evaluation
- Model Deployment
- Flask Development
- Frontend Development
- Model Serialization
- End-to-End AI Project Development

---
# 👩‍💻 Author

**Jyoshna Vijaya Lakshmi**

B.Tech – Artificial Intelligence & Machine Learning

Machine Learning | Data Science | Python | Flask | AI

---

# ⭐ If you found this project useful

Give this repository a ⭐ on GitHub!
