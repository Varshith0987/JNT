import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Application History",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

username = st.session_state.get("username", "Candidate")
role = st.session_state.get("role", "admin")
is_admin_view = role == "admin"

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
    padding: 2.5rem 2rem 3.25rem;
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
    margin-bottom: 1.35rem;
    flex-wrap: wrap;
    gap: 0.75rem;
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
    font-size: 1.24rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: linear-gradient(135deg, #0b132b 20%, #1e40af 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.nav-sublabel {
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--ink-secondary);
    border-left: 1px solid #cbd5e1;
    padding-left: 12px;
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

/* Main Card Container */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 22px !important;
    padding: 2.2rem 2.15rem 2rem !important;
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
    margin-bottom: 0.85rem;
}

.page-title {
    font-size: clamp(1.75rem, 3vw, 2.25rem);
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.35rem;
}

.page-subtitle {
    font-size: 0.93rem;
    color: var(--ink-secondary);
    margin: 0 0 1.5rem;
}

/* Table Header & Row Styling */
.table-header-row {
    background: #f1f5f9;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 0.75rem 1rem;
    margin-bottom: 0.65rem;
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #334155;
}

.app-row-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 0.95rem 1rem;
    margin-bottom: 0.6rem;
    transition: all 0.18s ease;
}

.app-row-card:hover {
    border-color: #bfdbfe;
    background: #f8fafc;
}

.cell-primary {
    font-weight: 700;
    font-size: 0.92rem;
    color: var(--ink-primary);
    margin-bottom: 2px;
}

.cell-secondary {
    font-size: 0.82rem;
    color: var(--ink-secondary);
    line-height: 1.4;
}

/* Status Pills */
.status-pill {
    display: inline-block;
    font-size: 0.75rem;
    font-weight: 700;
    padding: 4px 11px;
    border-radius: 999px;
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}

.status-accepted {
    background: #ecfdf5;
    color: #065f46;
    border-color: #a7f3d0;
}

.status-rejected {
    background: #fef2f2;
    color: #991b1b;
    border-color: #fecaca;
}

/* Empty State Box */
.empty-state-box {
    text-align: center;
    padding: 2.75rem 1.5rem;
    background: #f8fafc;
    border: 1.5px dashed #cbd5e1;
    border-radius: 16px;
    margin: 1rem 0;
}

.empty-state-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin-bottom: 0.35rem;
}

.empty-state-desc {
    font-size: 0.88rem;
    color: var(--ink-secondary);
    margin: 0;
}

/* Buttons */
.stButton > button {
    width: 100%;
    min-height: 42px;
    border-radius: 10px !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 6px 16px rgba(37, 99, 235, 0.22);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1px);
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
}

.divider-line {
    height: 1px;
    background: var(--border-soft);
    margin: 1.5rem 0 1.15rem;
}
</style>
""",
    unsafe_allow_html=True,
)


def fetch_applications(admin_mode: bool, current_username: str):
    """Reads applied job records joined with Customer and JobNotification from db.sqlite3."""
    if not os.path.exists(DB_PATH):
        return []

    records = []
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Inspect columns on delivery_appliedjob to handle optional snapshot fields safely
        cursor.execute("PRAGMA table_info(delivery_appliedjob)")
        app_cols = []
        for col_row in cursor.fetchall():
            app_cols.append(col_row["name"])

        fk_col = "customer_id" if "customer_id" in app_cols else "user_id"
        has_status = "status" in app_cols
        has_snapshot = "applicant_name" in app_cols

        select_parts = [
            "a.id AS app_id",
            "a.applied_at AS applied_at",
            "j.id AS job_id",
            "j.job_title AS job_title",
            "j.company_name AS company_name",
            "j.job_role AS job_role",
            "j.job_location AS job_location",
            "c.username AS cust_username",
            "c.email AS cust_email",
            "c.mobile AS cust_mobile",
            "c.address AS cust_address",
        ]
        if has_status:
            select_parts.append("a.status AS status")
        if has_snapshot:
            select_parts.extend([
                "a.applicant_name AS applicant_name",
                "a.applicant_email AS applicant_email",
                "a.applicant_mobile AS applicant_mobile",
                "a.applicant_address AS applicant_address",
            ])

        base_query = f"""
            SELECT {', '.join(select_parts)}
            FROM delivery_appliedjob a
            INNER JOIN delivery_jobnotification j ON a.job_id = j.id
            INNER JOIN delivery_customer c ON a.{fk_col} = c.id
        """

        if admin_mode:
            cursor.execute(base_query + " ORDER BY a.applied_at DESC")
        else:
            cursor.execute(base_query + " WHERE c.username = ? ORDER BY a.applied_at DESC", (current_username,))

        rows = cursor.fetchall()
        for r in rows:
            row_dict = dict(r)
            records.append({
                "app_id": row_dict.get("app_id"),
                "job_id": row_dict.get("job_id"),
                "applicant_name": row_dict.get("applicant_name") or row_dict.get("cust_username") or "N/A",
                "applicant_email": row_dict.get("applicant_email") or row_dict.get("cust_email") or "N/A",
                "applicant_mobile": row_dict.get("applicant_mobile") or row_dict.get("cust_mobile") or "N/A",
                "applicant_address": row_dict.get("applicant_address") or row_dict.get("cust_address") or "N/A",
                "job_title": row_dict.get("job_title", ""),
                "company_name": row_dict.get("company_name", ""),
                "job_role": row_dict.get("job_role", ""),
                "job_location": row_dict.get("job_location", ""),
                "applied_at": str(row_dict.get("applied_at", ""))[:19],
                "status": row_dict.get("status") or "Applied",
            })
    except sqlite3.Error:
        return []
    finally:
        if conn:
            conn.close()

    return records


def logout_user():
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
subtitle_badge = "Admin Portal - All Candidate Applications" if is_admin_view else f"Candidate: {username}"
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
        <span class="nav-sublabel">Application History · {subtitle_badge}</span>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        {username}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Top Navigation Action Buttons (matches .nav-links in applications.html)
nav_c1, nav_c2, nav_c3 = st.columns([1, 1, 1], gap="small")
if is_admin_view:
    with nav_c1:
        if st.button("ADMIN DASHBOARD", type="secondary", use_container_width=True):
            st.switch_page("pages/admin_home.py")
    with nav_c2:
        if st.button("MANAGE JOBS", type="secondary", use_container_width=True):
            st.switch_page("pages/show_job.py")
    with nav_c3:
        if st.button("LOG OUT", type="secondary", use_container_width=True):
            logout_user()
            st.switch_page("landingpage.py")
else:
    with nav_c1:
        if st.button("JOB SEEKER HOME", type="secondary", use_container_width=True):
            st.switch_page("pages/job_seeker_home.py")
    with nav_c2:
        if st.button("SAVED JOBS", type="secondary", use_container_width=True):
            st.switch_page("pages/saved_jobs.py")
    with nav_c3:
        if st.button("LOG OUT", type="secondary", use_container_width=True):
            logout_user()
            st.switch_page("landingpage.py")

st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

# Main Application History Card
with st.container(border=True):
    page_heading = "All Candidate Applications" if is_admin_view else "My Application History"
    eyebrow_text = "Administration Records" if is_admin_view else "Candidate Portal"
    sub_text = (
        "Review all submitted candidate applications, contact details, and role statuses."
        if is_admin_view
        else "Track the roles you have applied for and check your current application status."
    )

    st.markdown(
        f"""
        <div class="eyebrow-badge">{eyebrow_text}</div>
        <h1 class="page-title">{page_heading}</h1>
        <p class="page-subtitle">{sub_text}</p>
        """,
        unsafe_allow_html=True,
    )

    applied_jobs = fetch_applications(is_admin_view, username)

    if len(applied_jobs) == 0:
        empty_title = "No applications received yet." if is_admin_view else "No applications submitted yet."
        empty_desc = (
            "Candidate submissions will appear here once job seekers apply to active listings."
            if is_admin_view
            else "Explore open roles and submit your first application to start tracking progress."
        )
        st.markdown(
            f"""
            <div class="empty-state-box">
                <div class="empty-state-title">{empty_title}</div>
                <p class="empty-state-desc">{empty_desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if not is_admin_view:
            _, browse_col, _ = st.columns([1.2, 1, 1.2])
            with browse_col:
                if st.button("Browse Jobs →", type="primary", use_container_width=True):
                    st.switch_page("pages/job_seeker_home.py")
    else:
        # Table Header
        if is_admin_view:
            h1, h2, h3, h4, h5, h6, h7 = st.columns([1.1, 1.6, 1.5, 1.3, 1.2, 0.9, 0.9])
            h1.markdown("**Applicant**")
            h2.markdown("**Candidate Details**")
            h3.markdown("**Job Title & Company**")
            h4.markdown("**Role & Location**")
            h5.markdown("**Applied Date**")
            h6.markdown("**Status**")
            h7.markdown("**Action**")
        else:
            h1, h2, h3, h4, h5 = st.columns([1.7, 1.5, 1.3, 1.0, 1.0])
            h1.markdown("**Job Title & Company**")
            h2.markdown("**Role & Location**")
            h3.markdown("**Applied Date**")
            h4.markdown("**Status**")
            h5.markdown("**Action**")

        st.markdown("<hr style='margin: 0.5rem 0 0.85rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

        # Table Rows
        for idx, app in enumerate(applied_jobs):
            status_lower = app["status"].lower()
            pill_class = "status-pill"
            if "accept" in status_lower or "shortlist" in status_lower or "select" in status_lower:
                pill_class = "status-pill status-accepted"
            elif "reject" in status_lower or "declin" in status_lower:
                pill_class = "status-pill status-rejected"

            if is_admin_view:
                c1, c2, c3, c4, c5, c6, c7 = st.columns([1.1, 1.6, 1.5, 1.3, 1.2, 0.9, 0.9])
                with c1:
                    st.markdown(f'<div class="cell-primary">{app["applicant_name"]}</div>', unsafe_allow_html=True)
                with c2:
                    st.markdown(
                        f'<div class="cell-secondary">{app["applicant_email"]}<br>{app["applicant_mobile"]}<br>{app["applicant_address"]}</div>',
                        unsafe_allow_html=True,
                    )
                with c3:
                    st.markdown(
                        f'<div class="cell-primary">{app["job_title"]}</div><div class="cell-secondary">{app["company_name"]}</div>',
                        unsafe_allow_html=True,
                    )
                with c4:
                    st.markdown(
                        f'<div class="cell-primary">{app["job_role"]}</div><div class="cell-secondary">{app["job_location"]}</div>',
                        unsafe_allow_html=True,
                    )
                with c5:
                    st.markdown(f'<div class="cell-secondary">{app["applied_at"]}</div>', unsafe_allow_html=True)
                with c6:
                    st.markdown(f'<span class="{pill_class}">{app["status"]}</span>', unsafe_allow_html=True)
                with c7:
                    if st.button("View Job", key=f"view_admin_{app['app_id']}_{idx}", type="secondary", use_container_width=True):
                        st.session_state["selected_job_id"] = app["job_id"]
                        st.switch_page("pages/view_details.py")
            else:
                c1, c2, c3, c4, c5 = st.columns([1.7, 1.5, 1.3, 1.0, 1.0])
                with c1:
                    st.markdown(
                        f'<div class="cell-primary">{app["job_title"]}</div><div class="cell-secondary">{app["company_name"]}</div>',
                        unsafe_allow_html=True,
                    )
                with c2:
                    st.markdown(
                        f'<div class="cell-primary">{app["job_role"]}</div><div class="cell-secondary">{app["job_location"]}</div>',
                        unsafe_allow_html=True,
                    )
                with c3:
                    st.markdown(f'<div class="cell-secondary">{app["applied_at"]}</div>', unsafe_allow_html=True)
                with c4:
                    st.markdown(f'<span class="{pill_class}">{app["status"]}</span>', unsafe_allow_html=True)
                with c5:
                    if st.button("View Job", key=f"view_user_{app['app_id']}_{idx}", type="secondary", use_container_width=True):
                        st.session_state["selected_job_id"] = app["job_id"]
                        st.switch_page("pages/view_details.py")

            st.markdown("<hr style='margin: 0.65rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)

    # Bottom Conditional Navigation Link (matches bottom links in applications.html)
    st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)

    b_col1, b_col2 = st.columns([1, 2])
    with b_col1:
        if is_admin_view:
            if st.button("← Back to Admin Dashboard", type="secondary", use_container_width=True):
                st.switch_page("pages/admin_home.py")
        else:
            if st.button("← Back to Job Seeker Home", type="secondary", use_container_width=True):
                st.switch_page("pages/job_seeker_home.py")