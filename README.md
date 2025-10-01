# HousePricePrediction
# 🏡 House Price Prediction

This project predicts house prices using **machine learning regression models**.  
I trained and compared multiple algorithms (Linear Regression, Ridge, Lasso, Decision Tree, Random Forest, Gradient Boosting, XGBoost, etc.) and selected **Gradient Boosting** as the best-performing model.  

---

## 📌 Project Workflow
1. Data Collection (Boston Housing Dataset)
2. Data Cleaning & Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Correlation Analysis
5. Train-Test Split
6. Model Training (multiple ML models)
7. Model Evaluation (MSE, RMSE, MAE, R² Score)
8. Best Model Selection (Gradient Boosting)
9. Model Deployment using **Streamlit**

---

## 📊 Model Performance

| Model              | MSE    | MAE   | R² Score | RMSE  |
|---------------------|--------|-------|----------|-------|
| Linear Regression   | 24.29  | 3.18  | 0.66     | 4.92  |
| Ridge Regression    | 24.47  | 3.13  | 0.66     | 4.94  |
| Lasso Regression    | 24.40  | 3.25  | 0.67     | 4.94  |
| Decision Tree       | 21.86  | 2.65  | 0.70     | 4.67  |
| Random Forest       | 7.72   | 2.01  | 0.89     | 2.77  |
| Gradient Boosting   | 6.23   | 1.91  | 0.91     | 2.49  |
| XGBoost             | 6.90   | 1.89  | 0.90     | 2.62  |

👉 **Gradient Boosting performed the best** with the highest R² and lowest error.  

---

## 🚀 How to Run the Project

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/HousePricePrediction.git
cd HousePricePrediction

2. Create Virtual Environment & Install Dependencies
python -m venv venv
source venv/bin/activate   # for Linux/Mac
venv\Scripts\activate      # for Windows

pip install -r requirements.txt

3.Run the Streamlit App
streamlit run house_price_pred.py

4. Project Structure
HousePricePrediction/
├── data/                         # dataset files
├── notebook/                     # Jupyter notebooks for EDA & training
├── house_price_pred.py           # Streamlit app
├── requirements.txt              # dependencies
├── README.md                     # project documentation
└── final_gradient_boosting_model.pkl (saved model)

🛠️ Tech Stack

Python 🐍
Pandas, NumPy
Scikit-Learn, XGBoost
Matplotlib, Seaborn
Streamlit (for deployment

✨ Future Improvements
Add more hyperparameter tuning
Try advanced models (LightGBM, CatBoost)
Deploy on cloud (Heroku/Streamlit Cloud/AWS)

