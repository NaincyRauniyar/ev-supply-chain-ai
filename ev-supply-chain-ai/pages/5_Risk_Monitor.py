import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from src.data_loader import get_risk_events, get_material_risk_summary

st.set_page_config(page_title="Risk Monitor · EV AI", page_icon="🔔", layout="wide")

st.markdown("""
<h2 style="background:linear-gradient(90deg,#00C851,#00aaff);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:4px">
    🔔 Supply Chain Risk Monitor
</h2>
<p style="color:#90a4ae;margin-top:0">
    Live geopolitical, logistics, and commodity risk signals across EV battery material supply chains
</p>
""", unsafe_allow_html=True)

st.divider()

events  = get_risk_events()
summary = get_material_risk_summary()

# ── Overall risk score ────────────────────────────────────────────────────────
avg_risk = int(np.mean([v["score"] for v in summary.values()]))
overall_color = "#ff2222" if avg_risk >= 65 else "#ffaa00" if avg_risk >= 40 else "#00C851"
overall_label = "HIGH" if avg_risk >= 65 else "MEDIUM" if avg_risk >= 40 else "LOW"

top1, top2, top3 = st.columns([2,1,1])
with top1:
    critical_count = sum(1 for e in events if e["severity"] == "CRITICAL")
    high_count     = sum(1 for e in events if e["severity"] == "HIGH")
    st.markdown(
        f"<div style='background:rgba(255,34,34,0.08);border:1px solid #ff222244;"
        f"border-radius:12px;padding:18px 24px;'>"
        f"<span style='font-size:2rem;font-weight:700;color:{overall_color}'>{avg_risk}/100</span>"
        f"<span style='color:#90a4ae;margin-left:10px;font-size:1rem'>Overall Supply Risk Score</span><br>"
        f"<span style='color:{overall_color};font-size:0.95rem'>● {overall_label} RISK</span>"
        f" &nbsp;·&nbsp; {critical_count} CRITICAL &nbsp;·&nbsp; {high_count} HIGH alerts active"
        f"</div>",
        unsafe_allow_html=True
    )
with top2:
    st.metric("Materials at HIGH Risk", sum(1 for v in summary.values() if v["score"] >= 65),
              "immediate action needed", delta_color="inverse")
with top3:
    st.metric("Events This Week", len(events), "+3 since last week", delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

# ── Material risk bar chart ───────────────────────────────────────────────────
st.subheader("📊 Material Risk Scores")
materials = list(summary.keys())
scores    = [summary[m]["score"] for m in materials]
colors    = [summary[m]["color"] for m in materials]
trends    = [summary[m]["trend"] for m in materials]

fig = go.Figure(go.Bar(
    x=scores, y=materials,
    orientation="h",
    marker_color=colors,
    text=[f"{s} {t}" for s, t in zip(scores, trends)],
    textposition="outside",
    textfont=dict(size=12)
))
fig.add_vline(x=65, line_dash="dash", line_color="#ff4444",
              annotation_text="HIGH threshold", annotation_position="top",
              annotation_font=dict(color="#ff4444", size=11))
fig.add_vline(x=40, line_dash="dot", line_color="#ffaa00",
              annotation_text="MEDIUM threshold", annotation_position="bottom",
              annotation_font=dict(color="#ffaa00", size=11))
fig.update_layout(
    height=280, margin=dict(l=0,r=80,t=10,b=0),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(range=[0,110], gridcolor="rgba(255,255,255,0.08)", title="Risk Score (0–100)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
    font=dict(color="#e0e0e0")
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# ── Historical risk trend sparklines ─────────────────────────────────────────
st.subheader("📈 30-Day Risk Trend")
np.random.seed(7)
days = pd.date_range(end=datetime.today(), periods=30, freq="D")

trend_cols = st.columns(len(summary))
for col, (material, info) in zip(trend_cols, summary.items()):
    base = info["score"]
    noise = np.random.normal(0, 4, 30)
    spike = np.zeros(30)
    spike[-5:] = np.random.uniform(5, 15, 5)  # recent uptick
    series = np.clip(base - 12 + np.cumsum(noise * 0.15) + spike, 5, 100)

    fig_spark = go.Figure(go.Scatter(
        x=days, y=series,
        fill="tozeroy",
        fillcolor=f"{info['color']}22",
        line=dict(color=info["color"], width=2),
        mode="lines"
    ))
    fig_spark.update_layout(
        height=80, margin=dict(l=0,r=0,t=0,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(visible=False), yaxis=dict(visible=False, range=[0,105]),
        showlegend=False
    )
    col.markdown(f"<div style='text-align:center;font-size:0.75rem;color:{info['color']}'><b>{material}</b></div>",
                 unsafe_allow_html=True)
    col.plotly_chart(fig_spark, use_container_width=True)

st.divider()

# ── Live event feed ───────────────────────────────────────────────────────────
st.subheader("📰 Live Risk Event Feed")

sev_filter = st.multiselect(
    "Filter by severity:",
    ["CRITICAL","HIGH","MEDIUM","LOW"],
    default=["CRITICAL","HIGH","MEDIUM","LOW"],
    horizontal=True
)

filtered_events = [e for e in events if e["severity"] in sev_filter]

sev_styles = {
    "CRITICAL": ("🔴", "#ff2222", "rgba(255,34,34,0.10)"),
    "HIGH":     ("🟠", "#ff8800", "rgba(255,136,0,0.08)"),
    "MEDIUM":   ("🟡", "#ffcc00", "rgba(255,204,0,0.08)"),
    "LOW":      ("🟢", "#00C851", "rgba(0,200,81,0.06)"),
}

for event in filtered_events:
    dot, color, bg = sev_styles.get(event["severity"], ("⚪","#888","rgba(0,0,0,0.05)"))
    st.markdown(
        f"<div style='background:{bg};border-left:4px solid {color};"
        f"padding:14px 18px;border-radius:0 10px 10px 0;margin-bottom:12px'>"
        f"<div style='display:flex;justify-content:space-between;align-items:center'>"
        f"<span style='color:{color};font-weight:700;font-size:0.9rem'>{dot} {event['severity']}</span>"
        f"<span style='color:#90a4ae;font-size:0.82rem'>{event['date']} &nbsp;|&nbsp; {event['flag']} {event['material']}</span>"
        f"</div>"
        f"<div style='font-weight:600;margin:6px 0 4px 0;font-size:1rem'>{event['headline']}</div>"
        f"<div style='color:#b0bec5;font-size:0.87rem'>{event['detail']}</div>"
        f"<div style='margin-top:10px;display:flex;gap:20px;font-size:0.82rem'>"
        f"<span>💰 Price: <b style='color:{color}'>{event['price_impact']}</b></span>"
        f"<span>📦 Supply: <b style='color:{color}'>{event['supply_impact']}</b></span>"
        f"<span>⏳ Duration: <b>{event['duration']}</b></span>"
        f"</div>"
        f"<div style='margin-top:8px;background:rgba(255,255,255,0.05);"
        f"border-radius:6px;padding:6px 10px;font-size:0.83rem;color:#ccc'>"
        f"💡 <b>Recommended Action:</b> {event['action']}"
        f"</div>"
        f"</div>",
        unsafe_allow_html=True
    )

st.divider()

# ── Risk matrix ────────────────────────────────────────────────────────────────
st.subheader("🎯 Supply Risk Matrix — Probability vs Impact")

risk_matrix_data = {
    "Material":    ["Cobalt",    "Battery Cells","Nickel",    "Lithium",  "Copper",   "Graphite"],
    "Probability": [0.85,        0.72,           0.68,        0.45,       0.40,       0.20],
    "Impact":      [0.90,        0.88,           0.72,        0.85,       0.35,       0.25],
    "Supply Share":[24,          57,             39,          50,         10,         8],
    "Risk Level":  ["HIGH","HIGH","HIGH","MEDIUM","MEDIUM","LOW"],
}
rmd = pd.DataFrame(risk_matrix_data)

color_map = {"HIGH":"#ff2222","MEDIUM":"#ffaa00","LOW":"#00C851"}
rmd["Color"] = rmd["Risk Level"].map(color_map)

fig_matrix = go.Figure()
for idx, row in rmd.iterrows():
    fig_matrix.add_trace(go.Scatter(
        x=[row["Probability"]], y=[row["Impact"]],
        mode="markers+text",
        marker=dict(size=row["Supply Share"]*1.5, color=row["Color"], opacity=0.75,
                    line=dict(width=2, color=row["Color"])),
        text=[row["Material"]], textposition="top center",
        textfont=dict(color="#e0e0e0", size=11),
        name=row["Material"],
        showlegend=False
    ))

# Quadrant lines
fig_matrix.add_hline(y=0.5, line_dash="dot", line_color="rgba(255,255,255,0.2)")
fig_matrix.add_vline(x=0.5, line_dash="dot", line_color="rgba(255,255,255,0.2)")

fig_matrix.update_layout(
    height=340, margin=dict(l=0,r=0,t=10,b=0),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(title="Disruption Probability", range=[0,1.05],
               gridcolor="rgba(255,255,255,0.08)", tickformat=".0%"),
    yaxis=dict(title="Business Impact", range=[0,1.05],
               gridcolor="rgba(255,255,255,0.08)", tickformat=".0%"),
    font=dict(color="#e0e0e0"),
    annotations=[
        dict(x=0.82, y=0.95, text="⚠️ ACT NOW", showarrow=False,
             font=dict(color="#ff2222", size=11), bgcolor="rgba(255,34,34,0.1)"),
        dict(x=0.18, y=0.10, text="✅ MONITOR", showarrow=False,
             font=dict(color="#00C851", size=11), bgcolor="rgba(0,200,81,0.1)"),
    ]
)
st.plotly_chart(fig_matrix, use_container_width=True)

st.caption(
    "Bubble size = supply chain concentration share. "
    "Quadrant top-right = highest priority for immediate action."
)
