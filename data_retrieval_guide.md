# Data Retrieval Guide for Ireland GDP and Inflation Analysis

This guide provides step-by-step instructions for obtaining real quarterly data for Ireland (2019-2025) from official sources.

## Method 1: CSO Ireland (Central Statistics Office) - RECOMMENDED

### GDP Data

1. **Navigate to CSO Ireland National Accounts**:
   - URL: https://www.cso.ie/en/statistics/nationalaccounts/

2. **Select "Quarterly National Accounts"**:
   - Look for "QNQ" (Quarterly National Accounts) releases
   - Latest release typically available under "Publications"

3. **Download Options**:
   - **Excel/CSV Format**: Download the latest QNQ Excel file
   - **CSO StatBank**: Use interactive data explorer
     - URL: https://data.cso.ie/
     - Search: "Quarterly National Accounts" or "QNQ"

4. **Required Variables**:
   - GDP at market prices (chain-linked, 2019 prices)
   - Quarterly growth rates (QoQ and YoY)
   - Time period: Q1 2019 to Q4 2025

5. **Data Format for Script**:
   ```
   Date,GDP_Value,GDP_Growth_YoY,GDP_Growth_QoQ
   2019-03-31,350000,5.2,1.3
   2019-06-30,355000,5.4,1.4
   ...
   ```
   - Date: End of quarter (YYYY-MM-DD)
   - GDP_Value: GDP in millions EUR (chain-linked)
   - GDP_Growth_YoY: Year-over-year growth (%)
   - GDP_Growth_QoQ: Quarter-over-quarter growth (%)

### Inflation (CPI) Data

1. **Navigate to CSO Ireland Prices**:
   - URL: https://www.cso.ie/en/statistics/prices/

2. **Select "Consumer Price Index"**:
   - Look for "CPI" releases
   - Quarterly CPI data available

3. **Download Options**:
   - **Excel/CSV Format**: Download latest CPI Excel file
   - **CSO StatBank**: Search "Consumer Price Index"

4. **Required Variables**:
   - CPI Index (base year, typically 2015=100 or 2019=100)
   - Quarterly inflation rates (QoQ and YoY)
   - Time period: Q1 2019 to Q4 2025

5. **Data Format for Script**:
   ```
   Date,CPI_Index,Inflation_YoY,Inflation_QoQ
   2019-03-31,105.2,1.8,0.5
   2019-06-30,105.7,1.9,0.5
   ...
   ```
   - Date: End of quarter (YYYY-MM-DD)
   - CPI_Index: CPI index value
   - Inflation_YoY: Year-over-year inflation (%)
   - Inflation_QoQ: Quarter-over-quarter inflation (%)

**Citation Format**:
- CSO Ireland, "Quarterly National Accounts - Quarter X Year", [URL], accessed [Date]
- CSO Ireland, "Consumer Price Index - Month Year", [URL], accessed [Date]

---

## Method 2: Eurostat (European Statistical Office)

### GDP Data

1. **Navigate to Eurostat Database**:
   - URL: https://ec.europa.eu/eurostat/data/database

2. **Search for GDP Data**:
   - Dataset code: `NAMQ_10_GDP` (GDP and main components)
   - Or navigate: Economy and finance → National accounts → Quarterly national accounts

3. **Select Variables**:
   - **Geographic area**: Ireland (IE)
   - **Indicator**: B1GQ (Gross domestic product at market prices)
   - **Unit**: Chain linked volumes, reference year 2019 (index 2019 = 100) or CLV10_MNAC
   - **Frequency**: Quarterly (Q)
   - **Time period**: 2019-Q1 to 2025-Q4

4. **Download Options**:
   - **CSV**: Click "Download" → CSV format
   - **Bulk Download**: Use bulk download facility
     - URL: https://ec.europa.eu/eurostat/data/bulkdownload
     - File: `namq_10_gdp.tsv.gz`

5. **Data Processing**:
   Eurostat data requires processing. Example Python code:
   ```python
   import pandas as pd
   
   # Read Eurostat TSV file
   df = pd.read_csv('namq_10_gdp.tsv', sep='\t', skiprows=1)
   
   # Filter for Ireland, GDP, chain-linked
   df_ie = df[df['s_adj,unit,na_item,geo\\time'].str.contains('SCA,CLV10_MNAC,B1GQ,IE', na=False)]
   
   # Reshape and format for script
   # (Additional processing needed based on Eurostat format)
   ```

### Inflation (HICP) Data

1. **Navigate to Eurostat HICP**:
   - Dataset code: `PRC_HICP_Q` (Harmonised Indices of Consumer Prices - quarterly)
   - Or navigate: Economy and finance → Prices → Harmonised indices of consumer prices

2. **Select Variables**:
   - **Geographic area**: Ireland (IE)
   - **Coicop**: CP00 (All-items HICP)
   - **Unit**: Index (2015 = 100) or rate of change
   - **Frequency**: Quarterly (Q)
   - **Time period**: 2019-Q1 to 2025-Q4

3. **Download Options**:
   - **CSV**: Download directly from interface
   - **Bulk Download**: `prc_hicp_q.tsv.gz`

**Citation Format**:
- Eurostat, "NAMQ_10_GDP - GDP and main components", European Commission, [URL], accessed [Date]
- Eurostat, "PRC_HICP_Q - Harmonised Indices of Consumer Prices", European Commission, [URL], accessed [Date]

---

## Method 3: FRED API (Federal Reserve Economic Data)

### Setup

1. **Get Free API Key**:
   - URL: https://fred.stlouisfed.org/docs/api/api_key.html
   - Register for a free account
   - Generate API key

2. **Install FRED API Client** (optional but recommended):
   ```bash
   pip install fredapi
   ```

### Ireland GDP Series

**Series ID**: `CLVMNACSCAB1GQIE17`
- Description: Real Gross Domestic Product for Ireland (Chain-linked, 2019 prices)
- Frequency: Quarterly
- Units: Millions of Euros

**Alternative Series**:
- `NAGDPRNSAXDCIEQ` - Nominal GDP (not chain-linked)

### Ireland CPI Series

**Series ID**: `CPHPLA01IEM659N`
- Description: Consumer Price Index: Total All Items for Ireland
- Frequency: Quarterly (indexed monthly, aggregate to quarterly)
- Units: Index (base year varies)

**Alternative Series**:
- Search FRED for "Ireland CPI" for additional series

### Using FRED API

**Option A: Using `fredapi` library**:
```python
from fredapi import Fred

fred = Fred(api_key='YOUR_API_KEY_HERE')

# Fetch GDP data
gdp_data = fred.get_series('CLVMNACSCAB1GQIE17', 
                           observation_start='2019-01-01',
                           observation_end='2025-12-31',
                           frequency='q')

# Fetch CPI data
cpi_data = fred.get_series('CPHPLA01IEM659N',
                           observation_start='2019-01-01',
                           observation_end='2025-12-31',
                           frequency='q')
```

**Option B: Using `requests` (as in script)**:
See `ireland_gdp_inflation_analysis.py` for implementation.

**Citation Format**:
- Federal Reserve Bank of St. Louis, FRED Economic Data, Series: CLVMNACSCAB1GQIE17, accessed [Date], https://fred.stlouisfed.org/series/CLVMNACSCAB1GQIE17

---

## Method 4: IMF World Economic Outlook (WEO) Database

### Access

1. **Navigate to IMF WEO Database**:
   - URL: https://www.imf.org/en/Publications/WEO/weo-database

2. **Select Data**:
   - **Country**: Ireland
   - **Subject**: GDP (Gross domestic product, constant prices) and Inflation (Inflation, average consumer prices)
   - **Units**: Percent change (for growth rates) or Index (for levels)
   - **Frequency**: Annual (convert to quarterly via interpolation if needed)

3. **Download**:
   - Download Excel or CSV format
   - Note: IMF WEO typically provides annual data, not quarterly

**Citation Format**:
- International Monetary Fund, World Economic Outlook Database, October 2024 (or latest), accessed [Date], https://www.imf.org/en/Publications/WEO/weo-database

---

## Data Quality and Verification

### Cross-Validation

Compare data across sources:
1. **CSO Ireland** (primary source for Ireland) vs. **Eurostat** (EU harmonized)
2. **FRED** (aggregated from international sources) vs. **CSO/Eurostat**

### Common Issues

1. **Base Year Differences**:
   - CSO: May use 2019 or 2020 as base year
   - Eurostat: Typically 2015 or 2019
   - FRED: Varies by series

2. **Chain-Linking**:
   - Ensure GDP data uses chain-linked volumes (not fixed base year)
   - Chain-linked GDP is standard for EU countries

3. **Data Revisions**:
   - CSO revises quarterly GDP data in subsequent releases
   - Use latest available release for most recent data

4. **Projections vs. Actuals**:
   - 2024-2025 data may be forecasts (IMF, ECB) rather than actuals
   - CSO actual data typically available ~60-90 days after quarter end

5. **Frequency Mismatch**:
   - Some sources provide monthly CPI; aggregate to quarterly
   - GDP is inherently quarterly; annual data requires disaggregation (not recommended)

---

## Recommended Workflow

1. **Primary Source**: Use CSO Ireland for most accurate Ireland-specific data
2. **Validation**: Cross-check with Eurostat for EU harmonization
3. **Backup**: Use FRED for quick access or historical series
4. **Documentation**: Always cite data sources with URLs and access dates

---

## Quick Reference: CSO Ireland Direct Links

- **Quarterly National Accounts**: https://www.cso.ie/en/releasesandpublications/er/qna/
- **Consumer Price Index**: https://www.cso.ie/en/releasesandpublications/er/cpi/
- **CSO StatBank** (Interactive Data): https://data.cso.ie/
- **CSO Data Dissemination**: https://www.cso.ie/en/aboutus/lgdp/copyrightandlicence/

---

**Last Updated**: 2025
**Data Sources Verified**: CSO Ireland, Eurostat, FRED, IMF WEO

