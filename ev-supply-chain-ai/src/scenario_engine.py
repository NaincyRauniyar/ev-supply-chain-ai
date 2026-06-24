import numpy as np

# ── Scenario definitions ─────────────────────────────────────────────────────
SCENARIOS = {
    "cobalt_price_shock": {
        "name": "Cobalt Price Shock (DRC Royalty)",
        "description": "DRC 40% export royalty drives cobalt prices up sharply, heavily impacting NMC chemistry costs and availability.",
        "material": "Cobalt",
        "affected_chemistries": ["NMC"],
        "icon": "⛏️",
        "max_price_increase": {"mild": 0.25, "moderate": 0.55, "severe": 0.85},
        "max_supply_gap":     {"mild": 0.10, "moderate": 0.22, "severe": 0.38},
        "cost_multiplier": 1.2,
        "alternatives": [
            {"source": "Philippines Cobalt (Huayou)", "avail": "60%", "premium": "+18%", "lead_weeks": 8, "risk": "MEDIUM"},
            {"source": "Australian Cobalt Blue", "avail": "25%", "premium": "+28%", "lead_weeks": 14, "risk": "LOW"},
            {"source": "Pivot to LFP chemistry", "avail": "80%", "premium": "+5% cell cost", "lead_weeks": 18, "risk": "LOW"},
            {"source": "Secondary cobalt (battery recycling)", "avail": "12%", "premium": "+40%", "lead_weeks": 6, "risk": "LOW"},
        ],
        "recommendations": [
            "🔄 **Immediate**: Accelerate full fleet transition to LFP chemistry to eliminate cobalt dependency",
            "📦 **Week 1–2**: Activate strategic cobalt buffer — target 90-day inventory at pre-royalty prices",
            "🤝 **Month 1**: Fast-track offtake agreements with Philippine and Australian cobalt suppliers",
            "🔋 **Month 2**: Engage domestic battery recyclers (Attero, Lohum) for secondary cobalt pipeline",
            "📋 **Legal**: Trigger force majeure / price renegotiation clauses with NMC-dependent cell suppliers",
        ],
    },
    "lithium_shortage": {
        "name": "Lithium Supply Shortage (Atacama + Argentina)",
        "description": "Simultaneous Atacama drought and Argentine political instability reduce global lithium carbonate supply by 20–35%.",
        "material": "Lithium",
        "affected_chemistries": ["LFP", "NMC"],
        "icon": "⚡",
        "max_price_increase": {"mild": 0.18, "moderate": 0.38, "severe": 0.65},
        "max_supply_gap":     {"mild": 0.08, "moderate": 0.18, "severe": 0.32},
        "cost_multiplier": 1.0,
        "alternatives": [
            {"source": "Australian Spodumene (Pilbara Minerals)", "avail": "75%", "premium": "+20%", "lead_weeks": 10, "risk": "LOW"},
            {"source": "Zimbabwe Arcadia Lithium", "avail": "20%", "premium": "+32%", "lead_weeks": 16, "risk": "MEDIUM"},
            {"source": "Secondary lithium (recycled)", "avail": "12%", "premium": "+48%", "lead_weeks": 4, "risk": "LOW"},
            {"source": "Domestic: Tata Chemicals Li processing", "avail": "8%", "premium": "+55%", "lead_weeks": 8, "risk": "LOW"},
        ],
        "recommendations": [
            "🇦🇺 **Immediate**: Diversify lithium procurement to Australian spodumene on 12-month offtake contracts",
            "♻️ **Month 1**: Launch battery recycling program — target secondary lithium recovery from end-of-life packs",
            "📉 **Operational**: Prioritise fleet models with smaller battery packs to reduce per-vehicle lithium exposure",
            "🏭 **Strategic**: Accelerate Tata Chemicals and Amara Raja lithium processing capacity ramp",
            "🏛️ **Policy**: Coordinate with MNRE for strategic lithium reserve procurement under critical minerals programme",
        ],
    },
    "china_export_ban": {
        "name": "China Battery Cell Export Restriction",
        "description": "China restricts NMC/LFP cell exports amid US-China tech war spillover — affects 57% of India's cell supply.",
        "material": "Battery Cells",
        "affected_chemistries": ["LFP", "NMC"],
        "icon": "🚫",
        "max_price_increase": {"mild": 0.20, "moderate": 0.45, "severe": 0.80},
        "max_supply_gap":     {"mild": 0.15, "moderate": 0.35, "severe": 0.57},
        "cost_multiplier": 1.8,
        "alternatives": [
            {"source": "LG Energy Solution (South Korea)", "avail": "40%", "premium": "+28%", "lead_weeks": 12, "risk": "LOW"},
            {"source": "Samsung SDI (South Korea)", "avail": "25%", "premium": "+32%", "lead_weeks": 14, "risk": "LOW"},
            {"source": "Panasonic (Japan)", "avail": "15%", "premium": "+38%", "lead_weeks": 16, "risk": "LOW"},
            {"source": "Domestic PLI-backed capacity (Amara Raja, Tata Chemicals)", "avail": "10%", "premium": "+65%", "lead_weeks": 8, "risk": "LOW"},
        ],
        "recommendations": [
            "🇰🇷 **Immediate**: Emergency procurement from LG Energy Solution and Samsung SDI — issue RFQ within 48 hours",
            "🏭 **Month 1**: Advocate for PLI scheme expedited approvals for domestic cell manufacturing scale-up",
            "📊 **Operational**: Implement cell inventory rationing — priority allocation to critical industrial fleet segments",
            "🇯🇵 **Month 2**: Negotiate offtake from Panasonic Japan non-China production lines",
            "🔁 **Strategic**: Redesign cell sourcing strategy — cap China exposure at 30% maximum (current: 57%)",
        ],
    },
    "nickel_surge": {
        "name": "Nickel Price Surge (Russia Sanctions + Indonesia Ban)",
        "description": "EU sanctions on Norilsk combined with Indonesian ore export quota debate drives nickel prices to multi-year highs.",
        "material": "Nickel",
        "affected_chemistries": ["NMC"],
        "icon": "📈",
        "max_price_increase": {"mild": 0.20, "moderate": 0.42, "severe": 0.68},
        "max_supply_gap":     {"mild": 0.08, "moderate": 0.18, "severe": 0.30},
        "cost_multiplier": 0.9,
        "alternatives": [
            {"source": "Vale Canada (Sudbury — class-1 nickel)", "avail": "38%", "premium": "+22%", "lead_weeks": 10, "risk": "LOW"},
            {"source": "New Caledonia (SLN)", "avail": "18%", "premium": "+18%", "lead_weeks": 8, "risk": "MEDIUM"},
            {"source": "BHP Nickel West (Australia)", "avail": "20%", "premium": "+25%", "lead_weeks": 12, "risk": "LOW"},
            {"source": "Pivot to LFP (nickel-free chemistry)", "avail": "70%", "premium": "+4% cell cost", "lead_weeks": 18, "risk": "LOW"},
        ],
        "recommendations": [
            "🔄 **Immediate**: Pivot NMC specifications to LFP for all fleet segments tolerating slightly lower energy density",
            "🇨🇦 **Week 1**: Establish Canadian nickel supply agreements through Vale and Sherritt International",
            "📦 **Month 1**: Build 6-month nickel buffer inventory at current prices using commodity hedging",
            "🔁 **Financial**: Execute nickel forward contracts to lock in prices for NMC committed volumes",
            "🌏 **Diversify**: New Caledonia supply chains accessible via French trade relationships",
        ],
    },
    "multi_material_crisis": {
        "name": "Multi-Material Crisis (Simultaneous Disruption)",
        "description": "Concurrent disruption across cobalt, lithium, and cell supply chains — a worst-case resilience test scenario.",
        "material": "Multiple Materials",
        "affected_chemistries": ["LFP", "NMC"],
        "icon": "🚨",
        "max_price_increase": {"mild": 0.35, "moderate": 0.75, "severe": 1.30},
        "max_supply_gap":     {"mild": 0.20, "moderate": 0.45, "severe": 0.70},
        "cost_multiplier": 2.5,
        "alternatives": [
            {"source": "Emergency government procurement (MHI/MNRE)", "avail": "20%", "premium": "+55%", "lead_weeks": 6, "risk": "LOW"},
            {"source": "Battery recycling mobilisation", "avail": "15%", "premium": "+80%", "lead_weeks": 4, "risk": "LOW"},
            {"source": "Hybrid diesel-EV interim strategy", "avail": "85%", "premium": "+15%", "lead_weeks": 2, "risk": "LOW"},
            {"source": "Delay non-critical fleet electrification 12 months", "avail": "100%", "premium": "0%", "lead_weeks": 0, "risk": "LOW"},
        ],
        "recommendations": [
            "🚨 **Immediate**: Activate National EV Supply Chain Emergency Protocol — escalate to CXO and government liaison",
            "⏸️ **Week 1**: Temporary pause on new fleet electrification contracts pending supply stabilisation",
            "♻️ **Week 2**: Emergency battery recycling mobilisation — recover critical materials from end-of-life and second-life packs",
            "🚗 **Month 1**: Implement interim hybrid-electric fleet strategy to maintain electrification momentum",
            "🏛️ **Month 1**: G2G procurement corridors — India-Australia, India-Canada critical mineral supply agreements",
            "📋 **Convene**: Industry task force — SIAM + MHI + MNRE + battery makers + fleet operators within 2 weeks",
        ],
    },
}

# ── Cost-severity multipliers ─────────────────────────────────────────────────
SCENARIO_COST_BASE_CRORE_PER_MONTH = 620


def simulate_scenario(scenario_key: str, severity_label: str, duration_months: int) -> dict:
    """
    Run a supply chain disruption scenario simulation.

    Args:
        scenario_key: Key from SCENARIOS dict
        severity_label: 'mild', 'moderate', or 'severe'
        duration_months: 1-24

    Returns:
        dict with simulation results, KPIs, charts data, recommendations
    """
    scen = SCENARIOS[scenario_key]
    np.random.seed(42)

    max_price_pct = scen["max_price_increase"][severity_label] * 100
    max_gap_pct   = scen["max_supply_gap"][severity_label] * 100
    sev_factor    = {"mild": 0.3, "moderate": 0.65, "severe": 1.0}[severity_label]

    months = list(range(1, duration_months + 1))
    ramp   = duration_months // 3 + 1

    # ── Price impact trajectory ──────────────────────────────────────────────
    price_series = []
    for m in months:
        if m <= ramp:
            p = (m / ramp) * max_price_pct
        else:
            p = max_price_pct * (1 + np.random.normal(0, 0.04))
        price_series.append(round(p, 1))

    # ── Supply gap trajectory ────────────────────────────────────────────────
    gap_series = []
    for m in months:
        g = min(max_gap_pct, max_gap_pct * (m / max(1, ramp)))
        gap_series.append(round(g + np.random.normal(0, 1.0), 1))

    # ── Recovery projection (6 months post-disruption) ───────────────────────
    recovery_length = 6
    recovery_months = list(range(1, duration_months + recovery_length + 1))
    recovery_prices = price_series.copy()
    for i in range(1, recovery_length + 1):
        decay = max(0.0, price_series[-1] * (1 - i / recovery_length))
        recovery_prices.append(round(decay, 1))

    # ── KPI calculations ─────────────────────────────────────────────────────
    peak_price    = max(price_series)
    peak_gap      = max(gap_series)
    cost_crore    = round(sev_factor * duration_months * SCENARIO_COST_BASE_CRORE_PER_MONTH * scen["cost_multiplier"])
    veh_impacted  = int(sev_factor * duration_months * 380)
    fleet_delay   = int(sev_factor * duration_months * 2.2)
    nz_delay      = int(sev_factor * duration_months * 1.5)

    return {
        "scenario":         scen,
        "severity_label":   severity_label,
        "duration_months":  duration_months,
        "months":           months,
        "price_series":     price_series,
        "gap_series":       gap_series,
        "recovery_months":  recovery_months,
        "recovery_prices":  recovery_prices,
        "kpis": {
            "peak_price_increase":   f"+{peak_price:.0f}%",
            "max_supply_gap":        f"{peak_gap:.0f}%",
            "additional_cost_crore": f"₹{cost_crore:,} Cr",
            "vehicles_impacted":     f"{veh_impacted:,}",
            "fleet_delay_months":    fleet_delay,
            "net_zero_delay_months": nz_delay,
        },
        "alternatives":     scen["alternatives"],
        "recommendations":  scen["recommendations"],
    }
