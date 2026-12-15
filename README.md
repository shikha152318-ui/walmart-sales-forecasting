Walmart Sales Forecasting using Machine Learning, MLflow, FastAPI & Azure
Project Overview
This project focuses on forecasting Walmart weekly sales using Machine Learning techniques. The objective is to analyze historical sales data, build a predictive model, and provide sales forecasts to support business decision-making.

The project demonstrates an end-to-end Machine Learning workflow including:

Data Preprocessing
Exploratory Data Analysis (EDA)
Feature Engineering
Model Training
MLflow Experiment Tracking
FastAPI API Development
Azure Deployment
MLOps Workflow
Business Problem
Accurate sales forecasting is critical for retail businesses because it helps:

Improve inventory management
Reduce stock shortages
Optimize supply chain operations
Improve demand planning
Support strategic decision-making
Project Workflow
Data Collection
Data Cleaning & Preprocessing
Exploratory Data Analysis
Feature Engineering
Model Training
Model Evaluation
MLflow Experiment Tracking
FastAPI API Development
Azure Deployment
Model Prediction
Technologies Used
Programming & Analysis
Python
Pandas
NumPy
Matplotlib
Seaborn
Machine Learning
Scikit-Learn
Random Forest Regressor
MLOps
MLflow
Joblib
API Development
FastAPI
Uvicorn
Cloud
Microsoft Azure
Project Structure
walmart-sales-forecasting/
│
├── data/
│   └── walmart_cleaned.csv
│
├── notebooks/
│   └── walmart_forecasting.ipynb
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
Machine Learning Model
The Machine Learning model was trained using historical Walmart sales data.

The model predicts weekly sales based on business-related features and was evaluated using regression metrics.

MLflow Experiment Tracking
MLflow was used to:

Track experiments
Compare model runs
Log model parameters
Store evaluation metrics
Improve reproducibility
FastAPI Development
A FastAPI application was created to expose the trained model through REST APIs.

Local API Endpoints
Home Endpoint
http://127.0.0.1:8000/
Swagger Documentation
http://127.0.0.1:8000/docs
Prediction Endpoint
http://127.0.0.1:8000/predict
Azure Deployment
The application was successfully deployed and tested on Microsoft Azure during project development.

The Azure resources were later removed due to subscription limitations and cost management considerations.

As a result, the deployment endpoint is currently inactive.

The project can be redeployed using the source code and configuration provided in this repository.

Screenshots
MLflow Dashboard
screenshots/mlflow_dashboard.png

MLflow Experiments
screenshots/mlflow_experiments.png

FastAPI Swagger UI
screenshots/fastapi_home.png

Prediction Endpoint
screenshots/prediction_endpoint.png

Azure Deployment
screenshots/azure_deployment.png

Installation
Clone the repository:

git clone https://github.com/shikha152318-ui/walmart-sales-forecasting.git
Navigate to the project directory:

cd walmart-sales-forecasting
Install dependencies:

pip install -r requirements.txt
Run the FastAPI Application
uvicorn app:app --reload
Open:

http://127.0.0.1:8000/docs
Model File Information
The trained model file (model.pkl) is not included in this repository because its size exceeds GitHub upload limitations.

To reproduce the model:

Open the notebook
Run all preprocessing and training steps
Generate the model locally
Save the model using Joblib
Key Achievements
Built an end-to-end sales forecasting solution
Applied Machine Learning for retail demand forecasting
Tracked experiments using MLflow
Developed REST APIs using FastAPI
Successfully deployed and tested the application on Azure
Followed MLOps best practices
Created a scalable foundation for future cloud deployments
Future Enhancements
Deep Learning (LSTM) Sales Forecasting
Docker Containerization
CI/CD Pipeline
Real-Time Prediction Service
Azure Machine Learning Integration
Advanced Forecasting Models
Author
Shikha
Aspiring AI & Machine Learning Engineer

Skills
Python
SQL
Power BI
Machine Learning
Deep Learning
Generative AI
Azure
FastAPI
MLflow
MLOps
Contact
GitHub
https://github.com/shikha152318-ui

LinkedIn
(Add your LinkedIn profile link here)
