import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from src.data_loader import get_fleet_data

st.set_page_config(page_title="Fleet Dashboard · EV AI", page_icon="⚡", layout="wide")

st.markdown("""
<h2 style="background:linear-gradient(90deg,#00C851,#00aaff);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:4px">
    ⚡ Industrial EV Fleet Dashboard
</h2>
<p style="color:#90a4ae;margin-top:0">
    Real-time Asset Performance Management for 820 industrial EVs — battery health, maintenance, alerts
</p>
""", unsafe_allow_html=True)

st.divider()

@st.cache_data(ttl=300)
def load_fleet():
    return get_fleet_data()

df = load_fleet()

# ── Sidebar filters ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚡ Fleet Filters")

    vtype = st.multiselect("**Vehicle Type**", df["Type"].unique().tolist(),
                            default=df["Type"].unique().tolist())
    location = st.multiselect("**Location**", df["Location"].unique().tolist(),
                               default=df["Location"].unique().tolist())
    chemistry = st.multiselect("**Battery Chemistry**", ["LFP","NMC"], default=["LFP","NMC"])
    soh_range = st.slider("**Min Battery SoH (%)**", 55, 100, 55)
    alert_filter = st.multiselect(
        "**Alert Status**",
        df["Alert"].unique().tolist(),
        default=df["Alert"].unique().tolist()
    )
    st.divider()
    st.markdown(f"**Showing:** {len(df)} total EVs")

# Apply filters
mask = (
    df["Type"].isin(vtype) &
    df["Location"].isin(location) &
    df["Chemistry"].isin(chemistry) &
    (df["SoH (%)"] >= soh_range) &
    df["Alert"].isin(alert_filter)
)
fdf = df[mask].copy()

# ── KPI row ───────────────────────────────────────────────────────────────────
total     = len(fdf)
avg_soh   = fdf["SoH (%)"].mean()
critical  = (fdf["Alert"] != "Nominal ✅").sum()
maint_due = (fdf["Maintenance Due (days)"] < 0).sum()
thermal   = fdf["Alert"].str.contains("Thermal").sum()
rul_warn  = (fdf["SoH (%)"] < 75).sum()

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("Fleet Size",           f"{total:,}",        "in filter")
k2.metric("Avg Battery SoH",      f"{avg_soh:.1f}%",   f"{avg_soh-86:.1f}% vs benchmark", delta_color="normal" if avg_soh >= 80 else "inverse")
k3.metric("Active Alerts",        critical,             "need attention", delta_color="inverse")
k4.metric("Maintenance Overdue",  maint_due,            "vehicles", delta_color="inverse")
k5.metric("SoH < 75% (replace?)", rul_warn,             "vehicles", delta_color="inverse")

st.divider()

# ── Charts row ────────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3, gap="medium")

with c1:
    st.subheader("🔋 SoH Distribution")
    bins = [55,65,75,85,95,101]
    labels = ["55–65%","65–75%","75–85%","85–95%","95–100%"]
    colors = ["#ff2222","#ff6600","#ffaa00","#44cc88","#00C851"]
    counts = pd.cut(fdf["SoH (%)"], bins=bins, labels=labels, right=False).value_counts().reindex(labels).fillna(0)
    fig1 = go.Figure(go.Bar(
        x=labels, y=counts.values,
        marker_color=colors,
        text=counts.values.astype(int), textposition="outside"
    ))
    fig1.update_layout(
        height=280, margin=dict(l=0,r=0,t=5,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("🚛 Fleet by Type")
    type_counts = fdf["Type"].value_counts()
    fig2 = px.pie(
        values=type_counts.values, names=type_counts.index,
        color_discrete_sequence=["#00C851","#00aaff","#ffaa00","#ff6600","#aa66ff"],
        hole=0.40, height=280
    )
    fig2.update_layout(
        margin=dict(l=0,r=0,t=5,b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
        legend=dict(font=dict(size=10))
    )
    st.plotly_chart(fig2, use_container_width=True)

with c3:
    st.subheader("🔔 Alert Breakdown")
    alert_counts = fdf["Alert"].value_counts()
    alert_colors = {
        "Nominal ✅":             "#00C851",
        "Battery Degradation ⚠️": "#ff2222",
        "Maintenance Overdue 🔧": "#ffaa00",
        "Thermal Event 🌡️":      "#ff6600",
    }
    colors_list = [alert_colors.get(a, "#888") for a in alert_counts.index]
    fig3 = go.Figure(go.Bar(
        x=alert_counts.index, y=alert_counts.values,
        marker_color=colors_list,
        text=alert_counts.values, textposition="outside"
    ))
    fig3.update_layout(
        height=280, margin=dict(l=0,r=0,t=5,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)", tickangle=-20),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0", size=10)
    )
    st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ── SoH vs Age scatter ────────────────────────────────────────────────────────
st.subheader("🔍 Battery SoH vs Vehicle Age")
fig4 = px.scatter(
    fdf, x="Age (months)", y="SoH (%)",
    color="Chemistry", size="Capacity (kWh)",
    hover_data=["Vehicle ID","Type","Manufacturer","Alert"],
    color_discrete_map={"LFP":"#00C851","NMC":"#00aaff"},
    opacity=0.7, height=320
)
fig4.add_hline(y=75, line_dash="dash", line_color="#ff4444",
               annotation_text="Replace threshold (75%)",
               annotation_font=dict(color="#ff4444", size=11))
fig4.add_hline(y=85, line_dash="dot", line_color="#ffaa00",
               annotation_text="Monitor zone (85%)",
               annotation_font=dict(color="#ffaa00", size=11))
fig4.update_layout(
    margin=dict(l=0,r=0,t=10,b=0),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
    font=dict(color="#e0e0e0")
)
st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ── Vehicle table ─────────────────────────────────────────────────────────────
st.subheader(f"📋 Vehicle Detail — {len(fdf):,} vehicles")

col_search, col_sort = st.columns([3,1])
with col_search:
    search = st.text_input("Search by Vehicle ID", placeholder="e.g. EV-0042", label_visibility="collapsed")
with col_sort:
    sort_col = st.selectbox("Sort by", ["SoH (%)","Age (months)","Charge Cycles","Maintenance Due (days)"],
                             label_visibility="collapsed")

display_df = fdf.copy()
if search:
    display_df = display_df[display_df["Vehicle ID"].str.contains(search, case=False)]
display_df = display_df.sort_values(sort_col)

st.dataframe(
    display_df[[
        "Vehicle ID","Type","Manufacturer","Chemistry","Capacity (kWh)",
        "Age (months)","SoH (%)","Charge Cycles","Daily Range (km)",
        "Maintenance Due (days)","Location","Alert"
    ]],
    use_container_width=True,
    hide_index=True,
    column_config={
        "SoH (%)": st.column_config.ProgressColumn("SoH (%)", min_value=55, max_value=100, format="%.1f%%"),
        "Alert": st.column_config.TextColumn("Alert", width="medium"),
    },
    height=400
)

# ── Export ────────────────────────────────────────────────────────────────────
csv = display_df.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Export Fleet Data (CSV)", csv, "fleet_data.csv", "text/csv")
