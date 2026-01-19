# Quick Start Guide: Ireland GDP and Inflation Analysis

## Overview

This guide provides a quick start to run the Ireland GDP and Inflation analysis for the period 2019-2025 (quarterly data).

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation (5 minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- pandas (data manipulation)
- numpy (numerical computations)
- matplotlib (visualization)
- seaborn (enhanced visualization)
- requests (API calls, optional)

### Step 2: Run with Synthetic Data

```bash
python ireland_gdp_inflation_analysis.py
```

This will:
1. Generate synthetic quarterly data (2019-2025)
2. Calculate summary statistics
3. Create visualizations (4 charts)
4. Export data to CSV and statistics to JSON
5. Save outputs in `output/` and `data/` directories

**Expected Output:**
```
======================================================================
Ireland GDP and Inflation Analysis (2019-2025, Quarterly)
======================================================================

Step 1: Loading data...
⚠ Generated SYNTHETIC data for demonstration. Replace with actual CSO/Eurostat data.

Step 2: Calculating statistics...
...
Step 3: Generating visualizations...
...
Step 4: Exporting data...
✓ Exported data to data/ireland_economic_data.csv
✓ Exported statistics to output/ireland_statistics.json
```

## Using Real Data

### Option A: Use Sample CSV Files (Recommended for Testing)

1. **Sample files are provided** in `data/` directory:
   - `sample_gdp_data.csv`
   - `sample_inflation_data.csv`

2. **Modify the script** to load from CSV:

   In `ireland_gdp_inflation_analysis.py`, replace the `main()` function data loading section:

   ```python
   # In main() function, replace:
   # data_handler.create_synthetic_data()
   
   # With:
   data_handler.load_data_from_csv(
       gdp_file='data/sample_gdp_data.csv',
       inflation_file='data/sample_inflation_data.csv'
   )
   ```

3. **Run the script**:
   ```bash
   python ireland_gdp_inflation_analysis.py
   ```

### Option B: Download from CSO Ireland (Recommended for Real Analysis)

1. **Download GDP Data**:
   - Visit: https://www.cso.ie/en/statistics/nationalaccounts/
   - Download latest "Quarterly National Accounts" Excel/CSV
   - Save as `data/ireland_gdp_quarterly.csv`
   - Format columns: `Date,GDP_Value,GDP_Growth_YoY,GDP_Growth_QoQ`

2. **Download CPI Data**:
   - Visit: https://www.cso.ie/en/statistics/prices/
   - Download latest "Consumer Price Index" Excel/CSV
   - Save as `data/ireland_cpi_quarterly.csv`
   - Format columns: `Date,CPI_Index,Inflation_YoY,Inflation_QoQ`

3. **Update script** to load your files:
   ```python
   data_handler.load_data_from_csv(
       gdp_file='data/ireland_gdp_quarterly.csv',
       inflation_file='data/ireland_cpi_quarterly.csv'
   )
   ```

### Option C: Use FRED API (Requires Free API Key)

1. **Get FRED API Key**:
   - Register at: https://fred.stlouisfed.org/docs/api/api_key.html
   - Get your free API key

2. **Install FRED API Client** (optional but recommended):
   ```bash
   pip install fredapi
   ```

3. **Update script** to use FRED:
   ```python
   FRED_API_KEY = "YOUR_FRED_API_KEY_HERE"
   data_handler.fetch_from_fred(api_key=FRED_API_KEY)
   ```

## Output Files

After running, you'll find:

### 1. Visualizations
- **File**: `output/ireland_gdp_inflation_charts.png`
- **Contains**: 4 charts
  - GDP Level over time
  - GDP Growth (YoY)
  - Inflation Rate (YoY)
  - GDP Growth vs Inflation scatter plot

### 2. Data Export
- **File**: `data/ireland_economic_data.csv`
- **Contains**: Merged quarterly GDP and inflation data

### 3. Statistics
- **File**: `output/ireland_statistics.json`
- **Contains**: Summary statistics including:
  - Mean and std of GDP growth and inflation
  - Total growth/inflation over period
  - Correlation between GDP growth and inflation

## Example Statistics Output

```json
{
  "period": "2019-2025",
  "gdp": {
    "mean_growth_yoy": 5.23,
    "std_growth_yoy": 8.45,
    "mean_growth_qoq": 1.31,
    "std_growth_qoq": 2.89,
    "latest_gdp": 660.0,
    "total_growth_pct": 88.57
  },
  "inflation": {
    "mean_inflation_yoy": 4.56,
    "std_inflation_yoy": 3.21,
    "mean_inflation_qoq": 0.58,
    "std_inflation_qoq": 0.52,
    "latest_cpi": 125.3,
    "total_inflation_pct": 19.15
  },
  "correlation": {
    "gdp_inflation_correlation": 0.234
  }
}
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "No data available for visualization"
**Solution**: Check that data files exist and are formatted correctly. Verify CSV column names match expected format.

### Issue: "FRED API error"
**Solution**: 
- Verify API key is correct
- Check internet connection
- Verify series IDs are correct for Ireland

### Issue: "Matplotlib style not found"
**Solution**: The script automatically falls back to alternative styles. If issues persist, update matplotlib:
```bash
pip install --upgrade matplotlib
```

## Next Steps

1. **Read the full README.md** for detailed methodology and citations
2. **Check data_retrieval_guide.md** for comprehensive data source instructions
3. **Customize the script** for your specific analysis needs
4. **Verify results** against official CSO Ireland or Eurostat sources

## Data Sources (Quick Reference)

- **CSO Ireland**: https://www.cso.ie/en/statistics/
- **Eurostat**: https://ec.europa.eu/eurostat
- **FRED**: https://fred.stlouisfed.org/
- **IMF WEO**: https://www.imf.org/en/Publications/WEO/weo-database

---

**Note**: The synthetic data provided is for demonstration only. Always use official sources for research or policy purposes.

