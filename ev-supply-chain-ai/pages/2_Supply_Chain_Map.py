import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
from streamlit_folium import st_folium
import pandas as pd
from src.data_loader import get_supplier_data, get_material_risk_summary
from src.map_builder import build_supply_chain_map

st.set_page_config(page_title="Supply Chain Map · EV AI", page_icon="🗺️", layout="wide")

st.markdown("""
<h2 style="background:linear-gradient(90deg,#00C851,#00aaff);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:4px">
    🗺️ EV Battery Supply Chain Map
</h2>
<p style="color:#90a4ae;margin-top:0">
    Geospatial view of critical battery material flows — from mine to Indian manufacturing plant
</p>
""", unsafe_allow_html=True)

st.divider()

# ── Sidebar controls ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🗺️ Map Controls")

    st.markdown("**Filter by Material**")
    all_materials = ["Lithium", "Cobalt", "Nickel", "LFP/NMC Cells", "LFP Cells", "NMC Cells"]
    selected = st.multiselect(
        "Show materials:", all_materials,
        default=all_materials,
        label_visibility="collapsed"
    )

    color_by = st.radio(
        "**Colour markers by:**",
        options=["risk", "material"],
        format_func=lambda x: "🔴 Risk Level" if x == "risk" else "🎨 Material Type",
        index=0
    )

    st.divider()
    st.markdown("**Map Legend**")
    st.markdown("""
🔴 **HIGH risk** supplier  
🟡 **MEDIUM risk** supplier  
🟢 **LOW risk** supplier  

⚓ Indian import port  
🏭 EV manufacturer  
🔋 Battery plant  

Marker **size** = supply share %  
Line **width** = risk severity  
""")

# ── Build map ─────────────────────────────────────────────────────────────────
with st.spinner("Loading supply chain map…"):
    fmap = build_supply_chain_map(
        selected_materials=selected if selected else None,
        color_by=color_by
    )

# ── Render map ────────────────────────────────────────────────────────────────
map_data = st_folium(fmap, width="100%", height=520, returned_objects=[])

st.divider()

# ── Supplier stats table ──────────────────────────────────────────────────────
st.subheader("📋 Supplier Risk Intelligence")

suppliers = get_supplier_data()
if selected:
    suppliers = [s for s in suppliers if s["material"] in selected]

rows = []
for s in suppliers:
    risk_badge = {"HIGH": "🔴 HIGH", "MEDIUM": "🟡 MEDIUM", "LOW": "🟢 LOW"}.get(s["risk_level"], s["risk_level"])
    rows.append({
        "Supplier": f"{s['flag']} {s['name']}",
        "Material": s["material"],
        "Country": s["country"],
        "Supply Share": f"{s['supply_share_pct']}%",
        "Capacity (KT/yr)": s["capacity_kt_yr"],
        "Risk Level": risk_badge,
        "Risk Score": s["risk_score"],
        "Key Risk": s["risk_reason"][:55] + "…",
    })

df = pd.DataFrame(rows).sort_values("Risk Score", ascending=False)
st.dataframe(df, use_container_width=True, hide_index=True,
             column_config={
                 "Risk Score": st.column_config.ProgressColumn("Risk Score", min_value=0, max_value=100, format="%d")
             })

st.divider()

# ── Material risk summary ─────────────────────────────────────────────────────
st.subheader("📊 Material Risk Heatmap")
risk_summary = get_material_risk_summary()

cols = st.columns(len(risk_summary))
for col, (material, info) in zip(cols, risk_summary.items()):
    score = info["score"]
    trend = info["trend"]
    color = info["color"]
    col.markdown(
        f"<div style='background:rgba(255,255,255,0.04);border:1px solid {color}44;"
        f"border-radius:10px;padding:12px;text-align:center;'>"
        f"<div style='font-size:1.5rem;font-weight:700;color:{color}'>{score}</div>"
        f"<div style='font-size:0.8rem;color:#ccc;margin:2px 0'>{material}</div>"
        f"<div style='color:{color}'>{trend}</div>"
        f"</div>",
        unsafe_allow_html=True
    )
