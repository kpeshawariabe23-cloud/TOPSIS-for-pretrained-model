# Assignment 6: Data Generation & Machine Learning Analysis

## Overview
This project demonstrates the process of generating synthetic data using a discrete-event simulation tool and applying various Machine Learning models to predict system performance.

## Methodology

### 1. Simulation Setup
We used **SimPy**, a process-based discrete-event simulation framework for Python.
- **Scenario:** A single-server queue system (M/M/1), representing scenarios like a bank teller or a CPU process queue.
- **Goal:** Predict the **Average Wait Time** based on arrival and service characteristics.

### 2. Parameters
The simulation varies two key parameters:
1.  **Mean Interarrival Time**: Average time between two consecutive customer arrivals.
2.  **Mean Service Time**: Average time taken to serve one customer.

### 3. Data Generation
- We ran **1000** independent simulations.
- For each simulation, we selected random values for interarrival and service times.
- The output (Target Variable) is the **Average Wait Time** for that specific simulation run.

### 4. Machine Learning Models
We evaluated the dataset using the following regression models:
1.  Linear Regression
2.  Ridge Regression
3.  Lasso Regression
4.  K-Neighbors Regressor
5.  Decision Tree Regressor
6.  Random Forest Regressor
7.  Gradient Boosting Regressor
8.  AdaBoost Regressor
9.  Support Vector Regressor (SVR)
10. MLP Regressor (Neural Network)

## Results
The models were compared based on **R2 Score** (Coefficient of Determination) and **Mean Squared Error (MSE)**.

### Model Comparison Table
| Model                    |     MSE |   R2 Score |
|:-------------------------|--------:|-----------:|
| Gradient Boosting        | 24.9443 |   0.774327 |
| MLP Regressor            | 25.3288 |   0.770848 |
| Random Forest            | 27.8013 |   0.748479 |
| Support Vector Regressor | 29.2376 |   0.735485 |
| K-Neighbors Regressor    | 29.3972 |   0.734041 |
| AdaBoost                 | 33.6504 |   0.695562 |
| Linear Regression        | 44.2097 |   0.600031 |
| Ridge Regression         | 44.2221 |   0.599918 |
| Decision Tree            | 44.8218 |   0.594494 |
| Lasso Regression         | 48.1997 |   0.563933 |

### Performance Visualization
![Model Comparison Graph](model_comparison_graph.png)

Typically, ensemble methods like **Gradient Boosting** and **Random Forest** perform best in capturing the non-linear relationship between traffic intensity and wait times.

## How to Run
1.  Open `Assignment_6.ipynb` in Google Colab or Jupyter Notebook.
2.  Run all cells to generate data and train models.
3.  View the comparison table and bar chart.
