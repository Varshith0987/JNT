import datetime
import html
import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Job Details",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DJANGO_URL = "http://127.0.0.1:8000"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

username = st.session_state.get("username", "Guest")
role = st.session_state.get("role", "job_seeker")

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
    max-width: 1040px;
    padding: 2.35rem 2rem 3.5rem;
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

/* Main Details Card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 22px !important;
    padding: 2.25rem 2.25rem 2rem !important;
    box-shadow:
        0 25px 50px -12px rgba(30, 58, 138, 0.11),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
}

/* Job Header Section */
.job-header-box {
    display: flex;
    align-items: center;
    gap: 1.35rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid var(--border-soft);
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}

.company-logo-img {
    width: 72px;
    height: 72px;
    object-fit: cover;
    border-radius: 16px;
    border: 1px solid #dbeafe;
    background: #f8fafc;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06);
}

.company-logo-fallback {
    width: 72px;
    height: 72px;
    border-radius: 16px;
    background: linear-gradient(135deg, #1e3a8a 0%, #3b5bdb 100%);
    color: #ffffff;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.85rem;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 16px rgba(59, 91, 219, 0.24);
}

.job-title-main {
    font-size: clamp(1.55rem, 2.8vw, 2.05rem);
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.25rem;
}

.company-name-sub {
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--brand-royal);
    margin: 0 0 0.65rem;
}

.badge-row {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}

.badge-pill {
    display: inline-block;
    font-size: 0.74rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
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

/* Metadata Grid */
.details-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 0.9rem;
    margin-bottom: 1.75rem;
}

.detail-item {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 13px;
    padding: 0.85rem 1.05rem;
}

.detail-label {
    font-size: 0.73rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-muted);
    margin-bottom: 0.25rem;
}

.detail-value {
    font-size: 0.93rem;
    font-weight: 600;
    color: var(--ink-primary);
    word-break: break-word;
}

.detail-value a {
    color: var(--brand-royal);
    text-decoration: none;
}

.detail-value a:hover {
    text-decoration: underline;
}

/* Description Section */
.section-heading {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--ink-primary);
    margin: 0 0 0.75rem;
}

.description-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    font-size: 0.93rem;
    line-height: 1.68;
    color: #1e293b;
    white-space: pre-line;
    margin-bottom: 1.75rem;
}

/* Status Pill Banners for Already Applied / Saved */
.action-status-applied {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 46px;
    border-radius: 11px;
    font-size: 0.9rem;
    font-weight: 700;
    background: #eff6ff;
    color: #1d4ed8;
    border: 1.5px solid #93c5fd;
}

.action-status-saved {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 46px;
    border-radius: 11px;
    font-size: 0.9rem;
    font-weight: 700;
    background: #ecfdf5;
    color: #065f46;
    border: 1.5px solid #6ee7b7;
}

/* Buttons & Link Buttons */
.stButton > button,
.stLinkButton > a {
    width: 100%;
    min-height: 46px;
    border-radius: 11px !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.18s ease !important;
    text-decoration: none !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25);
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1px);
}

.stButton > button[kind="secondary"],
.stLinkButton > a[kind="secondary"] {
    background: #ffffff !important;
    color: var(--ink-primary) !important;
    border: 1.5px solid #cbd5e1 !important;
}

.stButton > button[kind="secondary"]:hover,
.stLinkButton > a[kind="secondary"]:hover {
    background: #eff6ff !important;
    border-color: #3b5bdb !important;
    color: #1d4ed8 !important;
}

/* Danger / Logout Button */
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
    padding: 2.5rem 1.5rem;
    background: #f8fafc;
    border: 1.5px dashed #cbd5e1;
    border-radius: 16px;
    margin: 0.75rem 0 1rem;
}
</style>
""",
    unsafe_allow_html=True,
)


def format_full_deadline(raw_deadline) -> str:
    if not raw_deadline:
        return "Ongoing / Rolling"
    text_val = str(raw_deadline).strip()
    if not text_val or text_val.lower() == "none":
        return "Ongoing / Rolling"
    try:
        parsed_date = datetime.date.fromisoformat(text_val[:10])
        return parsed_date.strftime("%B %d, %Y")
    except ValueError:
        return text_val


def fetch_all_jobs_summary():
    if not os.path.exists(DB_PATH):
        return []
    jobs = []
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT id, job_title, company_name FROM delivery_jobnotification ORDER BY id DESC")
        rows = cursor.fetchall()
        for row in rows:
            jobs.append(dict(row))
    except sqlite3.Error:
        return []
    finally:
        if conn:
            conn.close()
    return jobs


def load_job_and_status(job_id: int, current_username: str):
    """Fetches JobNotification details along with is_applied and is_saved flags for current_username."""
    if not job_id or not os.path.exists(DB_PATH):
        return None, False, False

    job_data = None
    is_applied = False
    is_saved = False
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM delivery_jobnotification WHERE id = ?", (job_id,))
        job_row = cursor.fetchone()
        if not job_row:
            return None, False, False
        job_data = dict(job_row)

        cursor.execute("SELECT id FROM delivery_customer WHERE username = ?", (current_username,))
        cust_row = cursor.fetchone()
        if cust_row:
            cust_id = cust_row["id"]

            # Check AppliedJob
            cursor.execute("PRAGMA table_info(delivery_appliedjob)")
            app_cols = []
            for col_row in cursor.fetchall():
                app_cols.append(col_row["name"])
            app_fk = "customer_id" if "customer_id" in app_cols else "user_id"
            cursor.execute(
                f"SELECT 1 FROM delivery_appliedjob WHERE {app_fk} = ? AND job_id = ? LIMIT 1",
                (cust_id, job_id),
            )
            if cursor.fetchone():
                is_applied = True

            # Check SavedJob
            cursor.execute("PRAGMA table_info(delivery_savedjob)")
            saved_cols = []
            for col_row in cursor.fetchall():
                saved_cols.append(col_row["name"])
            saved_fk = "customer_id" if "customer_id" in saved_cols else "user_id"
            cursor.execute(
                f"SELECT 1 FROM delivery_savedjob WHERE {saved_fk} = ? AND job_id = ? LIMIT 1",
                (cust_id, job_id),
            )
            if cursor.fetchone():
                is_saved = True

    except sqlite3.Error:
        return None, False, False
    finally:
        if conn:
            conn.close()

    return job_data, is_applied, is_saved


def trigger_django_action(endpoint_path: str) -> bool:
    """Calls Django /apply_job/<job_id>/<username>/ or /save_job/<job_id>/<username>/."""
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

    keys = list(st.session_state.keys())
    for key in keys:
        del st.session_state[key]


# Top Glassmorphic Header Bar (matches .details-nav in view_details.html)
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
            <div class="welcome-heading">Job Details</div>
            <div class="welcome-sub">Logged in as: {html.escape(str(username))}</div>
        </div>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        {html.escape(str(username))}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Navigation Bar Buttons (matches Back to jobs, Saved jobs, My applications, Log out)
nav1, nav2, nav3, nav4 = st.columns(4, gap="small")
with nav1:
    if st.button("Back to jobs", type="secondary", use_container_width=True):
        if role == "admin":
            st.switch_page("pages/show_job.py")
        else:
            st.switch_page("pages/job_seeker_home.py")
with nav2:
    if st.button("Saved jobs", type="secondary", use_container_width=True):
        st.switch_page("pages/saved_jobs.py")
with nav3:
    if st.button("My applications", type="secondary", use_container_width=True):
        st.switch_page("pages/applications.py")
with nav4:
    st.markdown('<div class="danger-zone">', unsafe_allow_html=True)
    if st.button("Log out", type="secondary", use_container_width=True):
        logout_user()
        st.switch_page("landingpage.py")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

selected_job_id = st.session_state.get("selected_job_id")
job, is_applied, is_saved = load_job_and_status(selected_job_id, username)

with st.container(border=True):
    if job is None:
        available_jobs = fetch_all_jobs_summary()
        st.markdown(
            """
            <div class="empty-state-box">
                <strong style="font-size: 1.08rem; color: #0b132b;">No job selected to inspect.</strong>
                <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                    Choose a job notification below or return to the job listings board.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if len(available_jobs) > 0:
            option_labels = []
            option_map = {}
            for item in available_jobs:
                label = f"#{item['id']} — {item['job_title']} ({item['company_name']})"
                option_labels.append(label)
                option_map[label] = item["id"]

            chosen_label = st.selectbox("Select Job Notification:", options=option_labels)
            if st.button("View Selected Job →", type="primary", use_container_width=True):
                st.session_state["selected_job_id"] = option_map[chosen_label]
                st.rerun()
    else:
        job_id = job.get("id")
        job_title = str(job.get("job_title", ""))
        company_name = str(job.get("company_name", ""))
        company_logo = str(job.get("company_logo") or "").strip()
        job_status = str(job.get("job_status", ""))
        employment_type = str(job.get("employment_type", ""))
        job_role = str(job.get("job_role", ""))
        job_location = str(job.get("job_location", ""))
        salary = str(job.get("salary", ""))
        experience = str(job.get("experience") or job.get("experience_required") or "")
        required_skills = str(job.get("required_skills", ""))
        openings_count = int(job.get("number_of_openings") or 0)
        opening_suffix = "" if openings_count == 1 else "s"
        deadline_display = format_full_deadline(job.get("deadline") or job.get("application_deadline"))
        company_url = str(job.get("company_url") or "").strip()
        apply_link = str(job.get("apply_link") or "").strip()
        job_description = str(job.get("job_description", ""))

        # Logo or First-Letter Fallback
        if company_logo:
            logo_html = f'<img src="{html.escape(company_logo)}" alt="{html.escape(company_name)} logo" class="company-logo-img">'
        else:
            first_char = html.escape(company_name[0].upper()) if company_name else "J"
            logo_html = f'<div class="company-logo-fallback" aria-hidden="true">{first_char}</div>'

        status_cls = "badge-pill badge-active" if job_status == "Active" else "badge-pill badge-closed"
        if employment_type == "Full-Time":
            emp_cls = "badge-pill badge-fulltime"
        elif employment_type == "Internship":
            emp_cls = "badge-pill badge-internship"
        else:
            emp_cls = "badge-pill badge-parttime"

        # Job Header Section
        st.markdown(
            f"""
            <div class="job-header-box">
                {logo_html}
                <div>
                    <h2 class="job-title-main">{html.escape(job_title)}</h2>
                    <div class="company-name-sub">{html.escape(company_name)}</div>
                    <div class="badge-row">
                        <span class="{status_cls}">{html.escape(job_status)}</span>
                        <span class="{emp_cls}">{html.escape(employment_type)}</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Optional Website & Official Apply Link cards
        website_card = ""
        if company_url:
            safe_comp_url = html.escape(company_url)
            website_card = f"""
            <div class="detail-item">
                <div class="detail-label">Company Website</div>
                <div class="detail-value"><a href="{safe_comp_url}" target="_blank" rel="noopener noreferrer">{safe_comp_url}</a></div>
            </div>
            """

        apply_card = ""
        if apply_link:
            safe_apply_url = html.escape(apply_link)
            apply_card = f"""
            <div class="detail-item">
                <div class="detail-label">Official Apply Link</div>
                <div class="detail-value"><a href="{safe_apply_url}" target="_blank" rel="noopener noreferrer">{safe_apply_url}</a></div>
            </div>
            """

        # JobNotification Field Details Grid (matches <dl class="job-details-grid">)
        st.markdown(
            f"""
            <div class="details-grid">
                <div class="detail-item">
                    <div class="detail-label">Job Role</div>
                    <div class="detail-value"><strong>{html.escape(job_role)}</strong></div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Company Name</div>
                    <div class="detail-value">{html.escape(company_name)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Job Location</div>
                    <div class="detail-value">{html.escape(job_location)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Employment Type</div>
                    <div class="detail-value">{html.escape(employment_type)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Salary / Package</div>
                    <div class="detail-value"><strong>₹ {html.escape(salary)}</strong></div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Experience Required</div>
                    <div class="detail-value">{html.escape(experience)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Required Skills</div>
                    <div class="detail-value">{html.escape(required_skills)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Number of Openings</div>
                    <div class="detail-value">{openings_count} opening{opening_suffix}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Application Deadline</div>
                    <div class="detail-value">{html.escape(deadline_display)}</div>
                </div>
                {website_card}
                {apply_card}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Full Job Description Section
        st.markdown(
            f"""
            <h3 class="section-heading">Full Job Description</h3>
            <div class="description-box">{html.escape(job_description)}</div>
            """,
            unsafe_allow_html=True,
        )

        # Application / Bookmark Actions (matches .detail-actions in view_details.html)
        has_portal_link = bool(apply_link and apply_link != "#")
        if has_portal_link:
            act1, act2, act3 = st.columns(3, gap="medium")
        else:
            act1, act2 = st.columns(2, gap="medium")
            act3 = None

        with act1:
            if is_applied:
                st.markdown('<div class="action-status-applied">✓ Already Applied</div>', unsafe_allow_html=True)
            else:
                if st.button("Apply for this Job →", type="primary", use_container_width=True):
                    if username == "Guest":
                        st.warning("Please sign in as a Job Seeker before applying.")
                    elif trigger_django_action(f"/apply_job/{job_id}/{username}/"):
                        st.rerun()
                    else:
                        st.error("Unable to submit application. Ensure Django is running.")

        with act2:
            if is_saved:
                st.markdown('<div class="action-status-saved">✓ Bookmarked in Saved Jobs</div>', unsafe_allow_html=True)
            else:
                if st.button("Save / Bookmark Job", type="secondary", use_container_width=True):
                    if username == "Guest":
                        st.warning("Please sign in as a Job Seeker to save jobs.")
                    elif trigger_django_action(f"/save_job/{job_id}/{username}/"):
                        st.rerun()
                    else:
                        st.error("Unable to bookmark job. Ensure Django is running.")

        if act3 is not None:
            with act3:
                st.link_button("Visit Company Portal ↗", url=apply_link, type="secondary", use_container_width=True)