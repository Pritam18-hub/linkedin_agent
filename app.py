import streamlit as st
import pandas as pd

from generator import generate_prospects
from scorer import rank_prospects
from filter import load_existing_links, filter_new_prospects
from agent import generate_messages
from crud import save_prospects, get_prospects, update_status

st.set_page_config(page_title="LinkedIn AI Agent", layout="wide")

# =========================================================
# 🔐 LOGIN SYSTEM
# =========================================================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_email" not in st.session_state:
    st.session_state.user_email = None


def login_ui():
    st.title("🔐 Login to LinkedIn AI Agent")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email and password:
            st.session_state.logged_in = True
            st.session_state.user_email = email
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid credentials")


def logout():
    st.session_state.logged_in = False
    st.session_state.user_email = None


if not st.session_state.logged_in:
    login_ui()
    st.stop()

# =========================================================
# 🎨 PREMIUM UI CSS
# =========================================================
st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: white;
}
section[data-testid="stSidebar"] {
    background-color: #020617;
}
.card {
    background-color: #111827;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.3);
}
.stButton>button {
    border-radius: 10px;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    font-weight: bold;
}
h1, h2, h3 {
    color: #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.header("⚙️ Controls")
st.sidebar.write(f"👤 {st.session_state.user_email}")

if st.sidebar.button("Logout"):
    logout()
    st.rerun()

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "📌 Navigation",
    ["🏠 Home", "🚀 Generate", "📊 Dashboard"]
)

# =========================================================
# 🏠 HOME
# =========================================================
if page == "🏠 Home":

    st.markdown("""
    # 🚀 LinkedIn Growth Engine

    ### Build, track, and scale your professional network intelligently.
    """)

    st.markdown("""
    ### 🎯 Features
    - AI-powered prospect generation  
    - Smart scoring & ranking  
    - Outreach tracking  
    - Analytics dashboard  
    """)

    st.stop()

# =========================================================
# 🚀 GENERATE
# =========================================================
if page == "🚀 Generate":

    st.title("🚀 Prospect Generator")
    st.caption("Find and manage high-quality LinkedIn prospects")

    # 🎯 ROLE SELECTION
    st.sidebar.subheader("🎯 Role Selection")

    role_mode = st.sidebar.radio(
        "Choose Input Method",
        ["Select from list", "Enter custom role"]
    )

    common_roles = [
        "Product Manager",
        "Associate Product Manager",
        "Software Engineer",
        "UI/UX Designer",
        "Data Scientist",
        "HR Manager",
        "Marketing Manager"
    ]

    if role_mode == "Select from list":
        role = st.sidebar.selectbox("Select Role", common_roles)
    else:
        role = st.sidebar.text_input("Enter Custom Role")

    location = st.sidebar.text_input("Location", "Kolkata")
    min_score = st.sidebar.slider("Minimum Score", 0, 100, 60)

    generate_btn = st.sidebar.button("Generate Prospects")

    if generate_btn:

        if not role or role.strip() == "":
            st.error("❌ Please enter a role")
            st.stop()

        with st.spinner("Generating prospects..."):

            prospects = generate_prospects(role, location, 100)
            existing_links = load_existing_links()
            new_prospects = filter_new_prospects(prospects, existing_links)
            ranked_prospects = rank_prospects(new_prospects, role, location)

            save_prospects(ranked_prospects, st.session_state.user_email)

            df = pd.DataFrame(ranked_prospects)
            df = df[df["score"] >= min_score]

        st.success(f"✅ Found {len(df)} high-quality prospects")

        st.markdown("## 📊 Generated Prospects")
        st.caption("Filtered high-score leads")

        if not df.empty:
            st.dataframe(df, use_container_width=True)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download CSV",
                csv,
                "prospects.csv",
                "text/csv"
            )
        else:
            st.warning("No prospects found")

        # ---------------- MESSAGES ----------------
        st.markdown("## 📩 Outreach Messages")

        messages = generate_messages(role)
        st.text_area("Generated Messages", messages, height=200)

    # ---------------- DATABASE ----------------
    st.markdown("---")
    st.markdown("## 📁 Prospect Database")
    st.caption("Your outreach pipeline")

    db_data = get_prospects(st.session_state.user_email)

    if db_data:
        df_db = pd.DataFrame([{
            "id": p.id,
            "role": p.role,
            "location": p.location,
            "status": p.status,
            "score": p.score
        } for p in db_data])

        st.dataframe(df_db, use_container_width=True)
    else:
        st.info("No data yet")

    # ---------------- UPDATE ----------------
    st.markdown("## 🔄 Update Outreach Status")

    col1, col2 = st.columns(2)

    with col1:
        selected_id = st.number_input("Prospect ID", step=1)

    with col2:
        new_status = st.selectbox(
            "Status",
            ["new", "connected", "replied"]
        )

    if st.button("Update Status"):
        update_status(selected_id, new_status, st.session_state.user_email)
        st.success("Updated!")
        st.rerun()

# =========================================================
# 📊 DASHBOARD
# =========================================================
if page == "📊 Dashboard":

    st.title("📊 Analytics Dashboard")

    db_data = get_prospects(st.session_state.user_email)

    if not db_data:
        st.warning("No data available yet")
        st.stop()

    df = pd.DataFrame([{
        "status": p.status,
        "score": p.score
    } for p in db_data])

    total = len(df)
    connected = len(df[df["status"] == "connected"])
    replied = len(df[df["status"] == "replied"])

    connect_rate = (connected / total) * 100 if total else 0
    reply_rate = (replied / total) * 100 if total else 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"<div class='card'><h3>Total</h3><h1>{total}</h1></div>", unsafe_allow_html=True)

    with col2:
        st.markdown(f"<div class='card'><h3>Connected</h3><h1>{connected}</h1><p>{connect_rate:.1f}%</p></div>", unsafe_allow_html=True)

    with col3:
        st.markdown(f"<div class='card'><h3>Replied</h3><h1>{replied}</h1><p>{reply_rate:.1f}%</p></div>", unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("📈 Status Breakdown")
    st.bar_chart(df["status"].value_counts())

    st.subheader("📊 Score Distribution")
    st.bar_chart(df["score"])

    st.markdown("---")

    if connect_rate < 20:
        st.warning("Low connection rate")
    else:
        st.success("Good performance 🚀")

# =========================================================
# FOOTER
# =========================================================
st.markdown("---")
st.markdown("Built By Pritam ❤️ | SaaS Prototype")