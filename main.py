import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.linear_model import LinearRegression

# ==========================================
# 1. DATA GENERATION (Module 2: Data Collection)
# ==========================================
def generate_data(n=100):
    """Simulates e-commerce data based on course syllabus requirements."""
    np.random.seed(42)
    data = {
        'order_id': range(1001, 1001 + n),
        'warehouse': np.random.choice(['North', 'South', 'East', 'West'], n),
        'product_cat': np.random.choice(['Elec', 'Fashion', 'Grocery'], n),
        'delivery_days': np.random.poisson(4, n) + 1,
        'order_value': np.random.normal(2500, 800, n).clip(500, 5000),
        'discount_percent': np.random.uniform(5, 25, n),
        'rating': np.random.choice([1, 2, 3, 4, 5], n, p=[0.05, 0.1, 0.2, 0.3, 0.35]),
        'returned': np.random.choice(['Yes', 'No'], n, p=[0.15, 0.85])
    }
    return pd.DataFrame(data)

def run_analysis(df):
    # ==========================================
    # 2. DESCRIPTIVE STATISTICS (Modules 4 & 5)
    # ==========================================
    print("--- Descriptive Statistics: Delivery Days ---")
    stats_desc = {
        "Mean": df['delivery_days'].mean(),
        "Median": df['delivery_days'].median(),
        "Mode": df['delivery_days'].mode()[0],
        "Std Dev": df['delivery_days'].std(),
        "CV (%)": (df['delivery_days'].std() / df['delivery_days'].mean()) * 100
    }
    for k, v in stats_desc.items():
        print(f"{k}: {v:.2f}")

    # ==========================================
    # 3. CORRELATION & REGRESSION (Modules 7 & 8)
    # ==========================================
    print("\n--- Correlation & Regression ---")
    # Spearman Correlation for Ordinal Rating
    corr, _ = stats.spearmanr(df['delivery_days'], df['rating'])
    print(f"Spearman Correlation (Delivery vs Rating): {corr:.2f}")

    # Linear Regression: X=Discount, Y=Order Value
    X = df[['discount_percent']].values
    y = df['order_value'].values
    model = LinearRegression().fit(X, y)
    
    print(f"Regression Equation: Y = {model.intercept_:.2f} + {model.coef_[0]:.2f}X")
    print(f"Predicted Value at 20% Discount: {model.predict([[20]])[0]:.2f}")

    # ==========================================
    # 4. VISUALIZATION (Module 3)
    # ==========================================
    plt.figure(figsize=(14, 6))

    # Subplot 1: Distribution of Delivery Days (Histogram)
    plt.subplot(1, 2, 1)
    sns.histplot(df['delivery_days'], kde=True, color='teal')
    plt.title('Distribution of Delivery Days')

    # Subplot 2: Regression Plot (Discount vs Order Value)
    plt.subplot(1, 2, 2)
    sns.regplot(x='discount_percent', y='order_value', data=df, line_kws={"color": "orange"})
    plt.title('Discount % vs Order Value')

    plt.tight_layout()
    plt.savefig('analysis_plots.png') # Saves for GitHub preview
    print("\nPlots saved as 'analysis_plots.png'")
    plt.show()

if __name__ == "__main__":
    ecommerce_df = generate_data(200)
    run_analysis(ecommerce_df)