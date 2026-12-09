import datetime
import requests
import streamlit as st

st.set_page_config(
    page_title="JOBIFY — Post New Job",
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
    --bg-base: #f4f7fe;
    --ink-primary: #0b132b;
    --ink-secondary: #475569;
    --ink-muted: #64748b;
    --brand-indigo: #3b5bdb;
    --brand-royal: #2563eb;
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
    max-width: 780px;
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
    margin-bottom: 1.75rem;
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
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1d4ed8;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 5px 12px;
    border-radius: 999px;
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
    margin: 0 0 0.3rem;
}

.form-subtitle {
    font-size: 0.92rem;
    color: var(--ink-secondary);
    margin: 0 0 1.6rem;
    line-height: 1.5;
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
    min-height: 48px;
    border-radius: 12px !important;
    font-size: 0.94rem !important;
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
</style>
""",
    unsafe_allow_html=True,
)


def submit_job_notification(form_data: dict):
    """Fetches Django CSRF token from /open_add_job and submits POST data to /add_job."""
    session = requests.Session()
    # Reuse authenticated Django cookies if available from signin.py
    if "django_cookies" in st.session_state:
        session.cookies.update(st.session_state["django_cookies"])

    try:
        session.get(f"{DJANGO_URL}/open_add_job", timeout=5)
        csrf_token = session.cookies.get("csrftoken", "")

        payload = {
            "csrfmiddlewaretoken": csrf_token,
            **form_data,
        }
        headers = {
            "Referer": f"{DJANGO_URL}/open_add_job",
            "X-CSRFToken": csrf_token,
        }
        response = session.post(
            f"{DJANGO_URL}/add_job",
            data=payload,
            headers=headers,
            allow_redirects=True,
            timeout=8,
        )
        return response
    except requests.exceptions.ConnectionError:
        return None


# Top Navigation Bar
st.markdown(
    """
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
    <span class="admin-pill">Admin Portal</span>
</div>
""",
    unsafe_allow_html=True,
)

with st.container(border=True):
    st.markdown(
        """
        <span class="eyebrow-badge">Job Notification</span>
        <h1 class="form-title">Post New Job</h1>
        <p class="form-subtitle">Where your next great hire begins. Fill in the role specifications below to publish a listing.</p>
        """,
        unsafe_allow_html=True,
    )

    with st.form("add_job_form", clear_on_submit=False, border=False):
        st.markdown('<div class="section-label">1. Role & Organization Details</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            job_title = st.text_input("Job Title *", placeholder="Eg: Developer")
            job_role = st.text_input("Job Role *", placeholder="Eg: Python developer")
        with col2:
            company_name = st.text_input("Company Name *", placeholder="Eg: XYZ Company")
            employment_type = st.selectbox(
                "Employment Type *",
                options=["Full-Time", "Part-Time", "Contract", "Internship", "Temporary"],
            )

        col3, col4 = st.columns(2)
        with col3:
            experience = st.text_input("Experience *", placeholder="Eg: 0-2 years, 3+ years")
        with col4:
            job_location = st.text_input("Job Location *", placeholder="Eg: Bengaluru")

        st.markdown('<div class="section-label">2. Compensation, Timeline & Status</div>', unsafe_allow_html=True)

        col5, col6 = st.columns(2)
        with col5:
            salary = st.number_input("Salary (Annual) *", min_value=0, step=10000, value=300000)
            deadline = st.date_input("Application Deadline *", value=datetime.date.today() + datetime.timedelta(days=30))
        with col6:
            number_of_openings = st.number_input("Number of Openings *", min_value=1, step=1, value=1)
            status_labels = {"Active": "Active", "Closed": "Expired", "Paused": "OnHold"}
            selected_status_label = st.selectbox("Job Status *", options=list(status_labels.keys()))
            job_status = status_labels[selected_status_label]

        required_skills = st.text_input("Required Skills *", placeholder="Eg: Java, Python, SQL, Django")

        st.markdown('<div class="section-label">3. External Links & Description</div>', unsafe_allow_html=True)

        col7, col8 = st.columns(2)
        with col7:
            company_url = st.text_input("Company URL *", placeholder="https://company.com")
        with col8:
            apply_link = st.text_input("Apply Link *", placeholder="https://company.com/careers/apply")

        company_logo = st.text_input(
            "Company Logo / Banner URL",
            value="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=400&q=80",
            placeholder="https://example.com/logo.png",
        )

        job_description = st.text_area(
            "Job Description *",
            height=150,
            placeholder="Enter role responsibilities, qualifications, and details...",
        )

        st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Post Job Notification →", type="primary", use_container_width=True)

    if submitted:
        required_fields = [
            job_title.strip(),
            company_name.strip(),
            job_role.strip(),
            experience.strip(),
            job_location.strip(),
            required_skills.strip(),
            company_url.strip(),
            apply_link.strip(),
            job_description.strip(),
        ]
        if not all(required_fields) or salary <= 0 or number_of_openings < 1:
            st.warning("Please complete all required (*) fields with valid values before posting.")
        else:
            payload = {
                "job_title": job_title.strip(),
                "company_name": company_name.strip(),
                "job_role": job_role.strip(),
                "employment_type": employment_type,
                "experience": experience.strip(),
                "job_location": job_location.strip(),
                "salary": str(int(salary)),
                "number_of_openings": str(int(number_of_openings)),
                "deadline": deadline.strftime("%Y-%m-%d"),
                "job_status": job_status,
                "required_skills": required_skills.strip(),
                "company_url": company_url.strip(),
                "company_logo": company_logo.strip(),
                "apply_link": apply_link.strip(),
                "job_description": job_description.strip(),
            }

            with st.spinner("Publishing job notification..."):
                res = submit_job_notification(payload)

            if res is None:
                st.error("Unable to connect to the JOBIFY server at 127.0.0.1:8000. Ensure Django is running.")
            elif res.status_code in (200, 201, 302):
                st.success(f"Job notification '{job_title}' at {company_name} posted successfully!")
            else:
                st.error(f"Failed to post job notification (Status {res.status_code}). Check your field values.")

    st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)

    nav_col1, nav_col2 = st.columns(2)
    with nav_col1:
        if st.button("← Back to Admin Dashboard", type="secondary", use_container_width=True):
            st.switch_page("pages/admin_home.py")
    with nav_col2:
        if st.button("Home Page", type="secondary", use_container_width=True):
            st.switch_page("landingpage.py")