import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Admin Dashboard",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
username = st.session_state.get("username", "Admin")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

:root {
    --bg-base: #f4f7fe;
    --ink-primary: #0b132b;
    --ink-secondary: #475569;
    --ink-muted: #64748b;
    --brand-indigo: #3b5bdb;
    --brand-royal: #2563eb;
    --brand-cyan: #0ea5e9;
    --brand-emerald: #10b981;
    --border-soft: #e2e8f0;
}

* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

h1, h2, h3, .brand-wordmark {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Hide Streamlit default chrome & sidebar */
#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stSidebar"] {
    display: none !important;
}

/* Layered Mesh & Subtle Grid Canvas */
.stApp {
    background-color: var(--bg-base);
    background-image:
        radial-gradient(at 8% 12%, rgba(59, 91, 219, 0.14) 0px, transparent 48%),
        radial-gradient(at 92% 18%, rgba(14, 165, 233, 0.13) 0px, transparent 45%),
        radial-gradient(at 78% 92%, rgba(99, 102, 241, 0.10) 0px, transparent 48%),
        linear-gradient(to right, rgba(203, 213, 225, 0.35) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(203, 213, 225, 0.35) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 100% 100%, 44px 44px, 44px 44px;
}

.block-container {
    max-width: 1060px;
    padding: 2.5rem 2rem 3rem;
}

/* Top Glassmorphic Header Bar */
.top-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.9rem 1.4rem;
    background: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    margin-bottom: 2.25rem;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 12px;
}

.brand-mark {
    width: 36px;
    height: 36px;
    background: linear-gradient(135deg, #1e3a8a 0%, #3b5bdb 55%, #0ea5e9 100%);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 14px rgba(59, 91, 219, 0.28);
}

.brand-wordmark {
    font-size: 1.26rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: linear-gradient(135deg, #0b132b 20%, #1e40af 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.session-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #1e3a8a;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 6px 14px;
    border-radius: 999px;
}

.session-dot {
    width: 7px;
    height: 7px;
    background-color: var(--brand-emerald);
    border-radius: 50%;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.22);
}

/* Main Dashboard Shell */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 22px !important;
    padding: 2.4rem 2.35rem 2.15rem !important;
    box-shadow:
        0 25px 50px -12px rgba(30, 58, 138, 0.11),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
}

.eyebrow-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--brand-indigo);
    background: rgba(59, 91, 219, 0.09);
    border: 1px solid rgba(59, 91, 219, 0.2);
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 0.9rem;
}

.dashboard-title {
    font-size: clamp(1.95rem, 3.2vw, 2.5rem);
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.65rem;
}

.welcome-line {
    font-size: 1.05rem;
    color: var(--ink-primary);
    margin: 0 0 0.45rem;
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.admin-role-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #ffffff;
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 100%);
    padding: 3px 10px;
    border-radius: 6px;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
}

.dashboard-subtitle {
    font-size: 0.95rem;
    color: var(--ink-secondary);
    margin: 0 0 1.85rem;
    line-height: 1.55;
}

/* Action Module Cards */
.action-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 1.25rem 1.2rem 1rem;
    margin-bottom: 0.65rem;
    transition: all 0.2s ease;
}

.action-card:hover {
    background: #ffffff;
    border-color: #bfdbfe;
    box-shadow: 0 10px 24px -8px rgba(30, 58, 138, 0.12);
}

.action-icon-blue,
.action-icon-indigo,
.action-icon-cyan {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.85rem;
}

.action-icon-blue {
    background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
    border: 1px solid #bfdbfe;
    color: #1d4ed8;
}

.action-icon-indigo {
    background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%);
    border: 1px solid #c7d2fe;
    color: #4338ca;
}

.action-icon-cyan {
    background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
    border: 1px solid #bae6fd;
    color: #0369a1;
}

.action-card-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.02rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0 0 0.3rem;
}

.action-card-desc {
    font-size: 0.84rem;
    color: var(--ink-secondary);
    line-height: 1.45;
    margin: 0;
    min-height: 2.5rem;
}

/* Buttons */
.stButton > button {
    width: 100%;
    min-height: 46px;
    border-radius: 11px !important;
    font-size: 0.91rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 8px 18px rgba(37, 99, 235, 0.25);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1.5px);
    box-shadow: 0 12px 24px rgba(37, 99, 235, 0.34);
}

.stButton > button[kind="secondary"] {
    background: #ffffff !important;
    color: var(--ink-primary) !important;
    border: 1.5px solid #cbd5e1 !important;
}

.stButton > button[kind="secondary"]:hover {
    background: #eff6ff !important;
    border-color: #3b5bdb !important;
    color: #1d4ed8 !important;
    transform: translateY(-1px);
}

.divider-line {
    height: 1px;
    background: var(--border-soft);
    margin: 1.75rem 0 1.25rem;
}

.footer-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
}

.footer-meta {
    font-size: 0.8rem;
    color: var(--ink-muted);
}

@media (max-width: 768px) {
    .block-container { padding: 1.25rem 1rem 2rem; }
    [data-testid="stVerticalBlockBorderWrapper"] { padding: 1.65rem 1.25rem !important; }
}
</style>
""",
    unsafe_allow_html=True,
)


def logout_admin():
    """Calls Django /signout endpoint and clears Streamlit session state."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])
    try:
        session.get(f"{DJANGO_URL}/signout", timeout=4)
    except requests.exceptions.RequestException:
        pass

    for key in list(st.session_state.keys()):
        del st.session_state[key]


# Top Glassmorphic Header Bar
st.markdown(
    f"""
<div class="top-nav">
    <div class="brand-lockup">
        <div class="brand-mark">
            <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
                <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
            </svg>
        </div>
        <span class="brand-wordmark">JOBIFY</span>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        Signed in as {username}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Main Dashboard Container
with st.container(border=True):
    st.markdown(
        f"""
        <div class="eyebrow-badge">Jobify Administration</div>
        <h1 class="dashboard-title">Hiring Dashboard</h1>
        <p class="welcome-line">
            Welcome, <strong>{username}</strong>.
            <span class="admin-role-tag">Admin</span>
        </p>
        <p class="dashboard-subtitle">
            Manage hiring drives, job notifications, and candidate applications from one central workspace.
        </p>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            """
            <div class="action-card">
                <div class="action-icon-blue">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <circle cx="12" cy="12" r="10"></circle>
                        <line x1="12" y1="8" x2="12" y2="16"></line>
                        <line x1="8" y1="12" x2="16" y2="12"></line>
                    </svg>
                </div>
                <div class="action-card-title">Post a New Job</div>
                <p class="action-card-desc">Create and publish a new role notification with compensation, skills, and deadlines.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Post a New Job →", type="primary", use_container_width=True):
            st.switch_page("pages/add_job.py")

    with col2:
        st.markdown(
            """
            <div class="action-card">
                <div class="action-icon-indigo">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
                        <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
                    </svg>
                </div>
                <div class="action-card-title">Show All Jobs</div>
                <p class="action-card-desc">View, update, or remove active, paused, and closed job notifications across organizations.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Show All Jobs", type="secondary", use_container_width=True):
            st.switch_page("pages/show_job.py")

    with col3:
        st.markdown(
            """
            <div class="action-card">
                <div class="action-icon-cyan">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                        <circle cx="9" cy="7" r="4"></circle>
                        <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                        <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                    </svg>
                </div>
                <div class="action-card-title">Candidate Applications</div>
                <p class="action-card-desc">Review submitted job seeker applications and inspect candidate details by role.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("View Candidate Applications", type="secondary", use_container_width=True):
            st.switch_page("pages/applications.py")

    st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)

    footer_col1, footer_col2 = st.columns([3, 1])
    with footer_col1:
        st.markdown(
            '<p class="footer-meta" style="margin-top: 0.7rem;">© 2026 JOBIFY Administration · Connected to 127.0.0.1:8000</p>',
            unsafe_allow_html=True,
        )
    with footer_col2:
        if st.button("Log Out", type="secondary", use_container_width=True):
            logout_admin()
            st.switch_page("landingpage.py")