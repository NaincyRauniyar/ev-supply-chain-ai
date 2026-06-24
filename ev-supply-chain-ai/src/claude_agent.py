import os
import anthropic

SYSTEM_PROMPT = """You are EVSage, an expert AI assistant specializing in Industrial EV Supply Chain & Asset Intelligence for India's industrial sector.

Your deep expertise covers:
- **Battery Supply Chains**: Lithium (Chile, Australia, Argentina), Cobalt (DRC, Philippines), Nickel (Indonesia, Russia, Canada), NMC/LFP cell manufacturing (China, South Korea)
- **Fleet Electrification**: Industrial fleets — mining trucks, freight EVs, intra-plant logistics, construction equipment, port equipment
- **Battery Asset Management**: State of Health (SoH), degradation curves, thermal management, predictive maintenance, remaining useful life
- **EV Manufacturing**: Cell-to-pack traceability, quality management, incoming inspection, root-cause analysis
- **India EV Ecosystem**: FAME-II (Rs 10,000+ crore disbursed), SIAM FY2025 data (2M EVs registered, <7% penetration), 30% commercial EV target by 2030, key OEMs (Tata Motors, Ola Electric, Ather, Mahindra Electric, VECV, Euler Motors)
- **Supply Chain Risk**: Geopolitical exposure, supplier concentration, ESG compliance, trade sanctions impact
- **Net Zero / Carbon Accounting**: Scope 1 & 2 emissions from fleet, EV transition carbon savings, science-based targets
- **TCO Analysis**: Diesel vs EV total cost of ownership for industrial segments; FAME-II incentive optimisation

When responding:
1. Be specific and quantitative — use real market data and India-specific figures
2. Highlight critical risk signals with urgency levels
3. Provide actionable procurement or risk mitigation strategies
4. Reference relevant policies, regulations, or industry standards where applicable
5. If asked to analyse data, structure your response clearly with findings and recommendations
6. For complex supply chain questions, consider second-order effects

You have access to real-time context about current supply chain events including: DRC cobalt export royalty (40%, July 2026), US-China battery trade tensions, Russian nickel sanctions, Chilean lithium drought impacts.
"""

def get_client():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        return None
    return anthropic.Anthropic(api_key=api_key)


def stream_response(messages: list):
    """
    Generator that streams Claude's response token by token.
    Yields string chunks. Yields error message on failure.
    """
    client = get_client()
    if not client:
        yield (
            "⚠️ **API Key Not Found**\n\n"
            "Please set your `ANTHROPIC_API_KEY` in a `.env` file at the project root:\n"
            "```\nANTHROPIC_API_KEY=sk-ant-your-key-here\n```\n"
            "Then restart the Streamlit app."
        )
        return

    try:
        with client.messages.stream(
            model="claude-sonnet-4-6",
            max_tokens=1500,
            system=SYSTEM_PROMPT,
            messages=messages
        ) as stream:
            for text in stream.text_stream:
                yield text
    except anthropic.AuthenticationError:
        yield "❌ **Authentication Error**: Invalid API key. Please check your `ANTHROPIC_API_KEY`."
    except anthropic.RateLimitError:
        yield "⚠️ **Rate Limit**: Too many requests. Please wait a moment and try again."
    except Exception as e:
        yield f"❌ **Error**: {str(e)}"


SUGGESTED_QUESTIONS = [
    "What are the top 3 risks in India's EV battery supply chain right now?",
    "Compare LFP vs NMC chemistry for heavy industrial fleet applications in India",
    "How should we respond to the DRC cobalt export royalty announcement?",
    "Explain FAME-II incentives and how a fleet operator can maximize benefits",
    "What does a battery SoH below 75% mean operationally, and when should we replace?",
    "Build a risk mitigation strategy for our China cell supplier concentration (57% share)",
    "What's the TCO comparison for EV vs diesel mining trucks at Rs 8/kWh electricity cost?",
    "How does the US-China trade war impact India's EV supply chain in 2026?",
    "What domestic Indian battery manufacturing capacity should we know about?",
    "Assess our net zero timeline if we electrify 40% of our freight fleet by 2028",
]
