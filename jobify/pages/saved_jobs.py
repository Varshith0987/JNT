import datetime
import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Saved Jobs",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

username = st.session_state.get("username", "Candidate")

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
    max-width: 1220px;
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
    padding: 1.95rem 1.85rem 1.85rem !important;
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
    font-size: 1.38rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 1.15rem;
}

/* Badges */
.badge-pill {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 999px;
}

.badge-fulltime {
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}

.badge-internship {
    background: #eef2ff;
    color: #4338ca;
    border: 1px solid #c7d2fe;
}

.badge-parttime {
    background: #f0f9ff;
    color: #0369a1;
    border: 1px solid #bae6fd;
}

.badge-active {
    background: #ecfdf5;
    color: #065f46;
    border: 1px solid #a7f3d0;
}

.badge-closed {
    background: #fef2f2;
    color: #991b1b;
    border: 1px solid #fecaca;
}

.badge-applied {
    display: block;
    text-align: center;
    font-size: 0.75rem;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 8px;
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
    margin: 4px 0;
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
    margin-bottom: 3px;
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

/* Danger / Logout Button Accent */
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

.divider-line {
    height: 1px;
    background: var(--border-soft);
    margin: 1.4rem 0 1.15rem;
}
</style>
""",
    unsafe_allow_html=True,
)


def format_deadline(raw_deadline) -> str:
    if not raw_deadline:
        return "N/A"
    text_val = str(raw_deadline).strip()
    if not text_val or text_val.lower() == "none":
        return "N/A"
    try:
        parsed_date = datetime.date.fromisoformat(text_val[:10])
        return parsed_date.strftime("%b %d, %Y")
    except ValueError:
        return text_val


def load_saved_entries(current_username: str):
    """Fetches bookmarked SavedJob entries joined with JobNotification and user's applied job IDs."""
    if not os.path.exists(DB_PATH):
        return [], set()

    entries = []
    applied_ids = set()
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM delivery_customer WHERE username = ?", (current_username,))
        cust_row = cursor.fetchone()
        if not cust_row:
            return [], set()

        cust_id = cust_row["id"]

        # Fetch applied job IDs so UI reflects already-applied bookmarks
        cursor.execute("PRAGMA table_info(delivery_appliedjob)")
        app_cols = []
        for col_row in cursor.fetchall():
            app_cols.append(col_row["name"])
        app_fk = "customer_id" if "customer_id" in app_cols else "user_id"
        cursor.execute(f"SELECT job_id FROM delivery_appliedjob WHERE {app_fk} = ?", (cust_id,))
        for r in cursor.fetchall():
            applied_ids.add(r["job_id"])

        # Fetch SavedJob entries joined with JobNotification
        cursor.execute("PRAGMA table_info(delivery_savedjob)")
        saved_cols = []
        for col_row in cursor.fetchall():
            saved_cols.append(col_row["name"])
        saved_fk = "customer_id" if "customer_id" in saved_cols else "user_id"

        query = f"""
            SELECT
                s.id AS saved_id,
                j.id AS job_id,
                j.job_title,
                j.company_name,
                j.required_skills,
                j.company_logo,
                j.job_role,
                j.job_location,
                j.employment_type,
                j.salary,
                j.experience,
                j.deadline,
                j.job_status
            FROM delivery_savedjob s
            INNER JOIN delivery_jobnotification j ON s.job_id = j.id
            WHERE s.{saved_fk} = ?
            ORDER BY s.id DESC
        """
        cursor.execute(query, (cust_id,))
        rows = cursor.fetchall()
        for r in rows:
            entries.append(dict(r))

    except sqlite3.Error:
        return [], set()
    finally:
        if conn:
            conn.close()

    return entries, applied_ids


def trigger_django_action(endpoint_path: str) -> bool:
    """Calls a Django URL (apply_job or remove_saved_job) using active session cookies."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])
    try:
        res = session.get(f"{DJANGO_URL}{endpoint_path}", allow_redirects=True, timeout=6)
        return res.status_code in (200, 201, 302)
    except requests.exceptions.RequestException:
        return False


def logout_user():
    """Calls Django /signout and clears Streamlit session state."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])
    try:
        session.get(f"{DJANGO_URL}/signout", timeout=4)
    except requests.exceptions.RequestException:
        pass

    for key in list(st.session_state.keys()):
        del st.session_state[key]


# Top Glassmorphic Header Bar (matches .nav-bar in saved_jobs.html)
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
            <div class="welcome-heading">Saved Jobs (Bookmarks)</div>
            <div class="welcome-sub">Candidate: {username}</div>
        </div>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        {username}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Top Navigation Buttons (matches .nav-links: BACK TO JOB LISTINGS, MY APPLICATIONS, LOG OUT)
nav1, nav2, nav3 = st.columns(3, gap="small")
with nav1:
    if st.button("BACK TO JOB LISTINGS", type="secondary", use_container_width=True):
        st.switch_page("pages/job_seeker_home.py")
with nav2:
    if st.button("MY APPLICATIONS", type="secondary", use_container_width=True):
        st.session_state["role"] = "job_seeker"
        st.switch_page("pages/applications.py")
with nav3:
    st.markdown('<div class="danger-zone">', unsafe_allow_html=True)
    if st.button("LOG OUT", type="secondary", use_container_width=True):
        logout_user()
        st.switch_page("landingpage.py")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

# Load saved entries
saved_entries, applied_job_ids = load_saved_entries(username)

# Main Saved Jobs Card
with st.container(border=True):
    st.markdown(
        f"""
        <span class="section-eyebrow">Candidate Bookmarks</span>
        <h2 class="section-title">Bookmarked Job Notifications ({len(saved_entries)})</h2>
        """,
        unsafe_allow_html=True,
    )

    if len(saved_entries) == 0:
        st.markdown(
            """
            <div class="empty-state-box">
                <strong style="font-size: 1.05rem; color: #0b132b;">You have not bookmarked any jobs yet.</strong>
                <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                    Save interesting roles from the job listings board to compare and apply later.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        _, browse_col, _ = st.columns([1.2, 1, 1.2])
        with browse_col:
            if st.button("Browse jobs to save →", type="primary", use_container_width=True):
                st.switch_page("pages/job_seeker_home.py")
    else:
        # 8-Column Table Header matching saved_jobs.html
        h1, h2, h3, h4, h5, h6, h7, h8 = st.columns([1.55, 0.65, 1.2, 1.0, 0.9, 1.2, 0.85, 1.15])
        h1.markdown("**Job Title & Company**")
        h2.markdown("**Logo**")
        h3.markdown("**Role & Location**")
        h4.markdown("**Employment Type**")
        h5.markdown("**Salary**")
        h6.markdown("**Experience & Deadline**")
        h7.markdown("**Status**")
        h8.markdown("**Operations**")

        st.markdown("<hr style='margin: 0.45rem 0 0.85rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

        for idx, entry in enumerate(saved_entries):
            saved_id = entry.get("saved_id")
            job_id = entry.get("job_id")
            job_title = entry.get("job_title", "")
            company_name = entry.get("company_name", "")
            required_skills = entry.get("required_skills", "")
            company_logo = entry.get("company_logo", "")
            job_role = entry.get("job_role", "")
            job_location = entry.get("job_location", "")
            employment_type = entry.get("employment_type", "")
            salary = entry.get("salary", "")
            experience = entry.get("experience", "")
            deadline_str = format_deadline(entry.get("deadline"))
            job_status = entry.get("job_status", "")

            c1, c2, c3, c4, c5, c6, c7, c8 = st.columns([1.55, 0.65, 1.2, 1.0, 0.9, 1.2, 0.85, 1.15])

            # Col 1: Job Title & Company + Required Skills
            with c1:
                st.markdown(
                    f'<div class="cell-title">{job_title}</div>'
                    f'<div class="cell-company">{company_name}</div>'
                    f'<div class="cell-muted">{required_skills}</div>',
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

            # Col 3: Role & Location
            with c3:
                st.markdown(
                    f'<div class="cell-title">{job_role}</div>'
                    f'<div class="cell-muted">{job_location}</div>',
                    unsafe_allow_html=True,
                )

            # Col 4: Employment Type
            with c4:
                if employment_type == "Full-Time":
                    emp_cls = "badge-pill badge-fulltime"
                elif employment_type == "Internship":
                    emp_cls = "badge-pill badge-internship"
                else:
                    emp_cls = "badge-pill badge-parttime"
                st.markdown(f'<span class="{emp_cls}">{employment_type}</span>', unsafe_allow_html=True)

            # Col 5: Salary
            with c5:
                st.markdown(f'<div class="cell-title">₹ {salary}</div>', unsafe_allow_html=True)

            # Col 6: Experience & Deadline
            with c6:
                st.markdown(
                    f'<div class="cell-muted">Exp: <strong>{experience}</strong></div>'
                    f'<div class="cell-muted">Deadline: {deadline_str}</div>',
                    unsafe_allow_html=True,
                )

            # Col 7: Status
            with c7:
                status_cls = "badge-pill badge-active" if job_status == "Active" else "badge-pill badge-closed"
                st.markdown(f'<span class="{status_cls}">{job_status}</span>', unsafe_allow_html=True)

            # Col 8: Operations (View Details, Apply Now, Remove)
            with c8:
                if st.button("View Details", key=f"saved_view_{saved_id}_{idx}", type="secondary", use_container_width=True):
                    st.session_state["selected_job_id"] = job_id
                    st.switch_page("pages/view_details.py")

                if job_id in applied_job_ids:
                    st.markdown('<span class="badge-applied">✓ Applied</span>', unsafe_allow_html=True)
                else:
                    if st.button("Apply Now", key=f"saved_apply_{saved_id}_{idx}", type="primary", use_container_width=True):
                        if trigger_django_action(f"/apply_job/{job_id}/{username}/"):
                            st.rerun()
                        else:
                            st.error("Failed to submit application.")

                st.markdown('<div class="danger-zone">', unsafe_allow_html=True)
                if st.button("Remove", key=f"saved_remove_{saved_id}_{idx}", type="secondary", use_container_width=True):
                    if trigger_django_action(f"/remove_saved_job/{saved_id}/{username}/"):
                        st.rerun()
                    else:
                        st.error("Failed to remove bookmark.")
                st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<hr style='margin: 0.7rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)

        # Bottom Batch Action Button (matches Review & Apply to All Saved Jobs in saved_jobs.html)
        st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)
        batch_col, _ = st.columns([1.6, 2.4])
        with batch_col:
            if st.button(
                f"Review & Apply to All Saved Jobs ({len(saved_entries)})",
                type="primary",
                use_container_width=True,
            ):
                applied_count = 0
                for entry in saved_entries:
                    target_job_id = entry.get("job_id")
                    if target_job_id not in applied_job_ids:
                        if trigger_django_action(f"/apply_job/{target_job_id}/{username}/"):
                            applied_count += 1
                if applied_count > 0:
                    st.success(f"Applied to {applied_count} saved job(s)!")
                    st.rerun()
                else:
                    st.info("You have already applied to all bookmarked jobs.")