import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Job Seeker Dashboard",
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
    max-width: 1200px;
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
    color: #065f46;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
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

/* Main Card Containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 20px !important;
    padding: 1.85rem 1.85rem 1.75rem !important;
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
    font-size: 1.32rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 1.15rem;
}

/* Inputs & Selectboxes */
.stTextInput > div > div > input,
.stSelectbox > div > div {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
    background-color: #f8fafc !important;
    color: var(--ink-primary) !important;
    font-size: 0.9rem !important;
}

.stTextInput > div > div > input:focus {
    background-color: #ffffff !important;
    border-color: var(--brand-indigo) !important;
    box-shadow: 0 0 0 3px rgba(59, 91, 219, 0.14) !important;
}

.stTextInput label,
.stSelectbox label {
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    color: var(--ink-primary) !important;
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

.badge-fulltime {
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}

.badge-other-type {
    background: #eef2ff;
    color: #4338ca;
    border: 1px solid #c7d2fe;
}

.badge-active {
    background: #ecfdf5;
    color: #065f46;
    border: 1px solid #a7f3d0;
}

.badge-inactive {
    background: #f1f5f9;
    color: #475569;
    border: 1px solid #cbd5e1;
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
    margin-top: 6px;
}

.badge-saved {
    display: block;
    text-align: center;
    font-size: 0.75rem;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 8px;
    background: #ecfdf5;
    color: #065f46;
    border: 1px solid #a7f3d0;
    margin-top: 6px;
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
    font-size: 0.8rem;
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
.stFormSubmitButton > button,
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

.stFormSubmitButton > button[kind="primary"],
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22);
}

.stFormSubmitButton > button[kind="primary"]:hover,
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1px);
}

.stFormSubmitButton > button[kind="secondary"],
.stButton > button[kind="secondary"] {
    background: #ffffff !important;
    color: var(--ink-primary) !important;
    border: 1.5px solid #cbd5e1 !important;
}

.stFormSubmitButton > button[kind="secondary"]:hover,
.stButton > button[kind="secondary"]:hover {
    background: #eff6ff !important;
    border-color: #3b5bdb !important;
    color: #1d4ed8 !important;
}

.empty-state-box {
    text-align: center;
    padding: 2.5rem 1.5rem;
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


def load_dashboard_data(current_username: str, q: str, location: str, skills: str, experience: str, emp_type: str):
    """Loads filtered JobNotification records along with saved_job_ids and applied_job_ids."""
    if not os.path.exists(DB_PATH):
        return [], set(), set()

    jobs_list = []
    saved_ids = set()
    applied_ids = set()
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # 1. Fetch customer ID for current_username
        cursor.execute("SELECT id FROM delivery_customer WHERE username = ?", (current_username,))
        cust_row = cursor.fetchone()
        if cust_row:
            cust_id = cust_row["id"]

            # Fetch saved job IDs
            cursor.execute("PRAGMA table_info(delivery_savedjob)")
            saved_cols = []
            for r in cursor.fetchall():
                saved_cols.append(r["name"])
            saved_fk = "customer_id" if "customer_id" in saved_cols else "user_id"
            cursor.execute(f"SELECT job_id FROM delivery_savedjob WHERE {saved_fk} = ?", (cust_id,))
            for r in cursor.fetchall():
                saved_ids.add(r["job_id"])

            # Fetch applied job IDs
            cursor.execute("PRAGMA table_info(delivery_appliedjob)")
            app_cols = []
            for r in cursor.fetchall():
                app_cols.append(r["name"])
            app_fk = "customer_id" if "customer_id" in app_cols else "user_id"
            cursor.execute(f"SELECT job_id FROM delivery_appliedjob WHERE {app_fk} = ?", (cust_id,))
            for r in cursor.fetchall():
                applied_ids.add(r["job_id"])

        # 2. Fetch all jobs ordered newest first
        cursor.execute("SELECT * FROM delivery_jobnotification ORDER BY id DESC")
        raw_jobs = cursor.fetchall()

        q_low = q.strip().lower()
        loc_low = location.strip().lower()
        skills_low = skills.strip().lower()
        exp_low = experience.strip().lower()

        for row in raw_jobs:
            job = dict(row)
            title_val = str(job.get("job_title", "")).lower()
            comp_val = str(job.get("company_name", "")).lower()
            role_val = str(job.get("job_role", "")).lower()
            loc_val = str(job.get("job_location", "")).lower()
            skills_val = str(job.get("required_skills", "")).lower()
            exp_val = str(job.get("experience", "")).lower()
            type_val = str(job.get("employment_type", ""))

            if q_low and (q_low not in title_val and q_low not in comp_val and q_low not in role_val):
                continue
            if loc_low and loc_low not in loc_val:
                continue
            if skills_low and skills_low not in skills_val:
                continue
            if exp_low and exp_low not in exp_val:
                continue
            if emp_type and emp_type != "All" and type_val != emp_type:
                continue

            jobs_list.append(job)

    except sqlite3.Error:
        return [], set(), set()
    finally:
        if conn:
            conn.close()

    return jobs_list, saved_ids, applied_ids


def trigger_django_action(endpoint_path: str):
    """Calls a Django GET/POST endpoint (save_job or apply_job) using active session cookies."""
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


# Initialize filter state keys
for filter_key, default_val in [
    ("js_q", ""),
    ("js_location", ""),
    ("js_skills", ""),
    ("js_experience", ""),
    ("js_employment_type", "All"),
]:
    if filter_key not in st.session_state:
        st.session_state[filter_key] = default_val

# Top Header Bar (matches .nav-bar in job_seeker_home.html)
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
            <div class="welcome-heading">Welcome, {username}</div>
            <div class="welcome-sub">Explore live job alerts and track your career opportunities</div>
        </div>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        Job Seeker Active
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Navigation Buttons (matches .nav-links: Saved jobs, My applications, Log out)
nav1, nav2, nav3 = st.columns(3, gap="small")
with nav1:
    if st.button("Saved jobs", type="secondary", use_container_width=True):
        st.switch_page("pages/saved_jobs.py")
with nav2:
    if st.button("My applications", type="secondary", use_container_width=True):
        st.session_state["role"] = "job_seeker"
        st.switch_page("pages/applications.py")
with nav3:
    if st.button("Log out", type="secondary", use_container_width=True):
        logout_user()
        st.switch_page("landingpage.py")

st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

# Search & Filter Bar Card (matches .search-filter-card)
with st.container(border=True):
    st.markdown(
        """
        <span class="section-eyebrow">Smart Discovery</span>
        <h2 class="section-title">Search & Filter Job Notifications</h2>
        """,
        unsafe_allow_html=True,
    )

    with st.form("job_filter_form", border=False):
        # Row 1: 3-column grid (Search Title / Company, Location, Required Skills)
        f_col1, f_col2, f_col3 = st.columns(3, gap="medium")
        with f_col1:
            q_input = st.text_input(
                "Search Title / Company:",
                value=st.session_state["js_q"],
                placeholder="e.g. Python, Infosys, Frontend...",
            )
        with f_col2:
            loc_input = st.text_input(
                "Location:",
                value=st.session_state["js_location"],
                placeholder="e.g. Bangalore, Remote, Pune...",
            )
        with f_col3:
            skills_input = st.text_input(
                "Required Skills:",
                value=st.session_state["js_skills"],
                placeholder="e.g. Django, SQL, React...",
            )

        # Row 2: Experience & Employment Type
        f_col4, f_col5 = st.columns(2, gap="medium")
        with f_col4:
            exp_input = st.text_input(
                "Experience:",
                value=st.session_state["js_experience"],
                placeholder="e.g. 0-2 years, 3+ years...",
            )
        with f_col5:
            emp_options = ["All", "Full-Time", "Part-Time", "Internship", "Temporary", "Contract"]
            emp_labels = {
                "All": "All Employment Types",
                "Full-Time": "Full-Time",
                "Part-Time": "Part-Time",
                "Internship": "Internship",
                "Temporary": "Temporary",
                "Contract": "Contract",
            }
            current_emp = st.session_state["js_employment_type"]
            default_idx = emp_options.index(current_emp) if current_emp in emp_options else 0
            emp_input = st.selectbox(
                "Employment Type:",
                options=emp_options,
                index=default_idx,
                format_func=lambda opt: emp_labels[opt],
            )

        has_active_filters = bool(
            st.session_state["js_q"]
            or st.session_state["js_location"]
            or st.session_state["js_skills"]
            or st.session_state["js_experience"]
            or (st.session_state["js_employment_type"] and st.session_state["js_employment_type"] != "All")
        )

        if has_active_filters:
            b_col1, b_col2, _ = st.columns([1.2, 0.8, 3])
            with b_col1:
                search_clicked = st.form_submit_button("Search Jobs", type="primary", use_container_width=True)
            with b_col2:
                clear_clicked = st.form_submit_button("Clear", type="secondary", use_container_width=True)
        else:
            b_col1, _ = st.columns([1.2, 3.8])
            with b_col1:
                search_clicked = st.form_submit_button("Search Jobs", type="primary", use_container_width=True)
            clear_clicked = False

    if search_clicked:
        st.session_state["js_q"] = q_input
        st.session_state["js_location"] = loc_input
        st.session_state["js_skills"] = skills_input
        st.session_state["js_experience"] = exp_input
        st.session_state["js_employment_type"] = emp_input
        st.rerun()

    if clear_clicked:
        st.session_state["js_q"] = ""
        st.session_state["js_location"] = ""
        st.session_state["js_skills"] = ""
        st.session_state["js_experience"] = ""
        st.session_state["js_employment_type"] = "All"
        st.rerun()

# Load filtered jobs & user statuses
jobs, saved_job_ids, applied_job_ids = load_dashboard_data(
    current_username=username,
    q=st.session_state["js_q"],
    location=st.session_state["js_location"],
    skills=st.session_state["js_skills"],
    experience=st.session_state["js_experience"],
    emp_type=st.session_state["js_employment_type"],
)

# Job Notifications Table Card (matches .jobseeker-table-wrap)
with st.container(border=True):
    st.markdown(
        f"""
        <span class="section-eyebrow">Live Opportunities</span>
        <h2 class="section-title">Latest Job Notifications ({len(jobs)})</h2>
        """,
        unsafe_allow_html=True,
    )

    if len(jobs) == 0:
        st.markdown(
            """
            <div class="empty-state-box">
                <strong style="font-size: 1.05rem; color: #0b132b;">No job notifications available.</strong>
                <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                    Try adjusting or clearing your search filters to view more open roles.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        # 7-Column Table Header matching job_seeker_home.html
        h1, h2, h3, h4, h5, h6, h7 = st.columns([1.5, 0.7, 1.5, 1.15, 1.1, 1.05, 1.15])
        h1.markdown("**Job Title & Company**")
        h2.markdown("**Logo**")
        h3.markdown("**Role & Skills**")
        h4.markdown("**Location & Type**")
        h5.markdown("**Experience & Salary**")
        h6.markdown("**Deadline & Status**")
        h7.markdown("**Operations**")

        st.markdown("<hr style='margin: 0.45rem 0 0.85rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

        for idx, job in enumerate(jobs):
            job_id = job.get("id")
            job_title = job.get("job_title", "")
            company_name = job.get("company_name", "")
            company_logo = job.get("company_logo", "")
            job_role = job.get("job_role", "")
            required_skills = truncate_chars(str(job.get("required_skills", "")), 45)
            job_location = job.get("job_location", "")
            employment_type = job.get("employment_type", "")
            experience = job.get("experience", "")
            salary = job.get("salary", "")
            deadline = job.get("deadline") or "Ongoing"
            job_status = job.get("job_status", "")

            c1, c2, c3, c4, c5, c6, c7 = st.columns([1.5, 0.7, 1.5, 1.15, 1.1, 1.05, 1.15])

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
                type_badge_cls = "badge-pill badge-fulltime" if employment_type == "Full-Time" else "badge-pill badge-other-type"
                st.markdown(
                    f'<div class="cell-muted">{job_location}</div><span class="{type_badge_cls}">{employment_type}</span>',
                    unsafe_allow_html=True,
                )

            # Col 5: Experience & Salary
            with c5:
                st.markdown(
                    f'<div class="cell-muted">{experience}</div><div class="cell-title" style="margin-top:2px;">₹ {salary}</div>',
                    unsafe_allow_html=True,
                )

            # Col 6: Deadline & Status
            with c6:
                status_badge_cls = "badge-pill badge-active" if job_status == "Active" else "badge-pill badge-inactive"
                st.markdown(
                    f'<div class="cell-muted">{deadline}</div><span class="{status_badge_cls}">{job_status}</span>',
                    unsafe_allow_html=True,
                )

            # Col 7: Operations (View Details, Save Job / Saved, Apply Now / Applied)
            with c7:
                if st.button("View Details", key=f"details_{job_id}_{idx}", type="secondary", use_container_width=True):
                    st.session_state["selected_job_id"] = job_id
                    st.switch_page("pages/view_details.py")

                if job_id in saved_job_ids:
                    st.markdown('<span class="badge-saved">✓ Saved</span>', unsafe_allow_html=True)
                else:
                    if st.button("Save Job", key=f"save_{job_id}_{idx}", type="secondary", use_container_width=True):
                        if trigger_django_action(f"/save_job/{job_id}/{username}/"):
                            st.rerun()
                        else:
                            st.error("Server error saving job.")

                if job_id in applied_job_ids:
                    st.markdown('<span class="badge-applied">✓ Applied</span>', unsafe_allow_html=True)
                else:
                    if st.button("Apply Now", key=f"apply_{job_id}_{idx}", type="primary", use_container_width=True):
                        if trigger_django_action(f"/apply_job/{job_id}/{username}/"):
                            st.rerun()
                        else:
                            st.error("Server error applying for job.")

            st.markdown("<hr style='margin: 0.7rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)