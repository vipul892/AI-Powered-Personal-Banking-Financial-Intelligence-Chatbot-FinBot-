import html
import logging

import pandas as pd
import streamlit as st

from authentication.session import get_authenticated_user_id
from chatbot.chatbot_controller import process_user_query


def initialize_chat():
    """Initialize chat UI state without changing authentication state."""
    defaults = {"messages": [], "pending_query": None}
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def load_chatbot_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --navy: #102A43;
            --muted: #62758B;
            --blue: #2878F0;
            --page: #F1F4FC;
            --border: #DCE5F2;
        }

        .stApp {
            background: var(--page);
            font-family: 'Inter', 'Segoe UI', sans-serif;
        }
        .block-container {
            max-width: 1450px;
            padding-top: 1.15rem;
            padding-bottom: 6rem;
        }
        #MainMenu, footer { visibility: hidden; }

        .finbot-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            background: linear-gradient(115deg, #102D4B 0%, #164B78 62%, #167B9C 100%);
            border: 1px solid rgba(255,255,255,.12);
            border-radius: 20px;
            padding: 20px 24px;
            box-shadow: 0 12px 28px rgba(16,45,75,.13);
            margin-bottom: 18px;
        }
        .finbot-brand { display: flex; align-items: center; gap: 14px; }
        .finbot-logo {
            display: flex; align-items: center; justify-content: center;
            width: 48px; height: 48px; border-radius: 15px;
            background: rgba(255,255,255,.16);
            border: 1px solid rgba(255,255,255,.22);
            font-size: 25px;
        }
        .finbot-title {
            color: #FFFFFF; font-size: 23px; line-height: 1.2;
            font-weight: 800; letter-spacing: -.5px;
        }
        .finbot-subtitle { color: #D7E8F8; font-size: 12px; margin-top: 5px; }
        .finbot-online {
            color: #D7FFEA; background: rgba(14,165,98,.19);
            border: 1px solid rgba(170,255,210,.28);
            padding: 8px 12px; border-radius: 999px;
            font-size: 12px; font-weight: 700; white-space: nowrap;
        }

        .welcome-panel {
            position: relative; overflow: hidden;
            background: linear-gradient(110deg, #DCEAFF 0%, #E8F2FF 55%, #D7F4F8 100%);
            border: 1px solid #C9DDF5; border-radius: 19px;
            padding: 23px 25px; margin: 8px 0 18px;
        }
        .welcome-title {
            color: var(--navy); font-size: 23px; font-weight: 800;
            letter-spacing: -.45px; margin-bottom: 7px;
        }
        .welcome-copy {
            color: #38536F; font-size: 13px; line-height: 1.7;
            max-width: 760px;
        }
        .section-eyebrow {
            color: #71839A; font-size: 10px; font-weight: 800;
            letter-spacing: 1.25px; text-transform: uppercase;
            margin: 18px 0 9px;
        }

        [class*="st-key-finbot_quick_"] button {
            min-height: 76px; height: auto; white-space: pre-wrap;
            text-align: left; justify-content: flex-start;
            background: #FFFFFF; color: var(--navy);
            border: 1px solid var(--border); border-radius: 15px;
            padding: 12px 14px; font-size: 12px; font-weight: 700;
            box-shadow: 0 4px 14px rgba(28,60,100,.045);
            transition: all .18s ease;
        }
        [class*="st-key-finbot_quick_"] button:hover {
            background: #F7FAFF; color: #1766D1;
            border-color: #8CB8F7; transform: translateY(-2px);
            box-shadow: 0 8px 18px rgba(40,120,240,.09);
        }

        [data-testid="stChatMessage"] {
            background: #FFFFFF; border: 1px solid #DFE7F2;
            border-radius: 16px; padding: 13px 15px;
            margin-bottom: 12px; box-shadow: 0 3px 12px rgba(25,55,90,.035);
        }
        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
            background: #E5EFFF; border-color: #D0E1FA;
        }
        [data-testid="stChatInput"] {
            background: #FFFFFF; border: 1px solid #CAD9EC;
            border-radius: 17px; box-shadow: 0 7px 22px rgba(25,65,120,.075);
        }
        [data-testid="stChatInput"] textarea {
            font-family: 'Inter', sans-serif; color: var(--navy);
        }
        .stButton button {
            font-family: 'Inter', sans-serif; border-radius: 11px; font-weight: 650;
        }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--border); border-radius: 16px;
        }
        .intent-tag {
            display: inline-block; margin-top: 7px; padding: 4px 9px;
            border-radius: 999px; background: #EDF4FF; color: #2865B2;
            border: 1px solid #D6E6FF; font-size: 10px; font-weight: 700;
        }
        .security-note {
            color: #7B8CA1; font-size: 11px; text-align: center; margin-top: 12px;
        }
        @media (max-width: 700px) {
            .block-container { padding-left: 1rem; padding-right: 1rem; }
            .finbot-header { padding: 16px; }
            .finbot-title { font-size: 19px; }
            .welcome-title { font-size: 19px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_header():
    st.markdown(
        """
        <div class="finbot-header">
            <div class="finbot-brand">
                <div class="finbot-logo">🤖</div>
                <div>
                    <div class="finbot-title">FinBot Assistant</div>
                    <div class="finbot-subtitle">
                        Personal Banking &amp; Financial Intelligence
                    </div>
                </div>
            </div>
            <div class="finbot-online">● &nbsp; SYSTEM ONLINE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_welcome():
    # Escape user-controlled text before inserting it into HTML.
    first_name = html.escape(str(st.session_state.get("first_name") or "there"))
    st.markdown(
        f"""
        <div class="welcome-panel">
            <div class="welcome-title">Welcome back, {first_name}! 👋</div>
            <div class="welcome-copy">
                I'm FinBot, your personal banking assistant. Ask me about
                your accounts, balances, transactions, budgets, bills or
                financial goals. You can also say hello or ask what I can do.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_quick_actions():
    st.markdown(
        '<div class="section-eyebrow">Quick actions · Start with one tap</div>',
        unsafe_allow_html=True,
    )
    actions = [
        ("💰  Check total balance", "Show my total bank balance"),
        ("💳  Recent transactions", "Show my last 10 transactions"),
        ("🎯  Financial goals", "Show all my financial goals"),
        ("🧾  Check bills", "show all bills"),
    ]
    columns = st.columns(4)
    for index, (label, query) in enumerate(actions):
        with columns[index]:
            if st.button(label, key=f"finbot_quick_{index}", use_container_width=True):
                st.session_state.pending_query = query
                st.rerun()


def get_backend_response(user_query):
    user_id = get_authenticated_user_id()
    if user_id is None:
        raise ValueError("Your authenticated user ID is missing. Please sign in again.")

    result = process_user_query(
        user_query=user_query,
        authenticated_user_id=user_id,
    )

    if isinstance(result, dict):
        return {
            "success": result.get("success", True),
            "response": result.get("response", result.get("message", "")),
            "intent": result.get("intent"),
            "entities": result.get("entities") or {},
            # Your current controller returns response/entities; data is optional.
            "data": result.get("data"),
        }

    return {
        "success": True,
        "response": str(result),
        "intent": None,
        "entities": {},
        "data": None,
    }


def show_structured_data(data):
    if data is None:
        return

    if isinstance(data, pd.DataFrame):
        if data.empty:
            st.info("No records found.")
        else:
            st.dataframe(data, use_container_width=True, hide_index=True)
        return

    if isinstance(data, list):
        if not data:
            st.info("No records found.")
        elif all(isinstance(item, dict) for item in data):
            st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
        else:
            st.write(data)
        return

    if isinstance(data, dict):
        scalar_values = all(
            not isinstance(value, (dict, list, pd.DataFrame))
            for value in data.values()
        )
        if scalar_values:
            items = list(data.items())
            for start in range(0, len(items), 3):
                cols = st.columns(3)
                for col, (key, value) in zip(cols, items[start:start + 3]):
                    with col:
                        col.metric(str(key).replace("_", " ").title(), str(value))
        else:
            st.json(data)
        return

    st.write(data)


def process_message(query):
    query = str(query).strip()
    if not query:
        return

    st.session_state.messages.append({"role": "user", "content": query})

    try:
        with st.spinner("FinBot is processing your request..."):
            result = get_backend_response(query)

        response = result.get("response")
        if not response:
            response = (
                "Your request has been processed."
                if result.get("success")
                else "I couldn't process that request. Please try again."
            )

        assistant_message = {
            "role": "assistant",
            "content": str(response),
            "intent": result.get("intent"),
            "entities": result.get("entities") or {},
            "data": result.get("data"),
            "success": result.get("success", True),
        }

    except Exception as error:
        logging.exception("FinBot backend error: %s", error)
        assistant_message = {
            "role": "assistant",
            "content": (
                "Sorry, something went wrong while processing your request. "
                "Please try again. If the issue continues, check the "
                "application terminal for the error details."
            ),
            "intent": None,
            "entities": {},
            "data": None,
            "success": False,
        }

    st.session_state.messages.append(assistant_message)


def show_chat_history():
    for message in st.session_state.messages:
        role = message.get("role", "assistant")
        avatar = "🤖" if role == "assistant" else "👤"

        with st.chat_message(role, avatar=avatar):
            st.markdown(message.get("content", ""))

            # if role == "assistant":
            #     intent = message.get("intent")
            #     if intent:
            #         safe_intent = html.escape(str(intent))
            #         st.markdown(
            #             f'<span class="intent-tag">INTENT · {safe_intent}</span>',
            #             unsafe_allow_html=True,
            #         )

            #     show_structured_data(message.get("data"))

                # entities = message.get("entities") or {}
                # if entities:
                #     with st.expander("Detected details"):
                #         st.json(entities)


def show_conversation_controls():
    if not st.session_state.messages:
        return

    with st.expander("⚙️ Conversation settings"):
        st.caption("Clear the messages displayed in this chat session.")
        if st.button(
            "🗑️ Clear conversation",
            key="finbot_clear_conversation",
            use_container_width=True,
        ):
            st.session_state.messages = []
            st.session_state.pending_query = None
            st.rerun()


def show_chatbot():
    initialize_chat()
    load_chatbot_css()
    show_header()

    if not st.session_state.messages:
        show_welcome()
        show_quick_actions()
    else:
        st.markdown(
            '<div class="section-eyebrow">Conversation</div>',
            unsafe_allow_html=True,
        )
        show_chat_history()

    pending_query = st.session_state.pending_query
    if pending_query:
        st.session_state.pending_query = None
        process_message(pending_query)
        st.rerun()

    user_prompt = st.chat_input(
        "Ask FinBot about your bank accounts, spending, bills or goals..."
    )
    if user_prompt:
        process_message(user_prompt)
        st.rerun()

    show_conversation_controls()

    st.markdown(
        """
        <div class="security-note">
            🔒 Your banking questions are processed using your authenticated
            account session. Never share your password or OTP in chat.
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    show_chatbot()
