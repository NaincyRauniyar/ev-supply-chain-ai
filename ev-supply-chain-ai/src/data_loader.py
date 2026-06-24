import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def get_supplier_data():
    """Returns list of global EV battery material suppliers with risk metadata."""
    return [
        # ── LITHIUM ──────────────────────────────────────────────────────────
        {"id": "L001", "name": "Albemarle / SQM (Atacama)", "country": "Chile", "flag": "🇨🇱",
         "lat": -23.5, "lon": -68.2, "material": "Lithium", "tier": 1,
         "capacity_kt_yr": 85, "supply_share_pct": 22, "risk_score": 48, "risk_level": "MEDIUM",
         "risk_reason": "Atacama drought reducing brine extraction; lithium nationalisation debate"},
        {"id": "L002", "name": "Pilbara Minerals", "country": "Australia", "flag": "🇦🇺",
         "lat": -21.2, "lon": 118.5, "material": "Lithium", "tier": 1,
         "capacity_kt_yr": 62, "supply_share_pct": 16, "risk_score": 18, "risk_level": "LOW",
         "risk_reason": "Stable; strong India-Australia bilateral trade (ECTA)"},
        {"id": "L003", "name": "Livent / Allkem (Salta)", "country": "Argentina", "flag": "🇦🇷",
         "lat": -24.8, "lon": -65.4, "material": "Lithium", "tier": 1,
         "capacity_kt_yr": 45, "supply_share_pct": 12, "risk_score": 42, "risk_level": "MEDIUM",
         "risk_reason": "Currency instability; government royalty renegotiation in progress"},
        # ── COBALT ───────────────────────────────────────────────────────────
        {"id": "C001", "name": "Glencore Katanga (DRC)", "country": "DRC", "flag": "🇨🇩",
         "lat": -10.7, "lon": 25.5, "material": "Cobalt", "tier": 1,
         "capacity_kt_yr": 42, "supply_share_pct": 18, "risk_score": 88, "risk_level": "HIGH",
         "risk_reason": "New 40% export royalty (Jul 2026); security incidents; ASM ESG exposure"},
        {"id": "C002", "name": "Huayou Philippines", "country": "Philippines", "flag": "🇵🇭",
         "lat": 9.5, "lon": 118.7, "material": "Cobalt", "tier": 1,
         "capacity_kt_yr": 15, "supply_share_pct": 6, "risk_score": 32, "risk_level": "MEDIUM",
         "risk_reason": "Weather disruption risk; limited scale vs demand"},
        # ── NICKEL ───────────────────────────────────────────────────────────
        {"id": "N001", "name": "Vale Indonesia (PTVI)", "country": "Indonesia", "flag": "🇮🇩",
         "lat": -2.5, "lon": 121.4, "material": "Nickel", "tier": 1,
         "capacity_kt_yr": 120, "supply_share_pct": 32, "risk_score": 38, "risk_level": "MEDIUM",
         "risk_reason": "Ore export quota debates; logistics complexity; processing capacity limits"},
        {"id": "N002", "name": "Norilsk Nickel", "country": "Russia", "flag": "🇷🇺",
         "lat": 69.3, "lon": 88.2, "material": "Nickel", "tier": 1,
         "capacity_kt_yr": 95, "supply_share_pct": 25, "risk_score": 80, "risk_level": "HIGH",
         "risk_reason": "EU/US sanctions escalation; payment processing blocked; reputational ESG risk"},
        {"id": "N003", "name": "Vale Canada (Sudbury)", "country": "Canada", "flag": "🇨🇦",
         "lat": 46.5, "lon": -81.0, "material": "Nickel", "tier": 1,
         "capacity_kt_yr": 55, "supply_share_pct": 14, "risk_score": 15, "risk_level": "LOW",
         "risk_reason": "Stable; strong ESG credentials; CETA facilitates India access"},
        # ── CELL MANUFACTURERS ────────────────────────────────────────────────
        {"id": "M001", "name": "CATL (Ningde)", "country": "China", "flag": "🇨🇳",
         "lat": 26.7, "lon": 119.5, "material": "LFP/NMC Cells", "tier": 0,
         "capacity_kt_yr": 450, "supply_share_pct": 35, "risk_score": 72, "risk_level": "HIGH",
         "risk_reason": "US-China trade war; potential export controls on battery IP; severe concentration risk"},
        {"id": "M002", "name": "BYD Battery (Shenzhen)", "country": "China", "flag": "🇨🇳",
         "lat": 22.5, "lon": 114.1, "material": "LFP Cells", "tier": 0,
         "capacity_kt_yr": 280, "supply_share_pct": 22, "risk_score": 68, "risk_level": "HIGH",
         "risk_reason": "Same geopolitical exposure as CATL; ~57% combined China concentration risk"},
        {"id": "M003", "name": "LG Energy Solution (Cheongju)", "country": "South Korea", "flag": "🇰🇷",
         "lat": 37.5, "lon": 127.0, "material": "NMC Cells", "tier": 0,
         "capacity_kt_yr": 180, "supply_share_pct": 14, "risk_score": 24, "risk_level": "LOW",
         "risk_reason": "Stable; high-quality NMC chemistry; CEPA trade facilitation with India"},
        {"id": "M004", "name": "Samsung SDI (Suwon)", "country": "South Korea", "flag": "🇰🇷",
         "lat": 37.3, "lon": 127.1, "material": "NMC Cells", "tier": 0,
         "capacity_kt_yr": 120, "supply_share_pct": 9, "risk_score": 20, "risk_level": "LOW",
         "risk_reason": "Technology leader for premium NMC; stable supply; solid India partnerships"},
    ]


def get_indian_facilities():
    """Returns list of Indian EV ecosystem ports and manufacturing facilities."""
    return [
        {"id": "P001", "name": "Mundra Port (Gujarat)", "type": "Port", "lat": 22.84, "lon": 69.70},
        {"id": "P002", "name": "JNPT Nhava Sheva (Mumbai)", "type": "Port", "lat": 18.95, "lon": 72.95},
        {"id": "P003", "name": "Chennai Port", "type": "Port", "lat": 13.08, "lon": 80.29},
        {"id": "E001", "name": "Tata Motors EV (Pune)", "type": "EV Manufacturer", "lat": 18.52, "lon": 73.86},
        {"id": "E002", "name": "Ola Electric Futurefactory (Hosur)", "type": "EV Manufacturer", "lat": 12.74, "lon": 77.83},
        {"id": "E003", "name": "Ather Energy (Hosur)", "type": "EV Manufacturer", "lat": 12.72, "lon": 77.80},
        {"id": "E004", "name": "Mahindra Electric (Chakan)", "type": "EV Manufacturer", "lat": 18.76, "lon": 73.87},
        {"id": "B001", "name": "Tata Chemicals Cell Plant (Gujarat)", "type": "Battery Plant", "lat": 22.30, "lon": 70.80},
        {"id": "B002", "name": "Amara Raja Batteries (Tirupati)", "type": "Battery Plant", "lat": 13.63, "lon": 79.40},
        {"id": "B003", "name": "Exide Industries (Haldia)", "type": "Battery Plant", "lat": 22.06, "lon": 88.07},
    ]


def get_fleet_data():
    """Returns realistic mock industrial EV fleet DataFrame."""
    np.random.seed(42)
    n = 820

    vehicle_types = ["Mining Truck", "Freight EV", "Intra-Plant Logistics", "Port Equipment", "Construction EV"]
    manufacturers = ["Tata Motors", "Mahindra Electric", "BYD (India)", "VECV", "Euler Motors"]
    locations = ["Mumbai", "Delhi NCR", "Chennai", "Pune", "Bengaluru", "Ahmedabad", "Kolkata"]

    records = []
    for i in range(n):
        age = np.random.randint(1, 54)
        soh = max(55.0, 100.0 - (age * 0.42) + np.random.normal(0, 4))
        cycles = int(age * np.random.randint(15, 28))
        chem = np.random.choice(["LFP", "NMC"], p=[0.60, 0.40])
        cap = np.random.choice([60, 80, 100, 150, 200, 240])
        maint_due = int(np.random.randint(-15, 120))

        if soh < 70:
            alert = "Battery Degradation ⚠️"
        elif maint_due < 0:
            alert = "Maintenance Overdue 🔧"
        elif np.random.random() < 0.05:
            alert = "Thermal Event 🌡️"
        else:
            alert = "Nominal ✅"

        records.append({
            "Vehicle ID": f"EV-{str(i+1).zfill(4)}",
            "Type": np.random.choice(vehicle_types, p=[0.20, 0.30, 0.25, 0.12, 0.13]),
            "Manufacturer": np.random.choice(manufacturers),
            "Chemistry": chem,
            "Capacity (kWh)": cap,
            "Age (months)": int(age),
            "SoH (%)": round(soh, 1),
            "Charge Cycles": cycles,
            "Daily Range (km)": max(50, int(np.random.normal(175, 50))),
            "Efficiency (kWh/km)": round(max(0.8, np.random.normal(1.85, 0.30)), 2),
            "Maintenance Due (days)": maint_due,
            "Location": np.random.choice(locations),
            "Alert": alert,
        })

    return pd.DataFrame(records)


def get_risk_events():
    """Returns current supply chain risk event log."""
    return [
        {"date": "2026-06-20", "severity": "CRITICAL", "material": "Cobalt", "flag": "🇨🇩",
         "headline": "DRC Announces 40% Export Royalty on Cobalt — Effective July 1",
         "detail": "Directly affects ~65% of global cobalt supply. Full cost pass-through to NMC cell buyers expected.",
         "price_impact": "+35%", "supply_impact": "-18%", "duration": "6–12 months",
         "action": "Accelerate LFP pivot; activate hedging contracts immediately"},

        {"date": "2026-06-18", "severity": "HIGH", "material": "LFP/NMC Cells", "flag": "🇨🇳",
         "headline": "US-China Battery Export Controls Signal Supply Disruption Risk",
         "detail": "USTR considering component restrictions. India-bound cell supply faces potential 6-week delay window.",
         "price_impact": "+22%", "supply_impact": "-12%", "duration": "3–9 months",
         "action": "Pre-buy 3-month cell inventory; fast-track South Korea supplier contracts"},

        {"date": "2026-06-14", "severity": "HIGH", "material": "Nickel", "flag": "🇷🇺",
         "headline": "New EU Sanctions Target Norilsk Export Licences",
         "detail": "Affects 25% of global class-1 nickel. Payment routing via non-sanctioned entities now under review.",
         "price_impact": "+28%", "supply_impact": "-15%", "duration": "Indefinite",
         "action": "Shift NMC to Indonesian/Canadian sources; explore LFP for lower-spec applications"},

        {"date": "2026-06-10", "severity": "MEDIUM", "material": "Lithium", "flag": "🇨🇱",
         "headline": "Atacama Drought Cuts Brine Extraction by 12%",
         "detail": "CODELCO reports water table at 15-year low. SQM and Albemarle reviewing force majeure provisions.",
         "price_impact": "+12%", "supply_impact": "-8%", "duration": "2–4 months",
         "action": "Increase Australian spodumene procurement; review lithium buffer stocks"},

        {"date": "2026-06-05", "severity": "MEDIUM", "material": "Copper", "flag": "🇵🇪",
         "headline": "Antapaccay & Las Bambas Mine Strikes Enter Week 3",
         "detail": "Labour action affecting ~8% of global copper supply. EV wiring harness costs rising.",
         "price_impact": "+8%", "supply_impact": "-5%", "duration": "1–3 months",
         "action": "Activate spot copper purchasing at current prices; monitor resolution"},

        {"date": "2026-05-28", "severity": "LOW", "material": "NMC Cells", "flag": "🇰🇷",
         "headline": "LG Energy Solution Cheongju Scheduled Maintenance (3 Weeks)",
         "detail": "Routine planned shutdown. 8% temporary capacity reduction. No long-term supply impact expected.",
         "price_impact": "+3%", "supply_impact": "-8% (temp)", "duration": "3 weeks",
         "action": "No action required — monitor delivery schedule"},
    ]


def get_material_risk_summary():
    """Returns material-level risk scores and trends."""
    return {
        "Cobalt":        {"score": 88, "trend": "↑↑", "color": "#ff2222"},
        "Nickel":        {"score": 74, "trend": "↑",  "color": "#ff6600"},
        "Battery Cells": {"score": 70, "trend": "↑",  "color": "#ff8800"},
        "Lithium":       {"score": 46, "trend": "→",  "color": "#ffcc00"},
        "Copper":        {"score": 38, "trend": "↑",  "color": "#ffdd44"},
        "Graphite":      {"score": 25, "trend": "↓",  "color": "#88cc00"},
        "Manganese":     {"score": 18, "trend": "→",  "color": "#00cc44"},
    }
