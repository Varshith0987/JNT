import datetime
import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Update Job Notification",
    page_icon="▪",
    layout="centered",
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
        linear-gradient(to right, rgba(203, 213, 225, 0.35) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(203, 213, 225, 0.35) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 44px 44px, 44px 44px;
}

.block-container {
    max-width: 800px;
    padding: 2.5rem 1.5rem 3.5rem;
}

/* Top Brand Lockup */
.brand-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.85rem 1.35rem;
    background: rgba(255, 255, 255, 0.85);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 16px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    margin-bottom: 1.65rem;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 11px;
}

.brand-mark {
    width: 34px;
    height: 34px;
    background: linear-gradient(135deg, #1e3a8a 0%, #3b5bdb 55%, #0ea5e9 100%);
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 6px 14px rgba(59, 91, 219, 0.26);
}

.brand-wordmark {
    font-size: 1.22rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: linear-gradient(135deg, #0b132b 20%, #1e40af 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.admin-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #1d4ed8;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 5px 12px;
    border-radius: 999px;
}

.session-dot {
    width: 7px;
    height: 7px;
    background-color: var(--brand-emerald);
    border-radius: 50%;
}

/* Main Card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 22px !important;
    padding: 2.35rem 2.25rem 2rem !important;
    box-shadow:
        0 25px 50px -12px rgba(30, 58, 138, 0.10),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
}

.eyebrow-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #3b5bdb;
    background: rgba(59, 91, 219, 0.09);
    padding: 4px 10px;
    border-radius: 6px;
    margin-bottom: 0.65rem;
}

.form-title {
    font-size: 1.65rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.025em;
    margin: 0 0 0.35rem;
}

.form-subtitle {
    font-size: 0.93rem;
    color: var(--ink-secondary);
    margin: 0 0 1.55rem;
    line-height: 1.5;
}

.form-subtitle strong {
    color: var(--brand-indigo);
}

.section-label {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--brand-indigo);
    border-bottom: 1px solid var(--border-soft);
    padding-bottom: 0.45rem;
    margin: 1.25rem 0 0.95rem;
}

/* Inputs, Selectboxes, Number Inputs, Date Inputs, Textareas */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stDateInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
    background-color: #f8fafc !important;
    color: var(--ink-primary) !important;
    font-size: 0.92rem !important;
}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus,
.stDateInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    background-color: #ffffff !important;
    border-color: var(--brand-indigo) !important;
    box-shadow: 0 0 0 3px rgba(59, 91, 219, 0.14) !important;
}

.stTextInput label,
.stNumberInput label,
.stDateInput label,
.stTextArea label,
.stSelectbox label {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    color: var(--ink-primary) !important;
}

/* Primary & Secondary Buttons */
.stFormSubmitButton > button,
.stButton > button {
    width: 100%;
    min-height: 46px;
    border-radius: 12px !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stFormSubmitButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.26);
}

.stFormSubmitButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    transform: translateY(-1.5px);
    box-shadow: 0 12px 24px rgba(37, 99, 235, 0.34);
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
}

.divider-line {
    height: 1px;
    background: var(--border-soft);
    margin: 1.5rem 0 1.1rem;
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


def fetch_all_jobs_summary():
    """Fetches basic job list for fallback selection if selected_job_id is missing."""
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


def fetch_job_by_id(job_id: int):
    """Fetches a single JobNotification row by primary key ID from db.sqlite3."""
    if not job_id or not os.path.exists(DB_PATH):
        return None
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM delivery_jobnotification WHERE id = ?", (job_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    except sqlite3.Error:
        return None
    finally:
        if conn:
            conn.close()


def parse_deadline_date(raw_deadline) -> datetime.date:
    """Converts stored date string to datetime.date for st.date_input."""
    if not raw_deadline:
        return datetime.date.today() + datetime.timedelta(days=30)
    text_val = str(raw_deadline).strip()
    if not text_val or text_val.lower() == "none":
        return datetime.date.today() + datetime.timedelta(days=30)
    try:
        return datetime.date.fromisoformat(text_val[:10])
    except ValueError:
        return datetime.date.today() + datetime.timedelta(days=30)


def update_job_notification(job_id: int, form_data: dict):
    """Fetches Django CSRF token from /open_update_job/<job_id>/ and submits POST to /update_job/<job_id>/."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])

    try:
        open_url = f"{DJANGO_URL}/open_update_job/{job_id}/"
        session.get(open_url, timeout=5)
        csrf_token = session.cookies.get("csrftoken", "")

        payload = {
            "csrfmiddlewaretoken": csrf_token,
            **form_data,
        }
        headers = {
            "Referer": open_url,
            "X-CSRFToken": csrf_token,
        }
        response = session.post(
            f"{DJANGO_URL}/update_job/{job_id}/",
            data=payload,
            headers=headers,
            allow_redirects=True,
            timeout=8,
        )
        return response
    except requests.exceptions.ConnectionError:
        return None


# Top Header Bar
st.markdown(
    f"""
<div class="brand-header">
    <div class="brand-lockup">
        <div class="brand-mark">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
                <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
            </svg>
        </div>
        <span class="brand-wordmark">JOBIFY</span>
    </div>
    <span class="admin-pill">
        <span class="session-dot"></span>
        Admin · {username}
    </span>
</div>
""",
    unsafe_allow_html=True,
)

selected_job_id = st.session_state.get("selected_job_id")
job = fetch_job_by_id(selected_job_id)

with st.container(border=True):
    # Fallback picker if user navigated directly to update_job.py without clicking Update in show_job.py
    if job is None:
        available_jobs = fetch_all_jobs_summary()
        st.markdown(
            """
            <span class="eyebrow-badge">Job Notification Editor</span>
            <h1 class="form-title">Update Job Notification</h1>
            """,
            unsafe_allow_html=True,
        )
        if len(available_jobs) == 0:
            st.markdown(
                """
                <div class="empty-state-box">
                    <strong style="font-size: 1.05rem; color: #0b132b;">No jobs available to update.</strong>
                    <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                        Post a job notification first before editing.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Post New Job →", type="primary", use_container_width=True):
                st.switch_page("pages/add_job.py")
        else:
            st.info("Select a posted job below to load its details for editing.")
            option_labels = []
            option_map = {}
            for item in available_jobs:
                label = f"#{item['id']} — {item['job_title']} ({item['company_name']})"
                option_labels.append(label)
                option_map[label] = item["id"]

            chosen_label = st.selectbox("Select Job Notification:", options=option_labels)
            if st.button("Load Job Details", type="primary", use_container_width=True):
                st.session_state["selected_job_id"] = option_map[chosen_label]
                st.rerun()
    else:
        job_id = job.get("id")
        current_title = str(job.get("job_title", ""))
        current_company = str(job.get("company_name", ""))
        current_role = str(job.get("job_role", ""))
        current_emp_type = str(job.get("employment_type", "Full-Time"))
        current_exp = str(job.get("experience") or job.get("experience_required") or "")
        current_location = str(job.get("job_location", ""))
        current_salary = str(job.get("salary", ""))
        current_openings = int(job.get("number_of_openings") or 1)
        if current_openings < 1:
            current_openings = 1
        current_deadline = parse_deadline_date(job.get("deadline") or job.get("application_deadline"))
        current_status = str(job.get("job_status", "Active"))
        current_skills = str(job.get("required_skills", ""))
        current_company_url = str(job.get("company_url", ""))
        current_logo = str(job.get("company_logo", ""))
        current_apply_link = str(job.get("apply_link", ""))
        current_desc = str(job.get("job_description", ""))

        st.markdown(
            f"""
            <span class="eyebrow-badge">Job Notification #{job_id}</span>
            <h1 class="form-title">Update Job Notification</h1>
            <p class="form-subtitle">
                Modify hiring criteria, deadlines, and descriptions for <strong>{current_title}</strong>
            </p>
            """,
            unsafe_allow_html=True,
        )

        with st.form(f"update_job_form_{job_id}", clear_on_submit=False, border=False):
            st.markdown('<div class="section-label">1. Role & Organization Details</div>', unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            with col1:
                job_title = st.text_input("Job Title:", value=current_title)
                job_role = st.text_input("Job Role:", value=current_role)
            with col2:
                company_name = st.text_input("Company Name:", value=current_company)
                emp_options = ["Full-Time", "Part-Time", "Contract", "Internship", "Temporary"]
                emp_index = emp_options.index(current_emp_type) if current_emp_type in emp_options else 0
                employment_type = st.selectbox("Employment Type:", options=emp_options, index=emp_index)

            col3, col4 = st.columns(2)
            with col3:
                experience = st.text_input("Experience Required:", value=current_exp)
            with col4:
                job_location = st.text_input("Job Location:", value=current_location)

            st.markdown('<div class="section-label">2. Compensation, Timeline & Status</div>', unsafe_allow_html=True)

            col5, col6 = st.columns(2)
            with col5:
                salary = st.text_input("Salary / Package:", value=current_salary)
                deadline = st.date_input("Deadline:", value=current_deadline)
            with col6:
                number_of_openings = st.number_input("Number of Openings:", min_value=1, step=1, value=current_openings)
                status_options = ["Active", "Closed", "Paused"]
                # Map legacy 'Expired' or 'OnHold' values cleanly if present in DB
                normalized_status = current_status
                if current_status == "Expired":
                    normalized_status = "Closed"
                elif current_status == "OnHold":
                    normalized_status = "Paused"
                status_index = status_options.index(normalized_status) if normalized_status in status_options else 0
                job_status = st.selectbox("Job Status:", options=status_options, index=status_index)

            required_skills = st.text_input("Required Skills:", value=current_skills)

            st.markdown('<div class="section-label">3. Links & Role Description</div>', unsafe_allow_html=True)

            col7, col8 = st.columns(2)
            with col7:
                company_url = st.text_input("Company URL:", value=current_company_url)
            with col8:
                apply_link = st.text_input("Apply Link:", value=current_apply_link)

            company_logo = st.text_input("Company Logo / Banner URL:", value=current_logo)

            job_description = st.text_area(
                "Job Description:",
                value=current_desc,
                height=145,
            )

            st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)
            saved = st.form_submit_button("Save Changes →", type="primary", use_container_width=True)

        if saved:
            required_values = [
                job_title.strip(),
                company_name.strip(),
                job_role.strip(),
                experience.strip(),
                job_location.strip(),
                salary.strip(),
                required_skills.strip(),
                company_url.strip(),
                apply_link.strip(),
                job_description.strip(),
            ]
            if not all(required_values) or number_of_openings < 1:
                st.warning("Please fill in all required fields before saving changes.")
            else:
                payload = {
                    "job_title": job_title.strip(),
                    "company_name": company_name.strip(),
                    "job_role": job_role.strip(),
                    "employment_type": employment_type,
                    "experience": experience.strip(),
                    "job_location": job_location.strip(),
                    "salary": salary.strip(),
                    "number_of_openings": str(int(number_of_openings)),
                    "deadline": deadline.strftime("%Y-%m-%d"),
                    "job_status": job_status,
                    "required_skills": required_skills.strip(),
                    "company_url": company_url.strip(),
                    "company_logo": company_logo.strip(),
                    "apply_link": apply_link.strip(),
                    "job_description": job_description.strip(),
                }

                with st.spinner("Saving changes..."):
                    res = update_job_notification(job_id, payload)

                if res is None:
                    st.error("Unable to connect to the JOBIFY server at 127.0.0.1:8000. Ensure Django is running.")
                elif res.status_code in (200, 201, 302):
                    st.success(f"Changes saved for '{job_title}'! Returning to Manage Jobs...")
                    st.switch_page("pages/show_job.py")
                else:
                    st.error(f"Failed to update job notification (Status {res.status_code}).")

    # Bottom Navigation Buttons (matches Back to Manage Jobs & Admin Dashboard in update_job.html)
    st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)

    nav_col1, nav_col2 = st.columns(2, gap="small")
    with nav_col1:
        if st.button("← Back to Manage Jobs", type="secondary", use_container_width=True):
            st.switch_page("pages/show_job.py")
    with nav_col2:
        if st.button("Admin Dashboard", type="secondary", use_container_width=True):
            st.switch_page("pages/admin_home.py")