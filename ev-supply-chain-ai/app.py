import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="EV Supply Chain AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Page header ──────────────────────────────────────────────────────────────
st.markdown("""
<div style="
    background: linear-gradient(135deg, #0a1628 0%, #0d2137 50%, #0a1628 100%);
    border: 1px solid rgba(0,200,81,0.3);
    border-radius: 14px;
    padding: 24px 32px;
    margin-bottom: 20px;">
  <h1 style="
    margin:0;
    font-size:2.2rem;
    background: linear-gradient(90deg, #00C851, #00aaff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;">
    ⚡ EV Supply Chain & Asset Intelligence
  </h1>
  <p style="margin:6px 0 0 0; color:#90a4ae; font-size:1rem;">
    AI-powered intelligence for India's Industrial EV Transition &nbsp;|&nbsp;
    Battery · Fleet · Net Zero &nbsp;|&nbsp;
    <span style="color:#00C851">●</span> Live
  </p>
</div>
""", unsafe_allow_html=True)

# ── KPI Row ──────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Industrial EV Adoption", "6.8%",  "+1.2% YoY",  help="vs 30% target by 2030 (SIAM)")
k2.metric("Active Supply Risks",    "7",      "+3 this week", delta_color="inverse")
k3.metric("Avg Fleet Battery SoH",  "84.3%",  "-2.1%",       delta_color="inverse")
k4.metric("CO₂ Saved (MTons)",      "12,450", "+890 MTons")
k5.metric("Fleet EVs Monitored",    "820",    "+48 this month")

st.divider()

# ── Row 1: Electrification progress + Risk signals ───────────────────────────
col_chart, col_risk = st.columns([3, 2], gap="large")

with col_chart:
    st.subheader("📈 Fleet Electrification Progress vs Target")

    months = pd.date_range("2023-01-01", periods=24, freq="ME")
    actual = [1.2,1.4,1.7,2.0,2.3,2.6,2.9,3.2,3.6,4.0,
              4.4,4.9,5.3,5.8,6.2,6.5,6.8,7.1, None,None,None,None,None,None]
    target = [2.0,2.5,3.0,3.5,4.1,4.7,5.3,6.0,6.7,7.5,
              8.3,9.2,10.1,11.0,12.0,13.1,14.2,15.3,16.5,17.8,19.1,20.5,22.0,23.5]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=actual, name="Actual",
                             line=dict(color="#00C851", width=3),
                             fill="tozeroy", fillcolor="rgba(0,200,81,0.1)"))
    fig.add_trace(go.Scatter(x=months, y=target, name="2030 Target Path",
                             line=dict(color="#00aaff", width=2, dash="dash")))
    fig.update_layout(
        height=300, margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Industrial EV Penetration (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig, use_container_width=True)

with col_risk:
    st.subheader("🔴 Live Supply Risk Signals")
    risks = [
        ("🔴", "Cobalt (DRC)",       "40% export royalty — July 1",    "↑35% cost impact"),
        ("🔴", "Cells (China)",       "US-China trade controls signal",  "6-wk supply delay risk"),
        ("🔴", "Nickel (Russia)",     "New EU sanctions on Norilsk",     "↑28% cost impact"),
        ("🟡", "Lithium (Chile)",     "Atacama drought — 12% cut",       "↑12% cost impact"),
        ("🟡", "Copper (Peru)",       "Mine strikes entering week 3",    "↑8% cost impact"),
        ("🟢", "NMC Cells (Korea)",  "LG scheduled maintenance (3wk)",  "Temporary 8% reduction"),
    ]
    for dot, material, event, impact in risks:
        st.markdown(
            f"{dot} **{material}**<br>"
            f"<span style='font-size:0.85rem;color:#bbb'>{event}</span><br>"
            f"<code style='font-size:0.78rem'>{impact}</code>",
            unsafe_allow_html=True
        )
    st.caption(f"Updated: {datetime.now().strftime('%d %b %Y %H:%M')}")

st.divider()

# ── Row 2: 3 charts ───────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3, gap="medium")

with c1:
    st.subheader("🔋 Battery SoH Distribution")
    health_df = pd.DataFrame({
        "SoH Range": ["95–100%", "85–95%", "75–85%", "65–75%", "<65%"],
        "Vehicles":  [145, 342, 218, 87, 28],
        "Color":     ["#00C851", "#44dd88", "#ffaa00", "#ff6600", "#ff2222"]
    })
    fig2 = go.Figure(go.Bar(
        x=health_df["SoH Range"], y=health_df["Vehicles"],
        marker_color=health_df["Color"],
        text=health_df["Vehicles"], textposition="outside"
    ))
    fig2.update_layout(
        height=260, margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="No. of Vehicles",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig2, use_container_width=True)

with c2:
    st.subheader("🌍 Cell Supplier Concentration")
    sup_df = pd.DataFrame({
        "Supplier Country": ["China (CATL+BYD)", "S. Korea (LG+SDI)", "India (domestic)", "Japan", "Other"],
        "Share %":          [57, 23, 8, 6, 6]
    })
    fig3 = px.pie(sup_df, values="Share %", names="Supplier Country",
                  color_discrete_sequence=["#ff4444","#00aaff","#00C851","#ffaa00","#888888"],
                  hole=0.42, height=260)
    fig3.update_layout(
        margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e0e0e0"),
        legend=dict(font=dict(size=11))
    )
    st.plotly_chart(fig3, use_container_width=True)

with c3:
    st.subheader("💨 Cumulative CO₂ Savings")
    quarters = ["Q1'24","Q2'24","Q3'24","Q4'24","Q1'25","Q2'25","Q3'25 E"]
    saved    = [4200,   5800,   7600,   9200,  10500, 12450, 14200]
    fig4 = go.Figure(go.Bar(
        x=quarters, y=saved,
        marker_color=["#00C851"]*6 + ["#44dd88"],
        text=[f"{v:,}" for v in saved], textposition="outside",
        textfont=dict(size=10)
    ))
    fig4.update_layout(
        height=260, margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="CO₂ Saved (MTons)",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0")
    )
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ── Navigation cards ──────────────────────────────────────────────────────────
st.subheader("🧭 Navigate to Module")
n1, n2, n3, n4, n5 = st.columns(5)

nav_cards = [
    ("🤖", "AI Assistant",       "Chat with EVSage — your EV supply chain expert",   "pages/1_AI_Assistant"),
    ("🗺️", "Supply Chain Map",   "Geospatial view of global battery material routes", "pages/2_Supply_Chain_Map"),
    ("📊", "Scenario Simulator",  "Model disruption what-ifs and their impacts",       "pages/3_Scenario_Simulator"),
    ("⚡", "Fleet Dashboard",    "Monitor 820 industrial EVs — battery & maintenance","pages/4_Fleet_Dashboard"),
    ("🔔", "Risk Monitor",       "Live geopolitical and supply risk signals",          "pages/5_Risk_Monitor"),
]
for col, (icon, title, desc, _) in zip([n1,n2,n3,n4,n5], nav_cards):
    col.markdown(
        f"<div style='background:rgba(0,200,81,0.06);border:1px solid rgba(0,200,81,0.2);"
        f"border-radius:10px;padding:14px;text-align:center;min-height:110px'>"
        f"<div style='font-size:1.8rem'>{icon}</div>"
        f"<div style='font-weight:600;margin:4px 0;color:#00C851'>{title}</div>"
        f"<div style='font-size:0.78rem;color:#90a4ae'>{desc}</div>"
        f"</div>",
        unsafe_allow_html=True
    )

st.markdown(
    "<br><div style='text-align:center;color:#546e7a;font-size:0.8rem'>"
    "⚡ EV Supply Chain AI Platform · Industrial EV Intelligence for India's 2030 Net Zero Goals · "
    "Built for Hackathon 2026"
    "</div>",
    unsafe_allow_html=True
)
