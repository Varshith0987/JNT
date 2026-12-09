import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Sign In",
    page_icon="▪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

:root {
    --bg-canvas: #f8fafc;
    --ink-primary: #0f172a;
    --ink-secondary: #475569;
    --ink-muted: #94a3b8;
    --accent: #1e40af;
    --border-subtle: #e2e8f0;
}

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

h1, h2, h3, .brand-wordmark {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Hide Streamlit default chrome & sidebar nav */
#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stSidebar"] {
    display: none !important;
}

.stApp {
    background-color: var(--bg-canvas);
    background-image:
        radial-gradient(at 0% 0%, rgba(30, 64, 175, 0.06) 0px, transparent 50%),
        radial-gradient(at 100% 100%, rgba(15, 23, 42, 0.05) 0px, transparent 50%),
        linear-gradient(to right, rgba(226, 232, 240, 0.45) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(226, 232, 240, 0.45) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 48px 48px, 48px 48px;
}

.block-container {
    max-width: 480px;
    padding: 3rem 1.25rem 3rem;
}

/* Brand Header */
.brand-header {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    margin-bottom: 1.75rem;
}

.brand-mark {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, #0f172a 0%, #1e40af 100%);
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 10px rgba(15, 23, 42, 0.15);
}

.brand-wordmark {
    font-size: 1.2rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    color: var(--ink-primary);
}

/* Main Auth Card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #e2e8f0 !important;
    border-radius: 20px !important;
    padding: 2.35rem 2rem 2rem !important;
    box-shadow:
        0 24px 48px -12px rgba(15, 23, 42, 0.08),
        0 2px 6px -1px rgba(15, 23, 42, 0.04);
}

.form-title {
    font-size: 1.55rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.35rem;
}

.form-subtitle {
    font-size: 0.9rem;
    color: var(--ink-secondary);
    margin: 0 0 1.65rem;
    line-height: 1.5;
}

/* Input Styling */
.stTextInput > div > div > input {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
    background-color: #f8fafc !important;
    color: var(--ink-primary) !important;
    font-size: 0.92rem !important;
    padding: 0.62rem 0.85rem !important;
    transition: all 0.15s ease;
}

.stTextInput > div > div > input:focus {
    background-color: #ffffff !important;
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(30, 64, 175, 0.12) !important;
}

.stTextInput label {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    color: var(--ink-primary) !important;
}

/* Form Submit & Navigation Buttons */
.stFormSubmitButton > button,
.stButton > button {
    width: 100%;
    min-height: 46px;
    border-radius: 10px !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stFormSubmitButton > button[kind="primary"] {
    background: #0f172a !important;
    color: #ffffff !important;
    border: 1px solid #0f172a !important;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.16);
}

.stFormSubmitButton > button[kind="primary"]:hover {
    background: #1e40af !important;
    border-color: #1e40af !important;
    transform: translateY(-1px);
    box-shadow: 0 8px 20px rgba(30, 64, 175, 0.24);
}

.stFormSubmitButton > button[kind="secondary"],
.stButton > button[kind="secondary"] {
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
}

.stFormSubmitButton > button[kind="secondary"]:hover,
.stButton > button[kind="secondary"]:hover {
    background: #f8fafc !important;
    border-color: #0f172a !important;
}

.divider-line {
    height: 1px;
    background: var(--border-subtle);
    margin: 1.5rem 0 1.15rem;
}

.switch-prompt {
    text-align: center;
    font-size: 0.84rem;
    color: var(--ink-secondary);
    margin-bottom: 0.65rem;
}

.security-note {
    margin-top: 1.35rem;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    font-size: 0.76rem;
    color: var(--ink-muted);
}
</style>
""",
    unsafe_allow_html=True,
)


def verify_in_sqlite(username: str, password: str):
    """Checks delivery_customer in db.sqlite3 as a fallback verification."""
    if not os.path.exists(DB_PATH):
        return None
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM delivery_customer WHERE username = ? AND password = ? LIMIT 1",
            (username, password),
        )
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    except sqlite3.Error:
        return None
    finally:
        if conn:
            conn.close()


def authenticate_user(username: str, password: str):
    """Fetches Django CSRF token from /open_signin and submits credentials to /signin."""
    session = requests.Session()
    try:
        session.get(f"{DJANGO_URL}/open_signin", timeout=5)
        csrf_token = session.cookies.get("csrftoken", "")

        payload = {
            "csrfmiddlewaretoken": csrf_token,
            "username": username,
            "password": password,
        }
        headers = {
            "Referer": f"{DJANGO_URL}/open_signin",
            "X-CSRFToken": csrf_token,
        }
        response = session.post(
            f"{DJANGO_URL}/signin",
            data=payload,
            headers=headers,
            allow_redirects=True,
            timeout=8,
        )
        return response, session
    except requests.exceptions.ConnectionError:
        return None, None


# Top Brand Lockup
st.markdown(
    """
<div class="brand-header">
    <div class="brand-mark">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
            <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
            <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
        </svg>
    </div>
    <span class="brand-wordmark">JOBIFY</span>
</div>
""",
    unsafe_allow_html=True,
)

with st.container(border=True):
    st.markdown(
        """
        <h1 class="form-title">Sign In</h1>
        <p class="form-subtitle">Welcome back. Enter your details to continue.</p>
        """,
        unsafe_allow_html=True,
    )

    with st.form("signin_form", clear_on_submit=False, border=False):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")

        st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

        btn_col1, btn_col2 = st.columns([2, 1])
        with btn_col1:
            submitted = st.form_submit_button("Sign In", type="primary", use_container_width=True)
        with btn_col2:
            cancelled = st.form_submit_button("Cancel", type="secondary", use_container_width=True)

    if cancelled:
        st.switch_page("landingpage.py")

    if submitted:
        clean_user = username.strip()
        if not clean_user or not password.strip():
            st.warning("Please enter both your username and password.")
        else:
            with st.spinner("Verifying credentials..."):
                res, auth_session = authenticate_user(clean_user, password)

            if res is None:
                st.error("Unable to connect to the JOBIFY server at 127.0.0.1:8000. Ensure Django is running.")
            else:
                final_url = res.url.lower()
                page_text = res.text.lower()

                st.session_state["username"] = clean_user
                st.session_state["django_cookies"] = auth_session.cookies.get_dict()

                is_admin_response = (
                    "admin_home" in final_url
                    or "admin dashboard" in page_text
                    or "hiring dashboard" in page_text
                )
                is_seeker_response = (
                    "job_seeker_home" in final_url
                    or "job seeker dashboard" in page_text
                    or f"welcome, {clean_user.lower()}" in page_text
                    or f"/{clean_user.lower()}" in final_url
                )

                if is_admin_response:
                    st.session_state["role"] = "admin"
                    st.switch_page("pages/admin_home.py")
                elif is_seeker_response:
                    st.session_state["role"] = "job_seeker"
                    st.switch_page("pages/job_seeker_home.py")
                else:
                    # Fallback check against db.sqlite3 in case Django returned a custom template
                    customer_record = verify_in_sqlite(clean_user, password)
                    if customer_record is not None:
                        if clean_user.lower() == "admin" or customer_record.get("is_admin"):
                            st.session_state["role"] = "admin"
                            st.switch_page("pages/admin_home.py")
                        else:
                            st.session_state["role"] = "job_seeker"
                            st.switch_page("pages/job_seeker_home.py")
                    else:
                        st.error("Invalid username or password. Please try again.")

    st.markdown(
        """
        <div class="divider-line"></div>
        <p class="switch-prompt">Don't have an account yet?</p>
        """,
        unsafe_allow_html=True,
    )

    nav_col1, nav_col2 = st.columns(2)
    with nav_col1:
        if st.button("← Back to Home", type="secondary", use_container_width=True):
            st.switch_page("landingpage.py")
    with nav_col2:
        if st.button("Create Account", type="secondary", use_container_width=True):
            st.switch_page("pages/signup.py")

    st.markdown(
        """
        <div class="security-note">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
            </svg>
            <span>Encrypted authentication via JOBIFY Identity</span>
        </div>
        """,
        unsafe_allow_html=True,
    )