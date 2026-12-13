import html
import time

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from landing import show_landing_page
from utils import read_resume
from auth import show_login_page, show_signup_page


st.set_page_config(page_title="AI Interviewer", layout="centered")


# Apply a clear, high-visibility dashboard theme without changing app behavior.
def dashboard_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --brand-blue: #2563EB;
            --brand-blue-dark: #1E40AF;
            --navy: #0F172A;
            --slate: #475569;
            --muted: #64748B;
            --border: #CBD5E1;
            --panel: #FFFFFF;
            --soft-blue: #EFF6FF;
        }

        [data-testid="stAppViewContainer"] {
            background: #F8FAFC;
            color: var(--navy);
            font-family: "Inter", "Segoe UI", sans-serif;
        }

        [data-testid="stHeader"] {
            background: rgba(255,255,255,.96);
            border-bottom: 1px solid #E2E8F0;
        }

        [data-testid="stToolbar"] {
            right: 1rem;
        }

        [data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none; }

        [data-testid="stMainBlockContainer"] {
            max-width: 980px;
            padding: 4.5rem 2rem 4rem;
        }

        .dashboard-brand {
            display: flex;
            align-items: center;
            gap: 11px;
            margin: 0 0 18px;
            padding: 12px 0 16px;
            border-bottom: 1px solid #E2E8F0;
            color: #0F172A;
            font-size: 15px;
            font-weight: 800;
        }
        .dashboard-brand-mark {
            width: 36px;
            height: 36px;
            display: grid;
            place-items: center;
            border-radius: 10px;
            color: white;
            background: #2563EB;
        }
        .dashboard-brand small {
            display: block;
            margin-top: 2px;
            color: #64748B;
            font-size: 11px;
            font-weight: 500;
        }
        .dashboard-user-label {
            padding-top: 9px;
            color: #475569;
            font-size: 13px;
            font-weight: 700;
            text-align: right;
        }
        .chat-row {
            display: flex;
            align-items: flex-end;
            gap: 10px;
            margin: 13px 0;
        }
        .chat-row.user { justify-content: flex-end; }
        .chat-avatar {
            width: 38px;
            height: 38px;
            flex: 0 0 38px;
            display: grid;
            place-items: center;
            overflow: hidden;
            border: 1px solid #BFDBFE;
            border-radius: 50%;
            background: #DBEAFE;
        }
        .chat-card {
            max-width: 78%;
            padding: 12px 15px;
            border: 1px solid #E2E8F0;
            border-radius: 4px 14px 14px 14px;
            color: #0F172A;
            background: white;
            box-shadow: 0 4px 14px rgba(15,23,42,.04);
            font-size: 15px;
            line-height: 1.6;
            overflow-wrap: anywhere;
        }
        .chat-row.user .chat-card {
            border-color: #BFDBFE;
            border-radius: 14px 4px 14px 14px;
            background: #EFF6FF;
        }
        .chat-author {
            display: block;
            margin-bottom: 3px;
            color: #1D4ED8;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: .02em;
        }
        .typing-text {
            color: #64748B;
            font-size: 13px;
            font-style: italic;
        }

        h1, h2, h3, h4 {
            color: var(--navy) !important;
            letter-spacing: -.025em;
        }

        h1 {
            margin-bottom: .55rem !important;
            font-size: clamp(2rem, 5vw, 3rem) !important;
            font-weight: 800 !important;
        }

        h2, h3 {
            font-weight: 750 !important;
        }

        p, li, label, span, div {
            color: inherit;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--muted);
            font-weight: 600;
        }

        [data-testid="stChatMessage"] {
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            background: var(--panel);
            box-shadow: 0 4px 14px rgba(15,23,42,.04);
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] *,
        [data-testid="stChatMessage"] p {
            color: #0F172A !important;
            opacity: 1 !important;
        }

        [data-testid="stChatInput"] {
            border: 1px solid #CBD5E1;
            border-radius: 12px;
            background: #0F172A;
            box-shadow: 0 8px 24px rgba(15,23,42,.07);
        }

        [data-testid="stChatInput"] textarea,
        [data-testid="stChatInputTextArea"],
        textarea[data-testid="stChatInputTextArea"] {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
            caret-color: #FFFFFF !important;
            background: #0F172A !important;
        }

        [data-testid="stChatInput"] textarea::placeholder,
        [data-testid="stChatInputTextArea"]::placeholder,
        textarea[data-testid="stChatInputTextArea"]::placeholder {
            color: #CBD5E1 !important;
            -webkit-text-fill-color: #CBD5E1 !important;
            opacity: 1 !important;
        }

        [data-testid="stTextArea"] textarea,
        [data-testid="stTextInput"] input {
            color: #0F172A !important;
            -webkit-text-fill-color: #0F172A !important;
            caret-color: #0F172A !important;
            font-size: 16px !important;
            opacity: 1 !important;
        }

        [data-testid="stTextArea"] textarea::placeholder,
        [data-testid="stTextInput"] input::placeholder {
            color: #64748B !important;
            -webkit-text-fill-color: #64748B !important;
            opacity: 1 !important;
        }

        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {
            border: 1px solid #CBD5E1 !important;
            border-radius: 9px !important;
            color: #0F172A !important;
            background: white !important;
            font-family: "Inter", "Segoe UI", sans-serif;
        }

        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextArea"] textarea:focus {
            border-color: var(--brand-blue) !important;
            box-shadow: 0 0 0 3px rgba(37,99,235,.12) !important;
        }

        .stButton button,
        .stLinkButton button,
        [data-testid="stFormSubmitButton"] button {
            min-height: 46px;
            border-radius: 9px;
            border: 1px solid #CBD5E1;
            color: #1E293B;
            background: white;
            font-weight: 700;
            transition: all .18s ease;
        }

        .stButton button:hover,
        .stLinkButton button:hover,
        [data-testid="stFormSubmitButton"] button:hover {
            border-color: #93C5FD;
            color: var(--brand-blue-dark);
            background: var(--soft-blue);
            transform: translateY(-1px);
        }

        .stButton button[kind="primary"],
        [data-testid="stFormSubmitButton"] button[kind="primary"] {
            border-color: var(--brand-blue);
            color: white !important;
            background: var(--brand-blue);
        }

        .stButton button[kind="primary"]:hover,
        [data-testid="stFormSubmitButton"] button[kind="primary"]:hover {
            border-color: var(--brand-blue-dark);
            color: white !important;
            background: var(--brand-blue-dark);
        }

        [data-testid="stMetric"] {
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 1.25rem;
            background: white;
            box-shadow: 0 6px 18px rgba(15,23,42,.05);
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {
            color: var(--navy) !important;
        }

        [data-testid="stExpander"] {
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            background: white;
            overflow: hidden;
        }

        [data-testid="stExpander"] summary {
            color: var(--navy);
            font-weight: 700;
        }

        [data-testid="stAlert"] {
            border-radius: 9px;
            font-weight: 600;
        }

        [data-testid="stFileUploaderDropzone"] {
            border: 2px dashed #93C5FD;
            border-radius: 12px;
            color: #334155 !important;
            background: #F8FBFF !important;
            transition: background .18s ease, border-color .18s ease;
        }

        [data-testid="stFileUploaderDropzone"]:hover,
        [data-testid="stFileUploaderDropzone"]:focus-within {
            border-color: #60A5FA !important;
            color: #0F172A !important;
            background: #EFF6FF !important;
        }

        [data-testid="stFileUploaderDropzone"]:hover *,
        [data-testid="stFileUploaderDropzone"]:focus-within * {
            color: #334155 !important;
            background-color: transparent !important;
        }

        [data-testid="stFileUploaderDropzone"] button {
            color: #FFFFFF !important;
            border: 1px solid #2563EB !important;
            background: #2563EB !important;
            transition: background .18s ease, box-shadow .18s ease;
        }

        [data-testid="stFileUploaderDropzone"]:hover button,
        [data-testid="stFileUploaderDropzone"]:focus-within button {
            color: #FFFFFF !important;
            border-color: #2563EB !important;
            background: #1D4ED8 !important;
            box-shadow: 0 2px 6px rgba(37,99,235,.16) !important;
        }

        [data-testid="stFileUploaderDropzone"]:active button {
            color: #FFFFFF !important;
            border-color: #1E40AF !important;
            background: #1E40AF !important;
            box-shadow: none !important;
        }

        [data-testid="stFileUploaderDropzone"] button:hover *,
        [data-testid="stFileUploaderDropzone"] button:focus *,
        [data-testid="stFileUploaderDropzone"] button:active * {
            color: #FFFFFF !important;
            background-color: transparent !important;
        }

        [data-testid="stSpinner"] {
            color: var(--brand-blue);
        }

        @media (max-width: 760px) {
            [data-testid="stMainBlockContainer"] {
                padding: 4.25rem 1rem 3rem;
            }
            h1 {
                font-size: 2rem !important;
            }
            [data-testid="stColumn"] {
                width: 100%;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                transition: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Clear all session memory and return to the first screen.
def start_over():
    authenticated = st.session_state.get("authenticated", False)
    is_demo = st.session_state.get("is_demo", False)
    account = st.session_state.get("account")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.view = "dashboard"
    st.session_state.authenticated = authenticated
    st.session_state.is_demo = is_demo
    if account:
        st.session_state.account = account
    st.session_state.step = "name"
    st.session_state.chat = []
    st.session_state.minutes_left = None
    st.session_state.minutes_checked = False
    st.rerun()


# Initialise the small session used by the whole app.
def init_session():
    if "step" not in st.session_state:
        st.session_state.step = "name"
    if "chat" not in st.session_state:
        st.session_state.chat = []
    if "minutes_checked" not in st.session_state:
        st.session_state.minutes_checked = False
    if "minutes_left" not in st.session_state:
        st.session_state.minutes_left = None


# Show account details and session actions in the dashboard top bar.
def show_dashboard_topbar():
    st.markdown(
        """
        <div class="dashboard-brand">
          <span class="dashboard-brand-mark">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
              <rect x="9" y="2" width="6" height="12" rx="3"/>
              <path d="M5 10a7 7 0 0 0 14 0M12 17v5M8 22h8"/>
            </svg>
          </span>
          <span>AI Interviewer<small>Your interview practice space</small></span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    account = st.session_state.get("account", {})
    account_label = (
        "Demo session" if st.session_state.get("is_demo")
        else account.get("name", "Signed in")
    )
    account_column, restart_column, logout_column = st.columns([5, 1.5, 1.2])
    with account_column:
        st.markdown(
            f'<div class="dashboard-user-label">{html.escape(account_label)}</div>',
            unsafe_allow_html=True,
        )
    with restart_column:
        if st.session_state.step != "name" and st.button(
            "Start over",
            use_container_width=True,
            key="topbar_start_over",
        ):
            start_over()
    with logout_column:
        if st.button(
            "Log out",
            use_container_width=True,
            key="topbar_logout",
        ):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.session_state.view = "landing"
            st.rerun()


# Return the inline illustrated profile used for interviewer Rama.
def rama_avatar_svg():
    return (
        '<svg width="38" height="38" viewBox="0 0 48 48" role="img" '
        'aria-label="Rama, AI interviewer">'
        '<circle cx="24" cy="24" r="24" fill="#DBEAFE"/>'
        '<path d="M9 45c1-10 7-15 15-15s14 5 15 15" fill="#1D4ED8"/>'
        '<path d="M12 21c0-10 5-15 13-15 8 0 13 6 12 16l-2 8H14z" fill="#26364A"/>'
        '<ellipse cx="24" cy="22" rx="10" ry="12" fill="#C98260"/>'
        '<path d="M14 20c0-9 5-14 12-14 6 0 10 4 11 10-4-1-8-4-10-7-2 5-7 8-13 9z" fill="#26364A"/>'
        '<circle cx="20" cy="22" r="1" fill="#243044"/>'
        '<circle cx="28" cy="22" r="1" fill="#243044"/>'
        '<path d="M21 27c2 2 4 2 6 0" fill="none" stroke="#8F4F40" stroke-width="1.5" stroke-linecap="round"/>'
        '</svg>'
    )


# Render one safely escaped conversation bubble for the named speaker.
def render_chat_bubble(who, text, typing=False):
    safe_text = html.escape(text).replace("\n", "<br>")
    if who == "assistant":
        if typing:
            content = f'<span class="typing-text">{safe_text}</span>'
        else:
            content = safe_text
        markup = (
            '<div class="chat-row"><span class="chat-avatar">'
            f'{rama_avatar_svg()}</span><div class="chat-card">'
            '<span class="chat-author">Rama · AI Interviewer</span>'
            f'{content}</div></div>'
        )
    else:
        name = html.escape(st.session_state.get("name", "You"))
        markup = (
            f'<div class="chat-row user"><div class="chat-card">'
            f'<span class="chat-author">{name}</span>{safe_text}</div></div>'
        )
    st.markdown(markup, unsafe_allow_html=True)


# Show Rama's typing state briefly before a new prompt appears.
def show_rama_message(text, message_key):
    shown_messages = st.session_state.setdefault("shown_rama_messages", set())
    if message_key not in shown_messages:
        placeholder = st.empty()
        with placeholder:
            render_chat_bubble("assistant", "Rama is typing...", typing=True)
        time.sleep(1.2)
        shown_messages.add(message_key)
        placeholder.empty()
    render_chat_bubble("assistant", text)


# Render stored messages with the premium interviewer and candidate bubbles.
def show_chat():
    pending_message = st.session_state.get("pending_rama_message")
    for item in st.session_state.chat:
        if item["who"] == "assistant" and item["text"] == pending_message:
            show_rama_message(item["text"], "pending:" + item["text"])
            st.session_state.pending_rama_message = None
        else:
            render_chat_bubble(item["who"], item["text"])


# Check free avatar minutes only once for this browser session.
def check_minutes_once():
    if st.session_state.minutes_checked:
        return
    st.session_state.minutes_checked = True
    with st.spinner("Checking free avatar minutes..."):
        try:
            st.session_state.minutes_left = get_minutes_left()
        except Exception:
            st.session_state.minutes_left = None


# Draw the common title and free-minute line.
def show_header():
    st.title("AI Interviewer")
    st.write(
        "Practise a real interview with an AI video interviewer. "
        "It takes about 5 minutes."
    )
    minutes = st.session_state.minutes_left
    if isinstance(minutes, (int, float)):
        whole_minutes = int(minutes)
        st.write(
            f"Free avatar minutes left this month: {whole_minutes}"
        )
        if whole_minutes < 2:
            st.warning(
                "The free avatar minutes for this month are used up. "
                "You can still practise in Text mode."
            )
    else:
        st.write("Free avatar minutes left this month: unknown")


# Display the welcome screen and collect the user's name.
def show_name_screen():
    show_header()
    show_rama_message("Hi! What's your name?", "name")

    name = st.chat_input("Type your name and press Enter")
    if name is not None:
        name = name.strip()
        if not name:
            st.error("Please type your name so I know what to call you.")
            return
        st.session_state.name = name[:40]
        st.session_state.chat.append(
            {"who": "user", "text": st.session_state.name}
        )
        st.session_state.step = "role"
        st.rerun()


# Display the role screen and collect the target role.
def show_role_screen():
    show_header()
    show_chat()
    show_rama_message(
        f"Nice to meet you, {st.session_state.name}! "
        "Which role are you applying for?",
        "role",
    )
    st.write("For example: AI Engineer, Software Developer")

    role = st.chat_input("Type the role, for example AI Engineer")
    if role is not None:
        role = role.strip()
        if not role:
            st.error("Please type the role you are applying for.")
            return
        st.session_state.role = role[:60]
        st.session_state.chat.append(
            {"who": "user", "text": st.session_state.role}
        )
        st.session_state.step = "resume"
        st.rerun()


# Display the resume screen and process the chosen PDF.
def show_resume_screen():
    show_header()
    show_chat()
    # A retry repeats only question writing, with the saved resume text.
    if st.session_state.pop("retry_questions_requested", False):
        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(
                    st.session_state.role,
                    st.session_state.resume_text,
                )
            st.session_state.questions = questions
            st.session_state.chat.append(
                {
                    "who": "assistant",
                    "text": f"Your 3 questions are ready, "
                    f"{st.session_state.name}.",
                }
            )
            st.session_state.pending_rama_message = (
                f"Your 3 questions are ready, {st.session_state.name}."
            )
            st.session_state.step = "choose"
            st.rerun()
        except Exception as error:
            st.error(str(error))
    show_rama_message(
        "Great. Please upload your resume as a PDF.",
        "resume",
    )
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    continue_button = st.button(
        "Continue",
        disabled=uploaded is None,
    )

    if continue_button:
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state.resume_text = resume_text
        except Exception as error:
            st.error(str(error))
            return

        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(
                    st.session_state.role,
                    st.session_state.resume_text,
                )
            st.session_state.questions = questions
            st.session_state.chat.append(
                {
                    "who": "assistant",
                    "text": f"Your 3 questions are ready, "
                    f"{st.session_state.name}.",
                }
            )
            st.session_state.pending_rama_message = (
                f"Your 3 questions are ready, {st.session_state.name}."
            )
            st.session_state.step = "choose"
            st.rerun()
        except Exception as error:
            st.error(str(error))
            st.button(
                "Try again",
                key="retry_questions",
                on_click=retry_questions,
            )


# Repeat only the question-writing step after a Groq failure.
def retry_questions():
    st.session_state.retry_questions_requested = True


# Let the user choose video or text interview mode.
def show_choose_screen():
    show_header()
    show_chat()
    show_rama_message(
        "How would you like to take the interview?",
        "choose",
    )

    video_column, text_column = st.columns(2)
    minutes = st.session_state.minutes_left
    low_minutes = isinstance(minutes, (int, float)) and int(minutes) < 2

    with video_column:
        video_button = st.button(
            "Start video interview",
            type="primary",
            disabled=low_minutes,
            use_container_width=True,
        )
        st.caption(
            "Uses up to 2 free avatar minutes. "
            "Allow your microphone when the browser asks."
        )
        if low_minutes:
            st.error(
                "The free avatar minutes for this month are used up. "
                "You can still practise in Text mode."
            )

    with text_column:
        text_button = st.button(
            "Use text mode",
            use_container_width=True,
        )
        st.caption(
            "Same 3 questions, but you type your answers."
        )

    if text_button:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()

    if video_button:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
            st.session_state.agent_id = agent_id
            st.session_state.mode = "video"
            st.session_state.step = "video"
            st.rerun()
        except Exception as error:
            st.error(str(error))


# Embed the selected video interviewer and finish the interview.
def show_video_screen():
    st.title(f"Your interview, {st.session_state.name}")
    st.write(
        "Allow your microphone when your browser asks. "
        "The interviewer will greet you and ask 3 short questions, "
        "one at a time. Speak your answer, then wait for the next question. "
        "The interview lasts about 90 seconds and ends by itself after at most "
        "2 minutes."
    )

    agent_id = st.session_state.agent_id
    html = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; '
        'border-radius:12px;"></iframe>'
    )
    components.html(html, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state.step = "scoring"
        st.rerun()


# Collect one text answer for each of the three questions.
def show_text_screen():
    st.title(f"Text interview for {st.session_state.role}")
    st.write("Answer each question in a few sentences.")

    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answer = st.text_area(
            f"Answer {index + 1}",
            height=150,
            placeholder="Type your answer here",
            label_visibility="collapsed",
            key=f"answer_{index}",
        )
        answers.append(answer)

    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [
            answer.strip() if answer.strip() else ""
            for answer in answers
        ]
        st.session_state.step = "scoring"
        st.rerun()


# Fetch a video transcript when needed and score the interview.
def show_scoring_screen():
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(
                    st.session_state.agent_id
                )
            st.session_state.conversation_text = conversation
        except Exception as error:
            message = str(error)
            st.error(message)

            if st.button("Try again"):
                st.rerun()
            if st.button("Use text mode"):
                st.session_state.mode = "text"
                st.session_state.step = "text"
                st.rerun()
            if "I didn't hear any answers" in message:
                if st.button("Try the video interview again"):
                    st.session_state.step = "choose"
                    st.rerun()
            return
    else:
        lines = []
        for index, answer in enumerate(st.session_state.answers):
            lines.append(
                f"Question {index + 1}: "
                f"{st.session_state.questions[index]} "
                f"Answer {index + 1}: {answer}"
            )
        st.session_state.conversation_text = "\n".join(lines)

    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                st.session_state.conversation_text,
            )
        st.session_state.result = result
        st.session_state.step = "scorecard"
        st.rerun()
    except Exception as error:
        st.error(str(error))
        if st.button("Try again"):
            st.rerun()


# Render the final scorecard and provide a clean restart.
def show_scorecard_screen():
    st.title("Your interview scorecard")
    st.write(
        f"{st.session_state.name} · {st.session_state.role}",
    )

    result = st.session_state.result
    left, right = st.columns(2)
    left.metric("Interview score", f"{result['interview_score']} / 100")
    right.metric(
        "Resume fit for this role",
        f"{result['resume_fit_percent']}%",
    )

    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        title = (
            f"Q{index + 1}: {answer['question']} "
            f"· {answer['score']}/10"
        )
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for point in answer["missing"]:
                    st.write(f"- {point}")
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")

    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])

    if st.button("Start a new interview", type="primary"):
        start_over()


# Run the one active screen for this session.
def main():
    dashboard_styles()
    # Read landing and authentication links, then route to the matching view.
    requested_view = st.query_params.get("view")
    if requested_view in ("landing", "login", "signup", "demo", "dashboard"):
        if requested_view == "landing":
            st.session_state.view = "landing"
            st.query_params.clear()
        elif requested_view == "login":
            st.session_state.view = "login"
            st.query_params.clear()
        elif requested_view == "signup":
            st.session_state.view = "signup"
            st.query_params.clear()
        elif requested_view == "demo":
            st.session_state.authenticated = False
            st.session_state.is_demo = True
            st.session_state.account = {"name": "Demo User", "email": "demo@local"}
            st.session_state.view = "dashboard"
            st.query_params.clear()
        elif requested_view == "dashboard":
            if not (
                st.session_state.get("authenticated")
                or st.session_state.get("is_demo")
            ):
                st.session_state.view = "login"
                st.query_params.clear()
            else:
                st.session_state.view = "dashboard"
                st.query_params.clear()

    # Keep authentication and marketing views separate from interview state.
    if st.session_state.get("view") == "landing":
        show_landing_page()
        return
    if st.session_state.get("view") is None:
        st.session_state.view = "landing"
        show_landing_page()
        return
    if st.session_state.get("view") == "login":
        show_login_page()
        return
    if st.session_state.get("view") == "signup":
        show_signup_page()
        return

    if not (
        st.session_state.get("authenticated")
        or st.session_state.get("is_demo")
    ):
        st.session_state.view = "login"
        show_login_page()
        return

    init_session()
    check_minutes_once()
    show_dashboard_topbar()

    try:
        step = st.session_state.step
        if step == "name":
            show_name_screen()
        elif step == "role":
            show_role_screen()
        elif step == "resume":
            show_resume_screen()
        elif step == "choose":
            show_choose_screen()
        elif step == "video":
            show_video_screen()
        elif step == "text":
            show_text_screen()
        elif step == "scoring":
            show_scoring_screen()
        elif step == "scorecard":
            show_scorecard_screen()
        else:
            st.session_state.step = "name"
            st.rerun()
    except Exception:
        st.error(
            "Something went wrong. "
            "Please click Start over and try again."
        )


if __name__ == "__main__":
    main()
