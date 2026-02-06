# Australian Social Housing Dashboard

An interactive Streamlit dashboard for exploring the Australian Productivity Commission's Report on Government Services 2026 - Housing Data.

## Features

The dashboard includes 8 interactive tabs:

### 📊 Overview
- National summary statistics
- Housing stock distribution by type
- Expenditure breakdown
- Key performance indicators

### 💰 Expenditure & Investment
- Government expenditure by jurisdiction and type
- Expenditure per dwelling analysis
- Capital vs. recurrent spending breakdown
- Investment efficiency metrics

### 🏠 Housing Stock Trends
- Historical dwelling numbers (2016-2025)
- Stock changes over time
- Distribution by housing type
- Jurisdictional comparisons

### ⏳ Waitlists & Access
- Current waitlist sizes
- Priority allocation analysis (greatest need)
- Waitlist-to-stock ratios
- Years to clear waitlist calculations
- Trend analysis over time

### 📏 Quality & Overcrowding
- Overcrowding rates by jurisdiction
- Trends in overcrowding (2021-2025)
- Quality metrics and improvements
- CNOS (Canadian National Occupancy Standard) analysis

### 😊 Satisfaction & Outcomes
- Tenant satisfaction levels
- Satisfaction trends over time
- Correlation with overcrowding and affordability
- Housing outcome metrics

### 🎯 Cross-Jurisdictional Comparison
- Detailed profiles for each jurisdiction
- Rankings across key metrics
- Comparison to national averages
- Historical performance tracking

### 🔍 Custom Analysis
- Multi-metric scatter plots
- Correlation analysis
- Time series comparisons
- Raw data explorer with CSV export

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure the data file is in the correct location:
```
/mnt/user-data/uploads/rogs-2026-partg-section18-housing-data-tables__1_.xlsx
```

## Usage

Run the dashboard:
```bash
streamlit run housing_dashboard.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## Data Source

Australian Productivity Commission - Report on Government Services 2026
Section 18: Housing Data Tables

## Navigation

Use the sidebar to navigate between different analysis tabs. Each tab provides:
- Interactive visualizations (charts, graphs, maps)
- Filters and selectors to customize views
- Data tables
- Key insights and analysis
- Export capabilities

## Key Metrics Tracked

- **Dwellings**: Total social housing stock
- **Expenditure**: Government investment (recurrent and capital)
- **Waitlists**: Households waiting for social housing
- **Overcrowding**: Percentage of overcrowded households
- **Satisfaction**: Tenant satisfaction rates
- **Affordability**: Rent as percentage of income
- **Priority Allocation**: Greatest need allocations

## Tips for Use

1. **Start with Overview**: Get familiar with national trends
2. **Use Filters**: Customize views by jurisdiction, housing type, or time period
3. **Compare Jurisdictions**: Use the comparison tab to benchmark performance
4. **Export Data**: Download processed data from the Custom Analysis tab
5. **Hover for Details**: Hover over charts for detailed values and context

## Technical Notes

- Data is cached for performance
- All monetary values in 2024-25 dollars
- Missing data shown as gaps in visualizations
- Percentages rounded to 1 decimal place

## Contact & Feedback

This dashboard was created to facilitate exploration of Australian social housing data.
For questions or issues, please refer to the original Productivity Commission reports.
