"""
Design System Preview — Phase 2
--------------------------------
A single page that shows every design token, component, and colour
combination in one place. Used for visual review only.
Remove or gate this page before production.
"""

import streamlit as st
from services.translation_service import t


def show():
    st.markdown("## Design System Preview")
    st.caption("Phase 2 — visual review only. Remove before production.")

    # ── Colour swatches ───────────────────────────────────────────────────────
    st.markdown("### Palette")

    swatches = [
        ("#0A3323", "Forest Green", "Primary actions, headings", "#F5F1E8"),
        ("#F5F1E8", "Warm Ivory",   "Page background",           "#0A3323"),
        ("#A7B89A", "Sage",         "Borders, dividers",         "#0D1B2A"),
        ("#0D1B2A", "Navy",         "Body text",                 "#F5F1E8"),
        ("#E07A5F", "Terracotta",   "Decorative only — no text", "#0D1B2A"),
        ("#EEF3EC", "Light Sage",   "Input fields, containers",  "#0A3323"),
    ]

    cols = st.columns(3)
    for i, (hex_val, name, role, text_col) in enumerate(swatches):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div style="
                    background:{hex_val};
                    color:{text_col};
                    border-radius:10px;
                    padding:1rem;
                    margin-bottom:0.75rem;
                    border:1px solid #A7B89A;
                    font-family:monospace;
                ">
                    <strong>{name}</strong><br>
                    {hex_val}<br>
                    <small>{role}</small>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Typography ────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Typography")
    st.markdown(
        """
        <h1>Heading 1 — 2rem bold (Forest Green on Ivory)</h1>
        <h2>Heading 2 — 1.5rem semibold</h2>
        <h3>Heading 3 — 1.2rem semibold (Navy)</h3>
        <p>Body paragraph — 1.125rem (18px), line-height 1.75. This text demonstrates how
        the base font looks for typical content. Devanagari: यह सामान्य पाठ का उदाहरण है।
        आपका राशन कार्ड आवेदन सफलतापूर्वक दर्ज हो गया।</p>
        <p class="text-muted">Muted helper text — 1rem (16px), darkened colour</p>
        """,
        unsafe_allow_html=True,
    )

    # ── Buttons ───────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Buttons")
    st.markdown(
        """
        <div style="max-width:360px;">
            <button class="btn-primary">Primary Button — Forest Green</button>
            <br><br>
            <button class="btn-secondary">Secondary Button — Outlined</button>
            <br><br>
            <button class="btn-ghost">Ghost / Link Button</button>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Language buttons ──────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Language Selection Buttons")
    st.markdown(
        """
        <div style="max-width:400px;">
            <button class="lang-btn">🇬🇧 &nbsp; English</button>
            <button class="lang-btn">🇮🇳 &nbsp; हिंदी (Hindi)</button>
            <button class="lang-btn">🇮🇳 &nbsp; भोजपुरी (Bhojpuri)</button>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Cards ─────────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Cards")
    st.markdown(
        """
        <div class="card">
            <div class="card-title">Standard Card Title</div>
            <p class="card-desc">This is the card body text. Forest Green title on white,
            Navy body on white — both AAA.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Service Cards (2-column grid)")
    service_items = [
        ("🍚", t("service_ration"),      t("service_ration_desc")),
        ("👴", t("service_pension"),     t("service_pension_desc")),
        ("🪪", t("service_aadhar"),      t("service_aadhar_desc")),
        ("🏥", t("service_health"),      t("service_health_desc")),
        ("🌾", t("service_agriculture"), t("service_agriculture_desc")),
        ("📢", t("service_complaint"),   t("service_complaint_desc")),
    ]

    grid_html = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;max-width:500px;">'
    for icon, title, desc in service_items:
        grid_html += f"""
        <div class="service-card">
            <div class="service-card-icon">{icon}</div>
            <div class="service-card-title">{title}</div>
            <p class="service-card-desc">{desc}</p>
        </div>"""
    grid_html += "</div>"
    st.markdown(grid_html, unsafe_allow_html=True)

    # ── Chat bubbles ──────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Chat Bubbles")
    st.markdown(
        """
        <div style="max-width:480px; padding:0.5rem 0;">
            <div class="chat-bubble-user">My ration card is not working. What do I do?</div>
            <div class="chat-bubble-assistant">
                I can help with that. Here are the steps to check your ration card status
                and raise a complaint if needed.
            </div>
            <div class="chat-bubble-user">मेरा राशन कार्ड काम नहीं कर रहा।</div>
            <div class="chat-bubble-assistant">मैं आपकी मदद कर सकता हूँ। पहले अपना कार्ड नंबर जाँचें।</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Disclaimer and soft prompt ────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Banners")
    st.markdown(
        """
        <div class="disclaimer">
            ⚠️ This is an AI assistant. It is not an official government service
            and cannot guarantee eligibility or outcomes.
        </div>
        <div class="soft-prompt">
            Sign in to save this conversation and access your history.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Navigation bar ────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Navigation Bar")
    st.markdown(
        """
        <div class="navbar">
            <div class="nav-item active">
                <span class="nav-item-icon">🏠</span>Home
            </div>
            <div class="nav-item">
                <span class="nav-item-icon">💬</span>Chat
            </div>
            <div class="nav-item">
                <span class="nav-item-icon">📋</span>History
            </div>
            <div class="nav-item">
                <span class="nav-item-icon">⚙️</span>Settings
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── 360px viewport simulation ─────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 360px viewport simulation")
    st.caption(
        "The box below is constrained to 360px and contains all interactive "
        "components. Check for horizontal overflow and Devanagari rendering."
    )
    st.markdown(
        """
        <div style="
            width: 360px;
            overflow-x: hidden;
            border: 2px dashed #A7B89A;
            border-radius: 12px;
            padding: 1rem;
            background: #F5F1E8;
        ">
            <h1>भाषा सेतु AI</h1>
            <p>अपनी भाषा चुनें — शुरू करने के लिए नीचे दबाएं।</p>
            <button class="lang-btn">🇮🇳 &nbsp; हिंदी (Hindi)</button>
            <button class="lang-btn">🇮🇳 &nbsp; भोजपुरी (Bhojpuri)</button>
            <button class="lang-btn">🇮🇳 &nbsp; अवधी (Awadhi)</button>
            <button class="lang-btn">🇮🇳 &nbsp; ब्रज भाषा (Braj Bhasha)</button>
            <br>
            <button class="btn-primary">Google से जारी रखें</button>
            <br><br>
            <button class="btn-secondary">मोबाइल नंबर से जारी रखें</button>
            <br><br>
            <div class="disclaimer">
                ⚠️ यह एक AI सहायक है। यह कोई आधिकारिक सरकारी सेवा नहीं है।
            </div>
            <div class="chat-bubble-user">मेरा राशन कार्ड काम नहीं कर रहा। मुझे क्या करना चाहिए?</div>
            <div class="chat-bubble-assistant">मैं आपकी मदद कर सकता हूँ। पहले अपना कार्ड नंबर जाँचें।</div>
            <div class="navbar" style="border-radius:10px; margin-top:1rem;">
                <div class="nav-item active"><span>🏠</span>होम</div>
                <div class="nav-item"><span>💬</span>चैट</div>
                <div class="nav-item"><span>📋</span>इतिहास</div>
                <div class="nav-item"><span>⚙️</span>सेटिंग</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Contrast table ────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### WCAG 2.1 Contrast — Complete Verified Table")
    st.markdown(
        """
        **Production text pairs — all used in the app**

        | Pair | Ratio | Grade | Used for |
        |---|---|---|---|
        | Navy on Ivory | 15.43 | ✅ AAA | Body text on page background |
        | Forest Green on Ivory | 12.33 | ✅ AAA | Headings |
        | Ivory on Forest Green | 12.33 | ✅ AAA | btn-primary text |
        | Navy on White | 17.39 | ✅ AAA | Card body text |
        | Forest Green on White | 13.90 | ✅ AAA | Card headings, service card titles |
        | Ivory on Navy | 15.43 | ✅ AAA | Chat user bubble text |
        | Navy on Sage | 8.25 | ✅ AAA | Text on Sage backgrounds |
        | Forest Green on Sage | 6.60 | ✅ AA | Headings on Sage backgrounds |
        | Navy on Light Sage | 15.46 | ✅ AAA | Soft-prompt text |
        | Forest Green on Light Sage | 12.36 | ✅ AAA | Soft-prompt heading |
        | Navy on disclaimer bg (#fdf8f2) | 16.47 | ✅ AAA | Disclaimer text |

        **Terracotta — complete enumeration**

        | Pair | Ratio | Grade | Decision |
        |---|---|---|---|
        | Terracotta on Navy | 5.90 | ✅ AA | Focus ring on nav-item (dark bg) ✓ |
        | Terracotta on Forest Green | 4.71 | ✅ AA | Focus ring on btn-primary (dark bg) ✓ |
        | Terracotta on Ivory | 2.62 | ⛔ FAIL | Decorative left-border stripe only — never text |
        | Terracotta on White | 2.95 | ⛔ FAIL | Decorative left-border stripe only — never text |
        | Terracotta on Light Sage | 2.62 | ⛔ FAIL | Decorative only — never text |
        | Navy on Terracotta | 5.90 | ✅ AA | Hypothetical — Terracotta not used as background |
        | Ivory on Terracotta | 2.62 | ⛔ FAIL | Hypothetical — Terracotta not used as background |

        **Focus ring colour rule:**
        Dark backgrounds (Forest Green, Navy) → Terracotta (AA ≥ 4.71) ✓
        Light backgrounds (White, Ivory, Light Sage) → Navy (AAA ≥ 15.43) ✓

        **Decorative only**

        | Pair | Ratio | Note |
        |---|---|---|
        | Ivory on Sage | 1.87 | Sage is border/outline only — never a text colour |
        """
    )
