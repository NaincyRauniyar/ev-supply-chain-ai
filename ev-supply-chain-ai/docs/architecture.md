# Architecture Overview — EV Supply Chain AI

## System Design

```
User (Browser)
     │
     ▼
┌─────────────────────────────────────────────────────────────────┐
│              Streamlit Multi-Page Application                    │
│                                                                  │
│  app.py (Home)                                                  │
│  ├── KPI metrics row (fleet size, avg SoH, CO₂ saved, risks)   │
│  ├── Electrification progress chart vs 2030 target              │
│  ├── Live risk signals sidebar                                   │
│  ├── Battery SoH distribution chart                             │
│  ├── Cell supplier concentration pie chart                      │
│  └── CO₂ savings bar chart                                      │
│                                                                  │
│  pages/1_AI_Assistant.py                                        │
│  ├── Streaming chat UI (st.chat_message)                        │
│  ├── Pre-loaded suggested questions                             │
│  └── Conversation history in session state                      │
│                                                                  │
│  pages/2_Supply_Chain_Map.py                                    │
│  ├── Material & colour-mode filters (sidebar)                   │
│  ├── Folium dark map with CircleMarker + PolyLine               │
│  ├── Supplier risk intelligence table                           │
│  └── Material risk heatmap cards                                │
│                                                                  │
│  pages/3_Scenario_Simulator.py                                  │
│  ├── Scenario + severity + duration controls (sidebar)          │
│  ├── KPI impact cards (price, gap, cost, fleet delay)          │
│  ├── Price trajectory + supply gap charts                       │
│  ├── Alternative sourcing table                                 │
│  └── Prioritised response action plan                           │
│                                                                  │
│  pages/4_Fleet_Dashboard.py                                     │
│  ├── Multi-filter sidebar (type, location, chemistry, SoH)     │
│  ├── SoH distribution, fleet type pie, alert breakdown          │
│  ├── SoH vs Age scatter (replace/monitor thresholds)           │
│  ├── Searchable & sortable vehicle detail table                 │
│  └── CSV export                                                 │
│                                                                  │
│  pages/5_Risk_Monitor.py                                        │
│  ├── Overall risk score banner                                  │
│  ├── Material risk horizontal bar chart                         │
│  ├── 30-day sparkline trends                                    │
│  ├── Live event feed (filterable by severity)                   │
│  └── Risk matrix scatter (probability vs impact)               │
└─────────────────────────────────────────────────────────────────┘
           │                    │                    │
           ▼                    ▼                    ▼
┌─────────────────┐  ┌──────────────────┐  ┌────────────────────┐
│  Anthropic API  │  │  Folium Library  │  │  Plotly Library    │
│  claude-sonnet  │  │  CartoDB tiles   │  │  go, px charts     │
│  -4-6 streaming │  │  dark_matter map │  │  bar, scatter, pie │
└─────────────────┘  └──────────────────┘  └────────────────────┘
           │
┌──────────▼──────────────────────────────────────────────────────┐
│  src/ — Business Logic & Data Layer                             │
│                                                                  │
│  claude_agent.py                                                │
│  ├── SYSTEM_PROMPT (EVSage persona & deep knowledge)           │
│  ├── stream_response() — yields text chunks via SDK            │
│  └── SUGGESTED_QUESTIONS — 10 expert starter prompts           │
│                                                                  │
│  data_loader.py                                                 │
│  ├── get_supplier_data() — 14 global suppliers with risk meta  │
│  ├── get_indian_facilities() — 10 ports/plants/factories       │
│  ├── get_fleet_data() — 820 synthetic EV records (NumPy seed) │
│  ├── get_risk_events() — 6 current geopolitical risk events    │
│  └── get_material_risk_summary() — 7-material risk scores      │
│                                                                  │
│  map_builder.py                                                 │
│  ├── build_supply_chain_map() — returns folium.Map             │
│  ├── Supplier CircleMarker (size=supply_share, color=risk)     │
│  ├── PolyLine shipping routes (width=risk severity)            │
│  └── Indian facilities Marker (port/plant/battery icons)       │
│                                                                  │
│  scenario_engine.py                                             │
│  ├── SCENARIOS dict — 5 disruption scenarios with full config  │
│  ├── simulate_scenario() — returns price/gap/KPI time series   │
│  └── SCENARIO_COST_BASE_CRORE_PER_MONTH = ₹620 Cr baseline   │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow: AI Chat

```
User types question
       │
       ▼
st.session_state.messages  ←──── appended
       │
       ▼
claude_agent.stream_response(messages)
       │
       ▼
anthropic.Anthropic().messages.stream(
    model="claude-sonnet-4-6",
    system=SYSTEM_PROMPT,       ← EVSage persona
    messages=full_history       ← all turns
)
       │
       ▼
text_stream generator yields chunks
       │
       ▼
st.empty() placeholder updated token by token
       │
       ▼
Final response appended to session state
```

## Data Flow: Scenario Simulation

```
User selects: scenario_key + severity_label + duration_months
       │
       ▼
simulate_scenario(key, severity, duration)
       │
       ├── SCENARIOS[key] → config dict
       ├── max_price_increase[severity] → pct ceiling
       ├── max_supply_gap[severity]     → gap ceiling
       ├── ramp = duration // 3 + 1     → escalation period
       │
       ├── price_series[]  → ramp up, then plateau + noise
       ├── gap_series[]    → ramp up to max, + noise
       ├── recovery_prices[] → post-disruption exponential decay
       │
       └── kpis: peak price, max gap, cost (₹Cr), vehicles, delays
               │
               ▼
       Plotly charts + Streamlit KPI cards + alternatives table
```

## Key Design Decisions

1. **Streaming AI**: Uses Anthropic SDK's `.stream()` context manager so responses feel instant
2. **Session state for chat**: Full conversation history sent each turn — Claude has memory within session
3. **Seed-based mock data**: `np.random.seed(42)` ensures reproducible fleet data across page refreshes
4. **Dark CartoDB tiles**: Matches the app's dark theme seamlessly
5. **Modular pages/**: Each page is independently importable — easy to extend or replace with live data
6. **`@st.cache_data(ttl=300)`**: Fleet data cached for 5 minutes to avoid regeneration on every interaction

## Extending with Live Data

| Mock source | Replace with |
|---|---|
| `get_supplier_data()` | Supplier ERP / procurement database API |
| `get_fleet_data()` | IoT telematics platform (Tata Connected Vehicle, etc.) |
| `get_risk_events()` | News API + sanctions registry + LME price feed |
| `build_supply_chain_map()` | Live AIS vessel tracking (MarineTraffic API) |
| Scenario price series | Bloomberg commodity futures + ML price models |
