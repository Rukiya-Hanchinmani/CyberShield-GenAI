import os
import streamlit as st
from dotenv import load_dotenv
from PIL import Image
from google import genai

def load_css():
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# =========================================================
# CONFIG
# =========================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash"

if API_KEY:
    client = genai.Client(api_key=API_KEY)
else:
    client = None

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# THEME
# =========================================================

if "dark_mode" not in st.session_state:
    st.session_state["dark_mode"] = True

theme_class = "dark-theme" if st.session_state["dark_mode"] else "light-theme"

st.markdown(
    f"""
    <style>
        .stApp {{
            /* Theme is controlled by the toggle below */
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# PREMIUM DARK UI
# =========================================================

st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(35, 120, 255, .14), transparent 24%),
            radial-gradient(circle at 88% 18%, rgba(137, 78, 255, .13), transparent 25%),
            radial-gradient(circle at 55% 90%, rgba(0, 210, 170, .07), transparent 22%),
            #030713;
        color: #f4f7ff;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #071225 0%, #030713 100%);
        border-right: 1px solid rgba(90, 150, 255, .22);
    }

    [data-testid="stSidebar"] > div:first-child { padding-top: 1.2rem; }

    .brand {
        padding: 10px 12px 24px 12px;
    }

    .brand-title {
        font-size: 24px;
        font-weight: 900;
        letter-spacing: -.7px;
    }

    .brand-sub {
        color: #8192ad;
        font-size: 12px;
        margin-top: 4px;
    }

    /* ================= HERO ================= */
    .landing-hero {
        position: relative;
        overflow: hidden;
        min-height: 455px;
        border: 1px solid rgba(93, 157, 255, .30);
        border-radius: 30px;
        padding: 48px 54px;
        margin: 12px 0 28px 0;
        background:
            radial-gradient(circle at 78% 48%, rgba(54, 124, 255, .20), transparent 28%),
            radial-gradient(circle at 95% 10%, rgba(167, 88, 255, .18), transparent 22%),
            linear-gradient(135deg, rgba(9, 25, 53, .98), rgba(3, 8, 20, .99));
        box-shadow: 0 25px 80px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.04);
    }

    .landing-hero:before {
        content: "";
        position: absolute;
        width: 520px;
        height: 520px;
        right: -150px;
        top: -150px;
        border: 1px solid rgba(84, 154, 255, .13);
        border-radius: 50%;
        box-shadow: 0 0 0 55px rgba(84,154,255,.025), 0 0 0 110px rgba(84,154,255,.018);
    }

    .hero-grid {
        position: relative;
        z-index: 2;
        display: grid;
        grid-template-columns: 1.25fr .75fr;
        gap: 38px;
        align-items: center;
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 14px;
        border-radius: 999px;
        background: rgba(20, 210, 145, .10);
        border: 1px solid rgba(20, 230, 160, .28);
        color: #65f0b0;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: .6px;
        margin-bottom: 18px;
    }

    .live-dot {
        width: 7px;
        height: 7px;
        background: #55f2ae;
        border-radius: 50%;
        box-shadow: 0 0 14px #55f2ae;
    }

    .hero-kicker {
        color: #79baff;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero-title {
        font-size: clamp(48px, 6vw, 78px);
        line-height: .96;
        font-weight: 950;
        margin: 0;
        letter-spacing: -3px;
    }

    .hero-title span {
        background: linear-gradient(90deg, #62b9ff, #9b78ff, #df83ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-sub {
        font-size: 20px;
        line-height: 1.5;
        color: #d3def1;
        margin-top: 20px;
        max-width: 680px;
    }

    .hero-description {
        color: #8294b2;
        font-size: 14px;
        line-height: 1.7;
        max-width: 650px;
        margin-top: 13px;
    }

    .hero-pills {
        display: flex;
        flex-wrap: wrap;
        gap: 9px;
        margin-top: 25px;
    }


    .click-hint { color: #7184a2; font-size: 11px; margin-top: 8px; }

    .hero-pill {
        padding: 8px 12px;
        border-radius: 10px;
        background: rgba(255,255,255,.045);
        border: 1px solid rgba(140,170,220,.15);
        color: #aebed7;
        font-size: 12px;
    }

    /* Hero visual */
    .hero-visual {
        position: relative;
        min-height: 330px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .shield-ring {
        width: 260px;
        height: 260px;
        border-radius: 50%;
        border: 1px solid rgba(79, 161, 255, .32);
        box-shadow: 0 0 45px rgba(55, 130, 255, .16), inset 0 0 45px rgba(55, 130, 255, .08);
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
    }

    .shield-ring:before,
    .shield-ring:after {
        content: "";
        position: absolute;
        border-radius: 50%;
        border: 1px dashed rgba(100, 165, 255, .20);
    }

    .shield-ring:before { inset: 23px; }
    .shield-ring:after { inset: 48px; }

    .shield-core {
        width: 142px;
        height: 142px;
        border-radius: 34px;
        transform: rotate(45deg);
        background: linear-gradient(145deg, rgba(43, 125, 255, .22), rgba(126, 70, 255, .18));
        border: 1px solid rgba(119, 183, 255, .35);
        box-shadow: 0 0 50px rgba(48, 133, 255, .25);
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .shield-emoji {
        transform: rotate(-45deg);
        font-size: 75px;
        filter: drop-shadow(0 0 18px rgba(75,170,255,.55));
    }

    .status-card {
        position: absolute;
        right: -4px;
        bottom: 2px;
        width: 205px;
        padding: 15px;
        border-radius: 16px;
        background: rgba(5, 14, 30, .88);
        border: 1px solid rgba(90,155,255,.25);
        box-shadow: 0 18px 45px rgba(0,0,0,.35);
        backdrop-filter: blur(12px);
    }

    .status-top {
        display: flex;
        justify-content: space-between;
        color: #91a4c2;
        font-size: 10px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .status-safe {
        color: #55edac;
        font-size: 15px;
        font-weight: 900;
        margin-top: 6px;
    }

    .status-bar {
        height: 5px;
        border-radius: 99px;
        background: linear-gradient(90deg, #4de7ad 0%, #4dbbff 72%, rgba(255,255,255,.08) 72%);
        margin-top: 10px;
    }

    .status-meta {
        display: flex;
        justify-content: space-between;
        margin-top: 8px;
        color: #657793;
        font-size: 9px;
    }

    /* ================= STATS ================= */
    .stats-wrap { margin-bottom: 30px; }

    .stat {
        min-height: 142px;
        padding: 22px;
        border-radius: 20px;
        border: 1px solid rgba(112, 160, 225, .18);
        background: linear-gradient(145deg, rgba(12, 25, 49, .96), rgba(5, 11, 24, .98));
        box-shadow: 0 15px 40px rgba(0,0,0,.22);
        position: relative;
        overflow: hidden;
    }

    .stat:after {
        content: "";
        position: absolute;
        width: 90px;
        height: 90px;
        right: -35px;
        top: -35px;
        border-radius: 50%;
        background: rgba(68,139,255,.08);
    }

    .stat-icon { font-size: 26px; }
    .stat-number { font-size: 31px; font-weight: 950; margin-top: 5px; letter-spacing: -.8px; }
    .stat-label { color: #c8d4e7; font-size: 13px; font-weight: 700; }
    .stat-small { color: #6f819e; font-size: 11px; margin-top: 5px; }

    /* ================= SECTION ================= */
    .section-title {
        font-size: 30px;
        font-weight: 900;
        margin-top: 14px;
        margin-bottom: 4px;
        letter-spacing: -.8px;
    }

    .section-sub {
        color: #8494ae;
        margin-bottom: 18px;
        font-size: 14px;
    }

    /* ================= TOOL CARDS ================= */
    .tool-card {
        min-height: 230px;
        padding: 28px 22px 20px;
        border-radius: 22px;
        border: 1px solid rgba(95, 150, 230, .20);
        background: linear-gradient(160deg, rgba(11,25,48,.97), rgba(4,10,23,.98));
        text-align: center;
        box-shadow: 0 15px 38px rgba(0,0,0,.22);
        margin-bottom: 9px;
        transition: all .25s ease;
    }

    .tool-card:hover {
        transform: translateY(-4px);
        border-color: rgba(77, 165, 255, .52);
        box-shadow: 0 22px 50px rgba(20,100,220,.15);
    }

    .tool-icon {
        width: 70px;
        height: 70px;
        margin: 0 auto 14px;
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 34px;
        background: linear-gradient(145deg, rgba(45,120,255,.17), rgba(139,70,255,.13));
        border: 1px solid rgba(100,165,255,.20);
    }

    .tool-name { font-size: 18px; font-weight: 850; margin-bottom: 8px; }
    .tool-desc { color: #91a2bc; font-size: 12px; line-height: 1.55; min-height: 40px; }

    div[data-testid="stButton"] > button {
        background: linear-gradient(135deg, #123f7c, #26317e);
        border: 1px solid rgba(100,170,255,.30);
        color: white;
        min-height: 44px;
        border-radius: 12px;
        font-weight: 800;
        transition: all .2s ease;
    }

    div[data-testid="stButton"] > button:hover {
        border-color: #58adff;
        color: white;
        transform: translateY(-1px);
        box-shadow: 0 8px 25px rgba(35,120,255,.18);
    }

    /* ================= WORKFLOW ================= */
    .workflow {
        margin-top: 32px;
        padding: 28px;
        border-radius: 24px;
        border: 1px solid rgba(100,150,220,.20);
        background: linear-gradient(145deg, rgba(8,18,38,.92), rgba(4,9,20,.98));
    }

    .workflow-title { font-size: 24px; font-weight: 900; }
    .workflow-sub { color: #7f90aa; font-size: 13px; margin-top: 5px; margin-bottom: 20px; }

    .workflow-step {
        min-height: 130px;
        padding: 20px;
        border-radius: 17px;
        background: rgba(255,255,255,.025);
        border: 1px solid rgba(120,160,220,.12);
    }

    .workflow-number { color: #65b8ff; font-size: 11px; font-weight: 900; letter-spacing: 1.5px; }
    .workflow-icon { font-size: 28px; margin: 9px 0 6px; }
    .workflow-name { font-size: 14px; font-weight: 850; }
    .workflow-text { color: #7f90aa; font-size: 11px; line-height: 1.5; margin-top: 5px; }

    .tip {
        margin-top: 30px;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid rgba(40, 140, 255, .20);
        background: linear-gradient(145deg, rgba(8,27,55,.9), rgba(6,13,27,.9));
    }

    @media (max-width: 900px) {
        .landing-hero { padding: 32px 24px; }
        .hero-grid { grid-template-columns: 1fr; }
        .hero-visual { min-height: 260px; }
        .hero-title { font-size: 48px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# HELPERS
# =========================================================

TOOLS = {
    "📧 Phishing Detector": {
        "icon": "📧",
        "name": "Phishing Detector",
        "desc": "Detect phishing emails and messages instantly.",
    },
    "📱 Scam Message Analyzer": {
        "icon": "📱",
        "name": "Scam Message Analyzer",
        "desc": "Analyze SMS and WhatsApp scams.",
    },
    "🔗 URL Safety Checker": {
        "icon": "🔗",
        "name": "URL Safety Checker",
        "desc": "Check suspicious website URLs.",
    },
    "🖼️ Screenshot Security Analyzer": {
        "icon": "🖼️",
        "name": "Screenshot Security Analyzer",
        "desc": "Analyze screenshots for hidden threats.",
    },
    "🔐 Password Security": {
        "icon": "🔐",
        "name": "Password Security",
        "desc": "Check password strength and safety.",
    },
    "🤖 Cyber Security Chatbot": {
        "icon": "🤖",
        "name": "Cyber Security Chatbot",
        "desc": "Ask questions about cyber security.",
    },
}

OPTIONS = ["🏠 Home"] + list(TOOLS.keys())


def check_model():
    if client is None:
        st.error("❌ GEMINI_API_KEY is missing. Put it in your .env file.")
        return False
    return True


def generate_response(prompt, image=None):
    if not check_model():
        return None

    try:
        contents = [prompt] if image is None else [prompt, image]
        return client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
        )
    except Exception as error:
        error_text = str(error)

        if "429" in error_text or "RESOURCE_EXHAUSTED" in error_text:
            st.error(
                "⚠️ Gemini API quota/rate limit reached. "
                "Please wait and try again later."
            )
        elif "401" in error_text or "UNAUTHENTICATED" in error_text:
            st.error("❌ API key is invalid or not authenticated.")
        elif "404" in error_text or "NOT_FOUND" in error_text:
            st.error(
                f"❌ Gemini model is unavailable: {MODEL_NAME}. "
                "Check the current model available to your API project."
            )
        else:
            st.error(f"❌ Error generating analysis: {error_text}")

        return None


def go_to(page):
    st.session_state["page"] = page


def render_tool_card(page, key):
    data = TOOLS[page]

    st.markdown(
        f"""
        <div class="tool-card">
            <div class="tool-icon">{data["icon"]}</div>
            <div class="tool-name">{data["name"]}</div>
            <div class="tool-desc">{data["desc"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    button_text = "Chat Now →" if page == "🤖 Cyber Security Chatbot" else "Use Now →"

    if st.button(
        button_text,
        key=key,
        use_container_width=True,
    ):
        go_to(page)
        st.rerun()


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state["page"] = "🏠 Home"

current_page = st.session_state["page"]

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-title">🛡️ CyberShield AI</div>
            <div class="brand-sub">AI Powered Cyber Security</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("CHOOSE SECURITY TOOL")

    selected_from_sidebar = st.radio(
        "Security tools",
        OPTIONS,
        index=OPTIONS.index(current_page),
        label_visibility="collapsed",
    )

    if selected_from_sidebar != st.session_state["page"]:
        st.session_state["page"] = selected_from_sidebar
        st.rerun()

    st.markdown(
        """
        <div class="tip">
            <b>🛡️ Safety Tip of the Day</b><br><br>
            Never share OTP, PIN or password with anyone.<br>
            Stay alert, stay safe!
        </div>
        """,
        unsafe_allow_html=True,
    )

# =========================================================
# HOME
# =========================================================

if current_page == "🏠 Home":

    st.markdown(
        """
        <div class="landing-hero">
            <div class="hero-grid">
                <div>
                    <div class="hero-badge"><span class="live-dot"></span> AI PROTECTION ACTIVE</div>
                    <div class="hero-kicker">GENERATIVE AI CYBER SECURITY</div>
                    <h1 class="hero-title">CyberShield <span>AI</span></h1>
                    <div class="hero-sub">
                        Your intelligent first line of defense against phishing, scams,
                        suspicious links and digital threats.
                    </div>
                    <div class="hero-description">
                        Analyze messages, URLs, screenshots and passwords with AI-powered
                        security checks and receive clear, easy-to-understand recommendations.
                    </div>

                </div>

                <div class="hero-visual">
                    <div class="shield-ring">
                        <div class="shield-core">
                            <div class="shield-emoji">🛡️</div>
                        </div>
                    </div>
                    <div class="status-card">
                        <div class="status-top"><span>System Status</span><span>LIVE</span></div>
                        <div class="status-safe">● Protection Active</div>
                        <div class="status-bar"></div>
                        <div class="status-meta"><span>Threat Engine</span><span>ONLINE</span></div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("✨ Click a feature to learn more")
    p1, p2, p3, p4 = st.columns(4, gap="small")
    with p1:
        if st.button("🧠 AI-Powered Analysis", key="hero_ai", use_container_width=True):
            st.info("🧠 **AI-Powered Analysis:** CyberShield AI analyzes suspicious messages, scams, URLs and screenshots and explains the findings in simple language.")
    with p2:
        if st.button("⚡ Instant Results", key="hero_instant", use_container_width=True):
            st.info("⚡ **Instant Results:** Enter your input and click Analyze to receive a risk level, warning signs, explanation and safety advice.")
    with p3:
        if st.button("🛡️ 6 Security Tools", key="hero_tools", use_container_width=True):
            st.info("🛡️ **6 Security Tools:** Phishing Detector, Scam Message Analyzer, URL Safety Checker, Screenshot Security Analyzer, Password Security and Cyber Security Chatbot.")
    with p4:
        if st.button("🔒 Privacy First", key="hero_privacy", use_container_width=True):
            st.info("🔒 **Privacy First:** Never share real OTPs, PINs or passwords. Use this project for security awareness and safe testing.")

    s1, s2, s3, s4 = st.columns(4)

    with s1:
        st.markdown("""
        <div class="stat">
            <div class="stat-icon">🔎</div>
            <div class="stat-number">24/7</div>
            <div class="stat-label">Threat Detection</div>
            <div class="stat-small">Always ready to analyze</div>
        </div>
        """, unsafe_allow_html=True)

    with s2:
        st.markdown("""
        <div class="stat">
            <div class="stat-icon">⚡</div>
            <div class="stat-number">06</div>
            <div class="stat-label">Security Tools</div>
            <div class="stat-small">One intelligent dashboard</div>
        </div>
        """, unsafe_allow_html=True)

    with s3:
        st.markdown("""
        <div class="stat">
            <div class="stat-icon">🧠</div>
            <div class="stat-number">AI</div>
            <div class="stat-label">Smart Analysis</div>
            <div class="stat-small">Explainable security results</div>
        </div>
        """, unsafe_allow_html=True)

    with s4:
        st.markdown("""
        <div class="stat">
            <div class="stat-icon">🔐</div>
            <div class="stat-number">SAFE</div>
            <div class="stat-label">Privacy First</div>
            <div class="stat-small">Think before you click</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        """
        <div class="section-title">🛡️ Security Command Center</div>
        <div class="section-sub">
            Six intelligent tools to detect suspicious activity and understand cyber threats.
        </div>
        """,
        unsafe_allow_html=True,
    )

    tool_list = list(TOOLS.keys())

    cols = st.columns(3, gap="medium")
    for i, page in enumerate(tool_list[:3]):
        with cols[i]:
            render_tool_card(page, f"home_tool_top_{i}")

    cols = st.columns(3, gap="medium")
    for i, page in enumerate(tool_list[3:]):
        with cols[i]:
            render_tool_card(page, f"home_tool_bottom_{i}")

    with st.expander("⚡ How CyberShield AI Works — Click to open / close", expanded=True):
        st.caption("From suspicious input to a clear security decision — click any step below to learn more.")

        h1, h2, h3, h4 = st.columns(4, gap="medium")

        with h1:
            st.markdown("""
            <div class="workflow-step">
                <div class="workflow-number">01 / INPUT</div>
                <div class="workflow-icon">📄</div>
                <div class="workflow-name">Provide an Input</div>
                <div class="workflow-text">Message, URL, screenshot or password.</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("📄 Learn about Input", key="workflow_input", use_container_width=True):
                st.info("📄 **INPUT:** You provide a message, URL, screenshot or password that you want CyberShield AI to check.")

        with h2:
            st.markdown("""
            <div class="workflow-step">
                <div class="workflow-number">02 / ANALYZE</div>
                <div class="workflow-icon">🧠</div>
                <div class="workflow-name">AI Analysis</div>
                <div class="workflow-text">AI checks the input for suspicious patterns.</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🧠 Learn about AI Analysis", key="workflow_analysis", use_container_width=True):
                st.info("🧠 **AI ANALYSIS:** The security-focused AI prompt examines the input and explains important findings in simple language.")

        with h3:
            st.markdown("""
            <div class="workflow-step">
                <div class="workflow-number">03 / DETECT</div>
                <div class="workflow-icon">🚨</div>
                <div class="workflow-name">Risk Detection</div>
                <div class="workflow-text">Threat indicators and risk level are identified.</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🚨 Learn about Risk Detection", key="workflow_risk", use_container_width=True):
                st.warning("🚨 **RISK DETECTION:** The system looks for suspicious patterns, phishing signs, scam indicators and other threats.")

        with h4:
            st.markdown("""
            <div class="workflow-step">
                <div class="workflow-number">04 / PROTECT</div>
                <div class="workflow-icon">🛡️</div>
                <div class="workflow-name">Safety Recommendation</div>
                <div class="workflow-text">Get clear advice on what to do next.</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🛡️ Learn about Recommendation", key="workflow_recommendation", use_container_width=True):
                st.success("🛡️ **RECOMMENDATION:** You receive clear safety advice explaining what you should do next to stay protected.")

# =========================================================

# PHISHING DETECTOR
# =========================================================

elif current_page == "📧 Phishing Detector":

    st.header("📧 AI Phishing Attack Detector")

    message = st.text_area(
        "Paste Email / Message",
        height=200,
        placeholder="Example: You won ₹50,000. Click this link and share OTP.",
    )

    if st.button("🔍 Analyze for Phishing", use_container_width=True):
        if not message.strip():
            st.warning("⚠️ Please enter a message.")
        else:
            prompt = f"""
You are CyberShield AI, a cybersecurity assistant.

Analyze the following message for phishing.

Give:
THREAT LEVEL: LOW / MEDIUM / HIGH / CRITICAL
RISK SCORE: 0-100
ATTACK TYPE:
WARNING SIGNS:
EXPLANATION:
SAFETY ADVICE:

Message:
{message}
"""
            with st.spinner("🛡️ Analyzing..."):
                response = generate_response(prompt)

            if response:
                st.success("✅ Analysis Complete")
                st.write(response.text)

# =========================================================
# SCAM MESSAGE ANALYZER
# =========================================================

elif current_page == "📱 Scam Message Analyzer":

    st.header("📱 AI Scam Message Analyzer")

    message = st.text_area(
        "Paste SMS / WhatsApp Message",
        height=200,
        placeholder="Example: Your KYC expired. Share OTP now.",
    )

    if st.button("🔍 Analyze Scam", use_container_width=True):
        if not message.strip():
            st.warning("⚠️ Please enter a message.")
        else:
            prompt = f"""
You are CyberShield AI.

Analyze this SMS or WhatsApp message for scams.

Check:
- OTP Scam
- Banking Scam
- KYC Scam
- Job Scam
- Lottery Scam
- Investment Scam
- Fake Customer Support
- Phishing

Give:
DANGER LEVEL: LOW / MEDIUM / HIGH / CRITICAL
RISK SCORE: 0-100
SCAM TYPE:
WARNING SIGNS:
EXPLANATION:
SAFETY ADVICE:

Message:
{message}
"""
            with st.spinner("🛡️ Analyzing scam..."):
                response = generate_response(prompt)

            if response:
                st.success("✅ Scam Analysis Complete")
                st.write(response.text)

# =========================================================
# URL SAFETY CHECKER
# =========================================================

elif current_page == "🔗 URL Safety Checker":

    st.header("🔗 AI URL Safety Checker")

    url = st.text_input(
        "Enter Website URL",
        placeholder="https://example.com",
    )

    if st.button("🔍 Check URL", use_container_width=True):
        if not url.strip():
            st.warning("⚠️ Please enter URL.")
        else:
            prompt = f"""
You are CyberShield AI.

Analyze this URL for security risks.

Check:
- Suspicious domain
- Typosquatting
- Fake websites
- Phishing patterns
- Suspicious login pages

Give:
RISK SCORE: 0-100
THREAT LEVEL: LOW / MEDIUM / HIGH / CRITICAL
WARNING SIGNS:
EXPLANATION:
SAFETY RECOMMENDATION:

URL:
{url}
"""
            with st.spinner("🛡️ Checking URL..."):
                response = generate_response(prompt)

            if response:
                st.success("✅ URL Analysis Complete")
                st.write(response.text)

# =========================================================
# SCREENSHOT ANALYZER
# =========================================================

elif current_page == "🖼️ Screenshot Security Analyzer":

    st.header("🖼️ AI Screenshot Security Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Screenshot",
        type=["png", "jpg", "jpeg"],
    )

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Screenshot", use_container_width=True)

        if st.button("🔍 Analyze Screenshot", use_container_width=True):
            prompt = """
You are CyberShield AI.

Analyze this screenshot for cybersecurity threats.

Detect:
- Phishing messages
- OTP scams
- Banking scams
- Fake payment requests
- Fake login pages
- Suspicious links

Give:
THREAT LEVEL: LOW / MEDIUM / HIGH / CRITICAL
RISK SCORE: 0-100
THREAT TYPE:
WARNING SIGNS:
EXPLANATION:
SAFETY ADVICE:
"""
            with st.spinner("🛡️ Analyzing screenshot..."):
                response = generate_response(prompt, image)

            if response:
                st.success("✅ Screenshot Analysis Complete")
                st.write(response.text)

# =========================================================
# PASSWORD SECURITY
# =========================================================

elif current_page == "🔐 Password Security":

    st.header("🔐 AI Password Security Checker")

    password = st.text_input(
        "Enter Password",
        type="password",
    )

    if st.button("🔍 Check Password", use_container_width=True):
        if not password:
            st.warning("⚠️ Please enter a password.")
        else:
            score = 0

            if len(password) >= 8:
                score += 25
            if len(password) >= 12:
                score += 15
            if any(c.isupper() for c in password):
                score += 15
            if any(c.islower() for c in password):
                score += 15
            if any(c.isdigit() for c in password):
                score += 15
            if any(not c.isalnum() for c in password):
                score += 15

            st.subheader("🛡️ Password Report")
            st.write(f"Security Score: {score}/100")
            st.progress(min(score, 100) / 100)

            if score >= 80:
                st.success("🟢 Strong Password")
            elif score >= 50:
                st.warning("🟡 Medium Password")
            else:
                st.error("🔴 Weak Password")

            st.info("💡 Never share your password or OTP.")

# =========================================================
# CYBER SECURITY CHATBOT
# =========================================================

elif current_page == "🤖 Cyber Security Chatbot":

    st.header("🤖 Cyber Security Chatbot")

    question = st.text_area(
        "Ask your cybersecurity question",
        height=150,
        placeholder="Example: What is phishing?",
    )

    if st.button("💬 Ask CyberShield AI", use_container_width=True):
        if not question.strip():
            st.warning("⚠️ Please enter a question.")
        else:
            prompt = f"""
You are CyberShield AI, a cybersecurity education assistant.

Answer the user's question in simple language.

You can explain:
- Phishing
- Malware
- Ransomware
- Online scams
- Password safety
- Privacy
- Safe browsing

Do not provide instructions for breaking into systems, stealing credentials,
bypassing security, or harming others.

Question:
{question}
"""
            with st.spinner("🛡️ Thinking..."):
                response = generate_response(prompt)

            if response:
                st.success("✅ CyberShield AI Response")
                st.write(response.text)