# IPL Win Prediction using Ridge Regression

🏆 **Winner – IPL Prediction Model, IIT Madras**

## Overview
This project predicts the number of IPL wins for teams using historical **season-level performance metrics**.  
A **Ridge Regression** model was used to handle multicollinearity among cricket statistics and improve generalization.

The project focuses on **team performance trends across multiple IPL seasons**, rather than match-level randomness, making it suitable for long-term season outcome prediction.

---

## Dataset
- **Seasons covered:** 2008–2024  
- **Granularity:** One row per team per season  
- **Target variable:** `WinsThisSeason`

### Data Sources
- Batting performance metrics
- Bowling performance metrics
- Team squad composition data

---

## Features Used
Only domain-relevant and high-impact features were selected:

- Run Rate  
- Powerplay Run Rate  
- Death Over Run Rate  
- Bowling Economy  
- Wickets Taken  
- Dot Ball Percentage  
- Powerplay Bowling Economy  
- Death Over Bowling Economy  

This feature selection reduces noise and improves model stability.

---

## Model
- **Algorithm:** Ridge Regression  
- **Why Ridge?**
  - Reduces overfitting
  - Handles correlated cricket metrics effectively
  - Produces stable and interpretable coefficients

---

## Evaluation Metrics
The model was evaluated using multiple metrics to ensure realistic performance assessment:

- **Mean Squared Error (MSE):** ~1.45  
- **R² Score:** ~0.57  
- **Accuracy within ±1 win:** ~55%

> ±1 win accuracy is included because season-level sports prediction is inherently noisy, and this metric better reflects real-world prediction reliability.

---

## Results
- The model successfully captures key batting and bowling indicators that influence IPL season wins.
- Predictions are close to actual outcomes for most team-seasons.
- A comparison of **actual vs predicted wins** is exported for transparency.

### Output File
- `predicted_vs_actual_wins.xlsx` – Actual wins vs predicted wins per team-season

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
