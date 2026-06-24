# ⚡ EV Supply Chain & Asset Intelligence Platform

> AI-powered intelligence for India's Industrial EV Transition — Battery · Fleet · Net Zero

Built for **Hackathon 2026** | Theme: *AI for Industrial EV Supply Chain & Asset Intelligence: Accelerating Net Zero*

---

## 🎯 Problem Statement

India registered over **2 million EVs in FY2025**, yet industrial/commercial EV penetration remains below **2.5%** (SIAM data). The barrier is no longer financial — it's **operational intelligence**:

- Fleet operators lack tools to manage EV procurement, battery lifecycle, and maintenance with industrial rigour
- EV manufacturers face complex multi-tier supply chains (lithium, cobalt, nickel) that generic tools handle poorly
- India needs to hit **30% commercial EV penetration by 2030** — requiring an AI intelligence layer now

---

## 🚀 What This Platform Does

| Module | Capability |
|---|---|
| 🤖 **AI Assistant (EVSage)** | Claude-powered chat expert on EV supply chains, fleet TCO, battery chemistry, FAME-II |
| 🗺️ **Supply Chain Map** | Geospatial view of global battery material flows from mine → Indian plant |
| 📊 **Scenario Simulator** | What-if modeller for cobalt shocks, China export bans, lithium droughts |
| ⚡ **Fleet Dashboard** | Asset performance management for 820 industrial EVs — SoH, alerts, maintenance |
| 🔔 **Risk Monitor** | Live geopolitical + commodity risk signals with risk matrix |

---

## 🛠️ Tech Stack

- **Frontend/UI**: [Streamlit](https://streamlit.io) — multi-page app
- **AI Backend**: [Anthropic Claude](https://anthropic.com) (`claude-sonnet-4-6`) via streaming API
- **Geospatial**: [Folium](https://python-visualization.github.io/folium/) + [streamlit-folium](https://github.com/randyzwitch/streamlit-folium)
- **Charts**: [Plotly](https://plotly.com/python/)
- **Data**: Pandas + NumPy (realistic mock data, India-specific)
- **Config**: python-dotenv

---

## ⚙️ Setup & Running Locally

### 1. Prerequisites

- Python **3.10+**
- An [Anthropic API key](https://console.anthropic.com/) (free tier works)

### 2. Clone / Download

```bash
git clone https://github.com/YOUR_USERNAME/ev-supply-chain-ai.git
cd ev-supply-chain-ai
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

```bash
cp .env.example .env
```

Edit `.env` and add your key:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 5. Run the App

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501** 🎉

---

## 📁 Project Structure

```
ev-supply-chain-ai/
│
├── app.py                        # 🏠 Main dashboard (home page)
│
├── pages/
│   ├── 1_AI_Assistant.py         # 🤖 Claude-powered EV supply chain chat
│   ├── 2_Supply_Chain_Map.py     # 🗺️ Folium geospatial map
│   ├── 3_Scenario_Simulator.py   # 📊 What-if disruption modeller
│   ├── 4_Fleet_Dashboard.py      # ⚡ Industrial EV fleet APM
│   └── 5_Risk_Monitor.py         # 🔔 Live risk signals & risk matrix
│
├── src/
│   ├── __init__.py
│   ├── claude_agent.py           # Anthropic API streaming integration
│   ├── data_loader.py            # Mock data: suppliers, fleet, risk events
│   ├── map_builder.py            # Folium map construction logic
│   └── scenario_engine.py        # Disruption scenario simulation engine
│
├── docs/
│   └── architecture.md           # System architecture diagram & notes
│
├── .streamlit/
│   └── config.toml               # Dark theme configuration
│
├── .env.example                  # API key template
├── requirements.txt              # Python dependencies
├── .gitignore                    # Excludes .env, __pycache__, etc.
└── README.md                     # This file
```

---

## 🧠 AI Features Deep Dive

### 🤖 EVSage — AI Supply Chain Assistant
- Powered by **Claude Sonnet 4.6** with streaming responses
- Specialised system prompt with deep EV supply chain knowledge
- Knows: FAME-II, SIAM data, LFP vs NMC chemistry, Scope 1/2 carbon, India OEMs
- 10 pre-loaded expert questions to demo immediately
- Full conversation history maintained in session

### 🗺️ Supply Chain Map
- **14 global suppliers** across Lithium, Cobalt, Nickel, and Battery Cells
- **10 Indian facilities** — ports, EV manufacturers, battery plants
- Colour-coded by risk level (HIGH / MEDIUM / LOW) or material type
- Shipping routes drawn from each supplier to nearest Indian import port
- Marker size = supply share %; line width = risk severity

### 📊 Scenario Simulator
- **5 built-in scenarios**: Cobalt shock, Lithium shortage, China cell ban, Nickel surge, Multi-material crisis
- 3 severity levels × 1–24 month duration = unlimited combinations
- Outputs: price trajectory, supply gap curve, cost impact (₹ Crore), fleet delay, net zero delay
- Alternative sourcing table with availability %, cost premium, lead time
- Prioritised response action plan

### ⚡ Fleet Dashboard
- **820 simulated industrial EVs** with realistic battery degradation curves
- Filters: vehicle type, location, chemistry, SoH threshold, alert status
- SoH vs Age scatter plot with replace/monitor thresholds
- Battery health distribution, alert breakdown, fleet composition charts
- Exportable CSV fleet report

### 🔔 Risk Monitor
- **6 live risk events** with severity, price/supply impact, duration, recommended action
- **7-material risk heatmap** with 30-day trend sparklines
- **Risk matrix** (probability vs impact) — bubble size = supply concentration
- Filter events by severity level

---

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Streamlit Multi-Page App               │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐  │
│  │Home KPIs │ │AI Chat   │ │Geo Map   │ │Scenarios │  │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘  │
└─────────────────────────────────────────────────────────┘
           │              │           │          │
    ┌──────▼──────┐ ┌────▼────┐ ┌───▼───┐ ┌──▼───────┐
    │ Claude API  │ │ Folium  │ │Plotly │ │Scenario  │
    │ (Streaming) │ │  Maps   │ │Charts │ │ Engine   │
    └─────────────┘ └─────────┘ └───────┘ └──────────┘
           │
    ┌──────▼──────────────────────────────┐
    │  src/ Data Layer                    │
    │  claude_agent · data_loader         │
    │  map_builder · scenario_engine      │
    └─────────────────────────────────────┘
```

---

## 🌐 Deploying to Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set **Main file**: `app.py`
5. Under **Secrets**, add:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-your-key-here"
   ```
6. Click **Deploy** — live in ~2 minutes!

---

## 📋 Judging Criteria Alignment

| Criterion | Implementation |
|---|---|
| **Business Impact (25%)** | India-specific data, FAME-II, SIAM, 2030 targets, ₹ cost impact |
| **Technical Excellence (25%)** | Claude streaming, Folium maps, Plotly, multi-page Streamlit |
| **Innovation (15%)** | Real-time AI chat + scenario simulation + geospatial in one platform |
| **Scalability (20%)** | Modular src/ package; swap mock data for live APIs |
| **User Experience (15%)** | Dark theme, KPI cards, filters, export, suggested questions |

---

## 🔮 Future Roadmap

- [ ] Live AIS vessel tracking API integration
- [ ] Real commodity price feeds (LME, Bloomberg)
- [ ] Battery recycling supply chain module
- [ ] FAME-II subsidy calculator
- [ ] Multi-user authentication for enterprise deployment
- [ ] PDF report export for procurement teams

---

## 📄 License

MIT License — free to use, modify, and deploy.

---

*Built with ❤️ for India's EV future · Powered by Anthropic Claude*
