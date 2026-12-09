import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Manage Job Notifications",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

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

h1, h2, h3, h4, .brand-wordmark {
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
    max-width: 1240px;
    padding: 2.35rem 2rem 3.25rem;
}

/* Top Glassmorphic Header Bar */
.top-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.95rem 1.45rem;
    background: rgba(255, 255, 255, 0.86);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    margin-bottom: 1.25rem;
    flex-wrap: wrap;
    gap: 0.85rem;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 12px;
}

.brand-mark {
    width: 38px;
    height: 38px;
    background: linear-gradient(135deg, #1e3a8a 0%, #3b5bdb 55%, #0ea5e9 100%);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 14px rgba(59, 91, 219, 0.28);
}

.brand-wordmark {
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: linear-gradient(135deg, #0b132b 20%, #1e40af 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.welcome-block {
    border-left: 1px solid #cbd5e1;
    padding-left: 14px;
}

.welcome-heading {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0;
}

.welcome-sub {
    font-size: 0.79rem;
    color: var(--ink-secondary);
    margin: 0;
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
    border-radius: 20px !important;
    padding: 2rem 1.85rem 1.85rem !important;
    box-shadow:
        0 20px 45px -12px rgba(30, 58, 138, 0.09),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
    margin-bottom: 1.35rem;
}

.section-eyebrow {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--brand-indigo);
    background: rgba(59, 91, 219, 0.09);
    padding: 4px 10px;
    border-radius: 6px;
    margin-bottom: 0.45rem;
}

.section-title {
    font-size: 1.45rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 0.35rem;
}

.section-desc {
    font-size: 0.9rem;
    color: var(--ink-secondary);
    margin: 0 0 1.25rem;
}

/* Badges */
.badge-pill {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 999px;
    margin-top: 4px;
}

.badge-type {
    background: #eef2ff;
    color: #4338ca;
    border: 1px solid #c7d2fe;
}

.badge-active {
    background: #ecfdf5;
    color: #065f46;
    border: 1px solid #a7f3d0;
}

.badge-paused {
    background: #fffbeb;
    color: #92400e;
    border: 1px solid #fde68a;
}

.badge-closed {
    background: #fef2f2;
    color: #991b1b;
    border: 1px solid #fecaca;
}

/* Table Cells */
.cell-title {
    font-weight: 700;
    font-size: 0.93rem;
    color: var(--ink-primary);
    margin-bottom: 2px;
}

.cell-company {
    font-weight: 600;
    font-size: 0.84rem;
    color: var(--brand-royal);
}

.cell-muted {
    font-size: 0.79rem;
    color: var(--ink-secondary);
    line-height: 1.4;
}

.logo-thumb {
    width: 50px;
    height: 50px;
    object-fit: cover;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    background: #f8fafc;
}

.no-logo-box {
    width: 50px;
    height: 50px;
    border-radius: 10px;
    border: 1px dashed #cbd5e1;
    background: #f8fafc;
    color: #94a3b8;
    font-size: 0.68rem;
    font-weight: 600;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
}

/* Buttons */
.stButton > button {
    width: 100%;
    min-height: 38px;
    border-radius: 9px !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.18s ease !important;
    padding: 0.35rem 0.65rem !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22);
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

/* Danger / Delete & Logout Button Accent */
.danger-zone .stButton > button {
    background: linear-gradient(180deg, #ef4444 0%, #dc2626 100%) !important;
    color: #ffffff !important;
    border: 1px solid #b91c1c !important;
}

.danger-zone .stButton > button:hover {
    background: linear-gradient(180deg, #dc2626 0%, #b91c1c 100%) !important;
    color: #ffffff !important;
    border-color: #991b1b !important;
}

.empty-state-box {
    text-align: center;
    padding: 2.75rem 1.5rem;
    background: #f8fafc;
    border: 1.5px dashed #cbd5e1;
    border-radius: 16px;
    margin: 0.75rem 0;
}
</style>
""",
    unsafe_allow_html=True,
)


def truncate_chars(text: str, max_len: int = 45) -> str:
    if not text:
        return ""
    if len(text) <= max_len:
        return text
    return text[: max_len - 3].rstrip() + "..."


def load_all_jobs():
    """Fetches all JobNotification records ordered newest first from db.sqlite3."""
    if not os.path.exists(DB_PATH):
        return []

    job_list = []
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM delivery_jobnotification ORDER BY id DESC")
        rows = cursor.fetchall()
        for row in rows:
            job_list.append(dict(row))
    except sqlite3.Error:
        return []
    finally:
        if conn:
            conn.close()

    return job_list


def delete_job_notification(job_id: int) -> bool:
    """Calls Django /delete_job/<job_id>/ endpoint using active session cookies."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])
    try:
        res = session.get(f"{DJANGO_URL}/delete_job/{job_id}/", allow_redirects=True, timeout=6)
        return res.status_code in (200, 201, 302)
    except requests.exceptions.RequestException:
        return False


def logout_admin():
    """Calls Django /signout and clears Streamlit session state."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])
    try:
        session.get(f"{DJANGO_URL}/signout", timeout=4)
    except requests.exceptions.RequestException:
        pass

    keys = list(st.session_state.keys())
    for key in keys:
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
        <div class="welcome-block">
            <div class="welcome-heading">Manage Posted Jobs</div>
            <div class="welcome-sub">Admin panel to view, update, delete, and inspect all posted job notifications</div>
        </div>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        Admin · {username}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Job Toolbar (matches .job-toolbar: Post New Job, Admin Dashboard, Log Out)
tool1, tool2, tool3 = st.columns(3, gap="small")
with tool1:
    if st.button("Post New Job", type="primary", use_container_width=True):
        st.switch_page("pages/add_job.py")
with tool2:
    if st.button("Admin Dashboard", type="secondary", use_container_width=True):
        st.switch_page("pages/admin_home.py")
with tool3:
    st.markdown('<div class="danger-zone">', unsafe_allow_html=True)
    if st.button("Log Out", type="secondary", use_container_width=True):
        logout_admin()
        st.switch_page("landingpage.py")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

# Load all jobs
job_list = load_all_jobs()

# Main Jobs Management Table Card
with st.container(border=True):
    st.markdown(
        f"""
        <span class="section-eyebrow">Job Inventory</span>
        <h2 class="section-title">Posted Job Notifications ({len(job_list)})</h2>
        <p class="section-desc">Inspect active hiring drives, edit role specifications, or remove expired listings.</p>
        """,
        unsafe_allow_html=True,
    )

    if len(job_list) == 0:
        st.markdown(
            """
            <div class="empty-state-box">
                <strong style="font-size: 1.05rem; color: #0b132b;">No job notifications posted yet.</strong>
                <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                    Create your first job listing to start receiving candidate applications.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        _, post_first_col, _ = st.columns([1.2, 1, 1.2])
        with post_first_col:
            if st.button("Post the first job! →", type="primary", use_container_width=True):
                st.switch_page("pages/add_job.py")
    else:
        # 8-Column Table Header matching show_job.html
        h1, h2, h3, h4, h5, h6, h7, h8 = st.columns([1.5, 0.65, 1.4, 1.15, 1.15, 0.9, 1.05, 1.15])
        h1.markdown("**Job Title & Company**")
        h2.markdown("**Logo**")
        h3.markdown("**Role & Skills**")
        h4.markdown("**Location & Type**")
        h5.markdown("**Experience & Openings**")
        h6.markdown("**Salary**")
        h7.markdown("**Deadline & Status**")
        h8.markdown("**Operations**")

        st.markdown("<hr style='margin: 0.45rem 0 0.85rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

        for idx, job in enumerate(job_list):
            job_id = job.get("id")
            job_title = job.get("job_title", "")
            company_name = job.get("company_name", "")
            company_logo = job.get("company_logo", "")
            job_role = job.get("job_role", "")
            required_skills = truncate_chars(str(job.get("required_skills", "")), 45)
            job_location = job.get("job_location", "")
            employment_type = job.get("employment_type", "")

            # Support both column naming variants safely
            experience_val = job.get("experience_required") or job.get("experience") or ""
            openings_count = int(job.get("number_of_openings") or 0)
            opening_label = "opening" if openings_count == 1 else "openings"

            salary_val = job.get("salary", "")
            deadline_val = job.get("application_deadline") or job.get("deadline") or "Ongoing"
            job_status = job.get("job_status", "")

            c1, c2, c3, c4, c5, c6, c7, c8 = st.columns([1.5, 0.65, 1.4, 1.15, 1.15, 0.9, 1.05, 1.15])

            # Col 1: Job Title & Company
            with c1:
                st.markdown(
                    f'<div class="cell-title">{job_title}</div><div class="cell-company">{company_name}</div>',
                    unsafe_allow_html=True,
                )

            # Col 2: Logo
            with c2:
                if company_logo:
                    st.markdown(
                        f'<img src="{company_logo}" class="logo-thumb" alt="{company_name} logo">',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown('<div class="no-logo-box">No Logo</div>', unsafe_allow_html=True)

            # Col 3: Role & Skills
            with c3:
                st.markdown(
                    f'<div class="cell-title">{job_role}</div><div class="cell-muted">Skills: {required_skills}</div>',
                    unsafe_allow_html=True,
                )

            # Col 4: Location & Type
            with c4:
                st.markdown(
                    f'<div class="cell-muted">{job_location}</div>'
                    f'<span class="badge-pill badge-type">{employment_type}</span>',
                    unsafe_allow_html=True,
                )

            # Col 5: Experience & Openings
            with c5:
                st.markdown(
                    f'<div class="cell-muted">{experience_val}</div>'
                    f'<div class="cell-title" style="margin-top:2px;">{openings_count} {opening_label}</div>',
                    unsafe_allow_html=True,
                )

            # Col 6: Salary
            with c6:
                st.markdown(f'<div class="cell-title">₹ {salary_val}</div>', unsafe_allow_html=True)

            # Col 7: Deadline & Status
            with c7:
                status_lower = str(job_status).lower()
                if status_lower == "active":
                    status_cls = "badge-pill badge-active"
                elif status_lower in ("onhold", "paused"):
                    status_cls = "badge-pill badge-paused"
                else:
                    status_cls = "badge-pill badge-closed"

                st.markdown(
                    f'<div class="cell-muted">{deadline_val}</div>'
                    f'<span class="{status_cls}">{job_status}</span>',
                    unsafe_allow_html=True,
                )

            # Col 8: Operations (Update, View, Delete)
            with c8:
                if st.button("Update", key=f"admin_update_{job_id}_{idx}", type="secondary", use_container_width=True):
                    st.session_state["selected_job_id"] = job_id
                    st.switch_page("pages/update_job.py")

                if st.button("View", key=f"admin_view_{job_id}_{idx}", type="primary", use_container_width=True):
                    st.session_state["selected_job_id"] = job_id
                    st.switch_page("pages/view_job.py")

                st.markdown('<div class="danger-zone">', unsafe_allow_html=True)
                if st.button("Delete", key=f"admin_delete_{job_id}_{idx}", type="secondary", use_container_width=True):
                    if delete_job_notification(job_id):
                        st.rerun()
                    else:
                        st.error("Failed to delete job notification.")
                st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<hr style='margin: 0.7rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)