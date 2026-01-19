"""
Quick GDP Visualization Script for Ireland Sample Data
======================================================

This script loads and visualizes the sample GDP data from data/sample_gdp_data.csv

Citation: CSO Ireland (sample data for demonstration purposes)
"""

import pandas as pd
import matplotlib.pyplot as plt
import os
import warnings

# Try to import seaborn (optional)
try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False
    print("Note: seaborn not available. Using matplotlib defaults.")

warnings.filterwarnings('ignore')

# Set style
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except OSError:
    try:
        plt.style.use('seaborn-darkgrid')
    except OSError:
        try:
            plt.style.use('ggplot')
        except OSError:
            plt.style.use('default')

if HAS_SEABORN:
    sns.set_palette("husl")

# Configuration
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load sample GDP data
print("Loading sample GDP data from data/sample_gdp_data.csv...")
try:
    df_gdp = pd.read_csv('data/sample_gdp_data.csv', parse_dates=['Date'], index_col='Date')
    print(f"[OK] Loaded {len(df_gdp)} quarters of GDP data")
    q1 = (df_gdp.index[0].month - 1) // 3 + 1
    q2 = (df_gdp.index[-1].month - 1) // 3 + 1
    print(f"  Period: {df_gdp.index[0].year}-Q{q1} to {df_gdp.index[-1].year}-Q{q2}")
except FileNotFoundError:
    print("[ERROR] data/sample_gdp_data.csv not found")
    exit(1)
except Exception as e:
    print(f"[ERROR] Error loading data: {e}")
    exit(1)

# Display basic statistics
print("\nGDP Summary Statistics:")
print("=" * 50)
print(f"Initial GDP (2019-Q1): {df_gdp['GDP_Value'].iloc[0]:,.0f} million EUR")
print(f"Latest GDP (2025-Q4): {df_gdp['GDP_Value'].iloc[-1]:,.0f} million EUR")
print(f"Total Growth (2019-2025): {((df_gdp['GDP_Value'].iloc[-1] / df_gdp['GDP_Value'].iloc[0] - 1) * 100):.2f}%")
print(f"Mean Annual Growth (YoY): {df_gdp['GDP_Growth_YoY'].mean():.2f}%")
print(f"Std Dev (YoY Growth): {df_gdp['GDP_Growth_YoY'].std():.2f}%")
print(f"Min Quarterly Growth (QoQ): {df_gdp['GDP_Growth_QoQ'].min():.2f}%")
print(f"Max Quarterly Growth (QoQ): {df_gdp['GDP_Growth_QoQ'].max():.2f}%")

# Create visualizations
print("\nGenerating visualizations...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Ireland GDP Analysis (2019-2025, Quarterly)\nSample Data Visualization', 
             fontsize=16, fontweight='bold')

# 1. GDP Level Over Time
ax1 = axes[0, 0]
ax1.plot(df_gdp.index, df_gdp['GDP_Value'], 
         marker='o', linewidth=2.5, markersize=7, 
         color='#2E86AB', label='GDP (Chain-linked)')
ax1.fill_between(df_gdp.index, df_gdp['GDP_Value'], alpha=0.3, color='#2E86AB')
ax1.set_title('GDP Level (Millions EUR)', fontweight='bold', fontsize=12)
ax1.set_xlabel('Quarter', fontsize=10)
ax1.set_ylabel('GDP (Millions EUR)', fontsize=10)
ax1.legend(loc='best')
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', rotation=45)
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1000:.0f}K'))

# Highlight COVID-19 period
covid_start = pd.Timestamp('2020-03-31')
covid_end = pd.Timestamp('2020-12-31')
ax1.axvspan(covid_start, covid_end, alpha=0.2, color='red', label='COVID-19 Impact')
ax1.legend(loc='best')

# 2. GDP Growth Year-over-Year (YoY)
ax2 = axes[0, 1]
colors = ['green' if x >= 0 else 'red' for x in df_gdp['GDP_Growth_YoY']]
bars = ax2.bar(range(len(df_gdp)), df_gdp['GDP_Growth_YoY'], 
               color=colors, alpha=0.7, edgecolor='black', linewidth=1.2)
ax2.axhline(y=0, color='black', linestyle='-', linewidth=1.5, alpha=0.5)
ax2.axhline(y=df_gdp['GDP_Growth_YoY'].mean(), color='blue', 
           linestyle='--', linewidth=2, alpha=0.7, label=f'Mean: {df_gdp["GDP_Growth_YoY"].mean():.2f}%')
ax2.set_title('GDP Growth (Year-over-Year, %)', fontweight='bold', fontsize=12)
ax2.set_xlabel('Quarter (Index)', fontsize=10)
ax2.set_ylabel('Growth Rate (%)', fontsize=10)
ax2.legend(loc='best')
ax2.grid(True, alpha=0.3, axis='y', linestyle='--')
ax2.set_xticks(range(0, len(df_gdp), 4))
ax2.set_xticklabels([f"{df_gdp.index[i].year}-Q{(df_gdp.index[i].month - 1) // 3 + 1}" 
                     for i in range(0, len(df_gdp), 4)], 
                    rotation=45, ha='right')

# 3. GDP Growth Quarter-over-Quarter (QoQ)
ax3 = axes[1, 0]
ax3.plot(df_gdp.index, df_gdp['GDP_Growth_QoQ'], 
         marker='s', linewidth=2.5, markersize=7, 
         color='#A23B72', label='GDP Growth (QoQ)')
ax3.fill_between(df_gdp.index, df_gdp['GDP_Growth_QoQ'], 0, 
                 where=(df_gdp['GDP_Growth_QoQ'] >= 0), alpha=0.3, color='green', label='Positive Growth')
ax3.fill_between(df_gdp.index, df_gdp['GDP_Growth_QoQ'], 0, 
                 where=(df_gdp['GDP_Growth_QoQ'] < 0), alpha=0.3, color='red', label='Negative Growth')
ax3.axhline(y=0, color='black', linestyle='-', linewidth=1.5, alpha=0.5)
ax3.set_title('GDP Growth (Quarter-over-Quarter, %)', fontweight='bold', fontsize=12)
ax3.set_xlabel('Quarter', fontsize=10)
ax3.set_ylabel('Growth Rate (%)', fontsize=10)
ax3.legend(loc='best')
ax3.grid(True, alpha=0.3, linestyle='--')
ax3.tick_params(axis='x', rotation=45)

# Highlight COVID-19 period
ax3.axvspan(covid_start, covid_end, alpha=0.2, color='red')

# 4. GDP Growth Comparison (YoY vs QoQ)
ax4 = axes[1, 1]
ax4.plot(df_gdp.index, df_gdp['GDP_Growth_YoY'], 
         marker='o', linewidth=2, markersize=6, 
         label='YoY Growth', color='#06A77D')
ax4.plot(df_gdp.index, df_gdp['GDP_Growth_QoQ'] * 4,  # Scale QoQ to annualized for comparison
         marker='s', linewidth=2, markersize=6, 
         label='QoQ Growth (Annualized)', color='#F18F01', linestyle='--')
ax4.axhline(y=0, color='black', linestyle='-', linewidth=1, alpha=0.3)
ax4.set_title('GDP Growth Comparison (YoY vs Annualized QoQ)', fontweight='bold', fontsize=12)
ax4.set_xlabel('Quarter', fontsize=10)
ax4.set_ylabel('Growth Rate (%)', fontsize=10)
ax4.legend(loc='best')
ax4.grid(True, alpha=0.3, linestyle='--')
ax4.tick_params(axis='x', rotation=45)

# Highlight COVID-19 period
ax4.axvspan(covid_start, covid_end, alpha=0.2, color='red')

plt.tight_layout()

# Save figure
output_file = os.path.join(OUTPUT_DIR, 'ireland_gdp_sample_visualization.png')
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"[OK] Saved visualization to {output_file}")

# Display figure
plt.show()

# Additional detailed statistics
print("\n" + "=" * 50)
print("Period-Specific Analysis:")
print("=" * 50)

# Pre-COVID (2019)
pre_covid = df_gdp[df_gdp.index.year == 2019]
print(f"\n2019 (Pre-COVID):")
print(f"  Mean GDP: {pre_covid['GDP_Value'].mean():,.0f} million EUR")
print(f"  Mean YoY Growth: {pre_covid['GDP_Growth_YoY'].mean():.2f}%")
print(f"  Mean QoQ Growth: {pre_covid['GDP_Growth_QoQ'].mean():.2f}%")

# COVID Impact (2020)
covid_period = df_gdp[df_gdp.index.year == 2020]
print(f"\n2020 (COVID-19 Impact):")
print(f"  Mean GDP: {covid_period['GDP_Value'].mean():,.0f} million EUR")
print(f"  Mean YoY Growth: {covid_period['GDP_Growth_YoY'].mean():.2f}%")
print(f"  Mean QoQ Growth: {covid_period['GDP_Growth_QoQ'].mean():.2f}%")
worst_quarter_date = covid_period.loc[covid_period['GDP_Value'].idxmin()].name
worst_quarter = f"{worst_quarter_date.year}-Q{(worst_quarter_date.month - 1) // 3 + 1}"
print(f"  Worst Quarter: {worst_quarter} "
      f"({covid_period['GDP_Value'].min():,.0f} million EUR)")

# Recovery (2021-2022)
recovery = df_gdp[df_gdp.index.year.isin([2021, 2022])]
print(f"\n2021-2022 (Recovery):")
print(f"  Mean GDP: {recovery['GDP_Value'].mean():,.0f} million EUR")
print(f"  Mean YoY Growth: {recovery['GDP_Growth_YoY'].mean():.2f}%")
print(f"  Mean QoQ Growth: {recovery['GDP_Growth_QoQ'].mean():.2f}%")

# Post-Recovery (2023-2025)
post_recovery = df_gdp[df_gdp.index.year >= 2023]
print(f"\n2023-2025 (Post-Recovery/Projected):")
print(f"  Mean GDP: {post_recovery['GDP_Value'].mean():,.0f} million EUR")
print(f"  Mean YoY Growth: {post_recovery['GDP_Growth_YoY'].mean():.2f}%")
print(f"  Mean QoQ Growth: {post_recovery['GDP_Growth_QoQ'].mean():.2f}%")

print("\n" + "=" * 50)
print("Visualization complete!")
print("=" * 50)

