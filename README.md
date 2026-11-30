
# Salary Prediction System 💼

A Machine Learning based web application that predicts an employee's estimated annual salary based on their age and years of professional experience.

The application uses a trained Linear Regression model and provides an interactive interface built with HTML, CSS, JavaScript and Bootstrap.

## ✨ Features

- Predicts estimated annual salary using Machine Learning.
- Takes age and years of experience as input.
- Uses a trained Linear Regression model.
- Uses MinMaxScaler for input preprocessing.
- FastAPI backend for handling predictions.
- Interactive and responsive frontend.
- Input validation for age (18–60 years).
- Experience validation based on employee age.
- Displays predicted salary in Indian Rupees (₹).
- Error handling for invalid inputs and predictions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Machine Learning | Salary prediction |
| Linear Regression | Prediction algorithm |
| Scikit-learn | Model training and preprocessing |
| MinMaxScaler | Feature scaling |
| FastAPI | REST API development |
| HTML | Frontend structure |
| CSS | Styling |
| JavaScript | Frontend functionality |
| Bootstrap | Responsive design |

## 📁 Project Structure

```text
Salary-Prediction/
│
├── frontend/
│   └── index.html
│
├── sal_app.py
├── final_model.pkl
├── scaler.pkl
├── model_building.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/harshadapadwal0305/Salary-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd Salary-Prediction
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the FastAPI Application

```bash
uvicorn sal_app:app --reload
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:8000
```

## 🤖 Machine Learning Model

This project uses a trained Linear Regression algorithm to estimate salary based on:

- Age
- Years of Experience

MinMaxScaler is used to scale the input features before passing them to the trained model.

## 🔍 Input Validation

The application includes validation to ensure:

- Employee age must be between 18 and 60 years.
- Experience cannot be negative.
- Experience cannot exceed the maximum possible working years based on age.
- Invalid or negative salary predictions are handled with error messages.

## 👩‍💻 Author

**Harshada Padwal**

---

⭐ If you find this project useful, feel free to explore the repository!
