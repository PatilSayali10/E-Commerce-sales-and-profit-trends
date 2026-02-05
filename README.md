# E-commerce Data Analytics: Warehouse & Delivery Performance

**Course Project: Statistics for Data Science**

## 1. Project Overview

This project performs a comprehensive statistical analysis of an Indian e-commerce company's operations. The goal is to analyze warehouse efficiency, delivery performance, and the impact of discounts on order value to improve customer satisfaction.

## 2. Modules Covered

This project implements key concepts from the following course modules:

* **Module 3 (Data Visualization):** Histograms and Regression plots.
* **Modules 4 & 5 (Central Tendency & Dispersion):** Mean, Median, and Coefficient of Variation (CV).
* **Module 6 (Skewness & Kurtosis):** Analyzing the shape of the Order Value distribution.
* **Module 7 (Correlation):** Spearman rank correlation between delivery days and customer ratings.
* **Module 8 (Regression):** Linear regression to predict order value based on discount percentage.

## 3. Key Findings & Interpretations

* **Delivery Reliability:** We calculate the **Coefficient of Variation (CV)**. A lower CV indicates more consistent delivery times across warehouses.
* **Customer Satisfaction:** Using **Spearman Correlation**, we determine if longer delivery times lead to lower customer ratings (Ordinal scale).
* **Revenue Growth:** Our **Linear Regression** model () identifies how much every 1% increase in discount contributes to the total order value.

## 4. Setup & Installation

1. **Clone the Repository:**
```bash
git clone https://github.com/YOUR_USERNAME/Ecomm-Stats-Analysis.git

```


2. **Install Dependencies:**
```bash
pip install -r requirements.txt

```


3. **Run the Analysis:**
```bash
python ecomm_analysis.py

```



## 5. Visualizations

The code generates an `analysis_plots.png` file which includes:

* **Histogram with KDE:** Shows if the delivery days follow a Normal or Poisson-like distribution.
* **Regression Plot:** Visualizes the relationship between discounts and customer spending.
