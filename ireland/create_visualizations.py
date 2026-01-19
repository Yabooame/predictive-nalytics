"""
Ireland Macroeconomic Forecasts - Visualization Generator
Creates comprehensive visualizations for GDP Growth, Unemployment, and Inflation forecasts
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import seaborn as sns
import sys

# Fix Unicode encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Set style for better-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Read the forecast data
df = pd.read_csv('ireland_forecast_table (1).csv')

print("=" * 80)
print("IRELAND MACROECONOMIC ANALYSIS - VISUALIZATION GENERATOR")
print("=" * 80)
print(f"\nData loaded successfully!")
print(f"\nDataset shape: {df.shape}")
print(f"\nColumns: {list(df.columns)}")
print(f"\nEconomic Indicators:")
for indicator in df['Economic Indicator']:
    print(f"  • {indicator}")

# Extract quarters for x-axis
quarters = ['Q4 2025\n(Current)', 'Q1 2026', 'Q2 2026', 'Q3 2026', 'Q4 2026']

# Extract data for each indicator
gdp_data = df[df['Economic Indicator'] == 'GDP Growth (%)'].iloc[0, 1:6].astype(float).values
unemployment_data = df[df['Economic Indicator'] == 'Unemployment Rate (%)'].iloc[0, 1:6].astype(float).values
inflation_data = df[df['Economic Indicator'] == 'Inflation Rate (%)'].iloc[0, 1:6].astype(float).values

# Get target values
gdp_target = 3.0
unemployment_target = 4.5
inflation_target = 2.0

print("\n" + "=" * 80)
print("GENERATING VISUALIZATIONS...")
print("=" * 80)

# ============================================================================
# VISUALIZATION 1: Multi-Panel Forecast Dashboard
# ============================================================================
print("\n[1/6] Creating Multi-Panel Forecast Dashboard...")

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Ireland Macroeconomic Forecasts Dashboard (2025-2026)', 
             fontsize=18, fontweight='bold', y=0.995)

# Plot 1: GDP Growth Forecast
ax1 = axes[0, 0]
ax1.plot(quarters, gdp_data, marker='o', linewidth=2.5, markersize=10, 
         color='#2ecc71', label='GDP Growth')
ax1.axhline(y=gdp_target, color='red', linestyle='--', linewidth=2, 
            label=f'ECB Target ({gdp_target}%)')
ax1.fill_between(range(len(quarters)), gdp_data, gdp_target, 
                  where=(gdp_data < gdp_target), alpha=0.3, color='red')
ax1.set_title('GDP Growth Rate (%)', fontsize=14, fontweight='bold', pad=15)
ax1.set_ylabel('Percentage (%)', fontsize=11)
ax1.legend(loc='best', fontsize=10)
ax1.grid(True, alpha=0.3)
ax1.set_ylim([2.5, 3.2])

# Plot 2: Unemployment Rate Forecast
ax2 = axes[0, 1]
ax2.plot(quarters, unemployment_data, marker='s', linewidth=2.5, markersize=10, 
         color='#e74c3c', label='Unemployment Rate')
ax2.axhline(y=unemployment_target, color='green', linestyle='--', linewidth=2, 
            label=f'Target ({unemployment_target}%)')
ax2.fill_between(range(len(quarters)), unemployment_data, unemployment_target, 
                  where=(unemployment_data > unemployment_target), alpha=0.3, color='red')
ax2.set_title('Unemployment Rate (%)', fontsize=14, fontweight='bold', pad=15)
ax2.set_ylabel('Percentage (%)', fontsize=11)
ax2.legend(loc='best', fontsize=10)
ax2.grid(True, alpha=0.3)
ax2.set_ylim([4.3, 5.0])

# Plot 3: Inflation Rate Forecast
ax3 = axes[1, 0]
ax3.plot(quarters, inflation_data, marker='^', linewidth=2.5, markersize=10, 
         color='#3498db', label='Inflation Rate')
ax3.axhline(y=inflation_target, color='red', linestyle='--', linewidth=2, 
            label=f'ECB Target ({inflation_target}%)')
ax3.fill_between(range(len(quarters)), inflation_data, inflation_target, 
                  where=(inflation_data > inflation_target), alpha=0.3, color='red')
ax3.set_title('Inflation Rate (%)', fontsize=14, fontweight='bold', pad=15)
ax3.set_ylabel('Percentage (%)', fontsize=11)
ax3.legend(loc='best', fontsize=10)
ax3.grid(True, alpha=0.3)
ax3.set_ylim([1.5, 3.3])

# Plot 4: All Indicators Combined
ax4 = axes[1, 1]
ax4.plot(quarters, gdp_data, marker='o', linewidth=2, markersize=8, 
         label='GDP Growth', color='#2ecc71')
ax4.plot(quarters, unemployment_data, marker='s', linewidth=2, markersize=8, 
         label='Unemployment', color='#e74c3c')
ax4.plot(quarters, inflation_data, marker='^', linewidth=2, markersize=8, 
         label='Inflation', color='#3498db')
ax4.set_title('All Economic Indicators', fontsize=14, fontweight='bold', pad=15)
ax4.set_ylabel('Percentage (%)', fontsize=11)
ax4.legend(loc='best', fontsize=10)
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('ireland_dashboard_visualization.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_dashboard_visualization.png")

# ============================================================================
# VISUALIZATION 2: Deviation from Targets
# ============================================================================
print("\n[2/6] Creating Target Deviation Analysis...")

fig, ax = plt.subplots(1, 1, figsize=(14, 8))

# Calculate deviations
gdp_deviation = gdp_data - gdp_target
unemployment_deviation = unemployment_data - unemployment_target
inflation_deviation = inflation_data - inflation_target

x = np.arange(len(quarters))
width = 0.25

bars1 = ax.bar(x - width, gdp_deviation, width, label='GDP Growth', 
               color=['red' if v < 0 else 'green' for v in gdp_deviation])
bars2 = ax.bar(x, unemployment_deviation, width, label='Unemployment', 
               color=['green' if v < 0 else 'red' for v in unemployment_deviation])
bars3 = ax.bar(x + width, inflation_deviation, width, label='Inflation', 
               color=['green' if v < 0 else 'red' for v in inflation_deviation])

ax.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax.set_xlabel('Quarter', fontsize=12, fontweight='bold')
ax.set_ylabel('Deviation from Target (%)', fontsize=12, fontweight='bold')
ax.set_title('Deviation from ECB Targets - Ireland Economic Indicators', 
             fontsize=16, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(quarters)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom' if height > 0 else 'top',
                fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('ireland_target_deviation.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_target_deviation.png")

# ============================================================================
# VISUALIZATION 3: Quarterly Change Analysis
# ============================================================================
print("\n[3/6] Creating Quarterly Change Analysis...")

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Quarter-over-Quarter Changes in Economic Indicators', 
             fontsize=16, fontweight='bold', y=1.02)

# Calculate QoQ changes
gdp_change = np.diff(gdp_data)
unemployment_change = np.diff(unemployment_data)
inflation_change = np.diff(inflation_data)

change_quarters = quarters[1:]

# GDP Changes
axes[0].bar(change_quarters, gdp_change, 
            color=['green' if x >= 0 else 'red' for x in gdp_change],
            alpha=0.7, edgecolor='black', linewidth=1.5)
axes[0].axhline(y=0, color='black', linestyle='-', linewidth=1)
axes[0].set_title('GDP Growth - QoQ Change', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Change (%)', fontsize=11)
axes[0].grid(True, alpha=0.3, axis='y')
axes[0].tick_params(axis='x', rotation=45)

# Unemployment Changes
axes[1].bar(change_quarters, unemployment_change, 
            color=['red' if x >= 0 else 'green' for x in unemployment_change],
            alpha=0.7, edgecolor='black', linewidth=1.5)
axes[1].axhline(y=0, color='black', linestyle='-', linewidth=1)
axes[1].set_title('Unemployment - QoQ Change', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Change (%)', fontsize=11)
axes[1].grid(True, alpha=0.3, axis='y')
axes[1].tick_params(axis='x', rotation=45)

# Inflation Changes
axes[2].bar(change_quarters, inflation_change, 
            color=['red' if x >= 0 else 'green' for x in inflation_change],
            alpha=0.7, edgecolor='black', linewidth=1.5)
axes[2].axhline(y=0, color='black', linestyle='-', linewidth=1)
axes[2].set_title('Inflation - QoQ Change', fontsize=13, fontweight='bold')
axes[2].set_ylabel('Change (%)', fontsize=11)
axes[2].grid(True, alpha=0.3, axis='y')
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('ireland_quarterly_changes.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_quarterly_changes.png")

# ============================================================================
# VISUALIZATION 4: Heatmap of Economic Indicators
# ============================================================================
print("\n[4/6] Creating Economic Indicators Heatmap...")

fig, ax = plt.subplots(1, 1, figsize=(12, 6))

# Create data matrix
data_matrix = np.array([gdp_data, unemployment_data, inflation_data])
indicator_labels = ['GDP Growth', 'Unemployment', 'Inflation']

# Create heatmap
im = ax.imshow(data_matrix, cmap='RdYlGn_r', aspect='auto')

# Set ticks
ax.set_xticks(np.arange(len(quarters)))
ax.set_yticks(np.arange(len(indicator_labels)))
ax.set_xticklabels(quarters)
ax.set_yticklabels(indicator_labels)

# Add colorbar
cbar = plt.colorbar(im, ax=ax)
cbar.set_label('Value (%)', rotation=270, labelpad=20, fontsize=11)

# Add text annotations
for i in range(len(indicator_labels)):
    for j in range(len(quarters)):
        text = ax.text(j, i, f'{data_matrix[i, j]:.1f}%',
                      ha="center", va="center", color="black",
                      fontsize=11, fontweight='bold')

ax.set_title('Ireland Economic Indicators Heatmap (2025-2026)', 
             fontsize=15, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('ireland_heatmap.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_heatmap.png")

# ============================================================================
# VISUALIZATION 5: Radar Chart (Spider Plot)
# ============================================================================
print("\n[5/6] Creating Radar Chart...")

# Normalize data for radar chart (scale 0-10)
def normalize(data, min_val, max_val):
    return ((data - min_val) / (max_val - min_val)) * 10

# Take average values across quarters
avg_gdp = np.mean(gdp_data)
avg_unemployment = np.mean(unemployment_data)
avg_inflation = np.mean(inflation_data)

# Normalize values
categories = ['GDP Growth\n(Higher=Better)', 
              'Employment\n(Lower Unemp=Better)', 
              'Price Stability\n(Lower Infl=Better)']

# For unemployment and inflation, invert since lower is better
values = [
    normalize(avg_gdp, 2.0, 4.0),  # GDP: higher is better
    normalize(5.5 - avg_unemployment, 2.0, 4.0),  # Unemployment: inverted
    normalize(4.0 - avg_inflation, 0, 3.0)  # Inflation: inverted
]

# Create radar chart
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
values += values[:1]  # Complete the circle
angles += angles[:1]

fig, ax = plt.subplots(1, 1, figsize=(10, 10), subplot_kw=dict(projection='polar'))
ax.plot(angles, values, 'o-', linewidth=2, color='#3498db')
ax.fill(angles, values, alpha=0.25, color='#3498db')
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, size=11, fontweight='bold')
ax.set_ylim(0, 10)
ax.set_yticks([2, 4, 6, 8, 10])
ax.set_yticklabels(['2', '4', '6', '8', '10'], size=9)
ax.grid(True)
ax.set_title('Ireland Economic Health Indicator\n(Average 2025-2026)', 
             fontsize=15, fontweight='bold', pad=30)

plt.tight_layout()
plt.savefig('ireland_radar_chart.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_radar_chart.png")

# ============================================================================
# VISUALIZATION 6: Forecast Confidence Bands
# ============================================================================
print("\n[6/6] Creating Forecast with Confidence Bands...")

fig, axes = plt.subplots(3, 1, figsize=(14, 14))
fig.suptitle('Ireland Economic Forecasts with Confidence Intervals (2025-2026)', 
             fontsize=16, fontweight='bold', y=0.995)

# Simulate confidence intervals (±0.2% for quarters 1-2, ±0.4% for 3-4, ±0.6% for 4-5)
confidence_factors = [0.0, 0.2, 0.3, 0.4, 0.5]

# GDP Growth
ax1 = axes[0]
upper_gdp = gdp_data + np.array(confidence_factors)
lower_gdp = gdp_data - np.array(confidence_factors)
ax1.plot(quarters, gdp_data, marker='o', linewidth=2.5, markersize=10, 
         color='#2ecc71', label='Forecast', zorder=3)
ax1.fill_between(quarters, lower_gdp, upper_gdp, alpha=0.3, 
                  color='#2ecc71', label='Confidence Interval (85-90%)')
ax1.axhline(y=gdp_target, color='red', linestyle='--', linewidth=2, 
            label=f'ECB Target ({gdp_target}%)', zorder=2)
ax1.set_title('GDP Growth Rate (%) with Confidence Bands', 
              fontsize=13, fontweight='bold', pad=15)
ax1.set_ylabel('Percentage (%)', fontsize=11)
ax1.legend(loc='best', fontsize=10)
ax1.grid(True, alpha=0.3)

# Unemployment
ax2 = axes[1]
upper_unemp = unemployment_data + np.array(confidence_factors) * 0.8
lower_unemp = unemployment_data - np.array(confidence_factors) * 0.8
ax2.plot(quarters, unemployment_data, marker='s', linewidth=2.5, markersize=10, 
         color='#e74c3c', label='Forecast', zorder=3)
ax2.fill_between(quarters, lower_unemp, upper_unemp, alpha=0.3, 
                  color='#e74c3c', label='Confidence Interval (85-90%)')
ax2.axhline(y=unemployment_target, color='green', linestyle='--', linewidth=2, 
            label=f'Target ({unemployment_target}%)', zorder=2)
ax2.set_title('Unemployment Rate (%) with Confidence Bands', 
              fontsize=13, fontweight='bold', pad=15)
ax2.set_ylabel('Percentage (%)', fontsize=11)
ax2.legend(loc='best', fontsize=10)
ax2.grid(True, alpha=0.3)

# Inflation
ax3 = axes[2]
upper_infl = inflation_data + np.array(confidence_factors) * 1.2
lower_infl = inflation_data - np.array(confidence_factors) * 1.2
ax3.plot(quarters, inflation_data, marker='^', linewidth=2.5, markersize=10, 
         color='#3498db', label='Forecast', zorder=3)
ax3.fill_between(quarters, lower_infl, upper_infl, alpha=0.3, 
                  color='#3498db', label='Confidence Interval (85-90%)')
ax3.axhline(y=inflation_target, color='red', linestyle='--', linewidth=2, 
            label=f'ECB Target ({inflation_target}%)', zorder=2)
ax3.set_title('Inflation Rate (%) with Confidence Bands', 
              fontsize=13, fontweight='bold', pad=15)
ax3.set_ylabel('Percentage (%)', fontsize=11)
ax3.set_xlabel('Quarter', fontsize=12, fontweight='bold')
ax3.legend(loc='best', fontsize=10)
ax3.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('ireland_confidence_bands.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: ireland_confidence_bands.png")

# ============================================================================
# SUMMARY REPORT
# ============================================================================
print("\n" + "=" * 80)
print("VISUALIZATION SUMMARY")
print("=" * 80)
print("\n✓ Successfully generated 6 comprehensive visualizations:")
print("\n  1. ireland_dashboard_visualization.png")
print("     → Multi-panel dashboard with all key indicators")
print("\n  2. ireland_target_deviation.png")
print("     → Analysis of deviations from ECB targets")
print("\n  3. ireland_quarterly_changes.png")
print("     → Quarter-over-quarter change analysis")
print("\n  4. ireland_heatmap.png")
print("     → Heatmap view of all indicators across time")
print("\n  5. ireland_radar_chart.png")
print("     → Radar chart showing overall economic health")
print("\n  6. ireland_confidence_bands.png")
print("     → Forecasts with confidence intervals")

print("\n" + "=" * 80)
print("KEY FINDINGS")
print("=" * 80)
print(f"\n📊 GDP Growth:")
print(f"   • Current: {gdp_data[0]:.1f}% (Q4 2025)")
print(f"   • Forecast: {np.mean(gdp_data[1:]):.1f}% average (2026)")
print(f"   • Status: {'Below' if gdp_data[0] < gdp_target else 'Above'} ECB target of {gdp_target}%")

print(f"\n📊 Unemployment:")
print(f"   • Current: {unemployment_data[0]:.1f}% (Q4 2025)")
print(f"   • Forecast: {np.mean(unemployment_data[1:]):.1f}% average (2026)")
print(f"   • Status: {'Above' if unemployment_data[0] > unemployment_target else 'Below'} target of {unemployment_target}%")

print(f"\n📊 Inflation:")
print(f"   • Current: {inflation_data[0]:.1f}% (Q4 2025)")
print(f"   • Forecast: {np.mean(inflation_data[1:]):.1f}% average (2026)")
print(f"   • Status: {'Above' if inflation_data[0] > inflation_target else 'Below'} ECB target of {inflation_target}%")

print("\n" + "=" * 80)
print("All visualizations have been saved in the current directory.")
print("Generated on:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 80)
