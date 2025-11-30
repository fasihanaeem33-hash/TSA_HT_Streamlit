import streamlit as st
import pandas as pd
import plotly.express as px
from statsmodels.tsa.seasonal import seasonal_decompose
from scipy import stats

st.set_page_config(page_title="Time Series & Hypothesis Testing", layout="wide")
st.title("📊 Time Series Analysis & 🔍 Hypothesis Testing Dashboard")

# Upload File
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview")
    st.dataframe(df.head())

    # Create Tabs
    tab1, tab2 = st.tabs(["📈 Time Series Analysis", "🧪 Hypothesis Testing"])

    # -----------------------------
    # TAB 1: TIME SERIES ANALYSIS
    # -----------------------------
    with tab1:
        st.header("📈 Time Series Analysis")

        # Select date column & value column
        date_col = st.selectbox("Select Date Column", df.columns)
        value_col = st.selectbox("Select Value Column", df.columns)

        # Convert date
        df[date_col] = pd.to_datetime(df[date_col])
        df_ts = df[[date_col, value_col]].set_index(date_col)

        # Plot time series
        st.subheader("Line Plot")
        fig = px.line(df_ts, y=value_col, title="Time Series Plot")
        st.plotly_chart(fig, use_container_width=True)

        # Moving average
        st.subheader("Moving Average")
        window = st.slider("Select window (days)", 2, 30, 7)
        df_ts["MA"] = df_ts[value_col].rolling(window=window).mean()
        fig_ma = px.line(df_ts, y=[value_col, "MA"], title=f"Moving Average ({window}-Day)")
        st.plotly_chart(fig_ma, use_container_width=True)

        # Seasonal Decomposition
        st.subheader("Seasonal Decomposition")
        try:
            decomposition = seasonal_decompose(df_ts[value_col], period=window)
            st.write("Trend")
            st.line_chart(decomposition.trend)
            st.write("Seasonal")
            st.line_chart(decomposition.seasonal)
            st.write("Residual")
            st.line_chart(decomposition.resid)
        except Exception as e:
            st.error(f"Cannot perform decomposition: {e}")

    # -----------------------------
    # TAB 2: HYPOTHESIS TESTING
    # -----------------------------
    with tab2:
        st.header("🧪 Hypothesis Testing")

        st.write("Choose columns for comparison (numeric only)")

        numeric_cols = df.select_dtypes(include="number").columns

        col1 = st.selectbox("Select first column", numeric_cols)
        col2 = st.selectbox("Select second column", numeric_cols)

        st.write("### Null Hypothesis (H₀):")
        st.write(f"Mean of **{col1}** = Mean of **{col2}**")

        st.write("### Alternative Hypothesis (H₁):")
        st.write(f"Mean of **{col1}** ≠ Mean of **{col2}**")

        # Perform t-test
        if st.button("Run t-test"):
            t_stat, p_value = stats.ttest_ind(df[col1], df[col2], equal_var=False)

            st.write("### Results")
            st.write(f"**t-statistic:** {t_stat}")
            st.write(f"**p-value:** {p_value}")

            if p_value < 0.05:
                st.success("Reject H₀ → The means are significantly different.")
            else:
                st.info("Fail to Reject H₀ → No significant difference in means.")

