import streamlit as st

st.set_page_config(
    page_title="SERVIO — Home Services Platform",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #f0f4ff; }
[data-testid="stSidebar"] { background: #0b1120 !important; }
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
[data-testid="stSidebar"] .stRadio label { padding: 8px 12px; border-radius: 8px; cursor: pointer; }
#MainMenu { visibility: hidden; } footer { visibility: hidden; } header { visibility: hidden; }
.card { background: white; border-radius: 16px; padding: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 16px; border: 1px solid #e8f0fe; }
.card-dark { background: #0d1628; border-radius: 16px; padding: 24px; margin-bottom: 16px; border: 1px solid #1e2d45; }
.hero { background: linear-gradient(135deg, #0b1120 0%, #0f2257 50%, #0891b2 100%); border-radius: 20px; padding: 48px 40px; color: white; margin-bottom: 24px; }
.hero h1 { font-size: 2.4rem; font-weight: 900; margin: 12px 0; line-height: 1.2; }
.hero p { color: #94a3b8; font-size: 1rem; margin: 0; }
.trust-score { background: linear-gradient(135deg, #1d6fe8, #06b6d4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 3rem; font-weight: 900; line-height: 1; }
.badge { display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px; border-radius: 999px; font-size: 0.78rem; font-weight: 600; }
.badge-blue   { background:#eff6ff; color:#1d6fe8; border:1px solid #bfdbfe; }
.badge-cyan   { background:#ecfeff; color:#0891b2; border:1px solid #a5f3fc; }
.badge-amber  { background:#fffbeb; color:#d97706; border:1px solid #fde68a; }
.badge-indigo { background:#eef2ff; color:#4f46e5; border:1px solid #c7d2fe; }
.badge-green  { background:#f0fdf4; color:#15803d; border:1px solid #bbf7d0; }
.progress-wrap { background:#e2e8f0; border-radius:999px; height:8px; overflow:hidden; margin-top:4px; }
.progress-fill { height:100%; border-radius:999px; }
.step-bar { display:flex; align-items:center; gap:8px; margin-bottom:24px; }
.step-dot { width:28px; height:28px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:0.75rem; font-weight:700; flex-shrink:0; }
.step-line { flex:1; height:2px; border-radius:2px; }
.section-title { font-size:1.3rem; font-weight:800; color:#1e293b; margin:0 0 16px 0; }
.logo-row { display:flex; align-items:center; gap:12px; margin-bottom:32px; }
.logo-text { font-size:1.4rem; font-weight:900; letter-spacing:0.08em; background:linear-gradient(90deg,#60a5fa,#06b6d4); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.review-card { padding:16px 0; border-bottom:1px solid #f1f5f9; }
.review-card:last-child { border-bottom:none; }
</style>
""", unsafe_allow_html=True)

# ── Session state
if "page" not in st.session_state:
    st.session_state.page = "Home"
if "payment_method" not in st.session_state:
    st.session_state.payment_method = "EasyPaisa"
if "search_query" not in st.session_state:
    st.session_state.search_query = ""
if "search_location" not in st.session_state:
    st.session_state.search_location = ""
if "search_active" not in st.session_state:
    st.session_state.search_active = False

# ── Sidebar
with st.sidebar:
    st.markdown('<div class="logo-row"><span class="logo-text">SERVIO</span></div><p style="color:#475569;font-size:0.8rem;margin:-20px 0 24px 0;">Home Services Platform</p>', unsafe_allow_html=True)
    pages = ["🏠  Home", "🛡️  Provider Passport", "📅  Booking & Payment", "📊  Admin Dashboard"]
    choice = st.radio("Navigate", pages, index=pages.index(
        "🏠  Home" if st.session_state.page == "Home" else
        "🛡️  Provider Passport" if st.session_state.page == "Provider" else
        "📅  Booking & Payment" if st.session_state.page == "Booking" else
        "📊  Admin Dashboard"
    ), label_visibility="collapsed")
    st.session_state.page = (
        "Home" if "Home" in choice else
        "Provider" if "Passport" in choice else
        "Booking" if "Booking" in choice else "Admin"
    )
    st.markdown("---")
    st.markdown("<p style='color:#334155;font-size:0.75rem;'>📍 Islamabad, G-11</p>", unsafe_allow_html=True)
    st.markdown("<p style='color:#334155;font-size:0.75rem;'>👤 Logged in as Fatima</p>", unsafe_allow_html=True)


# ════════════════════════════════════
# PAGE 1 — HOME
# ════════════════════════════════════
if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="badge badge-cyan" style="margin-bottom:12px;">🛡️ Pakistan's Most Trusted Home Services</div>
        <h1>Find Verified Home Services</h1>
        <p>Every provider CNIC-verified with a dynamic trust score. Your safety, guaranteed.</p>
        <div style="display:flex;gap:32px;margin-top:20px;">
            <span style="color:#06b6d4;font-weight:700;">1,273 <span style="color:#94a3b8;font-weight:400;font-size:0.85rem;">Verified Providers</span></span>
            <span style="color:#06b6d4;font-weight:700;">98% <span style="color:#94a3b8;font-weight:400;font-size:0.85rem;">Trust Rate</span></span>
            <span style="color:#06b6d4;font-weight:700;">24/7 <span style="color:#94a3b8;font-weight:400;font-size:0.85rem;">Emergency Cover</span></span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_s1, col_s2, col_s3 = st.columns([3, 2, 1])
    with col_s1:
        query = st.text_input("", placeholder="🔍  Search services (housekeeping, electrician…)",
                              label_visibility="collapsed", key="search_query_input",
                              value=st.session_state.search_query)
    with col_s2:
        location = st.text_input("", placeholder="📍  G-11, Islamabad",
                                 label_visibility="collapsed", key="search_location_input",
                                 value=st.session_state.search_location)
    with col_s3:
        if st.button("Search", use_container_width=True, type="primary"):
            st.session_state.search_query = query
            st.session_state.search_location = location
            st.session_state.search_active = True
            st.rerun()

    st.markdown("""
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 28px 0;">
        <span class="badge badge-blue">✅ CNIC Verified</span>
        <span class="badge badge-cyan">🛡️ Trust Scored</span>
        <span class="badge badge-amber">⚡ Emergency Cover</span>
        <span class="badge badge-indigo">📈 Live Analytics</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p class="section-title">Service Categories</p>', unsafe_allow_html=True)
    cats = [
        ("🧹","Housekeeping",142,False), ("👶","Babysitting",87,True),
        ("👴","Elderly Care",63,True),   ("📚","Home Tutoring",211,False),
        ("🚗","Driver-on-Demand",178,False), ("🍳","Food Prep",95,False),
        ("💆","Beauty & Wellness",134,False), ("🔌","Electrical",156,False),
        ("🔧","Appliance Repair",119,False), ("🚙","Car Wash",88,False),
    ]
    cols = st.columns(5)
    for i, (icon, name, count, ht) in enumerate(cats):
        with cols[i % 5]:
            trust_tag = "<br><span class='badge badge-blue' style='font-size:0.65rem;'>🛡️ High Trust</span>" if ht else ""
            st.markdown(f"""
            <div class="card" style="text-align:center;padding:16px;min-height:120px;">
                <div style="font-size:2rem;margin-bottom:6px;">{icon}</div>
                <div style="font-size:0.82rem;font-weight:600;color:#1e293b;">{name}</div>
                <div style="font-size:0.72rem;color:#94a3b8;">{count} providers</div>
                {trust_tag}
            </div>""", unsafe_allow_html=True)

    all_providers = [
        ("⚡","Zafar Ahmed","Electrical & Plumbing",94,4.9,312,"Top Rated"),
        ("🧹","Sana Malik","Housekeeping",88,4.8,207,"CNIC Verified"),
        ("📚","Ali Raza","Home Tutoring",91,4.9,145,"Certified"),
        ("👶","Nadia Bibi","Babysitting",90,4.9,98,"High Trust"),
        ("🍳","Rashida Khan","Food Prep",85,4.7,176,"CNIC Verified"),
        ("🔧","Imran Shah","Appliance Repair",87,4.8,203,"Top Rated"),
        ("💆","Ayesha Tariq","Beauty & Wellness",92,4.9,134,"Certified"),
        ("🚗","Sajid Mehmood","Driver-on-Demand",83,4.6,289,"CNIC Verified"),
        ("👴","Rukhsana Bano","Elderly Care",93,5.0,61,"High Trust"),
        ("🚙","Faisal Iqbal","Car Wash",79,4.5,312,"CNIC Verified"),
    ]

    q = st.session_state.search_query.lower().strip()
    if st.session_state.search_active and q:
        providers = [p for p in all_providers if q in p[1].lower() or q in p[2].lower()]
        loc = st.session_state.search_location or "your area"
        if providers:
            st.success(f"Found **{len(providers)} provider(s)** matching \"**{st.session_state.search_query}**\" in {loc}")
        else:
            st.warning(f"No providers found for \"**{st.session_state.search_query}**\". Showing all providers instead.")
            providers = all_providers[:3]
        section_title = "Search Results"
    else:
        providers = all_providers[:3]
        section_title = "Top Rated Near You"

    st.markdown(f'<p class="section-title" style="margin-top:8px;">{section_title}</p>', unsafe_allow_html=True)
    cols2 = st.columns(3)
    for i, (icon, name, svc, trust, rating, jobs, badge) in enumerate(providers):
        with cols2[i % 3]:
            st.markdown(f"""
            <div class="card">
                <div style="display:flex;align-items:center;gap:12px;margin-bottom:12px;">
                    <div style="width:48px;height:48px;border-radius:12px;background:linear-gradient(135deg,#eff6ff,#dbeafe);
                        display:flex;align-items:center;justify-content:center;font-size:1.5rem;border:1px solid #bfdbfe;">{icon}</div>
                    <div>
                        <div style="font-weight:700;color:#1e293b;">{name}</div>
                        <div style="font-size:0.78rem;color:#64748b;">{svc}</div>
                    </div>
                    <span class="badge badge-blue" style="margin-left:auto;">{badge}</span>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.78rem;color:#64748b;margin-bottom:4px;">
                    <span>Trust Score</span><span style="font-weight:700;color:#1447c0;">{trust}/100</span>
                </div>
                <div class="progress-wrap">
                    <div class="progress-fill" style="width:{trust}%;background:linear-gradient(90deg,#1d6fe8,#06b6d4);"></div>
                </div>
                <div style="margin-top:10px;font-size:0.82rem;">⭐ {rating} <span style="color:#94a3b8;">({jobs} jobs)</span></div>
            </div>""", unsafe_allow_html=True)

    _, col_btn, _ = st.columns([1,2,1])
    with col_btn:
        if st.button("View Zafar Ahmed's Trust Passport →", use_container_width=True, type="primary"):
            st.session_state.page = "Provider"
            st.rerun()

    st.markdown("""
    <div style="background:linear-gradient(135deg,#0b1120,#0f2257,#0891b2);border-radius:20px;padding:32px 40px;margin-top:16px;">
        <div class="badge badge-cyan" style="margin-bottom:10px;">💰 Save up to 30%</div>
        <h3 style="color:white;margin:0 0 6px 0;font-weight:800;">Household Service Bundles</h3>
        <p style="color:#94a3b8;margin:0;font-size:0.88rem;">Monthly plans for recurring cleaning, cooking & maintenance</p>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════
# PAGE 2 — PROVIDER TRUST PASSPORT
# ════════════════════════════════════
elif st.session_state.page == "Provider":

    st.markdown('<p style="font-size:0.85rem;color:#94a3b8;margin-bottom:20px;">SERVIO › <span style="color:#64748b;">Electrical & Plumbing</span> › <strong style="color:#1e293b;">Zafar Ahmed</strong></p>', unsafe_allow_html=True)

    col_main, col_side = st.columns([2, 1])

    with col_main:
        st.markdown("""
        <div class="card" style="border-top:3px solid #1d6fe8;">
            <div style="display:flex;align-items:flex-start;gap:20px;">
                <div style="width:80px;height:80px;border-radius:16px;background:linear-gradient(135deg,#1d6fe8,#06b6d4);
                    display:flex;align-items:center;justify-content:center;font-size:2.5rem;">⚡</div>
                <div style="flex:1;">
                    <div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">
                        <span style="font-size:1.3rem;font-weight:800;color:#1e293b;">Zafar Ahmed</span>
                        <span style="color:#1d6fe8;">✅</span>
                    </div>
                    <div style="color:#64748b;font-size:0.88rem;margin-bottom:6px;">Electrician & Plumber · 11 years experience</div>
                    <div style="color:#64748b;font-size:0.85rem;margin-bottom:10px;">📍 Lahore · Serves G-6, G-9, G-11, F-8</div>
                    <div style="display:flex;gap:20px;font-size:0.85rem;">
                        <span>⭐ <strong>4.9</strong> <span style="color:#94a3b8;">(312 reviews)</span></span>
                        <span>💼 <span style="color:#475569;">312 jobs</span></span>
                        <span>⏱️ <span style="color:#475569;">~12 min response</span></span>
                    </div>
                </div>
                <div style="text-align:right;">
                    <div class="trust-score">94</div>
                    <div style="font-size:0.78rem;color:#64748b;">Trust Score</div>
                    <span class="badge badge-blue" style="margin-top:6px;">Excellent</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:20px;">
                <div style="width:28px;height:28px;border-radius:8px;background:linear-gradient(135deg,#1d6fe8,#06b6d4);
                    display:flex;align-items:center;justify-content:center;font-size:0.75rem;color:white;">🛡</div>
                <span style="font-size:1rem;font-weight:800;color:#1e293b;">Trust Passport</span>
                <span class="badge badge-cyan" style="margin-left:auto;">CNIC: ●●●●●-●●●●●●●-●</span>
            </div>
        """, unsafe_allow_html=True)

        for label, score, weight, color in [
            ("Identity Verification", 30, 30, "#1d6fe8"),
            ("User Ratings",          23, 25, "#06b6d4"),
            ("Completion Rate",       19, 20, "#6366f1"),
            ("Complaint Record",      13, 15, "#f59e0b"),
            ("Response Time",          9, 10, "#10b981"),
        ]:
            pct = int(score / weight * 100)
            st.markdown(f"""
            <div style="margin-bottom:14px;">
                <div style="display:flex;justify-content:space-between;font-size:0.82rem;margin-bottom:4px;">
                    <span style="color:#475569;font-weight:500;">{label}</span>
                    <span style="font-weight:700;color:{color};">{score}/{weight}</span>
                </div>
                <div class="progress-wrap"><div class="progress-fill" style="width:{pct}%;background:{color};"></div></div>
            </div>""", unsafe_allow_html=True)

        st.markdown("""
            <div style="background:linear-gradient(135deg,#eff6ff,#ecfeff);border-radius:12px;padding:16px;display:flex;gap:16px;align-items:center;margin-top:8px;">
                <svg width="64" height="64" viewBox="0 0 64 64">
                    <circle cx="32" cy="32" r="28" fill="none" stroke="#dbeafe" stroke-width="6"/>
                    <circle cx="32" cy="32" r="28" fill="none" stroke="#1d6fe8" stroke-width="6"
                        stroke-dasharray="165 176" stroke-linecap="round" transform="rotate(-90 32 32)"/>
                    <text x="32" y="37" text-anchor="middle" font-size="13" font-weight="900" fill="#1447c0">94</text>
                </svg>
                <div>
                    <div style="font-weight:700;color:#1e293b;">Composite Trust Score</div>
                    <div style="color:#64748b;font-size:0.8rem;">Multi-signal dynamic evaluation</div>
                    <div style="color:#10b981;font-size:0.8rem;font-weight:600;margin-top:4px;">📈 +3 points this month</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <p class="section-title">Recent Reviews</p>
            <div class="review-card">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
                    <span style="font-weight:600;color:#1e293b;">Fatima K.</span>
                    <span>⭐⭐⭐⭐⭐ <span style="color:#94a3b8;font-size:0.75rem;">2 days ago</span></span>
                </div>
                <p style="color:#475569;font-size:0.85rem;margin:0;">Zafar was punctual, professional and fixed our wiring issue in under an hour. Highly recommend!</p>
            </div>
            <div class="review-card">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
                    <span style="font-weight:600;color:#1e293b;">Usman M.</span>
                    <span>⭐⭐⭐⭐⭐ <span style="color:#94a3b8;font-size:0.75rem;">1 week ago</span></span>
                </div>
                <p style="color:#475569;font-size:0.85rem;margin:0;">Excellent work on bathroom plumbing. The CNIC verification gave real peace of mind.</p>
            </div>
            <div class="review-card">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
                    <span style="font-weight:600;color:#1e293b;">Sara A.</span>
                    <span>⭐⭐⭐⭐ <span style="color:#94a3b8;font-size:0.75rem;">2 weeks ago</span></span>
                </div>
                <p style="color:#475569;font-size:0.85rem;margin:0;">Good service overall. Arrived slightly late but communicated ahead. Quality of work top-notch.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_side:
        st.markdown("""
        <div class="card" style="border-top:3px solid #06b6d4;text-align:center;">
            <div style="font-size:2rem;font-weight:900;color:#1e293b;">PKR 1,500</div>
            <div style="color:#94a3b8;font-size:0.8rem;margin-bottom:16px;">Starting rate / visit</div>
        </div>""", unsafe_allow_html=True)
        if st.button("📅 Book Now", use_container_width=True, type="primary"):
            st.session_state.page = "Booking"
            st.rerun()
        st.button("💬 Message Provider", use_container_width=True)
        st.caption("Free cancellation up to 2 hours before")

        st.markdown("""
        <div class="card" style="margin-top:12px;">
            <p style="font-weight:700;color:#1e293b;margin-bottom:12px;">Micro-Certifications</p>
            <div style="display:flex;flex-direction:column;gap:8px;">
                <div style="background:#fffbeb;border:1px solid #fde68a;border-radius:10px;padding:10px;display:flex;gap:10px;">
                    <span style="font-size:1.2rem;">⚡</span>
                    <div><div style="font-size:0.8rem;font-weight:600;color:#d97706;">Electrical Safety Certified</div><div style="font-size:0.72rem;color:#92400e;">Jan 2025</div></div>
                </div>
                <div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:10px;display:flex;gap:10px;">
                    <span style="font-size:1.2rem;">🏆</span>
                    <div><div style="font-size:0.8rem;font-weight:600;color:#1d6fe8;">Top Performer Q1 2025</div><div style="font-size:0.72rem;color:#1e40af;">Mar 2025</div></div>
                </div>
                <div style="background:#ecfeff;border:1px solid #a5f3fc;border-radius:10px;padding:10px;display:flex;gap:10px;">
                    <span style="font-size:1.2rem;">🔒</span>
                    <div><div style="font-size:0.8rem;font-weight:600;color:#0891b2;">CNIC Verified</div><div style="font-size:0.72rem;color:#164e63;">Oct 2024</div></div>
                </div>
                <div style="background:#eef2ff;border:1px solid #c7d2fe;border-radius:10px;padding:10px;display:flex;gap:10px;">
                    <span style="font-size:1.2rem;">⭐</span>
                    <div><div style="font-size:0.8rem;font-weight:600;color:#4f46e5;">300+ Completed Jobs</div><div style="font-size:0.72rem;color:#3730a3;">Feb 2025</div></div>
                </div>
            </div>
        </div>
        <div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;padding:14px;">
            <div style="font-weight:600;font-size:0.82rem;color:#1447c0;margin-bottom:6px;">✅ Trust Requirement Met</div>
            <p style="font-size:0.78rem;color:#1d4ed8;margin:0;">Score (94) exceeds minimum (70) for Electrical & Plumbing.</p>
        </div>
        """, unsafe_allow_html=True)


# ════════════════════════════════════
# PAGE 3 — BOOKING & PAYMENT
# ════════════════════════════════════
elif st.session_state.page == "Booking":

    st.markdown("<h2 style='color:#1e293b;font-weight:800;'>Complete Your Booking</h2>", unsafe_allow_html=True)
    st.markdown("""
    <div class="step-bar" style="margin-bottom:28px;">
        <div class="step-dot" style="background:linear-gradient(135deg,#1d6fe8,#06b6d4);color:white;">✓</div>
        <span style="font-size:0.82rem;font-weight:600;color:#1447c0;">Service Details</span>
        <div class="step-line" style="background:#1d6fe8;"></div>
        <div class="step-dot" style="background:linear-gradient(135deg,#1d6fe8,#06b6d4);color:white;">✓</div>
        <span style="font-size:0.82rem;font-weight:600;color:#1447c0;">Schedule</span>
        <div class="step-line" style="background:#e2e8f0;"></div>
        <div class="step-dot" style="border:2px solid #1d6fe8;color:#1d6fe8;background:#eff6ff;">3</div>
        <span style="font-size:0.82rem;font-weight:600;color:#1d6fe8;">Payment</span>
        <div class="step-line" style="background:#e2e8f0;"></div>
        <div class="step-dot" style="background:#f1f5f9;color:#94a3b8;">4</div>
        <span style="font-size:0.82rem;color:#94a3b8;">Confirmed</span>
    </div>
    """, unsafe_allow_html=True)

    col_main, col_side = st.columns([2, 1])

    with col_main:
        st.markdown("""
        <div class="card" style="border-top:3px solid #1d6fe8;">
            <p class="section-title">Booking Summary</p>
            <div style="display:flex;align-items:center;gap:16px;background:#f0f4ff;border-radius:12px;padding:16px;margin-bottom:16px;">
                <div style="width:48px;height:48px;border-radius:12px;background:linear-gradient(135deg,#eff6ff,#ecfeff);
                    display:flex;align-items:center;justify-content:center;font-size:1.5rem;border:1px solid #bfdbfe;">⚡</div>
                <div style="flex:1;">
                    <div style="font-weight:600;color:#1e293b;">Electrical & Plumbing</div>
                    <div style="font-size:0.8rem;color:#64748b;">Zafar Ahmed · CNIC Verified ✅</div>
                    <div style="font-size:0.78rem;color:#1d6fe8;font-weight:500;margin-top:4px;">🛡️ Trust Score: 94/100</div>
                </div>
                <div style="text-align:right;">
                    <div style="font-weight:800;font-size:1.1rem;color:#1e293b;">PKR 1,500</div>
                    <div style="font-size:0.75rem;color:#94a3b8;">Base rate</div>
                </div>
            </div>
            <table style="width:100%;font-size:0.88rem;color:#475569;">
                <tr><td style="padding:6px 0;">📅 Date & Time</td><td style="text-align:right;font-weight:600;color:#1e293b;">Sat, 10 May · 10:00 AM</td></tr>
                <tr><td style="padding:6px 0;">⏱️ Duration</td><td style="text-align:right;font-weight:600;color:#1e293b;">2 hours (estimated)</td></tr>
                <tr><td style="padding:6px 0;">📍 Address</td><td style="text-align:right;font-weight:600;color:#1e293b;">House 14, St 3, G-11/2</td></tr>
                <tr><td style="padding:6px 0;">Platform Fee</td><td style="text-align:right;font-weight:600;color:#1e293b;">PKR 150</td></tr>
                <tr style="border-top:1px solid #eff6ff;">
                    <td style="padding:10px 0;font-weight:800;color:#1e293b;font-size:1rem;">Total</td>
                    <td style="text-align:right;font-weight:900;color:#1d6fe8;font-size:1.1rem;">PKR 1,650</td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<p class="section-title">Payment Method</p>', unsafe_allow_html=True)
        pm = st.radio("", ["EasyPaisa", "JazzCash", "Bank Card"],
                      index=["EasyPaisa","JazzCash","Bank Card"].index(st.session_state.payment_method),
                      horizontal=True, label_visibility="collapsed")
        st.session_state.payment_method = pm

        if pm == "EasyPaisa":
            st.markdown("""
            <div style="background:#f0fdf4;border:1px solid #86efac;border-radius:14px;padding:20px;margin:12px 0;">
                <div style="font-weight:700;color:#15803d;margin-bottom:14px;">📱 EasyPaisa Reference Code</div>
                <div style="background:white;border:1px solid #86efac;border-radius:10px;padding:14px 18px;margin-bottom:14px;">
                    <code style="font-size:1.4rem;font-weight:900;letter-spacing:0.1em;color:#15803d;">SRV-2025-84927</code>
                </div>
                <div style="font-size:0.84rem;color:#15803d;display:flex;flex-direction:column;gap:8px;">
                    <div>① Open EasyPaisa app or dial <strong>*786#</strong></div>
                    <div>② Select <strong>"Bill Payment" → "SERVIO"</strong></div>
                    <div>③ Enter reference code: <strong>SRV-2025-84927</strong></div>
                    <div>④ Confirm payment of <strong>PKR 1,650</strong></div>
                </div>
            </div>
            <div style="background:#fffbeb;border:1px solid #fcd34d;border-radius:10px;padding:12px 16px;font-size:0.82rem;color:#b45309;">
                ⏰ Reference code expires in <strong>15:00</strong> minutes
            </div>
            """, unsafe_allow_html=True)
        elif pm == "JazzCash":
            st.markdown("""
            <div style="background:#fdf4ff;border:1px solid #e879f9;border-radius:14px;padding:20px;margin:12px 0;">
                <div style="font-weight:700;color:#9333ea;margin-bottom:8px;">💜 JazzCash Payment</div>
                <p style="color:#7c3aed;font-size:0.88rem;">Dial <strong>*786*2#</strong> or JazzCash app → Send Money → <strong>0300-1234567</strong> (SERVIO Official). Reference: <strong>SRV-2025-84927</strong></p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown('<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:20px;margin:12px 0;"><div style="font-weight:700;color:#334155;margin-bottom:12px;">🏦 Bank Card Payment</div></div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1: st.text_input("Card Number", placeholder="•••• •••• •••• ••••")
            with c2: st.text_input("Cardholder Name")
            c3, c4 = st.columns(2)
            with c3: st.text_input("Expiry", placeholder="MM / YY")
            with c4: st.text_input("CVV", type="password")

        if st.button("🛡️  Confirm & Pay  PKR 1,650", use_container_width=True, type="primary"):
            st.success("✅ Booking confirmed! Reference: **SRV-2025-84927**. Zafar Ahmed arrives Sat 10 May at 10:00 AM.")
            st.balloons()

    with col_side:
        st.markdown("""
        <div style="background:linear-gradient(135deg,#0b1120,#0f2257,#0891b2);border-radius:16px;padding:20px;color:white;margin-bottom:12px;">
            <div style="font-weight:700;margin-bottom:8px;">🛡️ Payment Protected</div>
            <p style="color:#bfdbfe;font-size:0.82rem;margin:0;">Funds held securely until service is completed and you confirm satisfaction.</p>
        </div>
        <div class="card">
            <p style="font-weight:700;color:#1e293b;margin-bottom:8px;">⚡ Emergency Cover</p>
            <p style="font-size:0.82rem;color:#475569;">If Zafar cancels, a qualified replacement is matched within 30 minutes.</p>
        </div>
        <div class="card">
            <p style="font-weight:700;color:#1e293b;margin-bottom:10px;">Provider Details</p>
            <table style="width:100%;font-size:0.82rem;">
                <tr><td style="color:#64748b;padding:4px 0;">Name</td><td style="font-weight:600;text-align:right;">Zafar Ahmed</td></tr>
                <tr><td style="color:#64748b;padding:4px 0;">CNIC</td><td style="color:#15803d;font-weight:600;text-align:right;">✅ Verified</td></tr>
                <tr><td style="color:#64748b;padding:4px 0;">Trust Score</td><td style="color:#1d6fe8;font-weight:800;text-align:right;">94/100</td></tr>
                <tr><td style="color:#64748b;padding:4px 0;">Rating</td><td style="font-weight:600;text-align:right;">⭐ 4.9</td></tr>
            </table>
        </div>
        <div style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;padding:14px;">
            <div style="font-weight:700;font-size:0.82rem;color:#1447c0;margin-bottom:6px;">SERVIO Guarantee</div>
            <p style="font-size:0.78rem;color:#1d4ed8;margin:0;">100% refund if service is unsatisfactory after review.</p>
        </div>
        """, unsafe_allow_html=True)


# ════════════════════════════════════
# PAGE 4 — ADMIN DASHBOARD
# ════════════════════════════════════
elif st.session_state.page == "Admin":

    st.markdown("""
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:24px;">
        <div>
            <span style="font-size:1.5rem;font-weight:900;background:linear-gradient(90deg,#60a5fa,#06b6d4);
                -webkit-background-clip:text;-webkit-text-fill-color:transparent;">SERVIO</span>
            <span style="color:#475569;font-size:0.88rem;margin-left:8px;">Admin Dashboard</span>
        </div>
        <div style="color:#10b981;font-size:0.82rem;">● System Live</div>
    </div>
    """, unsafe_allow_html=True)

    kpis = [
        ("Active Users",    "14,832", "+8.2%",  "#60a5fa", "#1e3a5f"),
        ("Bookings Today",  "312",    "+12.4%", "#22d3ee", "#164e63"),
        ("Revenue (MTD)",   "PKR 4.2M","+18.7%","#fbbf24", "#78350f"),
        ("Open Complaints", "23",     "-5.1%",  "#fb7185", "#881337"),
    ]
    cols = st.columns(4)
    for i, (label, val, chg, accent, border) in enumerate(kpis):
        with cols[i]:
            color = "#10b981" if chg.startswith("+") else "#f43f5e"
            st.markdown(f"""
            <div style="background:#0d1628;border:1px solid {border};border-radius:16px;padding:20px;margin-bottom:16px;">
                <div style="color:{accent};font-size:0.78rem;font-weight:500;margin-bottom:8px;">{label}</div>
                <div style="color:white;font-size:1.8rem;font-weight:900;margin-bottom:4px;">{val}</div>
                <div style="color:{color};font-size:0.78rem;font-weight:600;">{chg} vs last week</div>
            </div>""", unsafe_allow_html=True)

    col_chart, col_trust = st.columns([2, 1])
    with col_chart:
        import pandas as pd
        df = pd.DataFrame({"Bookings": [65,82,74,91,88,112,97]},
                          index=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"])
        st.markdown('<div class="card-dark"><p style="color:white;font-weight:700;margin-bottom:2px;">Booking Volume — This Week</p><p style="color:#475569;font-size:0.78rem;margin-bottom:12px;">709 total bookings</p>', unsafe_allow_html=True)
        st.bar_chart(df, color="#1d6fe8", height=200)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_trust:
        st.markdown('<div class="card-dark"><p style="color:white;font-weight:700;margin-bottom:4px;">Trust Score Distribution</p><p style="color:#475569;font-size:0.78rem;margin-bottom:14px;">1,181 active providers</p>', unsafe_allow_html=True)
        for label, count, color in [("90–100 Excellent",312,"#1d6fe8"),("75–89 Good",487,"#06b6d4"),("60–74 Fair",298,"#f59e0b"),("<60 At Risk",84,"#f43f5e")]:
            pct = int(count/1181*100)
            st.markdown(f"""
            <div style="margin-bottom:12px;">
                <div style="display:flex;justify-content:space-between;font-size:0.78rem;margin-bottom:4px;">
                    <span style="color:#94a3b8;">{label}</span><span style="color:white;font-weight:700;">{count}</span>
                </div>
                <div style="background:#1e2d45;border-radius:999px;height:8px;overflow:hidden;">
                    <div style="height:100%;width:{pct}%;background:{color};border-radius:999px;"></div>
                </div>
            </div>""", unsafe_allow_html=True)
        st.markdown("""
            <div style="border-top:1px solid #1e2d45;padding-top:12px;margin-top:4px;">
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;"><span style="color:#475569;font-size:0.75rem;">Payment Success Rate</span><span style="color:#60a5fa;font-weight:700;font-size:0.78rem;">98.2%</span></div>
                <div style="display:flex;justify-content:space-between;margin-bottom:6px;"><span style="color:#475569;font-size:0.75rem;">Emergency Replacements</span><span style="color:#10b981;font-weight:700;font-size:0.78rem;">12 deployed</span></div>
                <div style="display:flex;justify-content:space-between;"><span style="color:#475569;font-size:0.75rem;">Avg Trust Score</span><span style="color:#06b6d4;font-weight:700;font-size:0.78rem;">81.4 / 100</span></div>
            </div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_table, col_feed = st.columns([2, 1])
    with col_table:
        import pandas as pd
        st.markdown('<div class="card-dark"><p style="color:white;font-weight:700;margin-bottom:12px;">Category Performance</p>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame({
            "Category":    ["Housekeeping","Babysitting","Electrical","Tutoring","Elderly Care"],
            "Bookings":    [342,156,228,189,112],
            "Revenue":     ["PKR 513K","PKR 312K","PKR 456K","PKR 283K","PKR 336K"],
            "Completion":  ["97%","99%","95%","96%","98%"],
            "Avg Trust":   [81,91,88,85,93],
        }), use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_feed:
        st.markdown('<div class="card-dark"><p style="color:white;font-weight:700;margin-bottom:14px;">Live Activity ●</p>', unsafe_allow_html=True)
        for text, time_, color in [
            ("New booking: Housekeeping · G-11",        "2 min ago",  "#1d6fe8"),
            ("Complaint filed: Late arrival · Babysit", "8 min ago",  "#f59e0b"),
            ("CNIC verified: Ayesha Khalid (Beauty)",   "14 min ago", "#10b981"),
            ("Emergency replacement: G-9 Driver",       "22 min ago", "#f43f5e"),
            ("Badge awarded: Electrical · Zafar A.",    "31 min ago", "#06b6d4"),
            ("Subscription renewed: F-7 Bundle",        "45 min ago", "#1d6fe8"),
        ]:
            st.markdown(f"""
            <div style="display:flex;gap:10px;margin-bottom:12px;">
                <div style="width:8px;height:8px;border-radius:50%;background:{color};flex-shrink:0;margin-top:5px;"></div>
                <div><p style="color:#cbd5e1;font-size:0.78rem;margin:0 0 2px 0;">{text}</p><span style="color:#334155;font-size:0.72rem;">{time_}</span></div>
            </div>""", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:#2d0a14;border:1px solid #7f1d1d;border-radius:10px;padding:12px;margin-top:8px;">
            <div style="color:#fb7185;font-weight:700;font-size:0.8rem;">⚠️ Complaint Alert</div>
            <div style="color:#64748b;font-size:0.75rem;margin-top:4px;">Babysitting · Requires review</div>
        </div></div>""", unsafe_allow_html=True)
