# Salary Prediction Web App

## Project Overview

This project is a **Salary Prediction Web Application** built using **Flask**, **Python**, and **Machine Learning**. The app predicts an employee's salary based on input features such as Age, Gender, Education Level, Job Title, and Years of Experience. The prediction model is trained using a dataset (`Data.csv`) and saved as a **pickle file** (`salary_model.pkl`).

---

## Features

* Predict employee salaries dynamically based on user input.
* Uses a trained **Linear Regression model**.
* One-hot encodes categorical variables like Gender, Education Level, and Job Title.
* Maintains the same column structure as training data to ensure accurate predictions.
* Clean and simple web interface with dropdowns and input fields.

---

## File Structure

```
project_folder/
│
├── frontend/
│   ├── Data.csv                 # Dataset used for training
│   ├── salary_model.pkl         # Saved trained model
│   └── templates/
│       └── index.html           # HTML template for Flask app
│   └── static/
│       └── style.css            # Optional CSS for styling
│
├── app.py                       # Flask application script
├── README.md                    # Project documentation
└── requirements.txt             # Python dependencies
```

---

## Installation

1. **Clone the repository:**

```bash
git clone <repository_url>
cd project_folder
```

2. **Create and activate virtual environment (optional but recommended):**

```bash
python -m venv venv
# Windows
venv\Scripts\activate

```

3. **Install required packages:**

```bash
pip install -r requirements.txt
```

> `requirements.txt` should include:

```
Flask
pandas
scikit-learn
matplotlib
seaborn
```

---

## Usage

1. **Run the Flask application:**

```bash
python app.py
```

2. **Open your browser and go to:**

```
http://127.0.0.1:5000/
```

3. **Input the employee details** in the form:

   * Age
   * Gender
   * Education Level
   * Job Title
   * Years of Experience

4. **Click "Predict Salary"** to see the predicted salary.

---

## How It Works

1. The Flask app loads the saved **Linear Regression model** (`salary_model.pkl`) and the columns used during training.
2. User input is collected via the HTML form (`index.html`).
3. Categorical variables are **one-hot encoded** to match the training dataset.
4. Missing columns are added with zero values to maintain the same structure.
5. Salary is predicted using the model and displayed on the webpage.
