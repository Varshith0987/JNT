import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Create Account",
    page_icon="▪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"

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
    max-width: 540px;
    padding: 2.5rem 1.25rem 3rem;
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

/* Main Card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #e2e8f0 !important;
    border-radius: 20px !important;
    padding: 2.25rem 2rem 2rem !important;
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
    margin: 0 0 1.5rem;
    line-height: 1.5;
}

/* Input Styling */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
    background-color: #f8fafc !important;
    color: var(--ink-primary) !important;
    font-size: 0.92rem !important;
    padding: 0.6rem 0.85rem !important;
    transition: all 0.15s ease;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    background-color: #ffffff !important;
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(30, 64, 175, 0.12) !important;
}

.stTextInput label, .stTextArea label {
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

.stButton > button[kind="secondary"] {
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
}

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
</style>
""",
    unsafe_allow_html=True,
)


def register_user(username: str, password: str, email: str, mobile: str, address: str):
    """Fetches Django CSRF token from /open_signup and submits POST data to /signup."""
    session = requests.Session()
    try:
        # Step 1: GET /open_signup to obtain Django's csrftoken cookie
        init_res = session.get(f"{DJANGO_URL}/open_signup", timeout=5)
        csrf_token = session.cookies.get("csrftoken", "")

        # Step 2: POST form fields matching your Django view's request.POST keys
        payload = {
            "csrfmiddlewaretoken": csrf_token,
            "username": username,
            "password": password,
            "email": email,
            "mobile": mobile,
            "address": address,
        }
        headers = {
            "Referer": f"{DJANGO_URL}/open_signup",
            "X-CSRFToken": csrf_token,
        }
        response = session.post(
            f"{DJANGO_URL}/signup",
            data=payload,
            headers=headers,
            timeout=8,
        )
        return response
    except requests.exceptions.ConnectionError:
        return None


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
        <h1 class="form-title">Create your account</h1>
        <p class="form-subtitle">Complete your profile details below to join the JOBIFY talent network.</p>
        """,
        unsafe_allow_html=True,
    )

    with st.form("signup_form", clear_on_submit=False, border=False):
        username = st.text_input("Username", placeholder="Enter your name")
        password = st.text_input("Password", type="password", placeholder="Create a strong password")

        col1, col2 = st.columns(2)
        with col1:
            email = st.text_input("Email Address", placeholder="you@example.com")
        with col2:
            mobile = st.text_input("Phone Number", placeholder="Enter your phone number")

        address = st.text_input("Address", placeholder="City, State, or Street Address")

        st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

        btn_col1, btn_col2 = st.columns([2, 1])
        with btn_col1:
            submitted = st.form_submit_button("Create Account", type="primary", use_container_width=True)
        with btn_col2:
            cancelled = st.form_submit_button("Cancel", type="secondary", use_container_width=True)

    if cancelled:
        st.switch_page("landingpage.py")

    if submitted:
        if not all([username.strip(), password.strip(), email.strip(), mobile.strip(), address.strip()]):
            st.warning("Please fill in all required fields before submitting.")
        else:
            with st.spinner("Creating your account..."):
                res = register_user(
                    username=username.strip(),
                    password=password,
                    email=email.strip(),
                    mobile=mobile.strip(),
                    address=address.strip(),
                )

            if res is None:
                st.error("Unable to connect to the JOBIFY server at 127.0.0.1:8000. Ensure Django is running.")
            elif res.status_code in (200, 201, 302):
                st.success("Account created successfully! Redirecting to Sign In...")
                st.switch_page("pages/signin.py")
            else:
                st.error(f"Registration failed (Status {res.status_code}). Username or email may already exist.")

    st.markdown(
        """
        <div class="divider-line"></div>
        <p class="switch-prompt">Already have an account or want to go back?</p>
        """,
        unsafe_allow_html=True,
    )

    nav_col1, nav_col2 = st.columns(2)
    with nav_col1:
        if st.button("← Back to Home", type="secondary", use_container_width=True):
            st.switch_page("landingpage.py")
    with nav_col2:
        if st.button("Sign In Instead", type="secondary", use_container_width=True):
            st.switch_page("pages/signin.py")