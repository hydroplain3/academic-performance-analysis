# Student Success & Academic Performance Analytics

An end-to-end Exploratory Data Analysis (EDA) and statistical modeling project that investigates the key socio-economic and behavioral factors influencing student performance. This project leverages statistical hypothesis testing (ANOVA & Tukey's HSD) alongside data visualization to determine which variables hold genuine statistical significance over a student's final outcomes.

## Project Overview & Key Objectives
The goal of this analysis is to move past surface-level assumptions and statistically validate what truly impacts overall academic performance. Key questions explored include:
* **Behavioral Impact:** Does gaming frequency significantly hinder overall grades?
* **Institutional Factors:** Do certain academic departments consistently yield higher or lower average student performance?
* **Demographic & Socio-economic Factors:** How do gender intersections and income brackets correlate with a student's final marks?
* **Predictive Correlations:** What is the relationship strength between high school performance (`HSC`, `SSC`) and university-level outcomes?

## Tech Stack & Libraries
* **Language:** Python
* **Data Manipulation:** `pandas`
* **Statistical Analysis:** `scipy.stats` (ANOVA), `statsmodels` (Tukey's Honest Significant Difference test)
* **Data Visualization:** `seaborn`, `matplotlib`

## Methodology & Statistical Rigor

### 1. Exploratory Data Analysis (EDA)
* Evaluated summary statistics and distribution curves for overall grades to detect skewness and data quality issues.
* Aggregated performance across multi-variable segments (e.g., Gaming x Gender, Department, and Income).
* Constructed correlation matrices to isolate early academic predictors of final university metrics.

### 2. Hypothesis Testing & Post-Hoc Analysis
Rather than relying purely on visual trends, this pipeline uses a strict statistical approach to verify group variance:
* **One-Way ANOVA:** Utilized to verify if the performance variations across gaming habits and academic departments are statistically significant (p < 0.05).
* **Tukey's HSD (Honest Significant Difference):** Applied to perform pairwise comparisons across groups to precisely isolate *which* specific departments or gaming levels differ significantly from one another.
* **Sample Control Filtering:** Implemented a robust data filter targeting only departments with sample sizes (n > 10) to eliminate small-sample bias and ensure the validity of the post-hoc tests.

## How to Run the Code

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/student-success-analytics.git](https://github.com/YOUR_USERNAME/student-success-analytics.git)
   cd student-success-analytics
