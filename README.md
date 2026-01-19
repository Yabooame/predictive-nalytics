# Ireland GDP and Inflation Analysis (2019-2025, Quarterly)

## Overview

This repository contains a Python-based analysis framework for examining Ireland's Gross Domestic Product (GDP) and inflation trends from 2019 to 2025, with quarterly granularity.

## Data Sources and Citations

### Primary Data Sources (Recommended)

1. **Central Statistics Office (CSO) Ireland**
   - Website: https://www.cso.ie/en/statistics/
   - GDP Data: https://www.cso.ie/en/statistics/nationalaccounts/
   - CPI Data: https://www.cso.ie/en/statistics/prices/
   - Citation: CSO Ireland, Quarterly National Accounts and Consumer Price Index

2. **Eurostat (European Statistical Office)**
   - Website: https://ec.europa.eu/eurostat
   - GDP Data: NAMQ_10_GDP (GDP and main components)
   - CPI Data: PRC_HICP_Q (Harmonised Index of Consumer Prices)
   - Citation: Eurostat, European Commission

3. **FRED (Federal Reserve Economic Data)**
   - Website: https://fred.stlouisfed.org/
   - Ireland GDP Series: CLVMNACSCAB1GQIE17 (Real GDP, chain linked)
   - Ireland CPI Series: CPHPLA01IEM659N (Consumer Price Index)
   - Citation: Federal Reserve Bank of St. Louis

4. **IMF World Economic Outlook Database**
   - Website: https://www.imf.org/en/Publications/WEO/weo-database
   - Citation: IMF World Economic Outlook (WEO) Database, International Monetary Fund

5. **European Central Bank (ECB) Statistical Data Warehouse**
   - Website: https://sdw.ecb.europa.eu/
   - Citation: ECB Statistical Data Warehouse

### Academic and Research Sources

- **Central Bank of Ireland**: Economic and Financial Research Papers
- **Economic & Social Research Institute (ESRI)**: Quarterly Economic Commentary
- **NBER Working Papers**: Search for "Ireland GDP inflation" or related topics
- **Journal of the Statistical and Social Inquiry Society of Ireland**

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Optional: Install FRED API Client

For automated data retrieval from FRED:

```bash
pip install fredapi
```

Get a free FRED API key from: https://fred.stlouisfed.org/docs/api/api_key.html

## Usage

### Basic Execution (with synthetic data)

```bash
python ireland_gdp_inflation_analysis.py
```

This will generate synthetic data for demonstration purposes.

### Using Real Data

#### Option 1: Manual CSV Import

1. Download quarterly GDP data from CSO Ireland (https://www.cso.ie/en/statistics/nationalaccounts/)
2. Download quarterly CPI data from CSO Ireland (https://www.cso.ie/en/statistics/prices/)
3. Format CSV files with columns:
   - GDP CSV: `Date,GDP_Value,GDP_Growth_YoY,GDP_Growth_QoQ`
   - Inflation CSV: `Date,CPI_Index,Inflation_YoY,Inflation_QoQ`
4. Place files in the `data/` directory
5. Modify the script to use `load_data_from_csv()` method

#### Option 2: FRED API

1. Get a free FRED API key: https://fred.stlouisfed.org/docs/api/api_key.html
2. Set your API key in the script:
   ```python
   FRED_API_KEY = "YOUR_API_KEY_HERE"
   data_handler.fetch_from_fred(api_key=FRED_API_KEY)
   ```

#### Option 3: Eurostat Bulk Download

1. Visit https://ec.europa.eu/eurostat/data/bulkdownload
2. Download quarterly GDP (NAMQ_10_GDP) and HICP (PRC_HICP_Q) datasets
3. Process and format according to the script's expected structure

## Output

The script generates:

1. **Visualizations** (`output/ireland_gdp_inflation_charts.png`):
   - GDP level over time
   - GDP growth (YoY)
   - Inflation rate (YoY)
   - Scatter plot: GDP growth vs Inflation

2. **Data Export** (`data/ireland_economic_data.csv`):
   - Merged quarterly GDP and inflation data

3. **Statistics** (`output/ireland_statistics.json`):
   - Summary statistics (mean, std, total growth, etc.)
   - Correlation between GDP growth and inflation

## Methodology

### GDP Measurement

- **Definition**: Gross Domestic Product measures the total value of goods and services produced in Ireland over a quarter.
- **Measurement**: Chain-linked volume estimates (base year adjustment)
- **Components**: Consumption, Investment, Government Spending, Net Exports
- **Reference Framework**: European System of Accounts (ESA 2010)

**Citations**:
- European Commission (2013), "European System of Accounts - ESA 2010", Eurostat Methodologies and Working Papers
- CSO Ireland, "Quarterly National Accounts - Methodology"

### Inflation Measurement

- **Definition**: Consumer Price Index (CPI) measures the change in prices of a basket of goods and services purchased by households.
- **Measurement**: Harmonised Index of Consumer Prices (HICP) for EU comparability
- **Base Year**: Varies by series (typically 2015=100 or 2019=100)
- **Target**: ECB inflation target of 2% (symmetric, medium-term)

**Citations**:
- European Central Bank (2021), "ECB's monetary policy strategy"
- Eurostat, "HICP - Methodology and User Guide"

### Relationship Analysis

- **Phillips Curve**: Examines trade-off between inflation and unemployment (via GDP growth proxy)
- **Quantity Theory of Money**: MV = PY framework
- **Demand-Pull vs Cost-Push**: Identifies drivers of inflation-GDP relationship

**Citations**:
- Phillips, A.W. (1958), "The relation between unemployment and the rate of change of money wage rates in the United Kingdom, 1861-1957", Economica
- Lucas, R.E. (1976), "Econometric policy evaluation: A critique", Carnegie-Rochester Conference Series

## Limitations and Caveats

1. **Data Availability**: 
   - 2024-2025 data may be projections or estimates (not finalized)
   - CSO Ireland typically releases quarterly data with a lag of ~60-90 days

2. **COVID-19 Impact**:
   - 2020Q2-Q3 shows unprecedented volatility
   - Standard economic models may not fully capture pandemic effects

3. **Data Quality**:
   - Synthetic data provided for demonstration is NOT real data
   - Always verify against official CSO/Eurostat sources

4. **Methodological Notes**:
   - GDP growth rates may be revised in subsequent releases
   - Inflation measures may vary by basket composition
   - Chain-linked GDP requires careful interpretation of growth rates

5. **Currency**:
   - GDP values typically in EUR (millions or billions)
   - CPI is an index (not currency-denominated)

## Reproducibility

- **Seed**: NumPy random seed set to 42 for synthetic data reproducibility
- **Data Provenance**: All data should be sourced from official sources with citation
- **Version Control**: Script versioning recommended for replicability

## Additional Resources

### Ireland-Specific Economic Research

1. **Central Bank of Ireland**: 
   - Economic Letters and Research Papers
   - URL: https://www.centralbank.ie/publications/research

2. **ESRI (Economic & Social Research Institute)**:
   - Quarterly Economic Commentary
   - URL: https://www.esri.ie/publications/quarterly-economic-commentary

3. **Department of Finance, Ireland**:
   - Economic and Fiscal Outlook
   - URL: https://www.gov.ie/en/publication/economic-and-fiscal-outlook/

### International References

1. **IMF Country Reports for Ireland**:
   - URL: https://www.imf.org/en/Countries/IRL

2. **OECD Economic Surveys: Ireland**:
   - URL: https://www.oecd.org/economy/ireland-economic-snapshot/

## Contact and Support

For questions about:
- **Data sources**: Consult CSO Ireland or Eurostat directly
- **Methodology**: Refer to ESA 2010 manual or ECB publications
- **Script issues**: Review error messages and check data format compatibility

## License

This script is provided for research and educational purposes only. Users are responsible for ensuring compliance with data source terms of use.

## Version History

- **v1.0** (2025): Initial release with synthetic data generation and analysis framework

---

**Important**: Always verify results against official statistical sources before using for policy or research purposes.

