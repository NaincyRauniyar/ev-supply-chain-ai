import folium
from src.data_loader import get_supplier_data, get_indian_facilities


_MATERIAL_COLORS = {
    "Lithium":       "#00ff88",
    "Cobalt":        "#ff3333",
    "Nickel":        "#ffaa00",
    "LFP/NMC Cells": "#33aaff",
    "LFP Cells":     "#0088dd",
    "NMC Cells":     "#66bbff",
}

_RISK_COLORS = {
    "HIGH":   "#ff2222",
    "MEDIUM": "#ffaa00",
    "LOW":    "#00cc55",
}


def _route_weight(risk_level: str) -> int:
    return {"HIGH": 3, "MEDIUM": 2, "LOW": 1}.get(risk_level, 2)


def build_supply_chain_map(
    selected_materials: list = None,
    color_by: str = "risk"
) -> folium.Map:
    """
    Build and return a dark-themed Folium map of the EV supply chain.

    Args:
        selected_materials: List of material names to show (None = show all)
        color_by: "risk" (color by risk level) or "material" (color by material type)
    """
    suppliers  = get_supplier_data()
    facilities = get_indian_facilities()

    if selected_materials:
        suppliers = [s for s in suppliers if s["material"] in selected_materials]

    m = folium.Map(
        location=[20.0, 80.0],
        zoom_start=3,
        tiles="CartoDB dark_matter"
    )

    ports = [f for f in facilities if f["type"] == "Port"]

    # ── Indian facilities ──────────────────────────────────────────────────
    for fac in facilities:
        if fac["type"] == "Port":
            icon_color, icon_name = "blue", "anchor"
            tooltip_prefix = "⚓"
        elif fac["type"] == "EV Manufacturer":
            icon_color, icon_name = "green", "industry"
            tooltip_prefix = "🏭"
        else:
            icon_color, icon_name = "orange", "bolt"
            tooltip_prefix = "🔋"

        popup_html = (
            f"<div style='font-family:Arial;min-width:160px;'>"
            f"<b>{fac['name']}</b><br>"
            f"<span style='color:#aaa'>{fac['type']}</span>"
            f"</div>"
        )
        folium.Marker(
            location=[fac["lat"], fac["lon"]],
            popup=folium.Popup(popup_html, max_width=220),
            tooltip=f"{tooltip_prefix} {fac['name']}",
            icon=folium.Icon(color=icon_color, icon=icon_name, prefix="fa")
        ).add_to(m)

    # ── Supplier markers + shipping routes ────────────────────────────────
    for sup in suppliers:
        fill_color = (
            _RISK_COLORS.get(sup["risk_level"], "#ffffff")
            if color_by == "risk"
            else _MATERIAL_COLORS.get(sup["material"], "#ffffff")
        )
        radius = 7 + sup["supply_share_pct"] * 0.25

        popup_html = (
            f"<div style='font-family:Arial;min-width:210px;'>"
            f"<h4 style='margin:0 0 4px 0;color:#222'>{sup['name']}</h4>"
            f"<hr style='margin:4px 0'/>"
            f"<b>Material:</b> {sup['material']}<br>"
            f"<b>Country:</b> {sup['flag']} {sup['country']}<br>"
            f"<b>Supply Share:</b> {sup['supply_share_pct']}%<br>"
            f"<b>Capacity:</b> {sup['capacity_kt_yr']} KT/yr<br>"
            f"<b>Risk Level:</b> "
            f"<span style='color:{_RISK_COLORS[sup['risk_level']]};font-weight:bold'>{sup['risk_level']}</span>"
            f" ({sup['risk_score']}/100)<br>"
            f"<i style='color:#555;font-size:11px'>{sup['risk_reason']}</i>"
            f"</div>"
        )

        folium.CircleMarker(
            location=[sup["lat"], sup["lon"]],
            radius=radius,
            popup=folium.Popup(popup_html, max_width=260),
            tooltip=f"{sup['flag']} {sup['material']}: {sup['name']} — {sup['risk_level']} risk",
            color=fill_color,
            fill=True,
            fill_color=fill_color,
            fill_opacity=0.85,
            weight=2
        ).add_to(m)

        # Route to Indian port (cells → Chennai, raw materials → Mundra)
        if sup["material"] in ("LFP/NMC Cells", "LFP Cells", "NMC Cells"):
            port = next((p for p in ports if "Chennai" in p["name"]), ports[0])
        else:
            port = next((p for p in ports if "Mundra" in p["name"]), ports[0])

        folium.PolyLine(
            locations=[[sup["lat"], sup["lon"]], [port["lat"], port["lon"]]],
            color=_RISK_COLORS.get(sup["risk_level"], "#ffffff"),
            weight=_route_weight(sup["risk_level"]),
            opacity=0.7,
            tooltip=f"{sup['material']} route: {sup['country']} → {port['name']}"
        ).add_to(m)

    # ── Legend ─────────────────────────────────────────────────────────────
    legend_html = """
    <div style="
        position:fixed; bottom:28px; left:28px; z-index:1000;
        background:rgba(10,10,20,0.88); color:#e0e0e0;
        padding:14px 18px; border-radius:10px;
        font-family:Arial,sans-serif; font-size:12px;
        border:1px solid rgba(255,255,255,0.15); min-width:190px;">
      <b style="font-size:13px">⚡ EV Supply Chain Map</b><br><br>
      <b>Materials</b><br>
      <span style="color:#00ff88">■</span> Lithium &nbsp;
      <span style="color:#ff3333">■</span> Cobalt &nbsp;
      <span style="color:#ffaa00">■</span> Nickel<br>
      <span style="color:#33aaff">■</span> Battery Cells<br><br>
      <b>Risk Level</b><br>
      <span style="color:#ff2222">●</span> HIGH &nbsp;
      <span style="color:#ffaa00">●</span> MEDIUM &nbsp;
      <span style="color:#00cc55">●</span> LOW<br><br>
      <b>India Facilities</b><br>
      ⚓ Ports &nbsp; 🏭 EV Plants &nbsp; 🔋 Battery
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m
