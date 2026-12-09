import datetime
import html
import os
import sqlite3
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Job Openings & Applicants",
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
    max-width: 1180px;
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

/* Main Card Containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #dbeafe !important;
    border-top: 4px solid #3b5bdb !important;
    border-radius: 20px !important;
    padding: 2rem 1.95rem 1.85rem !important;
    box-shadow:
        0 20px 45px -12px rgba(30, 58, 138, 0.09),
        0 4px 12px -2px rgba(15, 23, 42, 0.04);
    margin-bottom: 1.45rem;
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
    font-size: 1.42rem;
    font-weight: 800;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 0.3rem;
}

.section-desc {
    font-size: 0.9rem;
    color: var(--ink-secondary);
    margin: 0 0 1.25rem;
}

/* Badges */
.badge-pill {
    display: inline-block;
    font-size: 0.73rem;
    font-weight: 700;
    padding: 3px 11px;
    border-radius: 999px;
}

.badge-active {
    background: #ecfdf5;
    color: #065f46;
    border: 1px solid #a7f3d0;
}

.badge-parttime {
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}

/* Table Cells */
.cell-title {
    font-weight: 700;
    font-size: 0.92rem;
    color: var(--ink-primary);
    margin-bottom: 2px;
}

.cell-muted {
    font-size: 0.82rem;
    color: var(--ink-secondary);
    line-height: 1.4;
}

.logo-thumb {
    width: 48px;
    height: 48px;
    object-fit: cover;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    background: #f8fafc;
}

.no-logo-box {
    width: 48px;
    height: 48px;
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

/* Inputs, Number Inputs, Textareas */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
    background-color: #f8fafc !important;
    color: var(--ink-primary) !important;
    font-size: 0.92rem !important;
}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    background-color: #ffffff !important;
    border-color: var(--brand-indigo) !important;
    box-shadow: 0 0 0 3px rgba(59, 91, 219, 0.14) !important;
}

.stTextInput label,
.stNumberInput label,
.stTextArea label {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    color: var(--ink-primary) !important;
}

/* Buttons */
.stFormSubmitButton > button,
.stButton > button {
    width: 100%;
    min-height: 44px;
    border-radius: 11px !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
    transition: all 0.18s ease !important;
}

.stFormSubmitButton > button[kind="primary"],
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b5bdb 55%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 6px 16px rgba(37, 99, 235, 0.24);
}

.stFormSubmitButton > button[kind="primary"]:hover,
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

.empty-state-box {
    text-align: center;
    padding: 2rem 1.25rem;
    background: #f8fafc;
    border: 1.5px dashed #cbd5e1;
    border-radius: 14px;
    margin: 0.5rem 0;
}
</style>
""",
    unsafe_allow_html=True,
)


def format_short_date(raw_dt) -> str:
    if not raw_dt:
        return "N/A"
    text_val = str(raw_dt).strip()
    if not text_val or text_val.lower() == "none":
        return "N/A"
    try:
        parsed = datetime.date.fromisoformat(text_val[:10])
        return parsed.strftime("%b %d, %Y")
    except ValueError:
        return text_val[:10]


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
        for row in cursor.fetchall():
            jobs.append(dict(row))
    except sqlite3.Error:
        return []
    finally:
        if conn:
            conn.close()
    return jobs


def load_job_overview(job_id: int):
    """Fetches JobNotification, Candidate Applications, and Specialized Openings/Tracks from db.sqlite3."""
    if not job_id or not os.path.exists(DB_PATH):
        return None, [], []

    job_data = None
    applications = []
    item_list = []
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # 1. Fetch main JobNotification
        cursor.execute("SELECT * FROM delivery_jobnotification WHERE id = ?", (job_id,))
        job_row = cursor.fetchone()
        if not job_row:
            return None, [], []
        job_data = dict(job_row)

        # 2. Fetch Candidate Applications for this job
        cursor.execute("PRAGMA table_info(delivery_appliedjob)")
        app_cols = []
        for col_row in cursor.fetchall():
            app_cols.append(col_row["name"])

        fk_col = "customer_id" if "customer_id" in app_cols else "user_id"
        has_status = "status" in app_cols
        has_snapshot = "applicant_email" in app_cols

        select_fields = [
            "a.id AS app_id",
            "a.applied_at AS applied_at",
            "c.username AS username",
            "c.email AS user_email",
            "c.mobile AS user_mobile",
            "c.address AS user_address",
        ]
        if has_status:
            select_fields.append("a.status AS status")
        if has_snapshot:
            select_fields.extend([
                "a.applicant_email AS applicant_email",
                "a.applicant_mobile AS applicant_mobile",
                "a.applicant_address AS applicant_address",
            ])

        app_query = f"""
            SELECT {', '.join(select_fields)}
            FROM delivery_appliedjob a
            INNER JOIN delivery_customer c ON a.{fk_col} = c.id
            WHERE a.job_id = ?
            ORDER BY a.applied_at DESC
        """
        cursor.execute(app_query, (job_id,))
        for r in cursor.fetchall():
            row_dict = dict(r)
            applications.append({
                "username": row_dict.get("username", ""),
                "email": row_dict.get("applicant_email") or row_dict.get("user_email") or "N/A",
                "mobile": row_dict.get("applicant_mobile") or row_dict.get("user_mobile") or "N/A",
                "address": row_dict.get("applicant_address") or row_dict.get("user_address") or "N/A",
                "applied_at": format_short_date(row_dict.get("applied_at")),
                "status": row_dict.get("status") or "Applied",
            })

        # 3. Discover & fetch Specialized Openings / Team Tracks table in delivery app
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'delivery_%'")
        candidate_tables = []
        for t_row in cursor.fetchall():
            t_name = t_row["name"]
            if t_name not in (
                "delivery_customer",
                "delivery_jobnotification",
                "delivery_appliedjob",
                "delivery_savedjob",
            ):
                candidate_tables.append(t_name)

        for table_name in candidate_tables:
            cursor.execute(f"PRAGMA table_info({table_name})")
            t_cols = []
            for c_row in cursor.fetchall():
                t_cols.append(c_row["name"])

            if "name" in t_cols and "price" in t_cols:
                job_fk = None
                for possible_fk in ("job_id", "job_notification_id", "jobnotification_id"):
                    if possible_fk in t_cols:
                        job_fk = possible_fk
                        break

                if job_fk:
                    cursor.execute(f"SELECT * FROM {table_name} WHERE {job_fk} = ? ORDER BY id ASC", (job_id,))
                    for item_row in cursor.fetchall():
                        item_list.append(dict(item_row))
                    break

    except sqlite3.Error:
        return None, [], []
    finally:
        if conn:
            conn.close()

    return job_data, applications, item_list


def submit_new_track(job_id: int, track_data: dict):
    """Fetches Django CSRF token from /view_job/<job_id>/ and posts to /add_job_opening/<job_id>."""
    session = requests.Session()
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])

    try:
        view_url = f"{DJANGO_URL}/view_job/{job_id}/"
        session.get(view_url, timeout=5)
        csrf_token = session.cookies.get("csrftoken", "")

        payload = {
            "csrfmiddlewaretoken": csrf_token,
            **track_data,
        }
        headers = {
            "Referer": view_url,
            "X-CSRFToken": csrf_token,
        }
        response = session.post(
            f"{DJANGO_URL}/add_job_opening/{job_id}",
            data=payload,
            headers=headers,
            allow_redirects=True,
            timeout=8,
        )
        return response
    except requests.exceptions.ConnectionError:
        return None


selected_job_id = st.session_state.get("selected_job_id")
job, applications, item_list = load_job_overview(selected_job_id)

# Top Glassmorphic Header Bar
header_title = f"{job['job_title']} - {job['company_name']}" if job else "Job Openings & Applicants"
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
            <div class="welcome-heading">{html.escape(header_title)}</div>
            <div class="welcome-sub">Manage job details, additional openings, and candidate applications</div>
        </div>
    </div>
    <div class="session-pill">
        <span class="session-dot"></span>
        Admin · {html.escape(str(username))}
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Top Navigation Bar (matches EDIT THIS JOB, ALL POSTED JOBS, ADMIN DASHBOARD in view_job.html)
nav1, nav2, nav3 = st.columns(3, gap="small")
with nav1:
    if st.button("EDIT THIS JOB", type="primary", use_container_width=True, disabled=(job is None)):
        st.session_state["selected_job_id"] = job["id"]
        st.switch_page("pages/update_job.py")
with nav2:
    if st.button("ALL POSTED JOBS", type="secondary", use_container_width=True):
        st.switch_page("pages/show_job.py")
with nav3:
    if st.button("ADMIN DASHBOARD", type="secondary", use_container_width=True):
        st.switch_page("pages/admin_home.py")

st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

if job is None:
    with st.container(border=True):
        available_jobs = fetch_all_jobs_summary()
        st.markdown(
            """
            <div class="empty-state-box">
                <strong style="font-size: 1.05rem; color: #0b132b;">No job notification selected.</strong>
                <p style="font-size: 0.88rem; color: #475569; margin: 0.35rem 0 0;">
                    Select a posted job below to inspect its applicants and specialized team tracks.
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
            if st.button("Inspect Selected Job →", type="primary", use_container_width=True):
                st.session_state["selected_job_id"] = option_map[chosen_label]
                st.rerun()
else:
    job_id = job.get("id")
    default_logo = str(job.get("company_logo") or "")

    # SECTION 1: Candidate Applications for this Job
    with st.container(border=True):
        st.markdown(
            f"""
            <span class="section-eyebrow">Applicant Pipeline</span>
            <h2 class="section-title">Candidate Applications for this Job ({len(applications)})</h2>
            <p class="section-desc">Candidates who have submitted applications for {html.escape(str(job.get('job_title', '')))}.</p>
            """,
            unsafe_allow_html=True,
        )

        if len(applications) == 0:
            st.markdown(
                """
                <div class="empty-state-box">
                    <span style="font-size: 0.92rem; color: #475569; font-weight: 500;">
                        No applications received for this job yet.
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            ah1, ah2, ah3, ah4, ah5, ah6 = st.columns([1.15, 1.5, 1.15, 1.45, 1.05, 0.9])
            ah1.markdown("**Applicant**")
            ah2.markdown("**Email**")
            ah3.markdown("**Mobile**")
            ah4.markdown("**Location**")
            ah5.markdown("**Applied Date**")
            ah6.markdown("**Status**")

            st.markdown("<hr style='margin: 0.45rem 0 0.8rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

            for app in applications:
                ac1, ac2, ac3, ac4, ac5, ac6 = st.columns([1.15, 1.5, 1.15, 1.45, 1.05, 0.9])
                with ac1:
                    st.markdown(f'<div class="cell-title">{html.escape(str(app["username"]))}</div>', unsafe_allow_html=True)
                with ac2:
                    st.markdown(f'<div class="cell-muted">{html.escape(str(app["email"]))}</div>', unsafe_allow_html=True)
                with ac3:
                    st.markdown(f'<div class="cell-muted">{html.escape(str(app["mobile"]))}</div>', unsafe_allow_html=True)
                with ac4:
                    st.markdown(f'<div class="cell-muted">{html.escape(str(app["address"]))}</div>', unsafe_allow_html=True)
                with ac5:
                    st.markdown(f'<div class="cell-muted">{html.escape(str(app["applied_at"]))}</div>', unsafe_allow_html=True)
                with ac6:
                    st.markdown(
                        f'<span class="badge-pill badge-active">{html.escape(str(app["status"]))}</span>',
                        unsafe_allow_html=True,
                    )

                st.markdown("<hr style='margin: 0.6rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)

    # SECTION 2: Specialized Openings / Team Tracks
    with st.container(border=True):
        st.markdown(
            f"""
            <span class="section-eyebrow">Team Tracks</span>
            <h2 class="section-title">Specialized Openings / Team Tracks ({len(item_list)})</h2>
            <p class="section-desc">Sub-roles, team allocations, and starting compensation packages under this posting.</p>
            """,
            unsafe_allow_html=True,
        )

        if len(item_list) == 0:
            st.markdown(
                """
                <div class="empty-state-box">
                    <span style="font-size: 0.92rem; color: #475569; font-weight: 500;">
                        No additional tracks added. You can add one below.
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            th1, th2, th3, th4, th5 = st.columns([1.4, 0.7, 2.2, 1.0, 0.95])
            th1.markdown("**Track / Role**")
            th2.markdown("**Image**")
            th3.markdown("**Description**")
            th4.markdown("**Base Package**")
            th5.markdown("**Remote Friendly**")

            st.markdown("<hr style='margin: 0.45rem 0 0.8rem; border-color: #e2e8f0;'>", unsafe_allow_html=True)

            for item in item_list:
                track_name = str(item.get("name", ""))
                track_pic = str(item.get("picture") or "").strip()
                track_desc = str(item.get("description", ""))
                track_price = item.get("price", 0)
                is_remote = bool(item.get("vegeterian", False))
                remote_label = "Yes" if is_remote else "No"
                remote_cls = "badge-pill badge-active" if is_remote else "badge-pill badge-parttime"

                tc1, tc2, tc3, tc4, tc5 = st.columns([1.4, 0.7, 2.2, 1.0, 0.95])
                with tc1:
                    st.markdown(f'<div class="cell-title">{html.escape(track_name)}</div>', unsafe_allow_html=True)
                with tc2:
                    if track_pic:
                        st.markdown(
                            f'<img src="{html.escape(track_pic)}" class="logo-thumb" alt="Role image">',
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown('<div class="no-logo-box">No Image</div>', unsafe_allow_html=True)
                with tc3:
                    st.markdown(f'<div class="cell-muted">{html.escape(track_desc)}</div>', unsafe_allow_html=True)
                with tc4:
                    st.markdown(f'<div class="cell-title">₹{html.escape(str(track_price))}</div>', unsafe_allow_html=True)
                with tc5:
                    st.markdown(f'<span class="{remote_cls}">{remote_label}</span>', unsafe_allow_html=True)

                st.markdown("<hr style='margin: 0.6rem 0; border-color: #f1f5f9;'>", unsafe_allow_html=True)

    # SECTION 3: Add New Team Track / Opening Form
    with st.container(border=True):
        st.markdown(
            """
            <span class="section-eyebrow">Expand Posting</span>
            <h2 class="section-title">Add New Team Track / Opening</h2>
            <p class="section-desc">Create an additional sub-role or team track linked directly to this job posting.</p>
            """,
            unsafe_allow_html=True,
        )

        with st.form(f"add_opening_form_{job_id}", clear_on_submit=True, border=False):
            col1, col2 = st.columns([1.5, 1])
            with col1:
                track_name_input = st.text_input(
                    "Track / Sub-Role Title:",
                    placeholder="e.g. Core API Team / Lead Track",
                )
            with col2:
                track_price_input = st.number_input(
                    "Starting Package / Budget (₹):",
                    min_value=0,
                    step=1000,
                    value=900000,
                )

            track_desc_input = st.text_area(
                "Track Responsibilities & Requirements:",
                height=105,
                placeholder="Describe track responsibilities...",
            )

            col3, col4 = st.columns([1.6, 1])
            with col3:
                track_picture_input = st.text_input(
                    "Track Image URL:",
                    value=default_logo,
                    placeholder="https://example.com/role-banner.png",
                )
            with col4:
                st.markdown("<div style='height: 1.75rem;'></div>", unsafe_allow_html=True)
                remote_permitted = st.checkbox("Remote Work Permitted", value=False)

            st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
            add_track_submitted = st.form_submit_button("Add Track / Opening →", type="primary", use_container_width=True)

        if add_track_submitted:
            if not track_name_input.strip() or not track_desc_input.strip() or track_price_input <= 0:
                st.warning("Please enter the track title, responsibilities, and a valid starting package.")
            else:
                payload = {
                    "name": track_name_input.strip(),
                    "description": track_desc_input.strip(),
                    "price": str(int(track_price_input)),
                    "picture": track_picture_input.strip(),
                }
                if remote_permitted:
                    payload["vegeterian"] = "on"

                with st.spinner("Adding new team track..."):
                    res = submit_new_track(job_id, payload)

                if res is None:
                    st.error("Unable to connect to the JOBIFY server at 127.0.0.1:8000. Ensure Django is running.")
                elif res.status_code in (200, 201, 302):
                    st.success(f"Track '{track_name_input}' added successfully!")
                    st.rerun()
                else:
                    st.error(f"Failed to add team track (Status {res.status_code}).")