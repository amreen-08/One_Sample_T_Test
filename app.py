import streamlit as st
import numpy as np
from scipy.stats import t
from statistics import stdev

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="One Sample T-Test",
    page_icon="📊",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
        .main-title {
            font-size: 36px;
            font-weight: bold;
            text-align: center;
            margin-bottom: 20px;
        }
        .result-box {
            padding: 20px;
            border-radius: 10px;
            background-color: #f5f7fa;
            margin-top: 20px;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">📊 One Sample T-Test Calculator</div>', unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.header("Test Settings")
alpha = st.sidebar.slider("Significance Level (α)", 0.01, 0.10, 0.05, 0.01)
alternative = st.sidebar.selectbox(
    "Alternative Hypothesis",
    ["less", "greater", "two-sided"]
)

# ---------------- FUNCTION ----------------
def one_sample_t_test(x, Mu, alpha, alternative):
    n = len(x)
    x_bar = np.mean(x)
    sd = stdev(x)
    df = n - 1
    sd_error = sd / np.sqrt(n)
    t_cal = (x_bar - Mu) / sd_error

    if alternative == "less":
        p_value = t.cdf(t_cal, df)
        t_crit = t.ppf(alpha, df)
        decision = "Reject H₀" if t_cal < t_crit else "Fail to Reject H₀"

    elif alternative == "greater":
        p_value = 1 - t.cdf(t_cal, df)
        t_crit = t.ppf(1 - alpha, df)
        decision = "Reject H₀" if t_cal > t_crit else "Fail to Reject H₀"

    else:  # two-sided
        p_value = 2 * (1 - t.cdf(abs(t_cal), df))
        t_left = t.ppf(alpha / 2, df)
        t_right = t.ppf(1 - alpha / 2, df)
        decision = "Reject H₀" if (t_cal < t_left or t_cal > t_right) else "Fail to Reject H₀"

    return t_cal, p_value, decision, x_bar, sd, df


# ---------------- MAIN INPUT AREA ----------------
st.subheader("📥 Enter Sample Data")

data_input = st.text_area(
    "Enter numbers separated by commas",
    placeholder="Example: 12, 15, 18, 20, 22"
)

Mu = st.number_input("Enter Population Mean (μ)", value=0.0)

# ---------------- RUN BUTTON ----------------
if st.button("🚀 Run Test"):

    if data_input.strip() == "":
        st.warning("Please enter sample data.")
    else:
        try:
            x = [float(i.strip()) for i in data_input.split(",")]

            if len(x) < 2:
                st.error("Sample must contain at least 2 values.")
            else:
                t_cal, p_value, decision, x_bar, sd, df = one_sample_t_test(x, Mu, alpha, alternative)

                st.markdown('<div class="result-box">', unsafe_allow_html=True)

                col1, col2 = st.columns(2)

                col1.metric("Sample Mean", round(x_bar, 4))
                col2.metric("Sample Std Dev", round(sd, 4))

                col1.metric("T-Statistic", round(t_cal, 4))
                col2.metric("P-Value", round(p_value, 6))

                st.write(f"**Degrees of Freedom:** {df}")

                if "Reject" in decision:
                    st.error(f"### Decision: {decision}")
                else:
                    st.success(f"### Decision: {decision}")

                st.markdown('</div>', unsafe_allow_html=True)

        except:
            st.error("Invalid input. Please enter valid numbers.")
        st.error("Invalid input! Please enter valid numbers.")