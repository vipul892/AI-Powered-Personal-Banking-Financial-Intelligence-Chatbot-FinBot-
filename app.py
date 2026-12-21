import streamlit as st
from textwrap import dedent
from html import escape

from authentication.session import (
    initialize_session,
    is_authenticated,
    logout_user
)

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="FinBot | Personal Banking",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. SESSION INITIALIZATION
# =====================================================

initialize_session()

st.markdown("""
<style>

/* =====================================================
   1. GOOGLE FONTS
===================================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0,0');


/* =====================================================
   2. GLOBAL APPLICATION
===================================================== */

.stApp {
    background: #F1F4FC;
    color: #102A43;
    font-family: 'Inter', sans-serif;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

#MainMenu,
footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}


/* =====================================================
   3. MATERIAL ICON FONT FIX
===================================================== */

[data-testid="stIconMaterial"],
.material-symbols-rounded {

    font-family: 'Material Symbols Rounded' !important;

    font-weight: normal !important;
    font-style: normal !important;

    font-size: 24px !important;
    line-height: 1 !important;

    letter-spacing: normal !important;
    text-transform: none !important;

    white-space: nowrap !important;
    word-wrap: normal !important;

    direction: ltr !important;

    font-feature-settings: 'liga' !important;
    -webkit-font-feature-settings: 'liga' !important;

    -webkit-font-smoothing: antialiased;
}


/* =====================================================
   4. SIDEBAR DESIGN
===================================================== */

[data-testid="stSidebar"] {

    background: linear-gradient(
        180deg,
        #102D4B 0%,
        #0B2946 100%
    ) !important;

    font-family: 'Inter', sans-serif;
}

/* Sidebar text */

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {

    color: #FFFFFF;
    font-family: 'Inter', sans-serif;
}

/* Sidebar divider */

[data-testid="stSidebar"] hr {
    border-color: #35516D;
}

/* Sidebar captions */

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    # color: #AFC3D9 !important;
    color: #11EDED !important;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.5px;
}


/* =====================================================
   5. SIDEBAR NAVIGATION BUTTONS
===================================================== */

[data-testid="stSidebar"] .stButton button {

    background: transparent !important;

    color: #E8F1FA !important;

    border: 1px solid transparent !important;

    border-radius: 9px !important;

    min-height: 44px;

    font-family: 'Inter', sans-serif;

    font-size: 14px;

    font-weight: 600;

    transition: all 0.2s ease;
}

/* Navigation hover */

[data-testid="stSidebar"] .stButton button:hover {

    background: #1C4770 !important;

    border-color: #35658F !important;

    color: #FFFFFF !important;
}

/* Active navigation */

[data-testid="stSidebar"] .stButton button[kind="primary"] {

    background: linear-gradient(
        90deg,
        #2878F0,
        #3692FF
    ) !important;

    color: #FFFFFF !important;

    border: none !important;

    box-shadow: 0 4px 12px rgba(40,120,240,0.25);
}


/* =====================================================
   6. SIDEBAR COLLAPSE BUTTON
===================================================== */

/* Collapse button positioning */

[data-testid="stSidebarCollapseButton"] {

    position: absolute !important;

    top: 10px !important;

    right: 10px !important;

    left: auto !important;

    z-index: 9999 !important;
}

/* Collapse button */

[data-testid="stSidebarCollapseButton"] button {

    background: rgba(255,255,255,0.10) !important;

    border: 1px solid rgba(255,255,255,0.15) !important;

    border-radius: 8px !important;

    color: #FFFFFF !important;

    width: 36px !important;

    height: 36px !important;

    transition: all 0.2s ease;
}

/* Collapse hover */

[data-testid="stSidebarCollapseButton"] button:hover {

    background: #2878F0 !important;

    border-color: #2878F0 !important;
}

/* Collapse icon */

[data-testid="stSidebarCollapseButton"] button
[data-testid="stIconMaterial"] {

    color: #FFFFFF !important;

    font-family: 'Material Symbols Rounded' !important;

    font-size: 23px !important;
}


/* =====================================================
   7. AUTHENTICATION PAGE
===================================================== */

.auth-heading {

    font-size: 25px;

    font-weight: 800;

    color: #102A43;

    margin-bottom: 5px;
}

.auth-subheading {

    font-size: 13px;

    color: #718096;

    margin-bottom: 22px;
}

.auth-security {

    background: #EAF7F1;

    border-radius: 9px;

    padding: 13px;

    text-align: center;

    font-size: 12px;

    color: #157347;

    margin-top: 20px;
}


/* =====================================================
   8. FORMS
===================================================== */

[data-testid="stForm"] {

    border: none;

    padding: 0;
}


/* =====================================================
   9. INPUT FIELDS
===================================================== */

.stTextInput input,
.stTextArea textarea {

    background: #FFFFFF !important;

    color: #102A43 !important;

    border: 1px solid #DCE7E3 !important;

    border-radius: 8px !important;

    font-family: 'Inter', sans-serif !important;

    font-size: 13px !important;
}

.stTextInput input {
    min-height: 43px;
}

.stTextInput input:focus,
.stTextArea textarea:focus {

    border-color: #159B78 !important;

    box-shadow: 0 0 0 2px rgba(21,155,120,0.10);
}

.stTextInput label,
.stTextArea label {

    color: #294B45 !important;

    font-size: 13px !important;

    font-weight: 600 !important;
}


/* =====================================================
   10. LOGIN AND SIGNUP BUTTONS
===================================================== */

.stFormSubmitButton button {

    background: linear-gradient(
        90deg,
        #11866A,
        #19A985
    ) !important;

    color: #FFFFFF !important;

    border: none !important;

    border-radius: 8px !important;

    min-height: 45px;

    font-family: 'Inter', sans-serif;

    font-weight: 700;

    transition: all 0.2s ease;
}

.stFormSubmitButton button:hover {

    background: #087C69 !important;

    box-shadow: 0 5px 15px rgba(17,134,106,0.2);

    transform: translateY(-1px);
}


/* =====================================================
   11. LOGIN AND SIGNUP TABS
===================================================== */

.stTabs [data-baseweb="tab-list"] {

    background: #E8F0ED;

    padding: 4px;

    border-radius: 9px;

    gap: 4px;
}

.stTabs [data-baseweb="tab"] {

    flex: 1;

    justify-content: center;

    color: #527168;

    font-family: 'Inter', sans-serif;

    font-size: 13px;

    font-weight: 600;

    border-radius: 7px;
}

.stTabs [aria-selected="true"] {

    background: #FFFFFF !important;

    color: #11866A !important;
}


/* =====================================================
   12. CHATBOT HEADER
===================================================== */

.chat-heading {

    font-size: 23px;

    font-weight: 800;

    color: #102A43;
}

.chat-subtitle {

    font-size: 13px;

    color: #536987;
}

.welcome-title {

    color: #102A43;

    font-size: 23px;

    font-weight: 800;
}

.welcome-description {

    color: #233D5C;

    font-size: 14px;

    line-height: 1.7;
}


/* =====================================================
   13. CHAT CONTAINERS
===================================================== */

[data-testid="stVerticalBlockBorderWrapper"] {

    border-radius: 15px;

    border-color: #DFE7F5;
}


/* =====================================================
   14. QUICK ACTION BUTTONS
===================================================== */

[class*="st-key-quick_"] .stButton button {

    background: #FFFFFF !important;

    color: #102A43 !important;

    border: 1px solid #D8E2F2 !important;

    border-radius: 12px !important;

    min-height: 52px;

    font-size: 13px;

    font-weight: 600;

    box-shadow: 0 3px 12px rgba(30,65,110,0.05);

    transition: all 0.2s ease;
}

[class*="st-key-quick_"] .stButton button:hover {

    background: #EAF2FF !important;

    border-color: #2878F0 !important;

    color: #1766D1 !important;
}


/* =====================================================
   15. CHAT MESSAGES
===================================================== */

[data-testid="stChatMessage"] {

    background: #FFFFFF;

    border: 1px solid #E0E8F5;

    border-radius: 15px;

    padding: 12px;

    margin-bottom: 12px;
}

/* User message */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {

    background: #DCEAFF;
}


/* =====================================================
   16. CHAT INPUT
===================================================== */

[data-testid="stChatInput"] {

    background: #FFFFFF;

    border: 1px solid #D5E1F2;

    border-radius: 15px;

    box-shadow: 0 4px 18px rgba(25,65,120,0.06);
}

[data-testid="stChatInput"] textarea {

    font-family: 'Inter', sans-serif !important;

    color: #102A43 !important;

    background: transparent !important;
}


/* =====================================================
   17. METRIC CARDS
===================================================== */

[data-testid="stMetric"] {

    background: #E7F7F0;

    border: 1px solid #C8E9DB;

    border-radius: 12px;

    padding: 13px;
}

[data-testid="stMetricValue"] {

    color: #087C42;

    font-weight: 800;
}


/* =====================================================
   18. DATAFRAME
===================================================== */

[data-testid="stDataFrame"] {

    border: 1px solid #DCE7F3;

    border-radius: 10px;

    overflow: hidden;
}


/* =====================================================
   19. GENERAL BUTTONS
===================================================== */

.stButton button {

    font-family: 'Inter', sans-serif;

    border-radius: 9px;

    font-weight: 600;

    transition: all 0.2s ease;
}


/* =====================================================
   20. RESPONSIVE DESIGN
===================================================== */

@media (max-width: 768px) {

    .block-container {

        padding: 1rem;
    }

    .chat-heading {

        font-size: 18px;
    }

    .welcome-title {

        font-size: 19px;
    }

}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. HTML RENDERING HELPER
# =====================================================

def render_html(content):

    if not isinstance(content, str):
        return

    html_content = dedent(content).strip()

    st.html(html_content)

# =====================================================
# 5. AUTHENTICATION PAGE
# =====================================================

def authentication_page():

    left, right = st.columns(
        [1, 1],
        gap="large"
    )

    # LEFT BRANDING PANEL

    with left:

        render_html("""
        <div style="
            background:linear-gradient(
                145deg,
                #087C69,
                #16B99A
            );
            border-radius:16px;
            min-height:610px;
            padding:45px 35px;
            color:white;
            display:flex;
            flex-direction:column;
            justify-content:center;
        ">

            <div style="font-size:48px;">
                🏦
            </div>

            <div style="
                font-size:40px;
                font-weight:800;
                margin-top:18px;
            ">
                FinBot
            </div>

            <div style="
                font-size:21px;
                font-weight:600;
                margin-top:8px;
            ">
                Banking made smarter.
            </div>

            <div style="
                font-size:14px;
                color:#D6FFF2;
                line-height:1.8;
                margin-top:15px;
            ">
                Your personal AI financial assistant.
                Secure, intelligent and designed to help
                you manage your money with confidence.
            </div>

            <div style="
                display:flex;
                gap:12px;
                margin-top:35px;
            ">

                <div style="
                    background:rgba(255,255,255,0.17);
                    border-radius:12px;
                    padding:17px;
                    flex:1;
                ">
                    <div style="font-size:23px;">🛡️</div>
                    <b>Secure</b>
                    <div style="
                        font-size:11px;
                        color:#D6FFF2;
                        margin-top:7px;
                    ">
                        Protected account access and privacy.
                    </div>
                </div>

                <div style="
                    background:rgba(255,255,255,0.17);
                    border-radius:12px;
                    padding:17px;
                    flex:1;
                ">
                    <div style="font-size:23px;">📊</div>
                    <b>Smart</b>
                    <div style="
                        font-size:11px;
                        color:#D6FFF2;
                        margin-top:7px;
                    ">
                        Intelligent financial insights.
                    </div>
                </div>

            </div>

            <div style="
                font-size:11px;
                color:#D6FFF2;
                margin-top:45px;
            ">
                YOUR MONEY. YOUR CONTROL. YOUR FINBOT.
            </div>

        </div>
        """)

    # RIGHT LOGIN / SIGNUP PANEL

    with right:

        st.write("")
        st.write("")
        st.write("")

        render_html("""
        <div style="
            text-align:center;
            margin-bottom:20px;
        ">
            <div style="
                font-size:25px;
                font-weight:800;
                color:#102A43;
            ">
                Welcome to FinBot
            </div>

            <div style="
                font-size:13px;
                color:#718096;
                margin-top:6px;
            ">
                Your financial journey starts here.
            </div>
        </div>
        """)

        login_tab, signup_tab = st.tabs([
            "🔐 Login",
            "📝 Sign Up"
        ])

        with login_tab:

            from ui_pages.login import show_login

            show_login()

        with signup_tab:

            from ui_pages.signup import show_signup

            show_signup()

        render_html("""
        <div style="
            text-align:center;
            color:#94A3B8;
            font-size:11px;
            margin-top:25px;
        ">
            🔒 Secure Personal Banking Assistant
            <br><br>
            © 2026 FinBot
        </div>
        """)


# =====================================================
# 6. AUTHENTICATED SIDEBAR
# =====================================================

def authenticated_sidebar():

    with st.sidebar:

        render_html("""
        <div style="
            font-size:30px;
            font-weight:800;
            color:white;
        ">
            🏦 FinBot
        </div>

        <div style="
            color:#D0DFEF;
            font-size:12px;
        ">
            Personal Banking Intelligence
        </div>
        """)

        st.write("")
        st.divider()

        st.caption("MAIN MENU")

        navigation = {
            "💬 Chatbot": "Chatbot",
    
        }

        for label, page in navigation.items():

            if st.button(
                label,
                key=f"navigation_{page}",
                use_container_width=True,
                type=(
                    "primary"
                    if st.session_state.page == page
                    else "secondary"
                )
            ):

                st.session_state.page = page

                st.rerun()

        st.divider()

        st.caption("MY ACCOUNT")

        first_name = escape(
            st.session_state.get("first_name") or "User"
        )

        last_name = escape(
            st.session_state.get("last_name") or ""
        )

        email = escape(
            st.session_state.get("email") or ""
        )

        city = escape(
            st.session_state.get("city") or "Not available"
        )

        render_html(f"""
        <div style="font-size:28px;">
            👤
        </div>

        <div style="
            font-size:15px;
            color:#27F546;
            font-weight:700;
            margin-top:5px;
        ">
            {first_name} {last_name}
        </div>

        <div style="
            font-size:11px;
            color:#D0DFEF;
            margin-top:5px;
        ">
            {email}
        </div>

        <div style="
            font-size:11px;
            color:#D0DFEF;
            margin-top:5px;
        ">
            📍 {city}
        </div>
        """)

        st.write("")

        if st.button(
            "↪ Logout",
            use_container_width=True
        ):

            logout_user()

            st.rerun()

        st.divider()

        st.caption("🛡️ FinBot v1.0.0")
        st.caption("Secure • Smart • Reliable")



# =====================================================
# 7. MAIN APPLICATION
# =====================================================

def main_application():

    authenticated_sidebar()

    page = st.session_state.get(
        "page",
        "Chatbot"
    )

    if page == "Chatbot":

        from ui_pages.chatbot import show_chatbot

        show_chatbot()


# =====================================================
# APPLICATION ENTRY POINT
# =====================================================

if is_authenticated():

    if "page" not in st.session_state:
        st.session_state.page = "Chatbot"

    main_application()

else:

    authentication_page()