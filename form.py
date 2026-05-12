from turtle import pd
import streamlit as st
import streamlit as st
from math import pow

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="CalcManager Pro",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>

    /* Main Background */
    .stApp {
        background: linear-gradient(to right, #0f172a, #1e293b);
        color: white;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #111827;
        border-right: 2px solid #334155;
    }

    /* Sidebar Text */
    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #3b82f6, #06b6d4);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px;
        font-size: 16px;
        font-weight: bold;
        transition: 0.3s;
    }

    .stButton>button:hover {
        transform: scale(1.03);
        background: linear-gradient(90deg, #2563eb, #0891b2);
    }

    /* Cards */
    .card {
        background-color: #1e293b;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }

    /* Titles */
    h1, h2, h3 {
        color: #38bdf8;
    }

    /* Footer */
    footer {
        visibility: hidden;
    }

</style>
""", unsafe_allow_html=True)

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("🧮 CalcManager Pro")
st.sidebar.markdown("### Smart Calculation Tools")

menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "🛠 Tools", "📖 About", "📩 Contact"]
)

# -------------------------------
# HOME PAGE
# -------------------------------
if menu == "🏠 Home":

    st.title("🚀 Welcome to CalcManager Pro")
    st.subheader("Your All-in-One Smart Calculator Suite")

    st.image(
        "https://images.unsplash.com/photo-1554224155-6726b3ff858f",
        use_container_width=True
    )

    st.markdown("""
    <div class="card">
    <h3>✨ What You Can Do</h3>
    <ul>
        <li>🌡 Convert Temperatures Instantly</li>
        <li>💰 Calculate Simple & Compound Interest</li>
        <li>⚖ Check Your BMI & Health Status</li>
        <li>⚡ Fast & Accurate Calculations</li>
        <li>📱 Fully Responsive Professional UI</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Trust", "100%")
    with c2:
        st.metric("Accuracy", "99.9%")
    with c3:
        st.metric("Response Time", "< 1 sec")

    # st.divider()

    # st.caption("© 2026 CalcManager Pro | Designed By Gadam ArunKumar")

# -------------------------------
# TOOLS PAGE
# -------------------------------
elif menu == "🛠 Tools":

    st.title("🛠 Calculator Tools")

    tool = st.selectbox(
        "Choose a Calculator",
        [
            "🌡 Temperature Converter",
            "💰 Interest Calculator",
            "⚖ BMI Calculator"
        ]
    )

    # ---------------------------
    # TEMPERATURE CONVERTER
    # ---------------------------
    if tool == "🌡 Temperature Converter":

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader("🌡 Temperature Converter")

        option = st.radio(
            "Conversion Type",
            ["Celsius to Fahrenheit", "Fahrenheit to Celsius"]
        )

        if option == "Celsius to Fahrenheit":
            c = st.number_input("Enter Celsius", value=0.0)

            if st.button("Convert"):
                f = (c * 9/5) + 32
                st.success(f"{c} °C = {f:.2f} °F")

        else:
            f = st.number_input("Enter Fahrenheit", value=0.0)

            if st.button("Convert "):
                c = (f - 32) * 5/9
                st.success(f"{f} °F = {c:.2f} °C")

        st.markdown('</div>', unsafe_allow_html=True)

    # ---------------------------
    # INTEREST CALCULATOR
    # ---------------------------
    elif tool == "💰 Interest Calculator":

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader("💰 Interest Calculator")

        interest_type = st.radio(
            "Interest Type",
            ["Simple Interest", "Compound Interest"]
        )

        principal = st.number_input("Principal Amount", min_value=0.0)
        rate = st.number_input("Rate of Interest (%)", min_value=0.0)
        time = st.number_input("Time (Years)", min_value=0.0)

        if interest_type == "Simple Interest":

            if st.button("Calculate Interest"):
                si = (principal * rate * time) / 100
                total = principal + si

                st.success(f"Simple Interest = ₹{si:.2f}")
                st.info(f"Total Amount = ₹{total:.2f}")

        else:

            n = st.number_input(
                "Compounded Per Year",
                min_value=1,
                step=1
            )

            if st.button("Calculate Compound Interest"):

                amount = principal * pow((1 + (rate / (100 * n))), n * time)
                ci = amount - principal

                st.success(f"Compound Interest = ₹{ci:.2f}")
                st.info(f"Total Amount = ₹{amount:.2f}")

        st.markdown('</div>', unsafe_allow_html=True)

    # ---------------------------
    # BMI CALCULATOR
    # ---------------------------
    elif tool == "⚖ BMI Calculator":

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader("⚖ BMI Calculator")

        weight = st.number_input("Weight (Kg)", min_value=1.0)
        height = st.number_input("Height (Meters)", min_value=0.1)

        if st.button("Calculate BMI"):

            bmi = weight / (height ** 2)

            st.success(f"Your BMI is {bmi:.2f}")

            if bmi < 18.5:
                st.warning("⚠ Underweight")
            elif bmi < 25:
                st.info("✅ Normal Weight")
            elif bmi < 30:
                st.warning("⚠ Overweight")
            else:
                st.error("🚨 Obesity")

        st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# ABOUT PAGE
# -------------------------------
elif menu == "📖 About":

    st.title("📖 About CalcManager Pro")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1554224154-26032ffc0d07",
            use_container_width=True
        )

    with col2:
        st.markdown("""
        ## 🚀 Our Mission

        CalcManager Pro was built to simplify calculations with a
        modern and intuitive interface.

        Whether you're:
        - 🎓 A Student
        - 💼 A Financial Planner
        - 🏋 Fitness Enthusiast
        - 👨‍💻 Developer

        our tools are designed for speed, precision, and simplicity.
        """)

        st.success("Version 3.0 | Released 2026")

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        ### ⚡ Fast
        Instant calculations with optimized performance.
        """)

    with c2:
        st.markdown("""
        ### 🔒 Secure
        Your data is never stored or shared.
        """)

    with c3:
        st.markdown("""
        ### 📈 Accurate
        Scientifically validated formulas.
        """)

# -------------------------------
# CONTACT PAGE
# -------------------------------
elif menu == "📩 Contact":

    st.title("📩 Contact Us")

    st.markdown("""
    <div class="card">
    We'd love to hear your feedback, ideas, or business inquiries.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:

        with st.form("contact_form", clear_on_submit=True):

            name = st.text_input("Full Name")
            email = st.text_input("Email Address")

            category = st.selectbox(
                "Topic",
                [
                    "Bug Report",
                    "Feature Request",
                    "Business Inquiry"
                ]
            )

            message = st.text_area("Your Message", height=150)

            submit = st.form_submit_button("Send Message")

            if submit:

                if name and email and message:
                    st.success(
                        f"Thank you {name}! Your message has been sent successfully."
                    )
                else:
                    st.error("Please fill all fields.")

    with col2:

        st.markdown("""
        ### 📍 Location
        A.N Universe Hub,
        Karimnagar, India

        ### 📧 Email
        arungadam131@gmail.com

        ### 🌐 Social Links
        - LinkedIn
        - GitHub
        - Twitter/X
        """)

        st.info("⏱ Response Time: Within 24 Hours")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("""
<hr style="border:1px solid #334155">

<center>
    <h5 style='color:gray'>
        Designed By Gadam ArunKumar | CalcManager Pro © 2026
    </h5>
</center>
""", unsafe_allow_html=True)