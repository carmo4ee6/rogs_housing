# Quick Start Guide - Housing Dashboard

## Installation & Setup (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Data File
Make sure the Excel file is located at:
```
/mnt/user-data/uploads/rogs-2026-partg-section18-housing-data-tables__1_.xlsx
```

### Step 3: Launch Dashboard
```bash
streamlit run housing_dashboard.py
```

Your browser will automatically open to `http://localhost:8501`

---

## Dashboard Tour (First-Time Users)

### Tab 1: 📊 Overview
**What you'll see:** National summary with key metrics
**Best for:** Getting a quick snapshot of the entire social housing system

**Try this:**
- Look at the housing stock pie chart to see the dominance of public housing
- Note the waitlist-to-stock ratio to understand demand pressure

### Tab 2: 💰 Expenditure & Investment
**What you'll see:** Where government money is going
**Best for:** Understanding investment patterns and efficiency

**Try this:**
- Toggle between "Net Recurrent", "Capital", or "Both" expenditure types
- Check the "Expenditure per Dwelling" chart to see cost efficiency variations
- Compare NT's high per-dwelling costs (remote area challenges) vs other states

### Tab 3: 🏠 Housing Stock Trends
**What you'll see:** How housing supply has changed over time
**Best for:** Identifying growth or decline patterns

**Try this:**
- Select "Public housing" and compare NSW vs Victoria trends
- Look at the "Stock Change Analysis" to see which states are declining
- Notice community housing growth vs public housing decline

### Tab 4: ⏳ Waitlists & Access
**What you'll see:** Demand for social housing
**Best for:** Understanding access challenges

**Try this:**
- Check Victoria's waitlist (56,230 households!)
- Compare "Years to Clear Waitlist" - some jurisdictions would take decades!
- Look at "Greatest Need" allocation percentages (Qld: 100%, WA: 70%)

### Tab 5: 📏 Quality & Overcrowding
**What you'll see:** Housing quality metrics
**Best for:** Understanding living conditions

**Try this:**
- Compare NT (8.8% overcrowding) vs SA (2.5%)
- Watch the trend lines - is overcrowding improving?
- Notice the gap between best and worst performing states

### Tab 6: 😊 Satisfaction & Outcomes
**What you'll see:** What tenants think about their housing
**Best for:** Understanding tenant experience

**Try this:**
- Look at satisfaction vs overcrowding scatter plot
- Compare Qld (75.6% satisfied) vs NSW (63.7%)
- Check if satisfaction is improving or declining over time

### Tab 7: 🎯 Cross-Jurisdictional Comparison
**What you'll see:** Deep dive into each state/territory
**Best for:** Detailed benchmarking

**Try this:**
- Select your state from the dropdown
- See how you rank against other jurisdictions
- Review historical trends for your location

### Tab 8: 🔍 Custom Analysis
**What you'll see:** Build your own charts
**Best for:** Exploring specific questions

**Try this:**
- **Multi-Metric Comparison:** Create scatter plots with any two variables
  - Example: Plot "Satisfaction %" vs "Overcrowding %" to see correlation
- **Correlation Analysis:** See which metrics move together
- **Time Series:** Compare multiple states on one chart
- **Data Explorer:** Download raw data as CSV

---

## Common Questions to Explore

### Policy & Performance
1. **Is social housing supply keeping up with demand?**
   → Housing Stock Trends + Waitlists tabs

2. **Which jurisdictions are most efficient with funding?**
   → Expenditure & Investment tab → "Expenditure per Dwelling"

3. **Are tenants satisfied with their housing?**
   → Satisfaction & Outcomes tab → Compare across states

4. **How severe is overcrowding?**
   → Quality & Overcrowding tab → National and state comparisons

### Research & Analysis
5. **Does higher spending lead to better satisfaction?**
   → Custom Analysis → Multi-Metric Comparison
   → Plot "Exp per Dwelling" (x-axis) vs "Satisfied %" (y-axis)

6. **Is there a trade-off between affordability and quality?**
   → Custom Analysis → Correlation Analysis
   → Look at relationships between metrics

7. **How has the pandemic affected social housing?**
   → Time Series Comparison → Select 2019-2025 period

8. **Which state has the biggest waitlist crisis?**
   → Waitlists tab → "Waitlist to Stock %" and "Years to Clear"

---

## Pro Tips

### Filters & Interactivity
- **Hover** over any chart for detailed values
- **Click legend items** to hide/show specific lines or bars
- **Use multi-select** boxes (hold Ctrl/Cmd) to compare multiple jurisdictions
- **Download charts** by clicking the camera icon in the top-right of plots

### Finding Insights
- Look for **outliers** - what makes NT or Tasmania different?
- Track **trends over time** - are things improving or declining?
- Compare **inputs vs outputs** - does spending correlate with satisfaction?
- Examine **equity** - are Indigenous housing programs adequately resourced?

### Export & Share
- **Download data** from Custom Analysis → Data Table Explorer
- **Take screenshots** of charts for reports
- **Note the date** - this is 2026 ROGS data (latest available)

---

## Example Analysis Workflow

**Question:** "Why does Victoria have such a long waitlist?"

1. **Tab: Overview** → Note Victoria has 56,230 on waitlist (second highest)
2. **Tab: Housing Stock** → Check Victoria's dwelling numbers vs other states
3. **Tab: Waitlists** → Calculate Victoria's "Years to Clear" (27+ years!)
4. **Tab: Expenditure** → Compare Victoria's capital investment
5. **Tab: Custom Analysis** → Plot dwelling growth vs waitlist growth
6. **Insight:** Victoria's allocations are very low (2,507 in 2024-25) despite high demand

---

## Troubleshooting

**Dashboard won't load?**
- Check that all dependencies are installed: `pip list`
- Verify the data file path is correct
- Try restarting: `Ctrl+C` then re-run `streamlit run housing_dashboard.py`

**Charts are empty?**
- Some jurisdictions have missing data (shown as ".." in source)
- This is normal - the dashboard handles gaps automatically

**Slow performance?**
- First load may take 10-20 seconds (data caching)
- Subsequent navigation should be fast
- Clear cache with `Ctrl+R` (refresh) if needed

---

## Next Steps

Once you're comfortable:
1. Export interesting data for further analysis
2. Create custom reports combining multiple tabs
3. Share findings with stakeholders
4. Monitor updates when new ROGS data is released

Enjoy exploring Australian social housing data! 🏘️
