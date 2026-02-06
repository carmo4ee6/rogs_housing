import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Australian Social Housing Dashboard",
    page_icon="🏘️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
        border-radius: 0.25rem;
    }
</style>
""", unsafe_allow_html=True)

# File path - Update this to match your local setup
import os

# Option 1: Relative path (Excel file in project root)
FILE_PATH = os.path.join(os.path.dirname(__file__), 'rogs-2026-partg-section18-housing-data-tables (1).xlsx')

# Option 2: Use this if running in the cloud environment
if not os.path.exists(FILE_PATH):
    FILE_PATH = '/mnt/user-data/uploads/rogs-2026-partg-section18-housing-data-tables__1_.xlsx'

# Option 3: Uncomment to use absolute path on your computer
# FILE_PATH = r'C:\Users\YourName\Documents\housing-dashboard\data\rogs-2026-partg-section18-housing-data-tables__1_.xlsx'  # Windows
# FILE_PATH = '/Users/YourName/Documents/housing-dashboard/data/rogs-2026-partg-section18-housing-data-tables__1_.xlsx'  # Mac/Linux

# Caching functions for data loading
@st.cache_data
def load_excel_file():
    """Load the entire Excel file"""
    return pd.ExcelFile(FILE_PATH)

@st.cache_data
def get_sheet_names():
    """Get all sheet names"""
    xls = load_excel_file()
    return xls.sheet_names

@st.cache_data
def parse_expenditure_data():
    """Parse Table 18A.1 - Government expenditure"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.1', header=None)
    
    # Extract jurisdiction names from row 1
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
    
    data = []
    years = []
    current_year = None
    
    for idx, row in df.iterrows():
        if pd.notna(row[0]) and str(row[0]).startswith('20'):
            current_year = str(row[0])
            years.append(current_year)
    
    # Parse 2024-25 data (rows 4-8 for net recurrent)
    for housing_type_idx, housing_type in enumerate([
        'Public housing', 'SOMIH', 'Community housing', 
        'Indigenous community housing', 'All social housing'
    ]):
        row_idx = 4 + housing_type_idx
        for jur_idx, jur in enumerate(jurisdictions):
            col_idx = 12 + jur_idx
            try:
                value = df.iloc[row_idx, col_idx]
                if pd.notna(value) and value != 'na' and value != '..':
                    data.append({
                        'Year': '2024-25',
                        'Jurisdiction': jur,
                        'Housing Type': housing_type,
                        'Expenditure Type': 'Net Recurrent',
                        'Value': float(value)
                    })
            except:
                pass
    
    # Parse capital expenditure (rows 10-14)
    for housing_type_idx, housing_type in enumerate([
        'Public housing', 'SOMIH', 'Community housing', 
        'Indigenous community housing', 'All social housing'
    ]):
        row_idx = 10 + housing_type_idx
        for jur_idx, jur in enumerate(jurisdictions):
            col_idx = 12 + jur_idx
            try:
                value = df.iloc[row_idx, col_idx]
                if pd.notna(value) and value != 'na' and value != '..':
                    data.append({
                        'Year': '2024-25',
                        'Jurisdiction': jur,
                        'Housing Type': housing_type,
                        'Expenditure Type': 'Capital',
                        'Value': float(value)
                    })
            except:
                pass
    
    return pd.DataFrame(data)

@st.cache_data
def parse_dwelling_numbers():
    """Parse Table 18A.3 - Number of dwellings over time"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.3', header=None)
    
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
    
    data = []
    
    # Public housing data starts at row 3
    for row_idx in range(3, 13):
        year = df.iloc[row_idx, 2]
        if pd.notna(year):
            for jur_idx, jur in enumerate(jurisdictions):
                col_idx = 12 + jur_idx
                try:
                    value = df.iloc[row_idx, col_idx]
                    if pd.notna(value):
                        data.append({
                            'Year': int(year),
                            'Jurisdiction': jur,
                            'Housing Type': 'Public housing',
                            'Dwellings': int(value)
                        })
                except:
                    pass
    
    # SOMIH data starts at row 14
    for row_idx in range(14, 24):
        year = df.iloc[row_idx, 2]
        if pd.notna(year):
            for jur_idx, jur in enumerate(jurisdictions):
                col_idx = 12 + jur_idx
                try:
                    value = df.iloc[row_idx, col_idx]
                    if pd.notna(value) and value != '..':
                        data.append({
                            'Year': int(year),
                            'Jurisdiction': jur,
                            'Housing Type': 'SOMIH',
                            'Dwellings': int(value)
                        })
                except:
                    pass
    
    # Community housing data
    for row_idx in range(25, 35):
        year = df.iloc[row_idx, 2]
        if pd.notna(year):
            for jur_idx, jur in enumerate(jurisdictions):
                col_idx = 12 + jur_idx
                try:
                    value = df.iloc[row_idx, col_idx]
                    if pd.notna(value) and value != '..':
                        data.append({
                            'Year': int(year),
                            'Jurisdiction': jur,
                            'Housing Type': 'Community housing',
                            'Dwellings': int(value)
                        })
                except:
                    pass
    
    return pd.DataFrame(data)

@st.cache_data
def parse_waitlist_data():
    """Parse Table 18A.29 - Waitlist and allocations"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.29', header=None)
    
    data = []
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT']
    
    # Starting rows for each jurisdiction
    jur_starts = {
        'NSW': 4, 'Vic': 9, 'Qld': 14, 'WA': 19,
        'SA': 24, 'Tas': 29, 'ACT': 34, 'NT': 39
    }
    
    def to_number(value):
        return pd.to_numeric(value, errors='coerce')
    
    for jur, start_row in jur_starts.items():
        for offset in range(4):  # 4 years of data
            year_row = start_row + offset
            try:
                year = df.iloc[year_row, 1]
                if pd.notna(year):
                    # Newly allocated - greatest need
                    greatest_allocated = to_number(df.iloc[year_row, 12])
                    all_allocated = to_number(df.iloc[year_row, 13])
                    
                    # Waitlist - greatest need
                    greatest_waitlist = to_number(df.iloc[year_row, 19])
                    all_waitlist = to_number(df.iloc[year_row, 20])
                    
                    if all(pd.notna(x) for x in [greatest_allocated, all_allocated, 
                                                  greatest_waitlist, all_waitlist]):
                        data.append({
                            'Year': str(year),
                            'Jurisdiction': jur,
                            'Greatest Need Allocated': int(greatest_allocated),
                            'All Allocated': int(all_allocated),
                            'Greatest Need Waitlist': int(greatest_waitlist),
                            'All Waitlist': int(all_waitlist)
                        })
            except:
                pass
    
    return pd.DataFrame(data)

@st.cache_data
def parse_overcrowding_data():
    """Parse Table 18A.32 - Overcrowding in public housing"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.32', header=None)
    
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
    
    data = []
    for row_idx in range(2, 7):  # Years 2025-2021
        year = df.iloc[row_idx, 0]
        if pd.notna(year):
            for jur_idx, jur in enumerate(jurisdictions):
                col_idx = 12 + jur_idx
                try:
                    value = df.iloc[row_idx, col_idx]
                    if pd.notna(value):
                        data.append({
                            'Year': int(year),
                            'Jurisdiction': jur,
                            'Overcrowding %': float(value)
                        })
                except:
                    pass
    
    return pd.DataFrame(data)

@st.cache_data
def parse_satisfaction_data():
    """Parse Table 18A.44 - Customer satisfaction"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.44', header=None)
    
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
    
    data = []
    
    # 2025 data - row 7 (satisfied or very satisfied)
    for jur_idx, jur in enumerate(jurisdictions):
        col_idx = 12 + (jur_idx * 2)  # Every other column
        try:
            value = df.iloc[7, col_idx]
            if pd.notna(value):
                data.append({
                    'Year': 2025,
                    'Jurisdiction': jur,
                    'Satisfied %': float(value)
                })
        except:
            pass
    
    # 2023 data - row 16
    for jur_idx, jur in enumerate(jurisdictions):
        col_idx = 12 + (jur_idx * 2)
        try:
            value = df.iloc[16, col_idx]
            if pd.notna(value):
                data.append({
                    'Year': 2023,
                    'Jurisdiction': jur,
                    'Satisfied %': float(value)
                })
        except:
            pass
    
    return pd.DataFrame(data)

@st.cache_data
def parse_affordability_data():
    """Parse Table 18A.25 - Affordability (rent as % of income)"""
    df = pd.read_excel(FILE_PATH, sheet_name='Table 18A.25', header=None)
    
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
    
    data = []
    
    # 2025 data - rent band 20-25% (row 9)
    for jur_idx, jur in enumerate(jurisdictions):
        col_idx = 12 + jur_idx
        try:
            value = df.iloc[9, col_idx]
            if pd.notna(value):
                data.append({
                    'Year': 2025,
                    'Jurisdiction': jur,
                    'Affordable %': float(value)
                })
        except:
            pass
    
    return pd.DataFrame(data)

# Main app
def main():
    st.markdown('<p class="main-header">🏘️ Australian Social Housing Dashboard</p>', 
                unsafe_allow_html=True)
    st.markdown("**Report on Government Services 2026 - Housing Data Analysis**")
    st.markdown("---")
    
    # Sidebar
    st.sidebar.title("Navigation")
    st.sidebar.markdown("Select a topic to explore:")
    
    tabs = st.sidebar.radio(
        "Topics",
        ["📊 Overview", 
         "💰 Expenditure & Investment",
         "🏠 Housing Stock Trends", 
         "⏳ Waitlists & Access",
         "📏 Quality & Overcrowding",
         "😊 Satisfaction & Outcomes",
         "🎯 Cross-Jurisdictional Comparison",
         "🔍 Custom Analysis"]
    )
    
    # Load data
    try:
        exp_data = parse_expenditure_data()
        dwelling_data = parse_dwelling_numbers()
        waitlist_data = parse_waitlist_data()
        overcrowding_data = parse_overcrowding_data()
        satisfaction_data = parse_satisfaction_data()
        affordability_data = parse_affordability_data()
        
        # Tab content
        if tabs == "📊 Overview":
            show_overview(exp_data, dwelling_data, waitlist_data)
        
        elif tabs == "💰 Expenditure & Investment":
            show_expenditure_analysis(exp_data, dwelling_data)
        
        elif tabs == "🏠 Housing Stock Trends":
            show_stock_trends(dwelling_data)
        
        elif tabs == "⏳ Waitlists & Access":
            show_waitlist_analysis(waitlist_data, dwelling_data)
        
        elif tabs == "📏 Quality & Overcrowding":
            show_quality_analysis(overcrowding_data)
        
        elif tabs == "😊 Satisfaction & Outcomes":
            show_satisfaction_analysis(satisfaction_data, affordability_data, overcrowding_data)
        
        elif tabs == "🎯 Cross-Jurisdictional Comparison":
            show_jurisdiction_comparison(exp_data, dwelling_data, waitlist_data, 
                                        overcrowding_data, satisfaction_data)
        
        elif tabs == "🔍 Custom Analysis":
            show_custom_analysis(exp_data, dwelling_data, waitlist_data, 
                                overcrowding_data, satisfaction_data, affordability_data)
    
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.info("Please ensure the data file is correctly formatted.")

def show_overview(exp_data, dwelling_data, waitlist_data):
    """Overview tab showing key statistics"""
    st.markdown('<p class="sub-header">Overview - 2024-25</p>', unsafe_allow_html=True)
    
    # Jurisdiction filter
    available_jurisdictions = sorted(
        j for j in dwelling_data['Jurisdiction'].dropna().unique().tolist() if j != 'Aust'
    )
    jur_options = ['Aust (national)'] + available_jurisdictions
    selected_jur = st.selectbox("Filter by State/Territory", jur_options)
    is_national = selected_jur == 'Aust (national)'
    jur_label = 'Aust' if is_national else selected_jur
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    # Total dwellings
    if is_national:
        latest_dwellings = dwelling_data[
            (dwelling_data['Year'] == 2025) & 
            (dwelling_data['Jurisdiction'] == 'Aust')
        ]['Dwellings'].sum()
    else:
        latest_dwellings = dwelling_data[
            (dwelling_data['Year'] == 2025) & 
            (dwelling_data['Jurisdiction'] == jur_label)
        ]['Dwellings'].sum()
    
    # Total expenditure
    if is_national:
        total_exp = exp_data[
            (exp_data['Jurisdiction'] == 'Aust') & 
            (exp_data['Housing Type'] == 'All social housing')
        ]['Value'].sum()
    else:
        total_exp = exp_data[
            (exp_data['Jurisdiction'] == jur_label) & 
            (exp_data['Housing Type'] == 'All social housing')
        ]['Value'].sum()
    
    # Total waitlist
    if is_national:
        latest_waitlist = waitlist_data[
            waitlist_data['Year'] == '2024-25'
        ]['All Waitlist'].sum()
    else:
        latest_waitlist = waitlist_data[
            (waitlist_data['Year'] == '2024-25') &
            (waitlist_data['Jurisdiction'] == jur_label)
        ]['All Waitlist'].sum()
    
    with col1:
        st.metric("Total Social Housing Dwellings", f"{latest_dwellings:,.0f}")
    
    with col2:
        st.metric("Total Government Investment", f"${total_exp:,.1f}M")
    
    with col3:
        st.metric("Total Households on Waitlist", f"{latest_waitlist:,.0f}")
    
    ratio = None
    with col4:
        if latest_waitlist > 0 and latest_dwellings > 0:
            ratio = (latest_waitlist / latest_dwellings) * 100
            st.metric("Waitlist to Stock Ratio", f"{ratio:.1f}%")
    
    st.markdown("---")
    
    # Housing stock by type
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Housing Stock by Type (2025)")
        stock_by_type = dwelling_data[
            (dwelling_data['Year'] == 2025) & 
            (dwelling_data['Jurisdiction'] == jur_label)
        ].groupby('Housing Type')['Dwellings'].sum().reset_index()
        
        fig = px.pie(stock_by_type, values='Dwellings', names='Housing Type',
                     title='Distribution of Social Housing Stock',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Expenditure by Type (2024-25)")
        exp_by_type = exp_data[
            (exp_data['Jurisdiction'] == jur_label) & 
            (exp_data['Housing Type'] != 'All social housing')
        ].groupby('Housing Type')['Value'].sum().reset_index()
        
        fig = px.bar(exp_by_type, x='Housing Type', y='Value',
                     title='Government Expenditure by Housing Type ($M)',
                     color='Housing Type',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="$ Millions")
        st.plotly_chart(fig, use_container_width=True)
    
    # Key insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Key Insights:**")
    public_share = 0
    if latest_dwellings > 0:
        public_share = (
            dwelling_data[
                (dwelling_data['Year'] == 2025) & 
                (dwelling_data['Jurisdiction'] == jur_label) & 
                (dwelling_data['Housing Type'] == 'Public housing')
            ]['Dwellings'].sum() / latest_dwellings * 100
        )
    ratio_text = f"{ratio:.1f}%" if ratio is not None else "N/A"
    st.markdown(f"""
    - Public housing remains the dominant form of social housing, representing approximately 
      {public_share:.1f}% 
      of total stock
    - The waitlist-to-stock ratio of {ratio_text} indicates significant unmet demand
    - Total government investment of ${total_exp:,.1f}M split between recurrent and capital expenditure
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_expenditure_analysis(exp_data, dwelling_data):
    """Expenditure and investment analysis"""
    st.markdown('<p class="sub-header">Government Expenditure & Capital Investment</p>', 
                unsafe_allow_html=True)
    
    # Expenditure type selection
    col1, col2 = st.columns([1, 3])
    
    with col1:
        exp_type = st.selectbox("Expenditure Type", 
                               ['Net Recurrent', 'Capital', 'Both'])
    
    # Filter data
    if exp_type == 'Both':
        plot_data = exp_data[exp_data['Jurisdiction'] != 'Aust']
    else:
        plot_data = exp_data[
            (exp_data['Expenditure Type'] == exp_type) & 
            (exp_data['Jurisdiction'] != 'Aust')
        ]
    
    # By jurisdiction
    st.markdown("### Expenditure by Jurisdiction")
    
    jur_exp = plot_data[
        plot_data['Housing Type'] == 'All social housing'
    ].groupby('Jurisdiction')['Value'].sum().reset_index()
    jur_exp = jur_exp.sort_values('Value', ascending=True)
    
    fig = px.bar(jur_exp, x='Value', y='Jurisdiction', orientation='h',
                 title=f'{exp_type} Expenditure by Jurisdiction ($M)',
                 color='Value',
                 color_continuous_scale='Blues')
    fig.update_layout(showlegend=False, xaxis_title="$ Millions", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
    
    # Expenditure per dwelling
    st.markdown("### Expenditure Efficiency")
    
    # Calculate per dwelling expenditure
    dwelling_2025 = dwelling_data[dwelling_data['Year'] == 2025].groupby('Jurisdiction')['Dwellings'].sum().reset_index()
    exp_total = exp_data[
        exp_data['Housing Type'] == 'All social housing'
    ].groupby('Jurisdiction')['Value'].sum().reset_index()
    
    efficiency = dwelling_2025.merge(exp_total, on='Jurisdiction')
    efficiency = efficiency[efficiency['Jurisdiction'] != 'Aust']
    efficiency['Exp per Dwelling'] = (efficiency['Value'] * 1_000_000) / efficiency['Dwellings']
    efficiency = efficiency.sort_values('Exp per Dwelling', ascending=True)
    
    fig = px.bar(efficiency, x='Exp per Dwelling', y='Jurisdiction', orientation='h',
                 title='Total Government Expenditure per Dwelling',
                 color='Exp per Dwelling',
                 color_continuous_scale='Oranges')
    fig.update_layout(showlegend=False, xaxis_title="$ per Dwelling", yaxis_title="")
    fig.update_traces(text=efficiency['Exp per Dwelling'].apply(lambda x: f'${x:,.0f}'), 
                     textposition='outside')
    st.plotly_chart(fig, use_container_width=True)
    
    # Capital vs Recurrent breakdown
    st.markdown("### Capital vs. Recurrent Expenditure")
    
    col1, col2 = st.columns(2)
    
    with col1:
        cap_rec = exp_data[
            (exp_data['Housing Type'] == 'All social housing') &
            (exp_data['Jurisdiction'] != 'Aust')
        ].groupby(['Jurisdiction', 'Expenditure Type'])['Value'].sum().reset_index()
        
        fig = px.bar(cap_rec, x='Jurisdiction', y='Value', color='Expenditure Type',
                     title='Capital vs. Recurrent by Jurisdiction',
                     barmode='group',
                     color_discrete_sequence=['#1f77b4', '#ff7f0e'])
        fig.update_layout(xaxis_title="", yaxis_title="$ Millions")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Calculate capital intensity
        cap_data = exp_data[
            (exp_data['Expenditure Type'] == 'Capital') &
            (exp_data['Housing Type'] == 'All social housing') &
            (exp_data['Jurisdiction'] != 'Aust')
        ].groupby('Jurisdiction')['Value'].sum().reset_index()
        cap_data.columns = ['Jurisdiction', 'Capital']
        
        rec_data = exp_data[
            (exp_data['Expenditure Type'] == 'Net Recurrent') &
            (exp_data['Housing Type'] == 'All social housing') &
            (exp_data['Jurisdiction'] != 'Aust')
        ].groupby('Jurisdiction')['Value'].sum().reset_index()
        rec_data.columns = ['Jurisdiction', 'Recurrent']
        
        intensity = cap_data.merge(rec_data, on='Jurisdiction')
        intensity['Capital %'] = (intensity['Capital'] / (intensity['Capital'] + intensity['Recurrent'])) * 100
        intensity = intensity.sort_values('Capital %', ascending=True)
        
        fig = px.bar(intensity, x='Capital %', y='Jurisdiction', orientation='h',
                     title='Capital Expenditure as % of Total',
                     color='Capital %',
                     color_continuous_scale='Greens')
        fig.update_layout(showlegend=False, xaxis_title="% of Total Expenditure", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Analysis:**")
    highest_per_dwelling = efficiency.iloc[-1]
    lowest_per_dwelling = efficiency.iloc[0]
    st.markdown(f"""
    - **Highest expenditure per dwelling:** {highest_per_dwelling['Jurisdiction']} 
      (${highest_per_dwelling['Exp per Dwelling']:,.0f})
    - **Lowest expenditure per dwelling:** {lowest_per_dwelling['Jurisdiction']} 
      (${lowest_per_dwelling['Exp per Dwelling']:,.0f})
    - This represents a **{(highest_per_dwelling['Exp per Dwelling'] / lowest_per_dwelling['Exp per Dwelling'] - 1) * 100:.1f}x difference** 
      across jurisdictions
    - Remote jurisdictions (NT) typically show higher per-dwelling costs due to remoteness, 
      maintenance challenges, and service delivery costs
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_stock_trends(dwelling_data):
    """Housing stock trends over time"""
    st.markdown('<p class="sub-header">Social Housing Stock Trends</p>', unsafe_allow_html=True)
    
    # Filters
    col1, col2 = st.columns([1, 3])
    
    with col1:
        housing_types = dwelling_data['Housing Type'].unique().tolist()
        selected_type = st.selectbox("Housing Type", ['All Types'] + housing_types)
        
        jurisdictions = ['Aust', 'NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT']
        selected_jurs = st.multiselect("Jurisdictions", jurisdictions, default=['Aust'])
    
    # Filter data
    if selected_type == 'All Types':
        plot_data = dwelling_data.groupby(['Year', 'Jurisdiction'])['Dwellings'].sum().reset_index()
    else:
        plot_data = dwelling_data[dwelling_data['Housing Type'] == selected_type].copy()
    
    plot_data = plot_data[plot_data['Jurisdiction'].isin(selected_jurs)]
    
    # Time series plot
    st.markdown("### Dwelling Numbers Over Time")
    
    fig = px.line(plot_data, x='Year', y='Dwellings', color='Jurisdiction',
                  markers=True,
                  title=f'{selected_type} - Dwelling Trends',
                  color_discrete_sequence=px.colors.qualitative.Set1)
    fig.update_layout(xaxis_title="Year", yaxis_title="Number of Dwellings",
                     hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)
    
    # Change analysis
    st.markdown("### Stock Change Analysis (2016-2025)")
    
    # Calculate change
    start_year = plot_data['Year'].min()
    end_year = plot_data['Year'].max()
    
    start_data = plot_data[plot_data['Year'] == start_year].set_index('Jurisdiction')['Dwellings']
    end_data = plot_data[plot_data['Year'] == end_year].set_index('Jurisdiction')['Dwellings']
    
    change_data = pd.DataFrame({
        'Jurisdiction': start_data.index,
        'Start': start_data.values,
        'End': end_data.values
    })
    change_data['Absolute Change'] = change_data['End'] - change_data['Start']
    change_data['% Change'] = ((change_data['End'] - change_data['Start']) / change_data['Start']) * 100
    change_data = change_data.sort_values('Absolute Change', ascending=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(change_data, x='Absolute Change', y='Jurisdiction', orientation='h',
                     title='Absolute Change in Dwellings',
                     color='Absolute Change',
                     color_continuous_scale='RdYlGn',
                     color_continuous_midpoint=0)
        fig.update_layout(showlegend=False, xaxis_title="Change in Dwellings", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(change_data, x='% Change', y='Jurisdiction', orientation='h',
                     title='Percentage Change in Dwellings',
                     color='% Change',
                     color_continuous_scale='RdYlGn',
                     color_continuous_midpoint=0)
        fig.update_layout(showlegend=False, xaxis_title="% Change", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    # Stock by housing type
    st.markdown("### Current Stock Distribution by Type (2025)")
    
    type_dist = dwelling_data[
        (dwelling_data['Year'] == 2025) & 
        (dwelling_data['Jurisdiction'] != 'Aust')
    ].pivot(index='Jurisdiction', columns='Housing Type', values='Dwellings').fillna(0)
    
    fig = px.bar(type_dist.reset_index().melt(id_vars='Jurisdiction'), 
                 x='Jurisdiction', y='value', color='Housing Type',
                 title='Housing Stock by Type and Jurisdiction',
                 barmode='stack',
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(xaxis_title="", yaxis_title="Number of Dwellings", 
                     legend_title="Housing Type")
    st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Stock Trends:**")
    
    declining = change_data[change_data['Absolute Change'] < 0]['Jurisdiction'].tolist()
    growing = change_data[change_data['Absolute Change'] > 0]['Jurisdiction'].tolist()
    
    st.markdown(f"""
    - **Jurisdictions with declining stock:** {', '.join(declining) if declining else 'None'}
    - **Jurisdictions with growing stock:** {', '.join(growing) if growing else 'None'}
    - National trend shows the challenge of maintaining and growing social housing supply
    - Community housing has generally grown while public housing has declined in many jurisdictions
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_waitlist_analysis(waitlist_data, dwelling_data):
    """Waitlist and access analysis"""
    st.markdown('<p class="sub-header">Waitlists & Access to Social Housing</p>', 
                unsafe_allow_html=True)
    
    # Latest year waitlist comparison
    st.markdown("### Current Waitlist Size (2024-25)")
    
    latest_waitlist = waitlist_data[waitlist_data['Year'] == '2024-25'].copy()
    latest_waitlist = latest_waitlist.sort_values('All Waitlist', ascending=True)
    
    fig = px.bar(latest_waitlist, x='All Waitlist', y='Jurisdiction', orientation='h',
                 title='Total Households on Waitlist by Jurisdiction',
                 color='All Waitlist',
                 color_continuous_scale='Reds')
    fig.update_layout(showlegend=False, xaxis_title="Households", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
    
    # Greatest need priority
    st.markdown("### Priority Allocation - Greatest Need")
    
    latest_waitlist['Greatest Need %'] = (latest_waitlist['Greatest Need Waitlist'] / 
                                          latest_waitlist['All Waitlist']) * 100
    latest_waitlist['Allocation Rate %'] = (latest_waitlist['Greatest Need Allocated'] / 
                                           latest_waitlist['All Allocated']) * 100
    
    col1, col2 = st.columns(2)
    
    with col1:
        sorted_data = latest_waitlist.sort_values('Allocation Rate %', ascending=True)
        fig = px.bar(sorted_data, x='Allocation Rate %', y='Jurisdiction', orientation='h',
                     title='Greatest Need as % of All Allocations',
                     color='Allocation Rate %',
                     color_continuous_scale='Blues')
        fig.update_layout(showlegend=False, xaxis_title="% of Allocations", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        sorted_data = latest_waitlist.sort_values('Greatest Need %', ascending=True)
        fig = px.bar(sorted_data, x='Greatest Need %', y='Jurisdiction', orientation='h',
                     title='Greatest Need as % of All Waitlist',
                     color='Greatest Need %',
                     color_continuous_scale='Oranges')
        fig.update_layout(showlegend=False, xaxis_title="% on Waitlist", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    # Waitlist to stock ratio
    st.markdown("### Waitlist Pressure - Ratio to Housing Stock")
    
    # Get latest dwelling numbers (all social housing types)
    latest_dwellings = dwelling_data[
        (dwelling_data['Year'] == 2025)
    ].groupby('Jurisdiction', as_index=False)['Dwellings'].sum()
    
    pressure = latest_waitlist.merge(latest_dwellings, on='Jurisdiction', how='left')
    pressure['Waitlist to Stock %'] = (pressure['All Waitlist'] / pressure['Dwellings']) * 100
    pressure['Years to Clear'] = pressure['All Waitlist'] / pressure['All Allocated']
    pressure = pressure.sort_values('Waitlist to Stock %', ascending=False)
    
    col1, col2 = st.columns(2)
    
    with col1:
        max_waitlist_pct = pressure['Waitlist to Stock %'].max()
        fig = px.bar(
            pressure, x='Waitlist to Stock %', y='Jurisdiction', orientation='h',
            title='Waitlist as % of Social Housing Stock',
            color='Waitlist to Stock %',
            color_continuous_scale='Reds',
            text='Waitlist to Stock %'
        )
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig.update_layout(showlegend=False, xaxis_title="% of Stock", yaxis_title="", margin=dict(r=80))
        if pd.notna(max_waitlist_pct):
            fig.update_xaxes(range=[0, max_waitlist_pct * 1.15])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        max_years = pressure['Years to Clear'].max()
        fig = px.bar(
            pressure, x='Years to Clear', y='Jurisdiction', orientation='h',
            title='Years to Clear Waitlist (at current allocation rate)',
            color='Years to Clear',
            color_continuous_scale='Purples',
            text='Years to Clear'
        )
        fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
        fig.update_layout(showlegend=False, xaxis_title="Years", yaxis_title="", margin=dict(r=80))
        if pd.notna(max_years):
            fig.update_xaxes(range=[0, max_years * 1.15])
        st.plotly_chart(fig, use_container_width=True)
    
    # Waitlist trends over time
    st.markdown("### Waitlist Trends Over Time")
    
    selected_jurs = st.multiselect("Select jurisdictions", 
                                   waitlist_data['Jurisdiction'].unique().tolist(),
                                   default=['NSW', 'Vic', 'Qld'])
    
    trend_data = waitlist_data[waitlist_data['Jurisdiction'].isin(selected_jurs)]
    
    fig = px.line(trend_data, x='Year', y='All Waitlist', color='Jurisdiction',
                  markers=True,
                  title='Waitlist Growth Over Time',
                  color_discrete_sequence=px.colors.qualitative.Set1)
    fig.update_layout(xaxis_title="Year", yaxis_title="Households on Waitlist")
    st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Waitlist Insights:**")
    
    highest_pressure = pressure.iloc[0]
    longest_wait = pressure.sort_values('Years to Clear', ascending=False).iloc[0]
    
    st.markdown(f"""
    - **Highest waitlist pressure:** {highest_pressure['Jurisdiction']} with waitlist at 
      {highest_pressure['Waitlist to Stock %']:.1f}% of stock
    - **Longest estimated wait:** {longest_wait['Jurisdiction']} would take 
      {longest_wait['Years to Clear']:.1f} years to clear at current allocation rates
    - **Priority allocation:** Jurisdictions vary significantly in how they prioritize 
      "greatest need" applicants, from {latest_waitlist['Allocation Rate %'].min():.1f}% to 
      {latest_waitlist['Allocation Rate %'].max():.1f}%
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_quality_analysis(overcrowding_data):
    """Housing quality and overcrowding analysis"""
    st.markdown('<p class="sub-header">Housing Quality - Overcrowding Analysis</p>', 
                unsafe_allow_html=True)
    
    st.info("📏 Overcrowding is measured using the Canadian National Occupancy Standard (CNOS), "
            "which determines if a household requires one or more additional bedrooms.")
    
    # Latest overcrowding rates
    st.markdown("### Current Overcrowding Rates (2025)")
    
    latest = overcrowding_data[overcrowding_data['Year'] == 2025].copy()
    latest = latest.sort_values('Overcrowding %', ascending=True)
    
    fig = px.bar(latest, x='Overcrowding %', y='Jurisdiction', orientation='h',
                 title='Overcrowded Households in Public Housing (%)',
                 color='Overcrowding %',
                 color_continuous_scale='Reds',
                 range_x=[0, latest['Overcrowding %'].max() * 1.1])
    fig.update_layout(showlegend=False, xaxis_title="% of Households", yaxis_title="")
    fig.add_vline(x=latest[latest['Jurisdiction'] == 'Aust']['Overcrowding %'].values[0], 
                  line_dash="dash", line_color="black", 
                  annotation_text="National Average")
    st.plotly_chart(fig, use_container_width=True)
    
    # Trends over time
    st.markdown("### Overcrowding Trends (2021-2025)")
    
    selected_jurs = st.multiselect("Select jurisdictions to compare",
                                   overcrowding_data['Jurisdiction'].unique().tolist(),
                                   default=['NSW', 'Vic', 'Qld', 'NT', 'Aust'])
    
    trend_data = overcrowding_data[overcrowding_data['Jurisdiction'].isin(selected_jurs)]
    
    fig = px.line(trend_data, x='Year', y='Overcrowding %', color='Jurisdiction',
                  markers=True,
                  title='Overcrowding Rate Trends',
                  color_discrete_sequence=px.colors.qualitative.Set1)
    fig.update_layout(xaxis_title="Year", yaxis_title="% Overcrowded Households",
                     hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)
    
    # Change analysis
    st.markdown("### Change in Overcrowding (2021-2025)")
    
    start = overcrowding_data[overcrowding_data['Year'] == 2021].set_index('Jurisdiction')['Overcrowding %']
    end = overcrowding_data[overcrowding_data['Year'] == 2025].set_index('Jurisdiction')['Overcrowding %']
    
    change = pd.DataFrame({
        'Jurisdiction': start.index,
        '2021': start.values,
        '2025': end.values
    })
    change['Change'] = change['2025'] - change['2021']
    change = change.sort_values('Change', ascending=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(change, x='Change', y='Jurisdiction', orientation='h',
                     title='Change in Overcrowding Rate (percentage points)',
                     color='Change',
                     color_continuous_scale='RdYlGn_r',
                     color_continuous_midpoint=0)
        fig.update_layout(showlegend=False, xaxis_title="Percentage Point Change", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Show 2021 vs 2025 comparison
        comparison = change[change['Jurisdiction'] != 'Aust'].melt(
            id_vars='Jurisdiction', 
            value_vars=['2021', '2025'],
            var_name='Year',
            value_name='Overcrowding %'
        )
        
        fig = px.bar(comparison, x='Jurisdiction', y='Overcrowding %', color='Year',
                     title='2021 vs 2025 Comparison',
                     barmode='group',
                     color_discrete_sequence=['#8dd3c7', '#fb8072'])
        fig.update_layout(xaxis_title="", yaxis_title="% Overcrowded")
        st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Quality & Overcrowding Insights:**")
    
    worst = latest[latest['Jurisdiction'] != 'Aust'].iloc[-1]
    best = latest[latest['Jurisdiction'] != 'Aust'].iloc[0]
    national_avg = latest[latest['Jurisdiction'] == 'Aust']['Overcrowding %'].values[0]
    
    improving = change[change['Change'] < 0]['Jurisdiction'].tolist()
    worsening = change[change['Change'] > 0]['Jurisdiction'].tolist()
    
    st.markdown(f"""
    - **Highest overcrowding rate:** {worst['Jurisdiction']} at {worst['Overcrowding %']:.1f}%
    - **Lowest overcrowding rate:** {best['Jurisdiction']} at {best['Overcrowding %']:.1f}%
    - **National average:** {national_avg:.1f}% of households are overcrowded
    - **Improving:** {', '.join(improving) if improving else 'None'}
    - **Worsening:** {', '.join(worsening) if worsening else 'None'}
    - Remote and regional areas (particularly NT) show significantly higher overcrowding rates
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_satisfaction_analysis(satisfaction_data, affordability_data, overcrowding_data):
    """Customer satisfaction and outcomes analysis"""
    st.markdown('<p class="sub-header">Customer Satisfaction & Housing Outcomes</p>', 
                unsafe_allow_html=True)
    
    # Current satisfaction levels
    st.markdown("### Tenant Satisfaction Levels (2025)")
    
    latest_sat = satisfaction_data[satisfaction_data['Year'] == 2025].copy()
    latest_sat = latest_sat.sort_values('Satisfied %', ascending=True)
    
    fig = px.bar(latest_sat, x='Satisfied %', y='Jurisdiction', orientation='h',
                 title='% of Tenants Satisfied or Very Satisfied',
                 color='Satisfied %',
                 color_continuous_scale='Greens',
                 range_x=[0, 100])
    fig.update_layout(showlegend=False, xaxis_title="% Satisfied", yaxis_title="")
    fig.add_vline(x=latest_sat[latest_sat['Jurisdiction'] == 'Aust']['Satisfied %'].values[0], 
                  line_dash="dash", line_color="black", 
                  annotation_text="National Average")
    st.plotly_chart(fig, use_container_width=True)
    
    # Satisfaction trends
    st.markdown("### Satisfaction Trends (2023-2025)")
    
    selected_jurs = st.multiselect("Select jurisdictions",
                                   satisfaction_data['Jurisdiction'].unique().tolist(),
                                   default=['NSW', 'Vic', 'Qld', 'Aust'])
    
    trend_data = satisfaction_data[satisfaction_data['Jurisdiction'].isin(selected_jurs)]
    
    fig = px.line(trend_data, x='Year', y='Satisfied %', color='Jurisdiction',
                  markers=True,
                  title='Satisfaction Rate Trends',
                  color_discrete_sequence=px.colors.qualitative.Set1)
    fig.update_layout(xaxis_title="Year", yaxis_title="% Satisfied",
                     hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)
    
    # Satisfaction vs Overcrowding correlation
    st.markdown("### Satisfaction vs. Housing Quality")
    
    # Merge satisfaction with overcrowding
    sat_2025 = satisfaction_data[
        (satisfaction_data['Year'] == 2025) & 
        (satisfaction_data['Jurisdiction'] != 'Aust')
    ][['Jurisdiction', 'Satisfied %']]
    
    overcrowd_2025 = overcrowding_data[
        (overcrowding_data['Year'] == 2025) & 
        (overcrowding_data['Jurisdiction'] != 'Aust')
    ][['Jurisdiction', 'Overcrowding %']]
    
    afford_2025 = affordability_data[
        (affordability_data['Year'] == 2025) & 
        (affordability_data['Jurisdiction'] != 'Aust')
    ][['Jurisdiction', 'Affordable %']]
    
    combined = sat_2025.merge(overcrowd_2025, on='Jurisdiction', how='inner')
    combined = combined.merge(afford_2025, on='Jurisdiction', how='inner')
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.scatter(combined, x='Overcrowding %', y='Satisfied %',
                        text='Jurisdiction',
                        title='Satisfaction vs. Overcrowding',
                        size='Overcrowding %',
                        color='Satisfied %',
                        color_continuous_scale='RdYlGn')
        fig.update_traces(textposition='top center')
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(combined, x='Affordable %', y='Satisfied %',
                        text='Jurisdiction',
                        title='Satisfaction vs. Affordability',
                        size='Affordable %',
                        color='Satisfied %',
                        color_continuous_scale='RdYlGn')
        fig.update_traces(textposition='top center')
        fig.update_layout(showlegend=False, xaxis_title="% Paying 20-25% of Income on Rent")
        st.plotly_chart(fig, use_container_width=True)
    
    # Satisfaction change
    st.markdown("### Change in Satisfaction (2023-2025)")
    
    sat_2023 = satisfaction_data[satisfaction_data['Year'] == 2023].set_index('Jurisdiction')['Satisfied %']
    sat_2025_vals = satisfaction_data[satisfaction_data['Year'] == 2025].set_index('Jurisdiction')['Satisfied %']
    
    sat_change = pd.DataFrame({
        'Jurisdiction': sat_2023.index,
        '2023': sat_2023.values,
        '2025': sat_2025_vals.values
    })
    sat_change['Change'] = sat_change['2025'] - sat_change['2023']
    sat_change = sat_change.sort_values('Change', ascending=True)
    
    fig = px.bar(sat_change, x='Change', y='Jurisdiction', orientation='h',
                 title='Change in Satisfaction Rate (percentage points)',
                 color='Change',
                 color_continuous_scale='RdYlGn',
                 color_continuous_midpoint=0)
    fig.update_layout(showlegend=False, xaxis_title="Percentage Point Change", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
    
    # Insights
    st.markdown('<div class="insight-box">', unsafe_allow_html=True)
    st.markdown("**💡 Satisfaction Insights:**")
    
    highest_sat = latest_sat[latest_sat['Jurisdiction'] != 'Aust'].iloc[-1]
    lowest_sat = latest_sat[latest_sat['Jurisdiction'] != 'Aust'].iloc[0]
    
    # Calculate correlation
    if len(combined) > 2:
        corr_overcrowd = combined['Overcrowding %'].corr(combined['Satisfied %'])
        corr_afford = combined['Affordable %'].corr(combined['Satisfied %'])
    else:
        corr_overcrowd = corr_afford = 0
    
    st.markdown(f"""
    - **Highest satisfaction:** {highest_sat['Jurisdiction']} at {highest_sat['Satisfied %']:.1f}%
    - **Lowest satisfaction:** {lowest_sat['Jurisdiction']} at {lowest_sat['Satisfied %']:.1f}%
    - **Overcrowding correlation:** {corr_overcrowd:.2f} (negative correlation suggests overcrowding 
      reduces satisfaction)
    - **Affordability correlation:** {corr_afford:.2f}
    - Satisfaction varies significantly across jurisdictions, suggesting local factors (quality, 
      location, management) play important roles beyond just affordability
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def show_jurisdiction_comparison(exp_data, dwelling_data, waitlist_data, 
                                 overcrowding_data, satisfaction_data):
    """Cross-jurisdictional comparison"""
    st.markdown('<p class="sub-header">Cross-Jurisdictional Comparison</p>', 
                unsafe_allow_html=True)
    
    # Jurisdiction selector
    jurisdictions = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT']
    selected_jur = st.selectbox("Select Jurisdiction", jurisdictions)
    
    st.markdown(f"## {selected_jur} - Comprehensive Profile")
    
    # Get metrics for selected jurisdiction
    col1, col2, col3, col4 = st.columns(4)
    
    # Dwellings
    jur_dwellings = dwelling_data[
        (dwelling_data['Year'] == 2025) & 
        (dwelling_data['Jurisdiction'] == selected_jur)
    ]['Dwellings'].sum()
    
    # Expenditure
    jur_exp = exp_data[
        (exp_data['Jurisdiction'] == selected_jur) &
        (exp_data['Housing Type'] == 'All social housing')
    ]['Value'].sum()
    
    # Waitlist
    jur_waitlist = waitlist_data[
        (waitlist_data['Year'] == '2024-25') &
        (waitlist_data['Jurisdiction'] == selected_jur)
    ]['All Waitlist'].values
    jur_waitlist = jur_waitlist[0] if len(jur_waitlist) > 0 else 0
    
    # Satisfaction
    jur_sat = satisfaction_data[
        (satisfaction_data['Year'] == 2025) &
        (satisfaction_data['Jurisdiction'] == selected_jur)
    ]['Satisfied %'].values
    jur_sat = jur_sat[0] if len(jur_sat) > 0 else 0
    
    with col1:
        st.metric("Total Dwellings", f"{jur_dwellings:,.0f}")
    
    with col2:
        st.metric("Total Investment", f"${jur_exp:.1f}M")
    
    with col3:
        st.metric("Waitlist Size", f"{jur_waitlist:,.0f}")
    
    with col4:
        st.metric("Satisfaction", f"{jur_sat:.1f}%")
    
    st.markdown("---")
    
    # Comparison to national average
    st.markdown("### Comparison to National Average")
    
    # Calculate national averages
    nat_dwellings = dwelling_data[
        (dwelling_data['Year'] == 2025) & 
        (dwelling_data['Jurisdiction'] == 'Aust')
    ]['Dwellings'].sum()
    
    nat_exp = exp_data[
        (exp_data['Jurisdiction'] == 'Aust') &
        (exp_data['Housing Type'] == 'All social housing')
    ]['Value'].sum()
    
    nat_sat = satisfaction_data[
        (satisfaction_data['Year'] == 2025) &
        (satisfaction_data['Jurisdiction'] == 'Aust')
    ]['Satisfied %'].values[0]
    
    nat_overcrowd = overcrowding_data[
        (overcrowding_data['Year'] == 2025) &
        (overcrowding_data['Jurisdiction'] == 'Aust')
    ]['Overcrowding %'].values[0]
    
    jur_overcrowd = overcrowding_data[
        (overcrowding_data['Year'] == 2025) &
        (overcrowding_data['Jurisdiction'] == selected_jur)
    ]['Overcrowding %'].values
    jur_overcrowd = jur_overcrowd[0] if len(jur_overcrowd) > 0 else 0
    
    # Create comparison dataframe
    comparison = pd.DataFrame({
        'Metric': ['Satisfaction %', 'Overcrowding %', 'Exp per Dwelling ($)'],
        selected_jur: [
            jur_sat, 
            jur_overcrowd, 
            (jur_exp * 1_000_000) / jur_dwellings if jur_dwellings > 0 else 0
        ],
        'National': [
            nat_sat, 
            nat_overcrowd, 
            (nat_exp * 1_000_000) / nat_dwellings if nat_dwellings > 0 else 0
        ]
    })
    
    comparison_melted = comparison.melt(id_vars='Metric', var_name='Level', value_name='Value')
    
    fig = px.bar(comparison_melted, x='Metric', y='Value', color='Level',
                 title=f'{selected_jur} vs National Average',
                 barmode='group',
                 color_discrete_sequence=['#1f77b4', '#ff7f0e'])
    fig.update_layout(xaxis_title="", yaxis_title="Value")
    st.plotly_chart(fig, use_container_width=True)
    
    # Ranking across all jurisdictions
    st.markdown("### Ranking Among Jurisdictions")
    
    # Create rankings
    rankings = []
    
    # Satisfaction ranking
    sat_rank = satisfaction_data[
        (satisfaction_data['Year'] == 2025) &
        (satisfaction_data['Jurisdiction'] != 'Aust')
    ].sort_values('Satisfied %', ascending=False).reset_index(drop=True)
    sat_rank['Rank'] = range(1, len(sat_rank) + 1)
    jur_sat_rank = sat_rank[sat_rank['Jurisdiction'] == selected_jur]['Rank'].values[0]
    
    # Overcrowding ranking (lower is better)
    over_rank = overcrowding_data[
        (overcrowding_data['Year'] == 2025) &
        (overcrowding_data['Jurisdiction'] != 'Aust')
    ].sort_values('Overcrowding %', ascending=True).reset_index(drop=True)
    over_rank['Rank'] = range(1, len(over_rank) + 1)
    jur_over_rank = over_rank[over_rank['Jurisdiction'] == selected_jur]['Rank'].values[0]
    
    # Exp per dwelling ranking (lower is better for efficiency)
    exp_per_dwell = exp_data[
        (exp_data['Jurisdiction'] != 'Aust') &
        (exp_data['Housing Type'] == 'All social housing')
    ].groupby('Jurisdiction')['Value'].sum().reset_index()
    dwell_2025 = dwelling_data[
        (dwelling_data['Year'] == 2025) &
        (dwelling_data['Jurisdiction'] != 'Aust')
    ].groupby('Jurisdiction')['Dwellings'].sum().reset_index()
    exp_eff = exp_per_dwell.merge(dwell_2025, on='Jurisdiction')
    exp_eff['Exp per Dwelling'] = (exp_eff['Value'] * 1_000_000) / exp_eff['Dwellings']
    exp_eff = exp_eff.sort_values('Exp per Dwelling', ascending=True).reset_index(drop=True)
    exp_eff['Rank'] = range(1, len(exp_eff) + 1)
    jur_exp_rank = exp_eff[exp_eff['Jurisdiction'] == selected_jur]['Rank'].values[0]
    
    ranking_df = pd.DataFrame({
        'Metric': ['Tenant Satisfaction', 'Low Overcrowding', 'Cost Efficiency'],
        'Rank': [f"{jur_sat_rank}/8", f"{jur_over_rank}/8", f"{jur_exp_rank}/8"],
        'Performance': [
            'Higher is better',
            'Lower overcrowding is better',
            'Lower cost per dwelling is better'
        ]
    })
    
    st.table(ranking_df)
    
    # Historical trends for this jurisdiction
    st.markdown("### Historical Trends")
    
    col1, col2 = st.columns(2)
    
    with col1:
        jur_dwell_trend = dwelling_data[
            (dwelling_data['Jurisdiction'] == selected_jur)
        ].groupby('Year')['Dwellings'].sum().reset_index()
        
        fig = px.line(jur_dwell_trend, x='Year', y='Dwellings',
                     markers=True,
                     title='Total Dwellings Over Time',
                     color_discrete_sequence=['#1f77b4'])
        fig.update_layout(xaxis_title="Year", yaxis_title="Number of Dwellings",
                         showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        jur_sat_trend = satisfaction_data[
            satisfaction_data['Jurisdiction'] == selected_jur
        ]
        
        if len(jur_sat_trend) > 0:
            fig = px.line(jur_sat_trend, x='Year', y='Satisfied %',
                         markers=True,
                         title='Tenant Satisfaction Trend',
                         color_discrete_sequence=['#2ca02c'])
            fig.update_layout(xaxis_title="Year", yaxis_title="% Satisfied",
                             showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

def show_custom_analysis(exp_data, dwelling_data, waitlist_data, 
                        overcrowding_data, satisfaction_data, affordability_data):
    """Custom analysis tools"""
    st.markdown('<p class="sub-header">Custom Analysis & Data Explorer</p>', 
                unsafe_allow_html=True)
    
    st.markdown("""
    Create your own visualizations and explore the data interactively.
    """)
    
    # Analysis type selector
    analysis_type = st.selectbox(
        "Select Analysis Type",
        ["Multi-Metric Comparison", "Correlation Analysis", "Time Series Comparison", 
         "Data Table Explorer"]
    )
    
    if analysis_type == "Multi-Metric Comparison":
        st.markdown("### Compare Multiple Metrics Across Jurisdictions")
        
        # Prepare combined dataset
        latest_data = pd.DataFrame()
        
        # Dwellings
        dwell_2025 = dwelling_data[
            (dwelling_data['Year'] == 2025) &
            (dwelling_data['Jurisdiction'] != 'Aust')
        ].groupby('Jurisdiction')['Dwellings'].sum().reset_index()
        latest_data = dwell_2025
        
        # Expenditure
        exp_total = exp_data[
            (exp_data['Housing Type'] == 'All social housing') &
            (exp_data['Jurisdiction'] != 'Aust')
        ].groupby('Jurisdiction')['Value'].sum().reset_index()
        exp_total.columns = ['Jurisdiction', 'Total Exp ($M)']
        latest_data = latest_data.merge(exp_total, on='Jurisdiction')
        
        # Satisfaction
        sat_2025 = satisfaction_data[
            (satisfaction_data['Year'] == 2025) &
            (satisfaction_data['Jurisdiction'] != 'Aust')
        ][['Jurisdiction', 'Satisfied %']]
        latest_data = latest_data.merge(sat_2025, on='Jurisdiction', how='left')
        
        # Overcrowding
        over_2025 = overcrowding_data[
            (overcrowding_data['Year'] == 2025) &
            (overcrowding_data['Jurisdiction'] != 'Aust')
        ][['Jurisdiction', 'Overcrowding %']]
        latest_data = latest_data.merge(over_2025, on='Jurisdiction', how='left')
        
        # Waitlist
        wait_2025 = waitlist_data[
            (waitlist_data['Year'] == '2024-25')
        ][['Jurisdiction', 'All Waitlist']]
        latest_data = latest_data.merge(wait_2025, on='Jurisdiction', how='left')
        
        # Calculate derived metrics
        latest_data['Exp per Dwelling ($)'] = (latest_data['Total Exp ($M)'] * 1_000_000) / latest_data['Dwellings']
        latest_data['Waitlist to Stock %'] = (latest_data['All Waitlist'] / latest_data['Dwellings']) * 100
        
        # Metric selectors
        col1, col2 = st.columns(2)
        
        with col1:
            x_metric = st.selectbox("X-Axis", 
                                   ['Dwellings', 'Total Exp ($M)', 'Exp per Dwelling ($)', 
                                    'Waitlist to Stock %', 'Overcrowding %'])
        
        with col2:
            y_metric = st.selectbox("Y-Axis", 
                                   ['Satisfied %', 'Overcrowding %', 'Waitlist to Stock %',
                                    'Exp per Dwelling ($)', 'Dwellings'])
        
        # Create scatter plot
        fig = px.scatter(latest_data, x=x_metric, y=y_metric,
                        text='Jurisdiction',
                        size='Dwellings',
                        color='Satisfied %',
                        title=f'{y_metric} vs {x_metric}',
                        color_continuous_scale='RdYlGn')
        fig.update_traces(textposition='top center')
        st.plotly_chart(fig, use_container_width=True)
        
        # Show data table
        st.markdown("### Data Table")
        st.dataframe(latest_data.round(2), use_container_width=True)
    
    elif analysis_type == "Correlation Analysis":
        st.markdown("### Correlation Matrix - Key Metrics")
        
        # Prepare dataset
        corr_data = pd.DataFrame()
        
        # Get latest values
        jurs = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT']
        
        for jur in jurs:
            row = {'Jurisdiction': jur}
            
            # Dwellings
            dwell = dwelling_data[
                (dwelling_data['Year'] == 2025) &
                (dwelling_data['Jurisdiction'] == jur)
            ]['Dwellings'].sum()
            row['Dwellings'] = dwell
            
            # Expenditure
            exp = exp_data[
                (exp_data['Jurisdiction'] == jur) &
                (exp_data['Housing Type'] == 'All social housing')
            ]['Value'].sum()
            row['Exp per Dwelling'] = (exp * 1_000_000) / dwell if dwell > 0 else 0
            
            # Satisfaction
            sat = satisfaction_data[
                (satisfaction_data['Year'] == 2025) &
                (satisfaction_data['Jurisdiction'] == jur)
            ]['Satisfied %'].values
            row['Satisfaction'] = sat[0] if len(sat) > 0 else np.nan
            
            # Overcrowding
            over = overcrowding_data[
                (overcrowding_data['Year'] == 2025) &
                (overcrowding_data['Jurisdiction'] == jur)
            ]['Overcrowding %'].values
            row['Overcrowding'] = over[0] if len(over) > 0 else np.nan
            
            # Waitlist
            wait = waitlist_data[
                (waitlist_data['Year'] == '2024-25') &
                (waitlist_data['Jurisdiction'] == jur)
            ]['All Waitlist'].values
            wait_val = wait[0] if len(wait) > 0 else 0
            row['Waitlist to Stock'] = (wait_val / dwell * 100) if dwell > 0 else np.nan
            
            corr_data = pd.concat([corr_data, pd.DataFrame([row])], ignore_index=True)
        
        # Calculate correlation
        numeric_cols = ['Exp per Dwelling', 'Satisfaction', 'Overcrowding', 'Waitlist to Stock']
        corr_matrix = corr_data[numeric_cols].corr()
        
        # Create heatmap
        fig = px.imshow(corr_matrix, 
                       text_auto='.2f',
                       aspect='auto',
                       color_continuous_scale='RdBu_r',
                       title='Correlation Matrix of Key Housing Metrics')
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **How to interpret:**
        - Values close to +1 indicate strong positive correlation
        - Values close to -1 indicate strong negative correlation
        - Values close to 0 indicate little to no correlation
        """)
    
    elif analysis_type == "Time Series Comparison":
        st.markdown("### Compare Multiple Jurisdictions Over Time")
        
        # Metric selector
        metric_map = {
            "Total Dwellings": ("dwelling_data", "Dwellings"),
            "Satisfaction Rate": ("satisfaction_data", "Satisfied %"),
            "Overcrowding Rate": ("overcrowding_data", "Overcrowding %"),
            "Waitlist Size": ("waitlist_data", "All Waitlist")
        }
        
        selected_metric = st.selectbox("Select Metric", list(metric_map.keys()))
        
        # Jurisdiction selector
        all_jurs = ['NSW', 'Vic', 'Qld', 'WA', 'SA', 'Tas', 'ACT', 'NT', 'Aust']
        selected_jurs = st.multiselect("Select Jurisdictions", all_jurs, 
                                       default=['NSW', 'Vic', 'Qld', 'Aust'])
        
        # Get data
        data_name, column = metric_map[selected_metric]
        
        if data_name == "dwelling_data":
            plot_data = dwelling_data[dwelling_data['Jurisdiction'].isin(selected_jurs)]
            plot_data = plot_data.groupby(['Year', 'Jurisdiction'])['Dwellings'].sum().reset_index()
            y_col = 'Dwellings'
            x_col = 'Year'
        elif data_name == "satisfaction_data":
            plot_data = satisfaction_data[satisfaction_data['Jurisdiction'].isin(selected_jurs)]
            y_col = column
            x_col = 'Year'
        elif data_name == "overcrowding_data":
            plot_data = overcrowding_data[overcrowding_data['Jurisdiction'].isin(selected_jurs)]
            y_col = column
            x_col = 'Year'
        elif data_name == "waitlist_data":
            plot_data = waitlist_data[waitlist_data['Jurisdiction'].isin(selected_jurs)]
            y_col = column
            x_col = 'Year'
        
        # Plot
        fig = px.line(plot_data, x=x_col, y=y_col, color='Jurisdiction',
                     markers=True,
                     title=f'{selected_metric} Over Time',
                     color_discrete_sequence=px.colors.qualitative.Set1)
        fig.update_layout(hovermode='x unified')
        st.plotly_chart(fig, use_container_width=True)
    
    elif analysis_type == "Data Table Explorer":
        st.markdown("### Raw Data Explorer")
        
        dataset = st.selectbox("Select Dataset", 
                              ["Expenditure", "Dwelling Numbers", "Waitlist", 
                               "Overcrowding", "Satisfaction", "Affordability"])
        
        if dataset == "Expenditure":
            st.dataframe(exp_data, use_container_width=True)
            st.download_button("Download CSV", 
                             exp_data.to_csv(index=False),
                             "expenditure_data.csv",
                             "text/csv")
        
        elif dataset == "Dwelling Numbers":
            st.dataframe(dwelling_data, use_container_width=True)
            st.download_button("Download CSV", 
                             dwelling_data.to_csv(index=False),
                             "dwelling_data.csv",
                             "text/csv")
        
        elif dataset == "Waitlist":
            st.dataframe(waitlist_data, use_container_width=True)
            st.download_button("Download CSV", 
                             waitlist_data.to_csv(index=False),
                             "waitlist_data.csv",
                             "text/csv")
        
        elif dataset == "Overcrowding":
            st.dataframe(overcrowding_data, use_container_width=True)
            st.download_button("Download CSV", 
                             overcrowding_data.to_csv(index=False),
                             "overcrowding_data.csv",
                             "text/csv")
        
        elif dataset == "Satisfaction":
            st.dataframe(satisfaction_data, use_container_width=True)
            st.download_button("Download CSV", 
                             satisfaction_data.to_csv(index=False),
                             "satisfaction_data.csv",
                             "text/csv")
        
        elif dataset == "Affordability":
            st.dataframe(affordability_data, use_container_width=True)
            st.download_button("Download CSV", 
                             affordability_data.to_csv(index=False),
                             "affordability_data.csv",
                             "text/csv")

if __name__ == "__main__":
    main()
