import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Career & Talent Platform",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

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
    max-width: 1140px;
    padding: 2.75rem 2rem 2.5rem;
}

/* Top Navigation Bar */
.top-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.9rem 1.4rem;
    background: rgba(255, 255, 255, 0.82);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    margin-bottom: 3.25rem;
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
    font-size: 1.28rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: linear-gradient(135deg, #0b132b 20%, #1e40af 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #065f46;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    padding: 6px 14px;
    border-radius: 999px;
}

.status-dot {
    width: 7px;
    height: 7px;
    background-color: var(--brand-emerald);
    border-radius: 50%;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.22);
}

/* Left Column Editorial Hero */
.eyebrow-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--brand-indigo);
    background: rgba(59, 91, 219, 0.09);
    border: 1px solid rgba(59, 91, 219, 0.2);
    padding: 6px 13px;
    border-radius: 999px;
    margin-bottom: 1.15rem;
}

.hero-headline {
    font-size: clamp(2.3rem, 3.9vw, 3.25rem);
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.03em;
    color: var(--ink-primary);
    margin: 0 0 1.2rem;
}

.hero-headline span {
    background: linear-gradient(135deg, #2563eb 0%, #4f46e5 50%, #0ea5e9 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-copy {
    font-size: 1.04rem;
    line-height: 1.65;
    color: var(--ink-secondary);
    max-width: 500px;
    margin-bottom: 2rem;
}

/* Feature Cards with Colored Icon Badges */
.feature-grid {
    display: flex;
    flex-direction: column;
    gap: 0.9rem;
    margin-bottom: 2.25rem;
}

.feature-row {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 0.85rem 1rem;
    background: rgba(255, 255, 255, 0.72);
    border: 1px solid rgba(226, 232, 240, 0.9);
    border-radius: 14px;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}

.feature-row:hover {
    transform: translateX(3px);
    background: #ffffff;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
}

.feature-icon-blue {
    width: 38px;
    height: 38px;
    flex-shrink: 0;
    background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #1d4ed8;
}

.feature-icon-indigo {
    width: 38px;
    height: 38px;
    flex-shrink: 0;
    background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%);
    border: 1px solid #c7d2fe;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #4338ca;
}

.feature-text strong {
    display: block;
    font-size: 0.93rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin-bottom: 2px;
}

.feature-text span {
    font-size: 0.84rem;
    color: var(--ink-secondary);
}

/* Metrics Strip */
.metrics-strip {
    display: flex;
    gap: 2.25rem;
    padding-top: 1.35rem;
    border-top: 1px solid rgba(203, 213, 225, 0.7);
}

.metric-value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #0b132b 0%, #2563eb 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.02em;
}

.metric-label {
    font-size: 0.78rem;
    font-weight: 500;
    color: var(--ink-muted);
    margin-top: 2px;
}

/* Right Column Auth Card with Accent Top Bar */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 22px !important;
    padding: 2.35rem 2.15rem 2rem !important;
    box-shadow:
        0 25px 50px -12px rgba(30, 58, 138, 0.12),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
}

.auth-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1d4ed8;
    background: #eff6ff;
    padding: 4px 10px;
    border-radius: 6px;
    margin-bottom: 0.75rem;
}

.auth-title {
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 0.35rem;
}

.auth-subtitle {
    font-size: 0.9rem;
    color: var(--ink-secondary);
    margin: 0 0 1.65rem;
    line-height: 1.5;
}

.field-caption {
    font-size: 0.81rem;
    font-weight: 600;
    color: var(--ink-secondary);
    margin: 0 0 0.45rem;
}

/* Primary & Secondary Navigation Buttons */
.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 12px !important;
    font-size: 0.94rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.28);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1.5px);
    box-shadow: 0 12px 24px rgba(37, 99, 235, 0.36);
}

.stButton > button[kind="secondary"] {
    background: #f8fafc !important;
    color: var(--ink-primary) !important;
    border: 1.5px solid #cbd5e1 !important;
}

.stButton > button[kind="secondary"]:hover {
    background: #eff6ff !important;
    border-color: #3b5bdb !important;
    color: #1d4ed8 !important;
    transform: translateY(-1px);
}

.or-separator {
    display: flex;
    align-items: center;
    text-align: center;
    color: #94a3b8;
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin: 1.25rem 0;
}

.or-separator::before,
.or-separator::after {
    content: "";
    flex: 1;
    border-bottom: 1px solid var(--border-soft);
}

.or-separator::before { margin-right: 0.75rem; }
.or-separator::after { margin-left: 0.75rem; }

.security-note {
    margin-top: 1.5rem;
    padding-top: 1.1rem;
    border-top: 1px solid #f1f5f9;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    font-size: 0.76rem;
    font-weight: 500;
    color: var(--ink-muted);
}

.page-footer {
    margin-top: 3.75rem;
    padding-top: 1.4rem;
    border-top: 1px solid rgba(203, 213, 225, 0.7);
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.8rem;
    color: var(--ink-muted);
}

@media (max-width: 768px) {
    .block-container { padding: 1.25rem 1rem 2rem; }
    .top-nav { margin-bottom: 2rem; padding: 0.8rem 1rem; }
    .metrics-strip { gap: 1.5rem; }
    .page-footer { flex-direction: column; gap: 0.5rem; text-align: center; }
}
</style>
""",
    unsafe_allow_html=True,
)

# Top Header Bar
st.markdown(
    """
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
    <div class="status-badge">
        <span class="status-dot"></span>
        Hiring Portal Live
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Main Asymmetric Two-Column Layout
left_col, right_col = st.columns([1.25, 1], gap="large")

with left_col:
    st.markdown(
        """
        <div class="eyebrow-pill">✦ Next-Gen Career Platform</div>
        <h1 class="hero-headline">Where ambitious talent meets <span>defining roles.</span></h1>
        <p class="hero-copy">
            Discover curated opportunities, track every application in real time, and connect directly with vetted hiring teams.
        </p>

        <div class="feature-grid">
            <div class="feature-row">
                <div class="feature-icon-blue">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                        <polyline points="22 4 12 14.01 9 11.01"></polyline>
                    </svg>
                </div>
                <div class="feature-text">
                    <strong>Verified Organizations</strong>
                    <span>Every listing is screened for active openings and transparent role details.</span>
                </div>
            </div>
            <div class="feature-row">
                <div class="feature-icon-indigo">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
                    </svg>
                </div>
                <div class="feature-text">
                    <strong>Instant Bookmarking & Apply</strong>
                    <span>Save roles for later or submit applications with live status tracking.</span>
                </div>
            </div>
        </div>

        <div class="metrics-strip">
            <div>
                <div class="metric-value">12,000+</div>
                <div class="metric-label">Active Opportunities</div>
            </div>
            <div>
                <div class="metric-value">94%</div>
                <div class="metric-label">Employer Response</div>
            </div>
            <div>
                <div class="metric-value">48 hrs</div>
                <div class="metric-label">Avg. First Review</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right_col:
    with st.container(border=True):
        st.markdown(
            """
            <span class="auth-badge">Portal Access</span>
            <h2 class="auth-title">Get started with JOBIFY</h2>
            <p class="auth-subtitle">Create a new account to explore roles, or sign in to access your dashboard.</p>
            <p class="field-caption">New to JOBIFY?</p>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Create an Account →", type="primary", use_container_width=True):
            st.switch_page("pages/signup.py")

        st.markdown(
            """
            <div class="or-separator">or</div>
            <p class="field-caption">Already have an account?</p>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Sign In to Dashboard", type="secondary", use_container_width=True):
            st.switch_page("pages/signin.py")

        st.markdown(
            """
            <div class="security-note">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#3b5bdb" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                    <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                </svg>
                <span>Protected Session · JOBIFY Authentication</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Footer
st.markdown(
    """
<div class="page-footer">
    <span>© 2026 JOBIFY Inc. All rights reserved.</span>
    <span>Connecting Talent With Opportunities</span>
</div>
""",
    unsafe_allow_html=True,
)