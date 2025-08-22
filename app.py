import streamlit as st
import pandas as pd
import plotly.express as px

# --- Helper Functions ---

@st.cache_data
def load_data():
    df = pd.read_csv('vehicle_registration_data.csv', parse_dates=['date'])
    df_yearly = pd.read_csv('yearly_growth_data.csv')
    df_quarterly = pd.read_csv('quarterly_growth_data.csv')
    return df, df_yearly, df_quarterly

def filter_data(df, start_year, end_year, categories, manufacturers, states):
    mask = (
        (df['year'] >= start_year) & (df['year'] <= end_year) &
        (df['vehicle_category'].isin(categories)) &
        (df['manufacturer'].isin(manufacturers)) &
        (df['state'].isin(states))
    )
    return df.loc[mask].copy()

def color_growth(val):
    if pd.isna(val):
        return ""
    elif val > 0:
        return "background-color: #d4f4dd"  # light green
    else:
        return "background-color: #f9d6d5"  # light red

# --- Streamlit UI ---

st.set_page_config(page_title="Vehicle Registration Analytics Dashboard", layout="wide")

st.title("🚗 Vehicle Registration Analytics Dashboard")
st.markdown("Investor Insights into Indian Vehicle Registration Trends")

# Load data
df, df_yearly, df_quarterly = load_data()

all_years = sorted(df['year'].unique())
all_categories = sorted(df['vehicle_category'].unique())
all_manufacturers = sorted(df['manufacturer'].unique())
all_states = sorted(df['state'].unique())

# Sidebar Filters
st.sidebar.header("Filters")

year_range = st.sidebar.slider("Select Year Range", min_value=min(all_years), max_value=max(all_years), value=(2020, 2025))
selected_categories = st.sidebar.multiselect("Select Vehicle Categories", all_categories, default=all_categories)
selected_manufacturers = st.sidebar.multiselect("Select Manufacturers", all_manufacturers, default=all_manufacturers)
selected_states = st.sidebar.multiselect("Select States", all_states, default=all_states[:10])  # top 10 selected by default

# Filter main data
filtered_df = filter_data(df, year_range[0], year_range[1], selected_categories, selected_manufacturers, selected_states)

# Aggregate metrics for KPIs
total_regs = filtered_df['registrations'].sum()

# Compute YoY Growth KPI (average across filtered manufacturers and categories)
dfy_filtered = df_yearly[
    (df_yearly['year'] >= year_range[0]) & (df_yearly['year'] <= year_range[1]) &
    (df_yearly['vehicle_category'].isin(selected_categories)) &
    (df_yearly['manufacturer'].isin(selected_manufacturers))
]
avg_yoy_growth = dfy_filtered['yoy_growth'].mean()

# Compute QoQ Growth KPI
dfq_filtered = df_quarterly[
    (df_quarterly['year'] >= year_range[0]) & (df_quarterly['year'] <= year_range[1]) &
    (df_quarterly['vehicle_category'].isin(selected_categories)) &
    (df_quarterly['manufacturer'].isin(selected_manufacturers))
]
avg_qoq_growth = dfq_filtered['qoq_growth'].mean()

# Market leader by registrations
if not filtered_df.empty:
    mkt_leader = filtered_df.groupby('manufacturer')['registrations'].sum().idxmax()
else:
    mkt_leader = "N/A"

# KPIs display
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Registrations", f"{total_regs:,}")

if pd.notna(avg_yoy_growth):
    kpi2.metric("Average YoY Growth", f"{avg_yoy_growth:.2f} %")
else:
    kpi2.metric("Average YoY Growth", "N/A")

if pd.notna(avg_qoq_growth):
    kpi3.metric("Average QoQ Growth", f"{avg_qoq_growth:.2f} %")
else:
    kpi3.metric("Average QoQ Growth", "N/A")

kpi4.metric("Market Leader", mkt_leader)

st.markdown("---")

# Trends by vehicle category over time (monthly data)
agg_trends = filtered_df.groupby(['date', 'vehicle_category'])['registrations'].sum().reset_index()
fig_trends = px.line(
    agg_trends, x='date', y='registrations', color='vehicle_category',
    title="Registration Trends by Vehicle Category",
    labels={'date': 'Date', 'registrations': 'Registrations', 'vehicle_category': 'Vehicle Category'}
)
st.plotly_chart(fig_trends, use_container_width=True)

# YoY Growth Trends from yearly data
agg_yoy = dfy_filtered.groupby(['year', 'vehicle_category'])['yoy_growth'].mean().reset_index()
fig_yoy = px.line(
    agg_yoy, x='year', y='yoy_growth', color='vehicle_category',
    title="YoY Growth Trends by Vehicle Category",
    labels={'year': 'Year', 'yoy_growth': 'YoY Growth (%)', 'vehicle_category': 'Vehicle Category'}
)
st.plotly_chart(fig_yoy, use_container_width=True)

st.markdown("---")

# Top 10 manufacturers by registrations
top_mfrs = filtered_df.groupby('manufacturer')['registrations'].sum().sort_values(ascending=False).head(10).reset_index()
fig_bar = px.bar(top_mfrs, x='registrations', y='manufacturer', orientation='h',
                 title='Top 10 Manufacturers by Registrations')
st.plotly_chart(fig_bar, use_container_width=True)

# Heatmap of manufacturer performance YoY growth
heatmap_data = dfy_filtered.pivot_table(index='manufacturer', columns='year', values='yoy_growth').fillna(0)
fig_heatmap = px.imshow(
    heatmap_data,
    labels=dict(x="Year", y="Manufacturer", color="YoY Growth (%)"),
    x=heatmap_data.columns,
    y=heatmap_data.index,
    color_continuous_scale='RdYlGn',
    title="Manufacturer YoY Growth Heatmap"
)
st.plotly_chart(fig_heatmap, use_container_width=True)

st.markdown("---")

# Geographic: State-wise registrations
state_regs = filtered_df.groupby('state')['registrations'].sum().sort_values(ascending=False).reset_index()
fig_state = px.bar(state_regs, x='state', y='registrations', title="State-wise Registrations")
st.plotly_chart(fig_state, use_container_width=True)

st.markdown("---")

# Tabs for Growth Tables
tab1, tab2 = st.tabs(["YoY Growth Analysis", "QoQ Growth Analysis"])

with tab1:
    yoy_disp = dfy_filtered.copy()
    yoy_disp = yoy_disp[['year', 'vehicle_category', 'manufacturer', 'registrations', 'yoy_growth']]
    yoy_disp['Previous Year Registrations'] = yoy_disp.groupby(['vehicle_category', 'manufacturer'])['registrations'].shift(1)
    st.dataframe(yoy_disp.style.format({"yoy_growth": "{:.2f}"}).applymap(color_growth, subset=['yoy_growth']))

with tab2:
    qoq_disp = dfq_filtered.copy()
    qoq_disp = dfq_filtered[['year', 'quarter', 'vehicle_category', 'manufacturer', 'registrations', 'qoq_growth']].copy()
    qoq_disp['Previous Quarter Registrations'] = qoq_disp.groupby(['vehicle_category', 'manufacturer'])['registrations'].shift(1)
    st.dataframe(qoq_disp.style.format({"qoq_growth": "{:.2f}"}).applymap(color_growth, subset=['qoq_growth']))

# Footer and data source attribution
st.markdown("---")
st.markdown("Data Source: Official Vahan Dashboard and simulated datasets")
st.markdown("© 2025 Vehicle Registration Analytics Dashboard")
