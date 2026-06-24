import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from src.scenario_engine import SCENARIOS, simulate_scenario

st.set_page_config(page_title="Scenario Simulator · EV AI", page_icon="📊", layout="wide")

st.markdown("""
<h2 style="background:linear-gradient(90deg,#00C851,#00aaff);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:4px">
    📊 Disruption Scenario Simulator
</h2>
<p style="color:#90a4ae;margin-top:0">
    Model supply chain disruptions and their downstream impact on fleet costs, supply gaps, and net zero timelines
</p>
""", unsafe_allow_html=True)

st.divider()

# ── Sidebar: scenario controls ────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Simulation Parameters")

    scenario_options = {k: f"{v['icon']} {v['name']}" for k, v in SCENARIOS.items()}
    chosen_key = st.selectbox(
        "**Select Scenario**",
        options=list(scenario_options.keys()),
        format_func=lambda k: scenario_options[k]
    )

    severity_label = st.select_slider(
        "**Disruption Severity**",
        options=["mild", "moderate", "severe"],
        value="moderate",
        format_func=lambda x: {"mild": "🟡 Mild (20–30%)", "moderate": "🟠 Moderate (50–65%)", "severe": "🔴 Severe (80–100%)"}[x]
    )

    duration = st.slider("**Duration (months)**", min_value=1, max_value=24, value=6, step=1)

    st.divider()
    run_btn = st.button("▶️ Run Simulation", use_container_width=True, type="primary")
    st.caption("Results update instantly on parameter change.")

# ── Auto-run on load / on control change ─────────────────────────────────────
results = simulate_scenario(chosen_key, severity_label, duration)
scen    = results["scenario"]

# ── Scenario summary banner ───────────────────────────────────────────────────
sev_color = {"mild": "#ffcc00", "moderate": "#ff8800", "severe": "#ff2222"}[severity_label]
st.markdown(
    f"<div style='background:rgba(255,255,255,0.04);border-left:4px solid {sev_color};"
    f"padding:14px 20px;border-radius:0 10px 10px 0;margin-bottom:16px'>"
    f"<b style='font-size:1.1rem'>{scen['icon']} {scen['name']}</b><br>"
    f"<span style='color:#b0bec5'>{scen['description']}</span><br>"
    f"<span style='color:#aaa;font-size:0.85rem'>Affected materials: <b>{scen['material']}</b> · "
    f"Chemistries impacted: <b>{', '.join(scen['affected_chemistries'])}</b></span>"
    f"</div>",
    unsafe_allow_html=True
)

# ── KPI Cards ─────────────────────────────────────────────────────────────────
kpis = results["kpis"]
k1, k2, k3, k4, k5, k6 = st.columns(6)
kpi_data = [
    (k1, "Peak Price Increase",    kpis["peak_price_increase"],    "📈", "#ff4444"),
    (k2, "Max Supply Gap",         kpis["max_supply_gap"],          "⬇️", "#ff8800"),
    (k3, "Additional Cost",        kpis["additional_cost_crore"],   "💸", "#ffcc00"),
    (k4, "Vehicles Impacted",      kpis["vehicles_impacted"],       "🚛", "#aaaaff"),
    (k5, "Fleet Program Delay",    f"{kpis['fleet_delay_months']} mo","⏳","#ff8800"),
    (k6, "Net Zero Delay",         f"{kpis['net_zero_delay_months']} mo","🌿","#ff4444"),
]
for col, label, val, icon, color in kpi_data:
    col.markdown(
        f"<div style='background:rgba(255,255,255,0.04);border:1px solid {color}33;"
        f"border-radius:10px;padding:14px;text-align:center'>"
        f"<div style='font-size:1.6rem'>{icon}</div>"
        f"<div style='font-size:1.25rem;font-weight:700;color:{color}'>{val}</div>"
        f"<div style='font-size:0.78rem;color:#90a4ae;margin-top:3px'>{label}</div>"
        f"</div>",
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Charts Row ────────────────────────────────────────────────────────────────
ch1, ch2 = st.columns(2, gap="large")

with ch1:
    st.subheader("📈 Material Price Impact Over Time")
    months_all   = results["recovery_months"]
    prices_all   = results["recovery_prices"]
    disruption_m = results["months"]

    fig1 = go.Figure()
    # Recovery zone
    fig1.add_vrect(
        x0=duration, x1=max(months_all),
        fillcolor="rgba(0,200,81,0.06)", line_width=0,
        annotation_text="Recovery", annotation_position="top left",
        annotation_font=dict(color="#00C851", size=11)
    )
    # Disruption zone
    fig1.add_vrect(
        x0=0, x1=duration,
        fillcolor="rgba(255,60,60,0.05)", line_width=0,
        annotation_text="Disruption", annotation_position="top left",
        annotation_font=dict(color="#ff4444", size=11)
    )
    fig1.add_trace(go.Scatter(
        x=months_all, y=prices_all,
        name="Price Impact (%)",
        line=dict(color="#ff4444", width=3),
        fill="tozeroy", fillcolor="rgba(255,68,68,0.12)"
    ))
    fig1.add_hline(y=0, line_dash="dash", line_color="rgba(255,255,255,0.3)")
    fig1.update_layout(
        height=310, margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Price Increase (%)", xaxis_title="Month",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0"),
        legend=dict(orientation="h", y=1.08)
    )
    st.plotly_chart(fig1, use_container_width=True)

with ch2:
    st.subheader("⬇️ Supply Gap Trajectory")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=results["months"], y=results["gap_series"],
        name="Supply Gap (%)",
        line=dict(color="#ff8800", width=3),
        fill="tozeroy", fillcolor="rgba(255,136,0,0.15)"
    ))
    # Add threshold line at 20%
    fig2.add_hline(
        y=20, line_dash="dot", line_color="rgba(255,200,0,0.5)",
        annotation_text="Critical threshold (20%)",
        annotation_font=dict(color="#ffcc00", size=10)
    )
    fig2.update_layout(
        height=310, margin=dict(l=0,r=0,t=10,b=0),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Supply Gap (%)", xaxis_title="Month",
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)"),
        font=dict(color="#e0e0e0"),
        legend=dict(orientation="h", y=1.08)
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ── Alternative sourcing options ──────────────────────────────────────────────
st.subheader("🔄 Alternative Sourcing Options")
alt_rows = []
for alt in results["alternatives"]:
    risk_icon = {"LOW": "🟢", "MEDIUM": "🟡", "HIGH": "🔴"}.get(alt.get("risk", "MEDIUM"), "🟡")
    alt_rows.append({
        "Alternative Source":  alt["source"],
        "Availability":        alt["avail"],
        "Cost Premium":        alt["premium"],
        "Lead Time (weeks)":   alt.get("lead_weeks", "—"),
        "Risk":                f"{risk_icon} {alt.get('risk','—')}",
    })

alt_df = pd.DataFrame(alt_rows)
st.dataframe(alt_df, use_container_width=True, hide_index=True)

st.divider()

# ── AI Recommendations ────────────────────────────────────────────────────────
st.subheader("🎯 Recommended Response Actions")
for rec in results["recommendations"]:
    st.markdown(f"- {rec}")

st.info(
    "💡 **Next Step**: Open the **AI Assistant** tab to ask EVSage for a deep-dive on any of these recommendations, "
    "including supplier contact strategy, contract terms, and FAME-II incentive optimisation.",
    icon="🤖"
)
