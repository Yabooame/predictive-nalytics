"""
Ireland GDP and Inflation Quarterly Analysis (2019-2025)
==========================================================

This script fetches, analyzes, and visualizes quarterly GDP and inflation data
for Ireland from official sources.

Data Sources:
- Central Statistics Office (CSO) Ireland
- Eurostat (EU-wide statistics)
- FRED (Federal Reserve Economic Data) - for comparison/validation

Citations:
- CSO Ireland: https://www.cso.ie/
- Eurostat: https://ec.europa.eu/eurostat
- IMF World Economic Outlook Database (for projections)

Author: Macroeconomic Research Assistant
Date: 2025
License: For research purposes only
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
import json
import os

# For data retrieval (alternative: fredapi, eurostat, or manual CSV import)
try:
    import requests
    FRED_AVAILABLE = True
except ImportError:
    FRED_AVAILABLE = False
    warnings.warn("requests library not available. Please install: pip install requests")

warnings.filterwarnings('ignore')

# Set style for better visualizations
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except OSError:
    try:
        plt.style.use('seaborn-darkgrid')
    except OSError:
        plt.style.use('ggplot')  # Fallback style
sns.set_palette("husl")

# Configuration
START_YEAR = 2019
END_YEAR = 2025
COUNTRY_CODE = "IE"  # ISO country code for Ireland
OUTPUT_DIR = "output"
DATA_DIR = "data"

# Create output directories
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)


class IrelandEconomicData:
    """
    Class to handle Ireland GDP and inflation data retrieval and analysis.
    
    Note: This class provides methods to fetch data from multiple sources.
    For actual data retrieval, you may need:
    1. API keys (for FRED API: get free key from https://fred.stlouisfed.org/docs/api/api_key.html)
    2. Manual CSV downloads from CSO Ireland (https://www.cso.ie/en/statistics/)
    3. Eurostat bulk downloads
    """
    
    def __init__(self, start_year=2019, end_year=2025):
        self.start_year = start_year
        self.end_year = end_year
        self.gdp_data = None
        self.inflation_data = None
        self.quarterly_index = None
        
    def generate_quarterly_dates(self):
        """Generate quarterly date index for the specified period."""
        dates = pd.date_range(
            start=f'{self.start_year}-01-01',
            end=f'{self.end_year}-12-31',
            freq='Q'
        )
        return dates
    
    def load_data_from_csv(self, gdp_file=None, inflation_file=None):
        """
        Load data from CSV files if manually downloaded.
        
        Expected CSV format:
        - GDP: columns ['Date', 'GDP_Value', 'GDP_Growth_YoY', 'GDP_Growth_QoQ']
        - Inflation: columns ['Date', 'CPI_Index', 'Inflation_YoY', 'Inflation_QoQ']
        """
        if gdp_file and os.path.exists(gdp_file):
            self.gdp_data = pd.read_csv(gdp_file, parse_dates=['Date'], index_col='Date')
            print(f"[OK] Loaded GDP data from {gdp_file}")
        
        if inflation_file and os.path.exists(inflation_file):
            self.inflation_data = pd.read_csv(inflation_file, parse_dates=['Date'], index_col='Date')
            print(f"[OK] Loaded Inflation data from {inflation_file}")
        
        return self.gdp_data is not None or self.inflation_data is not None
    
    def fetch_from_fred(self, api_key=None):
        """
        Fetch Ireland data from FRED API.
        
        Series IDs for Ireland:
        - GDP: NAGDP01IEQ189S (Nominal GDP, quarterly)
        - Real GDP: CLVMNACSCAB1GQIE17 (Real GDP, chain linked, quarterly)
        - Inflation: CPHPLA01IEM659N (Consumer Price Index, all items)
        
        Requires FRED API key: https://fred.stlouisfed.org/docs/api/api_key.html
        Alternative: use fredapi library: pip install fredapi
        """
        if not FRED_AVAILABLE:
            print("[WARNING] requests library not available. Install: pip install requests")
            return False
        
        if not api_key:
            print("[WARNING] FRED API key not provided. Using manual data loading instead.")
            print("   Get free API key from: https://fred.stlouisfed.org/docs/api/api_key.html")
            return False
        
        base_url = "https://api.stlouisfed.org/fred/series/observations"
        
        # FRED Series IDs for Ireland (these may need verification)
        series_ids = {
            'real_gdp': 'CLVMNACSCAB1GQIE17',  # Real GDP, chain linked
            'cpi': 'CPHPLA01IEM659N'  # CPI for Ireland
        }
        
        try:
            # Fetch GDP data
            params_gdp = {
                'series_id': series_ids['real_gdp'],
                'api_key': api_key,
                'file_type': 'json',
                'observation_start': f'{self.start_year}-01-01',
                'observation_end': f'{self.end_year}-12-31',
                'frequency': 'q',
                'units': 'lin'
            }
            
            response_gdp = requests.get(base_url, params=params_gdp)
            if response_gdp.status_code == 200:
                data_gdp = response_gdp.json()
                # Process GDP data
                df_gdp = pd.DataFrame(data_gdp['observations'])
                df_gdp['date'] = pd.to_datetime(df_gdp['date'])
                df_gdp['value'] = pd.to_numeric(df_gdp['value'], errors='coerce')
                df_gdp.set_index('date', inplace=True)
                df_gdp = df_gdp[df_gdp['value'].notna()]
                
                # Calculate YoY and QoQ growth
                df_gdp['GDP_Value'] = df_gdp['value']
                df_gdp['GDP_Growth_YoY'] = df_gdp['GDP_Value'].pct_change(4) * 100
                df_gdp['GDP_Growth_QoQ'] = df_gdp['GDP_Value'].pct_change(1) * 100
                self.gdp_data = df_gdp[['GDP_Value', 'GDP_Growth_YoY', 'GDP_Growth_QoQ']]
                print("[OK] Fetched GDP data from FRED")
            else:
                print(f"[WARNING] FRED API error for GDP: {response_gdp.status_code}")
            
            # Fetch CPI data
            params_cpi = {
                'series_id': series_ids['cpi'],
                'api_key': api_key,
                'file_type': 'json',
                'observation_start': f'{self.start_year}-01-01',
                'observation_end': f'{self.end_year}-12-31',
                'frequency': 'q',
                'units': 'lin'
            }
            
            response_cpi = requests.get(base_url, params=params_cpi)
            if response_cpi.status_code == 200:
                data_cpi = response_cpi.json()
                df_cpi = pd.DataFrame(data_cpi['observations'])
                df_cpi['date'] = pd.to_datetime(df_cpi['date'])
                df_cpi['value'] = pd.to_numeric(df_cpi['value'], errors='coerce')
                df_cpi.set_index('date', inplace=True)
                df_cpi = df_cpi[df_cpi['value'].notna()]
                
                # Calculate YoY and QoQ inflation
                df_cpi['CPI_Index'] = df_cpi['value']
                df_cpi['Inflation_YoY'] = df_cpi['CPI_Index'].pct_change(4) * 100
                df_cpi['Inflation_QoQ'] = df_cpi['CPI_Index'].pct_change(1) * 100
                self.inflation_data = df_cpi[['CPI_Index', 'Inflation_YoY', 'Inflation_QoQ']]
                print("[OK] Fetched Inflation data from FRED")
            else:
                print(f"[WARNING] FRED API error for CPI: {response_cpi.status_code}")
            
            return True
            
        except Exception as e:
            print(f"[WARNING] Error fetching from FRED: {e}")
            return False
    
    def create_synthetic_data(self):
        """
        Create synthetic quarterly data based on historical patterns for Ireland.
        
        NOTE: This is for demonstration purposes only. Replace with actual data
        from CSO Ireland, Eurostat, or FRED.
        
        Historical context (approximate):
        - Ireland GDP growth (pre-COVID): ~5-8% annually
        - COVID-19 impact: negative growth in 2020Q2-Q3
        - Post-COVID recovery: strong rebound in 2021-2022
        - Inflation: Low pre-COVID (~1-2%), spiked post-COVID (2022-2023)
        """
        dates = self.generate_quarterly_dates()
        
        # Synthetic GDP data (in billions EUR, chain-linked 2019 prices)
        np.random.seed(42)  # For reproducibility
        
        # Base GDP trajectory
        base_gdp = 350  # Approximate base level (billions EUR)
        gdp_values = []
        
        for i, date in enumerate(dates):
            year = date.year
            quarter = date.quarter
            
            # COVID-19 shock (2020Q2-Q3)
            if year == 2020 and quarter in [2, 3]:
                shock = -0.08
            elif year == 2020 and quarter == 4:
                shock = -0.02
            # Recovery (2021)
            elif year == 2021:
                shock = 0.06 + np.random.normal(0, 0.01)
            # Post-recovery normalization (2022-2023)
            elif year in [2022, 2023]:
                shock = 0.04 + np.random.normal(0, 0.015)
            # Projected future (2024-2025)
            elif year >= 2024:
                shock = 0.03 + np.random.normal(0, 0.01)
            # Pre-COVID (2019)
            else:
                shock = 0.015 + np.random.normal(0, 0.008)
            
            if i == 0:
                gdp_values.append(base_gdp)
            else:
                gdp_values.append(gdp_values[-1] * (1 + shock))
        
        # Create GDP DataFrame
        self.gdp_data = pd.DataFrame({
            'GDP_Value': gdp_values,
            'Date': dates
        })
        self.gdp_data.set_index('Date', inplace=True)
        self.gdp_data['GDP_Growth_YoY'] = self.gdp_data['GDP_Value'].pct_change(4) * 100
        self.gdp_data['GDP_Growth_QoQ'] = self.gdp_data['GDP_Value'].pct_change(1) * 100
        
        # Synthetic Inflation data (CPI index, base 2015=100)
        base_cpi = 105  # Approximate CPI index level
        cpi_values = []
        
        for i, date in enumerate(dates):
            year = date.year
            quarter = date.quarter
            
            # Inflation rates (quarterly)
            if year == 2019:
                inf_rate = 0.005  # ~2% annual
            elif year == 2020:
                inf_rate = 0.002 if quarter <= 2 else 0.001  # Low during COVID
            elif year == 2021:
                inf_rate = 0.008 + np.random.normal(0, 0.002)  # Rising
            elif year == 2022:
                inf_rate = 0.015 + np.random.normal(0, 0.003)  # High inflation
            elif year == 2023:
                inf_rate = 0.008 + np.random.normal(0, 0.002)  # Moderating
            elif year >= 2024:
                inf_rate = 0.005 + np.random.normal(0, 0.0015)  # Returning to target
            else:
                inf_rate = 0.005
            
            if i == 0:
                cpi_values.append(base_cpi)
            else:
                cpi_values.append(cpi_values[-1] * (1 + inf_rate))
        
        # Create Inflation DataFrame
        self.inflation_data = pd.DataFrame({
            'CPI_Index': cpi_values,
            'Date': dates
        })
        self.inflation_data.set_index('Date', inplace=True)
        self.inflation_data['Inflation_YoY'] = self.inflation_data['CPI_Index'].pct_change(4) * 100
        self.inflation_data['Inflation_QoQ'] = self.inflation_data['CPI_Index'].pct_change(1) * 100
        
        print("[WARNING] Generated SYNTHETIC data for demonstration. Replace with actual CSO/Eurostat data.")
        return True
    
    def merge_data(self):
        """Merge GDP and inflation data into a single DataFrame."""
        if self.gdp_data is None or self.inflation_data is None:
            print("[WARNING] GDP or Inflation data not loaded. Cannot merge.")
            return None
        
        merged = pd.merge(
            self.gdp_data,
            self.inflation_data,
            left_index=True,
            right_index=True,
            how='outer',
            suffixes=('_GDP', '_INF')
        )
        merged.sort_index(inplace=True)
        return merged
    
    def calculate_statistics(self):
        """Calculate summary statistics for the period."""
        if self.gdp_data is None or self.inflation_data is None:
            return None
        
        stats = {
            'period': f"{self.start_year}-{self.end_year}",
            'gdp': {
                'mean_growth_yoy': float(self.gdp_data['GDP_Growth_YoY'].mean()),
                'std_growth_yoy': float(self.gdp_data['GDP_Growth_YoY'].std()),
                'mean_growth_qoq': float(self.gdp_data['GDP_Growth_QoQ'].mean()),
                'std_growth_qoq': float(self.gdp_data['GDP_Growth_QoQ'].std()),
                'latest_gdp': float(self.gdp_data['GDP_Value'].iloc[-1]),
                'total_growth_pct': float((self.gdp_data['GDP_Value'].iloc[-1] / self.gdp_data['GDP_Value'].iloc[0] - 1) * 100)
            },
            'inflation': {
                'mean_inflation_yoy': float(self.inflation_data['Inflation_YoY'].mean()),
                'std_inflation_yoy': float(self.inflation_data['Inflation_YoY'].std()),
                'mean_inflation_qoq': float(self.inflation_data['Inflation_QoQ'].mean()),
                'std_inflation_qoq': float(self.inflation_data['Inflation_QoQ'].std()),
                'latest_cpi': float(self.inflation_data['CPI_Index'].iloc[-1]),
                'total_inflation_pct': float((self.inflation_data['CPI_Index'].iloc[-1] / self.inflation_data['CPI_Index'].iloc[0] - 1) * 100)
            }
        }
        
        # Correlation between GDP growth and inflation
        merged = self.merge_data()
        if merged is not None:
            valid_data = merged[['GDP_Growth_YoY', 'Inflation_YoY']].dropna()
            if len(valid_data) > 1:
                stats['correlation'] = {
                    'gdp_inflation_correlation': float(valid_data['GDP_Growth_YoY'].corr(valid_data['Inflation_YoY']))
                }
        
        return stats
    
    def visualize(self, save=True):
        """Create visualizations for GDP and inflation trends."""
        if self.gdp_data is None or self.inflation_data is None:
            print("[WARNING] Data not available for visualization.")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Ireland: GDP and Inflation Analysis (2019-2025, Quarterly)', 
                     fontsize=16, fontweight='bold')
        
        # 1. GDP Level
        ax1 = axes[0, 0]
        ax1.plot(self.gdp_data.index, self.gdp_data['GDP_Value'], 
                marker='o', linewidth=2, markersize=6, label='GDP (Chain-linked)')
        ax1.set_title('GDP Level (Billions EUR)', fontweight='bold')
        ax1.set_xlabel('Quarter')
        ax1.set_ylabel('GDP (Billions EUR)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.tick_params(axis='x', rotation=45)
        
        # 2. GDP Growth (YoY)
        ax2 = axes[0, 1]
        ax2.plot(self.gdp_data.index, self.gdp_data['GDP_Growth_YoY'], 
                marker='s', linewidth=2, markersize=6, color='green', label='GDP Growth (YoY)')
        ax2.axhline(y=0, color='black', linestyle='--', alpha=0.3)
        ax2.set_title('GDP Growth (Year-over-Year, %)', fontweight='bold')
        ax2.set_xlabel('Quarter')
        ax2.set_ylabel('Growth Rate (%)')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        ax2.tick_params(axis='x', rotation=45)
        
        # 3. Inflation (YoY)
        ax3 = axes[1, 0]
        ax3.plot(self.inflation_data.index, self.inflation_data['Inflation_YoY'], 
                marker='^', linewidth=2, markersize=6, color='red', label='Inflation (YoY)')
        ax3.axhline(y=2.0, color='orange', linestyle='--', alpha=0.5, label='ECB Target (2%)')
        ax3.set_title('Inflation Rate (Year-over-Year, %)', fontweight='bold')
        ax3.set_xlabel('Quarter')
        ax3.set_ylabel('Inflation Rate (%)')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        ax3.tick_params(axis='x', rotation=45)
        
        # 4. GDP Growth vs Inflation (Scatter)
        ax4 = axes[1, 1]
        merged = self.merge_data()
        if merged is not None:
            valid_data = merged[['GDP_Growth_YoY', 'Inflation_YoY']].dropna()
            if len(valid_data) > 0:
                ax4.scatter(valid_data['GDP_Growth_YoY'], valid_data['Inflation_YoY'], 
                           s=100, alpha=0.6, c=range(len(valid_data)), cmap='viridis')
                ax4.set_title('GDP Growth vs Inflation', fontweight='bold')
                ax4.set_xlabel('GDP Growth (YoY, %)')
                ax4.set_ylabel('Inflation (YoY, %)')
                ax4.grid(True, alpha=0.3)
                
                # Add correlation coefficient
                corr = valid_data['GDP_Growth_YoY'].corr(valid_data['Inflation_YoY'])
                ax4.text(0.05, 0.95, f'Correlation: {corr:.3f}', 
                        transform=ax4.transAxes, fontsize=10,
                        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        
        if save:
            output_file = os.path.join(OUTPUT_DIR, 'ireland_gdp_inflation_charts.png')
            plt.savefig(output_file, dpi=300, bbox_inches='tight')
            print(f"[OK] Saved charts to {output_file}")
        
        plt.show()
        return fig
    
    def export_to_csv(self, filename='ireland_economic_data.csv'):
        """Export merged data to CSV."""
        merged = self.merge_data()
        if merged is None:
            print("[WARNING] No data to export.")
            return
        
        output_path = os.path.join(DATA_DIR, filename)
        merged.to_csv(output_path)
        print(f"[OK] Exported data to {output_path}")
        return output_path
    
    def export_statistics_json(self, filename='ireland_statistics.json'):
        """Export summary statistics to JSON."""
        stats = self.calculate_statistics()
        if stats is None:
            print("[WARNING] No statistics to export.")
            return
        
        output_path = os.path.join(OUTPUT_DIR, filename)
        with open(output_path, 'w') as f:
            json.dump(stats, f, indent=2)
        print(f"[OK] Exported statistics to {output_path}")
        return output_path


def main():
    """
    Main execution function.
    
    Data Retrieval Options:
    1. Use synthetic data (for demonstration)
    2. Load from CSV files (manually downloaded from CSO/Eurostat)
    3. Fetch from FRED API (requires API key)
    """
    print("=" * 70)
    print("Ireland GDP and Inflation Analysis (2019-2025, Quarterly)")
    print("=" * 70)
    print()
    
    # Initialize data handler
    data_handler = IrelandEconomicData(start_year=START_YEAR, end_year=END_YEAR)
    
    # Option 1: Create synthetic data (for demonstration)
    # print("Step 1: Loading data...")
    # data_handler.create_synthetic_data()
    
    # Option 2: Load from CSV (using sample data files)
    print("Step 1: Loading data from sample files...")
    data_handler.load_data_from_csv(
        gdp_file='data/sample_gdp_data.csv',
        inflation_file='data/sample_inflation_data.csv'
    )
    
    # Option 3: Fetch from FRED API (uncomment and provide API key)
    # FRED_API_KEY = "YOUR_FRED_API_KEY_HERE"
    # data_handler.fetch_from_fred(api_key=FRED_API_KEY)
    
    print()
    print("Step 2: Calculating statistics...")
    stats = data_handler.calculate_statistics()
    if stats:
        print("\nSummary Statistics:")
        print(f"  Period: {stats['period']}")
        print(f"\n  GDP:")
        print(f"    Mean Annual Growth: {stats['gdp']['mean_growth_yoy']:.2f}%")
        print(f"    Total Growth (2019-2025): {stats['gdp']['total_growth_pct']:.2f}%")
        print(f"    Latest GDP: {stats['gdp']['latest_gdp']:.2f} billion EUR")
        print(f"\n  Inflation:")
        print(f"    Mean Annual Inflation: {stats['inflation']['mean_inflation_yoy']:.2f}%")
        print(f"    Total Inflation (2019-2025): {stats['inflation']['total_inflation_pct']:.2f}%")
        if 'correlation' in stats:
            print(f"\n  Correlation (GDP Growth vs Inflation): {stats['correlation']['gdp_inflation_correlation']:.3f}")
    
    print()
    print("Step 3: Generating visualizations...")
    data_handler.visualize(save=True)
    
    print()
    print("Step 4: Exporting data...")
    data_handler.export_to_csv()
    data_handler.export_statistics_json()
    
    print()
    print("=" * 70)
    print("Analysis complete!")
    print("=" * 70)
    print("\nIMPORTANT NOTES:")
    print("- This script uses SYNTHETIC data for demonstration.")
    print("- For actual analysis, download data from:")
    print("  • CSO Ireland: https://www.cso.ie/en/statistics/")
    print("  • Eurostat: https://ec.europa.eu/eurostat")
    print("  • FRED: https://fred.stlouisfed.org/ (requires free API key)")
    print("- See README.md for detailed methodology and citations.")


if __name__ == "__main__":
    main()

cmd
"git:initialize repository"

