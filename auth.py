import hashlib
import secrets
import sqlite3
from pathlib import Path

import streamlit as st


# Store account records locally without adding authentication dependencies.
DATABASE_PATH = Path(__file__).resolve().parent / "users.db"


# Create the account table if it does not exist yet.
def init_auth_database():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    connection.close()


# Make email addresses consistent before validation or storage.
def normalize_email(email):
    return email.strip().lower()


# Apply a simple local email validation suitable for account creation.
def valid_email(email):
    email = normalize_email(email)
    return "@" in email and "." in email.rsplit("@", 1)[-1] and " " not in email


# Hash a password with a unique random salt using the Python standard library.
def hash_password(password, salt=None):
    used_salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        used_salt.encode("utf-8"),
        120000,
    )
    return used_salt, digest.hex()


# Create a new account and return a friendly error or success.
def create_account(name, email, password, confirm_password):
    clean_name = " ".join(name.strip().split())
    clean_email = normalize_email(email)

    if not clean_name:
        return False, "Please enter your full name."
    if not valid_email(clean_email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Your password must be at least 8 characters."
    if password != confirm_password:
        return False, "The passwords do not match."

    try:
        init_auth_database()
        salt, password_hash = hash_password(password)
        connection = sqlite3.connect(DATABASE_PATH)
        connection.execute(
            """
            INSERT INTO users (name, email, password_salt, password_hash)
            VALUES (?, ?, ?, ?)
            """,
            (clean_name, clean_email, salt, password_hash),
        )
        connection.commit()
        connection.close()
        return True, "Account created successfully."
    except sqlite3.IntegrityError:
        return False, "An account already exists for this email."
    except Exception:
        return False, "We could not create your account. Please try again."


# Verify one stored account by normalized email and password.
def verify_account(email, password):
    clean_email = normalize_email(email)
    try:
        init_auth_database()
        connection = sqlite3.connect(DATABASE_PATH)
        row = connection.execute(
            """
            SELECT name, password_salt, password_hash
            FROM users
            WHERE email = ?
            """,
            (clean_email,),
        ).fetchone()
        connection.close()
        if not row:
            return None

        name, salt, stored_hash = row
        _, supplied_hash = hash_password(password, salt)
        if secrets.compare_digest(supplied_hash, stored_hash):
            return {"name": name, "email": clean_email}
        return None
    except Exception:
        return None


# Apply shared blue-and-white styling to login and sign-up pages.
def auth_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --auth-blue: #2563EB;
            --auth-navy: #0F172A;
            --auth-muted: #64748B;
            --auth-border: #CBD5E1;
        }

        [data-testid="stAppViewContainer"] { background: #F8FAFC; }
        [data-testid="stHeader"], [data-testid="stToolbar"] { display: none; }
        [data-testid="stMainBlockContainer"] {
            max-width: 1040px;
            padding: 28px 24px 48px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        .auth-shell {
            min-height: 680px;
            display: grid;
            grid-template-columns: 1fr 1fr;
            overflow: hidden;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            background: white;
            box-shadow: 0 18px 48px rgba(15,23,42,.09);
        }
        .auth-brand-panel {
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            padding: 44px;
            color: white;
            background: linear-gradient(145deg, #1E40AF 0%, #2563EB 100%);
        }
        .auth-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            color: white;
            font-size: 20px;
            font-weight: 800;
        }
        .auth-brand-mark {
            width: 38px;
            height: 38px;
            display: grid;
            place-items: center;
            border-radius: 10px;
            background: rgba(255,255,255,.16);
            border: 1px solid rgba(255,255,255,.24);
        }
        .auth-brand-copy h1 {
            max-width: 420px;
            margin: 0 0 16px;
            font-size: 46px;
            line-height: 1.08;
            letter-spacing: -.04em;
            color: white;
        }
        .auth-brand-copy p { color: #DBEAFE; line-height: 1.7; }
        .auth-proof { color: #EFF6FF; font-size: 13px; font-weight: 600; }
        .auth-form-panel { display: flex; flex-direction: column; justify-content: center; padding: 54px; }
        .auth-form-panel h2 { margin: 0 0 8px; color: var(--auth-navy); font-size: 34px; letter-spacing: -.03em; }
        .auth-form-panel .auth-subtitle { margin: 0 0 24px; color: var(--auth-muted); }
        .auth-back {
            display: inline-block;
            margin-bottom: 22px;
            color: var(--auth-blue);
            font-size: 13px;
            font-weight: 700;
            text-decoration: none;
        }
        .auth-form-panel .stTextInput input {
            min-height: 48px;
            border: 1px solid var(--auth-border);
            border-radius: 9px;
            color: var(--auth-navy);
            background: white;
        }
        .auth-form-panel .stTextInput input:focus {
            border-color: var(--auth-blue);
            box-shadow: 0 0 0 3px rgba(37,99,235,.10);
        }
        [data-testid="stWidgetLabel"],
        [data-testid="stWidgetLabel"] p,
        [data-testid="stWidgetLabel"] label,
        .stTextInput label,
        .stTextInput label p {
            display: block !important;
            visibility: visible !important;
            color: #0F172A !important;
            font-size: 14px !important;
            font-weight: 700 !important;
            line-height: 1.4 !important;
            opacity: 1 !important;
        }
        [data-testid="stTextInput"] {
            margin-bottom: 12px;
        }
        [data-testid="stTextInput"] input:hover {
            border-color: #93C5FD !important;
            color: #0F172A !important;
            background: #F8FAFC !important;
            box-shadow: 0 0 0 2px rgba(37,99,235,.06) !important;
        }
        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextInput"] input:focus:hover {
            border-color: #60A5FA !important;
            color: #0F172A !important;
            background: #FFFFFF !important;
            box-shadow: 0 0 0 3px rgba(37,99,235,.12) !important;
        }
        [data-testid="stTextInput"] input:-webkit-autofill,
        [data-testid="stTextInput"] input:-webkit-autofill:hover,
        [data-testid="stTextInput"] input:-webkit-autofill:focus {
            -webkit-text-fill-color: #0F172A !important;
            box-shadow: 0 0 0 1000px #FFFFFF inset !important;
            transition: background-color 9999s ease-out;
        }
        .auth-form-panel .stButton button {
            min-height: 48px;
            border-radius: 9px;
            font-weight: 750;
        }
        .auth-switch { margin-top: 18px; text-align: center; color: #64748B; font-size: 13px; }
        .auth-switch a { color: #2563EB; font-weight: 700; text-decoration: none; }
        @media (max-width: 760px) {
            [data-testid="stMainBlockContainer"] { padding: 12px; }
            .auth-shell { grid-template-columns: 1fr; min-height: 0; }
            .auth-brand-panel { min-height: 220px; padding: 28px; }
            .auth-brand-copy h1 { font-size: 34px; }
            .auth-proof { display: none; }
            .auth-form-panel { padding: 32px 24px 40px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Show the account login form and demo entry.
def show_login_page():
    auth_styles()
    st.markdown(
        """
        <div class="auth-shell">
          <aside class="auth-brand-panel">
            <div class="auth-brand"><span class="auth-brand-mark">◎</span><span>AI Interviewer</span></div>
            <div class="auth-brand-copy"><h1>Welcome back.</h1><p>Continue your interview preparation and receive clear, personalized feedback.</p></div>
            <div class="auth-proof">Practice smarter. Interview better. Get career ready.</div>
          </aside>
          <main class="auth-form-panel">
            <a class="auth-back" href="?view=landing">← Back to home</a>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<h1 style="color:#0F172A;font-size:34px;font-weight:800;margin:0 0 6px">Log in</h1>'
        '<p style="color:#475569;margin:0 0 22px">Enter your email and password to continue.</p>',
        unsafe_allow_html=True,
    )
    with st.form("login_form", clear_on_submit=False):
        email = st.text_input(
            "Email address",
            placeholder="you@example.com",
            label_visibility="visible",
        )
        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            label_visibility="visible",
        )
        submitted = st.form_submit_button("Log in", use_container_width=True, type="primary")
        if submitted:
            account = verify_account(email, password)
            if account:
                st.session_state.authenticated = True
                st.session_state.is_demo = False
                st.session_state.account = account
                st.session_state.view = "dashboard"
                st.query_params.clear()
                st.rerun()
            else:
                st.error("The email or password is incorrect.")

    if st.button("Try Demo", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.is_demo = True
        st.session_state.account = {"name": "Demo User", "email": "demo@local"}
        st.session_state.view = "dashboard"
        st.query_params.clear()
        st.rerun()

    switch_columns = st.columns(2)
    with switch_columns[0]:
        st.write("New to AI Interviewer?")
    with switch_columns[1]:
        if st.button("Create account", use_container_width=True):
            st.session_state.view = "signup"
            st.query_params.clear()
            st.rerun()
    st.markdown("</main></div>", unsafe_allow_html=True)


# Show the new account form and demo entry.
def show_signup_page():
    auth_styles()
    st.markdown(
        """
        <div class="auth-shell">
          <aside class="auth-brand-panel">
            <div class="auth-brand"><span class="auth-brand-mark">◎</span><span>AI Interviewer</span></div>
            <div class="auth-brand-copy"><h1>Build confidence before the interview.</h1><p>Create an account for a structured, personalized practice experience.</p></div>
            <div class="auth-proof">Resume-aware questions and actionable feedback.</div>
          </aside>
          <main class="auth-form-panel">
            <a class="auth-back" href="?view=landing">← Back to home</a>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<h1 style="color:#0F172A;font-size:34px;font-weight:800;margin:0 0 6px">Create your account</h1>'
        '<p style="color:#475569;margin:0 0 22px">Enter your details to get started.</p>',
        unsafe_allow_html=True,
    )
    with st.form("signup_form", clear_on_submit=False):
        name = st.text_input(
            "Full name",
            placeholder="Your name",
            label_visibility="visible",
        )
        email = st.text_input(
            "Email address",
            placeholder="you@example.com",
            label_visibility="visible",
        )
        password = st.text_input(
            "Password",
            type="password",
            placeholder="At least 8 characters",
            label_visibility="visible",
        )
        confirm_password = st.text_input(
            "Confirm password",
            type="password",
            placeholder="Re-enter your password",
            label_visibility="visible",
        )
        submitted = st.form_submit_button("Create account", use_container_width=True, type="primary")
        if submitted:
            success, message = create_account(name, email, password, confirm_password)
            if success:
                account = verify_account(email, password)
                st.session_state.authenticated = True
                st.session_state.is_demo = False
                st.session_state.account = account
                st.session_state.view = "dashboard"
                st.query_params.clear()
                st.success("Your account is ready.")
                st.rerun()
            else:
                st.error(message)

    if st.button("Try Demo", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.is_demo = True
        st.session_state.account = {"name": "Demo User", "email": "demo@local"}
        st.session_state.view = "dashboard"
        st.query_params.clear()
        st.rerun()

    switch_columns = st.columns(2)
    with switch_columns[0]:
        st.write("Already have an account?")
    with switch_columns[1]:
        if st.button("Log in", use_container_width=True):
            st.session_state.view = "login"
            st.query_params.clear()
            st.rerun()
    st.markdown("</main></div>", unsafe_allow_html=True)
