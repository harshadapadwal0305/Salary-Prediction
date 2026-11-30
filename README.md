
# Salary Prediction System 💼

A Machine Learning based Salary Prediction System that estimates an employee's annual salary based on their age and years of professional experience.

## Features

- Predicts estimated salary using Machine Learning.
- Takes age and years of experience as input.
- Uses a trained Linear Regression model.
- Uses MinMaxScaler for data preprocessing.
- FastAPI backend for salary prediction.
- Interactive frontend using HTML, CSS, JavaScript and Bootstrap.
- Input validation for age and work experience.
- Displays estimated annual salary in Indian Rupees.

## Technologies Used

- Python
- Machine Learning
- Linear Regression
- FastAPI
- Scikit-learn
- HTML
- CSS
- JavaScript
- Bootstrap

## Project Structure

```text
Salary-Prediction/
│
├── frontend/
│   └── index.html
│
├── final_model.pkl
├── scaler.pkl
├── model_building.ipynb
├── requirements.txt
├── sal_app.py
└── README.md
```

## Installation and Setup

1. Clone this repository.

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the FastAPI application:

```bash
uvicorn sal_app:app --reload
```

4. Open your browser and visit:

```text
http://127.0.0.1:8000
```

## Machine Learning Model

The project uses a trained Linear Regression model to predict salary based on employee age and years of experience.

MinMaxScaler is used to scale the input data before prediction.

## Author

**Harshada Padwal**
