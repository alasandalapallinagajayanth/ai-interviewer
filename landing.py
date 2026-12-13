import streamlit as st


# Apply the isolated landing-page theme and responsive layout styles.
def landing_styles():
    st.markdown(
        """
        <style>
        :root {
            --blue: #2563EB;
            --navy: #0F172A;
            --text: #64748B;
            --border: #E2E8F0;
            --light: #F8FAFC;
        }
        [data-testid="stAppViewContainer"] {
            background: #FFFFFF;
        }
        [data-testid="stHeader"], [data-testid="stToolbar"] {
            display: none;
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 1180px;
            padding-top: 0;
            padding-bottom: 0;
        }
        html { scroll-behavior: smooth; }
        body, .landing-page {
            color: var(--navy);
            font-family: Inter, "Segoe UI", sans-serif;
        }
        .landing-page { overflow: hidden; }
        .landing-nav {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            height: 72px;
            z-index: 100;
            background: rgba(255,255,255,.96);
            border-bottom: 1px solid var(--border);
            backdrop-filter: blur(12px);
        }
        .nav-inner {
            max-width: 1180px;
            height: 72px;
            margin: 0 auto;
            padding: 0 16px;
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            align-items: center;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 10px;
            color: var(--navy);
            font-weight: 750;
            text-decoration: none;
        }
        .brand-mark {
            width: 36px;
            height: 36px;
            display: grid;
            place-items: center;
            color: white;
            border-radius: 10px;
            background: var(--blue);
        }
        .nav-links { display: flex; gap: 28px; }
        .mobile-menu { display: none; }
        .nav-links a {
            color: #475569;
            font-size: 14px;
            font-weight: 600;
            text-decoration: none;
            transition: color .2s ease;
        }
        .nav-links a:hover { color: var(--blue); }
        .nav-action { justify-self: end; }
        .nav-actions { display: flex; align-items: center; justify-content: flex-end; gap: 8px; }
        .nav-actions .demo-link {
            color: #1D4ED8;
            background: #EFF6FF;
            border: 1px solid #DBEAFE;
        }
        .nav-actions .demo-link:hover { background: #DBEAFE; }
        .nav-action a, .nav-actions a, .primary-cta, .secondary-cta {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            min-height: 44px;
            padding: 0 18px;
            border-radius: 8px;
            font-weight: 700;
            font-size: 14px;
            text-decoration: none;
            transition: transform .2s ease, background .2s ease, border .2s ease;
        }
        .nav-action a, .nav-actions a, .primary-cta {
            color: white;
            background: var(--blue);
            border: 1px solid var(--blue);
        }
        .nav-action a:hover, .nav-actions a:hover, .primary-cta:hover {
            background: #1D4ED8;
            transform: translateY(-1px);
        }
        .secondary-cta {
            color: var(--navy);
            background: white;
            border: 1px solid var(--border);
        }
        .secondary-cta:hover { border-color: #CBD5E1; transform: translateY(-1px); }
        .section { scroll-margin-top: 72px; padding: 88px 16px; }
        .hero {
            min-height: 650px;
            display: grid;
            grid-template-columns: 1fr 1.08fr;
            align-items: center;
            gap: 54px;
            padding-top: 136px;
            padding-bottom: 70px;
        }
        .eyebrow {
            display: inline-flex;
            align-items: center;
            min-height: 30px;
            padding: 0 10px;
            border: 1px solid #DBEAFE;
            border-radius: 6px;
            color: #1D4ED8;
            background: #EFF6FF;
            font-size: 12px;
            font-weight: 800;
            letter-spacing: .08em;
        }
        .hero h1 {
            max-width: 620px;
            margin: 20px 0 18px;
            font-size: clamp(44px, 5vw, 68px);
            line-height: .98;
            letter-spacing: -.045em;
        }
        .hero h1 span { color: var(--blue); }
        .hero-copy {
            max-width: 590px;
            color: var(--text);
            font-size: 18px;
            line-height: 1.7;
        }
        .hero-actions {
            display: flex;
            gap: 12px;
            margin-top: 28px;
        }
        .trust-row {
            display: flex;
            align-items: center;
            gap: 14px;
            margin-top: 24px;
            color: #64748B;
            font-size: 12px;
            font-weight: 700;
        }
        .trust-item { display: flex; align-items: center; gap: 6px; }
        .trust-divider { width: 1px; height: 16px; background: var(--border); }
        .mockup-shell {
            position: relative;
            min-height: 510px;
            border: 1px solid var(--border);
            border-radius: 16px;
            background: #F8FAFC;
            box-shadow: 0 24px 60px rgba(15,23,42,.10);
            overflow: hidden;
        }
        .mockup-top {
            height: 48px;
            display: flex;
            align-items: center;
            gap: 6px;
            padding: 0 16px;
            border-bottom: 1px solid var(--border);
            background: white;
        }
        .mockup-dot { width: 8px; height: 8px; border-radius: 50%; background: #CBD5E1; }
        .mockup-grid {
            display: grid;
            grid-template-columns: 1.45fr .75fr;
            gap: 12px;
            padding: 14px;
        }
        .video-panel, .mini-card {
            border: 1px solid var(--border);
            border-radius: 10px;
            background: white;
        }
        .video-panel { height: 306px; padding: 16px; }
        .panel-head { display: flex; justify-content: space-between; align-items: center; }
        .live-label { color: #16A34A; font-size: 10px; font-weight: 800; letter-spacing: .08em; }
        .role-name { margin-top: 8px; font-size: 18px; font-weight: 800; }
        .duration { color: var(--text); font-size: 12px; }
        .avatar-stage {
            height: 190px;
            margin-top: 16px;
            display: grid;
            place-items: center;
            border-radius: 8px;
            background: linear-gradient(145deg,#EFF6FF,#DBEAFE);
        }
        .avatar-circle {
            width: 82px;
            height: 82px;
            display: grid;
            place-items: center;
            border: 6px solid white;
            border-radius: 50%;
            color: white;
            background: #2563EB;
            box-shadow: 0 12px 30px rgba(37,99,235,.22);
        }
        .ready-line { margin-top: 10px; text-align: center; color: #475569; font-size: 12px; }
        .mini-card { padding: 14px; margin-bottom: 12px; }
        .mini-card-title { font-size: 12px; font-weight: 800; }
        .skill-tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
        .skill-tag { padding: 5px 7px; border-radius: 5px; background: #EFF6FF; color: #1D4ED8; font-size: 10px; font-weight: 700; }
        .score-line { display: flex; align-items: end; justify-content: space-between; margin-top: 8px; }
        .score-number { font-size: 28px; line-height: 1; font-weight: 850; }
        .score-number span { color: #94A3B8; font-size: 12px; }
        .progress { height: 6px; margin-top: 12px; border-radius: 99px; background: #E2E8F0; overflow: hidden; }
        .progress div { width: 85%; height: 100%; background: var(--blue); }
        .value-strip { border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); background: #FAFBFC; }
        .value-strip h2 { text-align: center; margin: 0 0 30px; font-size: 28px; letter-spacing: -.02em; }
        .value-grid { display: grid; grid-template-columns: repeat(4,1fr); }
        .value-item {
            display: flex;
            align-items: center;
            gap: 12px;
            min-height: 64px;
            padding: 8px 22px;
            border-right: 1px solid var(--border);
            font-size: 14px;
            font-weight: 750;
        }
        .value-item:last-child { border-right: none; }
        .blue-icon { color: var(--blue); flex: none; }
        .section-heading { max-width: 680px; margin: 0 auto 44px; text-align: center; }
        .section-heading h2 { margin: 0 0 12px; font-size: 38px; line-height: 1.12; letter-spacing: -.035em; }
        .section-heading p { margin: 0; color: var(--text); font-size: 17px; line-height: 1.7; }
        .process-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 18px; }
        .process-card {
            position: relative;
            min-height: 250px;
            padding: 24px;
            border: 1px solid var(--border);
            border-radius: 10px;
            background: white;
            transition: transform .2s ease, box-shadow .2s ease;
        }
        .process-card:hover { transform: translateY(-4px); box-shadow: 0 14px 34px rgba(15,23,42,.07); }
        .step-number { color: #94A3B8; font-size: 11px; font-weight: 850; letter-spacing: .08em; }
        .process-icon {
            width: 44px;
            height: 44px;
            display: grid;
            place-items: center;
            margin: 18px 0;
            border-radius: 9px;
            color: var(--blue);
            background: #EFF6FF;
        }
        .process-card h3 { margin: 0 0 10px; font-size: 16px; }
        .process-card p { margin: 0; color: var(--text); font-size: 13px; line-height: 1.65; }
        .feature-section { background: #F8FAFC; }
        .feature-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; }
        .feature-card {
            min-height: 210px;
            padding: 24px;
            border: 1px solid var(--border);
            border-radius: 10px;
            background: white;
            transition: transform .2s ease, box-shadow .2s ease;
        }
        .feature-card:hover { transform: translateY(-3px); box-shadow: 0 12px 30px rgba(15,23,42,.06); }
        .feature-icon {
            width: 40px;
            height: 40px;
            display: grid;
            place-items: center;
            margin-bottom: 18px;
            border: 1px solid #DBEAFE;
            border-radius: 8px;
            color: var(--blue);
            background: #EFF6FF;
        }
        .feature-card h3 { margin: 0 0 8px; font-size: 17px; }
        .feature-card p { margin: 0; color: var(--text); font-size: 13px; line-height: 1.65; }
        .score-layout { display: grid; grid-template-columns: 1.25fr .75fr; gap: 48px; align-items: center; }
        .score-dashboard { padding: 22px; border: 1px solid var(--border); border-radius: 12px; background: #F8FAFC; box-shadow: 0 18px 44px rgba(15,23,42,.08); }
        .dashboard-main { display: grid; grid-template-columns: 180px 1fr; gap: 12px; }
        .overall-card, .breakdown-card, .answer-card, .insight-card {
            border: 1px solid var(--border);
            border-radius: 9px;
            background: white;
        }
        .overall-card { padding: 18px; text-align: center; }
        .overall-card strong { display: block; margin: 10px 0 2px; color: var(--blue); font-size: 36px; }
        .breakdown-card { padding: 16px 18px; }
        .metric-row { margin: 10px 0; }
        .metric-label { display: flex; justify-content: space-between; font-size: 12px; }
        .answer-card { margin-top: 12px; padding: 16px 18px; }
        .answer-card p { color: var(--text); font-size: 12px; line-height: 1.55; }
        .insights-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
        .insight-card { padding: 16px; }
        .insight-card h4 { margin: 0 0 8px; font-size: 12px; }
        .insight-card ul { margin: 0; padding-left: 16px; color: var(--text); font-size: 12px; line-height: 1.7; }
        .project-box { margin-top: 12px; color: #1E40AF; background: #EFF6FF; }
        .explanation .eyebrow { margin-bottom: 18px; }
        .explanation h2 { margin: 0 0 16px; font-size: 38px; line-height: 1.12; letter-spacing: -.035em; }
        .explanation > p { color: var(--text); line-height: 1.7; }
        .benefit { display: grid; grid-template-columns: 34px 1fr; gap: 12px; margin-top: 20px; }
        .benefit-number { width: 34px; height: 34px; display: grid; place-items: center; border-radius: 50%; color: var(--blue); background: #EFF6FF; font-size: 12px; font-weight: 800; }
        .benefit h3 { margin: 0 0 4px; font-size: 15px; }
        .benefit p { margin: 0; color: var(--text); font-size: 13px; }
        .comparison-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
        .comparison-card { padding: 28px; border: 1px solid var(--border); border-radius: 10px; }
        .comparison-card.ai { border-color: #BFDBFE; background: #EFF6FF; }
        .comparison-card h3 { margin: 0 0 18px; font-size: 18px; }
        .comparison-card ul { margin: 0; padding: 0; list-style: none; }
        .comparison-card li { display: flex; gap: 10px; margin: 12px 0; color: #475569; font-size: 14px; }
        .comparison-card.ai li { color: #1E293B; }
        .final-cta { margin: 20px 16px 88px; padding: 72px 36px; text-align: center; border-radius: 12px; color: white; background: #1E40AF; }
        .final-cta h2 { max-width: 760px; margin: 0 auto 14px; font-size: 42px; letter-spacing: -.035em; }
        .final-cta p { max-width: 680px; margin: 0 auto 24px; color: #DBEAFE; line-height: 1.7; }
        .final-cta .primary-cta { color: #1E40AF; background: white; border-color: white; }
        .final-cta .support { display: block; margin-top: 16px; color: #BFDBFE; font-size: 12px; }
        .faq-section { max-width: 820px; margin: 0 auto; }
        .faq-section [data-testid="stExpander"] { border: 1px solid var(--border); border-radius: 8px; margin-bottom: 10px; background: white; }
        .landing-footer { border-top: 1px solid var(--border); background: #FAFBFC; }
        .footer-grid { display: grid; grid-template-columns: 2fr 1fr 1fr; gap: 40px; padding: 54px 16px 40px; }
        .footer-grid p { max-width: 330px; color: var(--text); font-size: 13px; line-height: 1.65; }
        .footer-col h4 { margin: 4px 0 14px; font-size: 13px; }
        .footer-col a { display: block; margin: 9px 0; color: var(--text); font-size: 13px; text-decoration: none; }
        .footer-col a:hover { color: var(--blue); }
        .footer-bottom { display: flex; justify-content: space-between; padding: 20px 16px; border-top: 1px solid var(--border); color: #64748B; font-size: 12px; }
        @media (max-width: 900px) {
            .nav-inner { grid-template-columns: 1fr auto; }
            .nav-links { display: none; }
            .mobile-menu {
                display: block;
                position: relative;
                justify-self: end;
                margin-right: 116px;
            }
            .mobile-menu summary {
                width: 40px;
                height: 40px;
                display: grid;
                place-items: center;
                list-style: none;
                cursor: pointer;
                border: 1px solid var(--border);
                border-radius: 8px;
                color: var(--navy);
                background: white;
            }
            .mobile-menu summary::-webkit-details-marker { display: none; }
            .mobile-menu-links {
                position: absolute;
                top: 48px;
                right: 0;
                width: 210px;
                padding: 8px;
                border: 1px solid var(--border);
                border-radius: 10px;
                background: white;
                box-shadow: 0 16px 36px rgba(15,23,42,.12);
            }
            .mobile-menu-links a {
                display: block;
                padding: 10px 12px;
                color: #475569;
                border-radius: 6px;
                text-decoration: none;
                font-size: 14px;
                font-weight: 600;
            }
            .nav-action { position: absolute; right: 16px; }
            .hero { grid-template-columns: 1fr; padding-top: 120px; }
            .mockup-shell { max-width: 620px; width: 100%; }
            .value-grid { grid-template-columns: 1fr 1fr; }
            .value-item:nth-child(2) { border-right: none; }
            .value-item { border-bottom: 1px solid var(--border); }
            .process-grid { grid-template-columns: 1fr 1fr; }
            .feature-grid { grid-template-columns: 1fr 1fr; }
            .score-layout { grid-template-columns: 1fr; }
        }
        @media (max-width: 600px) {
            .nav-inner { padding: 0 12px; }
            .brand span { display: none; }
            .nav-actions { position: absolute; right: 16px; }
            .nav-actions a { min-height: 40px; padding: 0 12px; }
            .nav-actions .demo-link { display: none; }
            .section { padding: 64px 12px; }
            .hero { min-height: 0; gap: 34px; padding-top: 108px; }
            .hero h1 { font-size: 43px; }
            .hero-copy { font-size: 16px; }
            .hero-actions { flex-direction: column; }
            .hero-actions a { width: 100%; }
            .trust-row { flex-wrap: wrap; gap: 8px; }
            .trust-divider { display: none; }
            .mockup-shell { min-height: 460px; }
            .mockup-grid { grid-template-columns: 1fr; }
            .mockup-grid > div:last-child { display: none; }
            .value-grid, .process-grid, .feature-grid, .comparison-grid { grid-template-columns: 1fr; }
            .value-item { border-right: none; }
            .section-heading h2, .explanation h2 { font-size: 32px; }
            .dashboard-main { grid-template-columns: 1fr; }
            .overall-card { text-align: left; }
            .insights-row { grid-template-columns: 1fr; }
            .final-cta { margin: 20px 12px 64px; padding: 56px 20px; }
            .final-cta h2 { font-size: 34px; }
            .footer-grid { grid-template-columns: 1fr 1fr; }
            .footer-grid > div:first-child { grid-column: 1 / -1; }
            .footer-bottom { flex-direction: column; gap: 8px; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            *, *::before, *::after { transition: none !important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Render the full landing-page navigation and hero.
def show_header_and_hero():
    st.markdown(
        """
        <div class="landing-page">
        <nav class="landing-nav" aria-label="Primary navigation">
          <div class="nav-inner">
            <a class="brand" href="#home" aria-label="AI Interviewer home">
              <span class="brand-mark">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5M8 22h8"/></svg>
              </span>
              <span>AI Interviewer</span>
            </a>
            <div class="nav-links">
              <a href="#home">Home</a>
              <a href="#how-it-works">How It Works</a>
              <a href="#features">Features</a>
              <a href="#why">Why AI Interviewer</a>
              <a href="#faq">FAQ</a>
            </div>
            <details class="mobile-menu">
              <summary aria-label="Open navigation menu">☰</summary>
              <div class="mobile-menu-links">
                <a href="#home">Home</a>
                <a href="#how-it-works">How It Works</a>
                <a href="#features">Features</a>
                <a href="#why">Why AI Interviewer</a>
                <a href="#faq">FAQ</a>
              </div>
            </details>
            <div class="nav-actions">
              <a class="demo-link" href="?view=demo">Try Demo</a>
              <a href="?view=login">Log In</a>
              <a href="?view=signup">Create Account</a>
            </div>
          </div>
        </nav>
        <section class="hero section" id="home">
          <div>
            <div class="eyebrow">AI-POWERED INTERVIEW PREPARATION</div>
            <h1>Your Next Interview.<br><span>Best Performance.</span></h1>
            <p class="hero-copy">Turn interview anxiety into interview confidence. Practice with an AI interviewer, get personalized feedback, discover your skill gaps, and prepare for the career you want.</p>
            <div class="hero-actions">
              <a class="primary-cta" href="?view=dashboard">Start Your Interview →</a>
              <a class="secondary-cta" href="?view=demo">Try Demo</a>
              <a class="secondary-cta" href="#how-it-works">Explore How It Works</a>
            </div>
            <div class="trust-row">
              <span class="trust-item">◷ 5-Minute Mock Interviews</span>
              <span class="trust-divider"></span>
              <span class="trust-item">✦ AI-Powered Feedback</span>
              <span class="trust-divider"></span>
              <span class="trust-item">↗ Personalized Career Insights</span>
            </div>
          </div>
          <div class="mockup-shell" aria-label="AI Interviewer product preview">
            <div class="mockup-top"><span class="mockup-dot"></span><span class="mockup-dot"></span><span class="mockup-dot"></span></div>
            <div class="mockup-grid">
              <div class="video-panel">
                <div class="panel-head"><span class="live-label">LIVE INTERVIEW</span><span class="duration">05:00</span></div>
                <div class="role-name">Python Developer</div>
                <div class="avatar-stage"><div class="avatar-circle">
                  <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5M8 22h8"/></svg>
                </div></div>
                <div class="ready-line">AI Interviewer Ready</div>
              </div>
              <div>
                <div class="mini-card"><div class="mini-card-title">AI Interviewer</div><div class="ready-line" style="text-align:left">Ready to begin</div></div>
                <div class="mini-card">
                  <div class="mini-card-title">Resume Analyzed</div>
                  <div class="skill-tags"><span class="skill-tag">Python</span><span class="skill-tag">SQL</span><span class="skill-tag">Problem Solving</span></div>
                </div>
                <div class="mini-card">
                  <div class="mini-card-title">Performance Score</div>
                  <div class="score-line"><div class="score-number">85 <span>/ 100</span></div></div>
                  <div class="progress"><div></div></div>
                  <div class="ready-line" style="text-align:left">Strong technical fundamentals</div>
                </div>
              </div>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


# Render the value strip and four-step process.
def show_value_and_process():
    st.markdown(
        """
        <section class="value-strip section" aria-labelledby="value-title">
          <h2 id="value-title">Everything you need to prepare with confidence.</h2>
          <div class="value-grid">
            <div class="value-item"><span class="blue-icon">▤</span>Resume-Based Questions</div>
            <div class="value-item"><span class="blue-icon">◉</span>Realistic AI Interviews</div>
            <div class="value-item"><span class="blue-icon">▥</span>Instant Performance Analysis</div>
            <div class="value-item"><span class="blue-icon">↗</span>Personalized Improvement Plan</div>
          </div>
        </section>
        <section class="section" id="how-it-works">
          <div class="section-heading"><h2>From Resume to Interview Ready.</h2><p>A simple, structured process that helps you understand your strengths and improve your interview performance.</p></div>
          <div class="process-grid">
            <article class="process-card"><span class="step-number">STEP 01</span><div class="process-icon">▧</div><h3>Upload Your Resume</h3><p>Start by entering your name and target job role. Upload your resume in PDF format so the AI can understand your background, skills, and experience.</p></article>
            <article class="process-card"><span class="step-number">STEP 02</span><div class="process-icon">◫</div><h3>Choose Your Interview Mode</h3><p>Choose how you want to practice. Experience a video interview or answer questions through an interactive text-based interview.</p></article>
            <article class="process-card"><span class="step-number">STEP 03</span><div class="process-icon">⌁</div><h3>Interview with AI</h3><p>Participate in a focused 5-minute interview. Answer role-specific questions and demonstrate your knowledge, communication, and problem-solving abilities.</p></article>
            <article class="process-card"><span class="step-number">STEP 04</span><div class="process-icon">▥</div><h3>Get Your AI Scorecard</h3><p>Receive an overall performance score, detailed answer-by-answer feedback, missing skill insights, and a personalized project recommendation.</p></article>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


# Render the six-feature grid.
def show_features():
    st.markdown(
        """
        <section class="section feature-section" id="features">
          <div class="section-heading"><h2>More Than Just a Mock Interview.</h2><p>An intelligent interview preparation experience designed to help you improve with every attempt.</p></div>
          <div class="feature-grid">
            <article class="feature-card"><div class="feature-icon">▤</div><h3>Resume Intelligence</h3><p>AI analyzes your uploaded resume to understand your skills, experience, projects, and technical background.</p></article>
            <article class="feature-card"><div class="feature-icon">◎</div><h3>Role-Based Questions</h3><p>Interview questions are tailored to your selected job role and resume context.</p></article>
            <article class="feature-card"><div class="feature-icon">◫</div><h3>Two Interview Experiences</h3><p>Practice through a video-based interview or a convenient text-based interview.</p></article>
            <article class="feature-card"><div class="feature-icon">◆</div><h3>AI-Powered Evaluation</h3><p>Receive an overall performance score and personalized insights into your interview responses.</p></article>
            <article class="feature-card"><div class="feature-icon">≡</div><h3>Answer-by-Answer Feedback</h3><p>Understand what you answered well, where you struggled, and how you can improve each response.</p></article>
            <article class="feature-card"><div class="feature-icon">↗</div><h3>Personalized Project Recommendation</h3><p>Discover missing skills and receive one practical project recommendation to strengthen your portfolio.</p></article>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


# Render the scorecard preview and accompanying benefits.
def show_scorecard_preview():
    st.markdown(
        """
        <section class="section">
          <div class="section-heading"><h2>Know Where You Stand. Understand What to Improve.</h2><p>Your interview does not end with a score. It ends with a clear direction for improvement.</p></div>
          <div class="score-layout">
            <div class="score-dashboard">
              <div class="dashboard-main">
                <div class="overall-card"><span class="step-number">OVERALL SCORE</span><strong>85</strong><span class="duration">/ 100</span></div>
                <div class="breakdown-card">
                  <div class="metric-row"><div class="metric-label"><span>Technical Knowledge</span><strong>88%</strong></div><div class="progress"><div style="width:88%"></div></div></div>
                  <div class="metric-row"><div class="metric-label"><span>Communication</span><strong>82%</strong></div><div class="progress"><div style="width:82%"></div></div></div>
                  <div class="metric-row"><div class="metric-label"><span>Problem Solving</span><strong>85%</strong></div><div class="progress"><div style="width:85%"></div></div></div>
                </div>
              </div>
              <div class="answer-card"><strong>Question</strong><p>"Explain the difference between a list and a tuple in Python."</p><strong>Feedback</strong><p>Your explanation was conceptually correct. Improve your answer by explaining mutability and providing a practical example.</p></div>
              <div class="insights-row">
                <div class="insight-card"><h4>Skills to Strengthen</h4><ul><li>Advanced Python</li><li>REST API Development</li><li>Database Optimization</li></ul></div>
                <div class="insight-card project-box"><h4>Your Next Recommended Project</h4><p>Build a Job Application Tracker using Python, FastAPI, and a database.</p></div>
              </div>
            </div>
            <div class="explanation">
              <div class="eyebrow">PERSONALIZED AI INSIGHTS</div>
              <h2>Feedback that actually moves you forward.</h2>
              <p>Instead of simply telling you whether you performed well or poorly, AI Interviewer helps you understand the reasons behind your performance.</p>
              <div class="benefit"><span class="benefit-number">01</span><div><h3>Understand Every Answer</h3><p>Get actionable feedback instead of vague suggestions.</p></div></div>
              <div class="benefit"><span class="benefit-number">02</span><div><h3>Identify Missing Skills</h3><p>Discover the skills your target job role expects but your resume may not demonstrate.</p></div></div>
              <div class="benefit"><span class="benefit-number">03</span><div><h3>Know What to Build Next</h3><p>Get one project recommendation that helps you turn skill gaps into practical experience.</p></div></div>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


# Render the comparison and final CTA.
def show_comparison_cta_faq_and_footer():
    st.markdown(
        """
        <section class="section" id="why">
          <div class="section-heading"><h2>Practice With Purpose. Improve With Clarity.</h2></div>
          <div class="comparison-grid">
            <article class="comparison-card"><h3>Traditional Preparation</h3><ul><li>× <span>Generic interview questions.</span></li><li>× <span>Limited personalized feedback.</span></li><li>× <span>Difficult to identify skill gaps.</span></li><li>× <span>Unclear next steps.</span></li><li>× <span>Feedback may depend on availability of mentors.</span></li></ul></article>
            <article class="comparison-card ai"><h3>AI Interviewer</h3><ul><li>✓ <span>Resume-informed interview preparation.</span></li><li>✓ <span>Personalized answer-level feedback.</span></li><li>✓ <span>Job-role-related skill gap insights.</span></li><li>✓ <span>One practical project recommendation.</span></li><li>✓ <span>Structured performance scorecard.</span></li></ul></article>
          </div>
        </section>
        <section class="final-cta">
          <h2>Your Next Opportunity Starts With Preparation.</h2>
          <p>Take five minutes to understand your interview readiness. Practice, receive feedback, and take your next step toward your career goals.</p>
          <a class="primary-cta" href="?view=dashboard">Start Your AI Interview →</a>
          <span style="display:inline-block;width:8px"></span>
          <a class="secondary-cta" href="?view=demo">Try Demo</a>
          <span class="support">5 minutes. Personalized insights. A clearer path forward.</span>
        </section>
        """,
        unsafe_allow_html=True,
    )


# Render accessible FAQ accordions using Streamlit expanders.
def show_faq():
    st.markdown('<section class="section faq-section" id="faq"><div class="section-heading"><h2>Frequently Asked Questions</h2></div></section>', unsafe_allow_html=True)
    faq_items = [
        ("What is AI Interviewer?", "AI Interviewer is an AI-powered mock interview platform that helps students practice job interviews and receive personalized performance feedback."),
        ("How long does an interview take?", "Each mock interview is designed to take approximately five minutes."),
        ("Can I choose between video and text interviews?", "Yes. You can choose either a video-based interview or a text-based interview."),
        ("Do I need to upload my resume?", "Yes. Uploading your resume allows the AI to understand your background and tailor the interview experience to your selected job role."),
        ("What will I receive after completing an interview?", "You will receive an overall score, feedback for every answer, identified skill gaps, and one personalized project recommendation."),
        ("Is this a real job interview?", "No. AI Interviewer is a practice platform designed to help you prepare for actual job interviews."),
    ]
    for question, answer in faq_items:
        with st.expander(question):
            st.write(answer)


# Render the complete premium footer.
def show_footer():
    st.markdown(
        """
        <footer class="landing-footer">
          <div class="footer-grid">
            <div><a class="brand" href="#home"><span class="brand-mark">◎</span><span>AI Interviewer</span></a><p>Helping students practice smarter, understand their strengths, and prepare confidently for their next interview.</p></div>
            <div class="footer-col"><h4>Product</h4><a href="#home">Home</a><a href="#how-it-works">How It Works</a><a href="#features">Features</a><a href="#faq">FAQ</a></div>
            <div class="footer-col"><h4>Get Started</h4><a href="?view=dashboard">Start Interview</a><a href="?view=dashboard">Go to Dashboard</a><a href="?view=demo">Try Demo</a></div>
          </div>
          <div class="footer-bottom"><span>© 2026 AI Interviewer. All rights reserved.</span><span>Built to help students become interview ready.</span></div>
        </footer>
        """,
        unsafe_allow_html=True,
    )


# Combine isolated sections into the landing page.
def show_landing_page():
    landing_styles()
    show_header_and_hero()
    show_value_and_process()
    show_features()
    show_scorecard_preview()
    show_comparison_cta_faq_and_footer()
    show_faq()
    show_footer()
