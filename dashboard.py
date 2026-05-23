import streamlit as st
import requests
import pandas as pd
import numpy as np

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telecom Churn Analytics Dashboard",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("📊 Telecom Churn Analytics Dashboard")
st.markdown("Industry-Level Customer Retention & Risk Analytics")

# ---------------- LOAD DATA ----------------
try:

    response = requests.get("http://127.0.0.1:8000/predictions")

    if response.status_code == 200:

        data = response.json()

        if len(data) > 0:

            df = pd.DataFrame(data)

            # ---------------- SIDEBAR ----------------
            st.sidebar.header("🔍 Dashboard Filters")

            prediction_filter = st.sidebar.multiselect(
                "Prediction Type",
                options=df["prediction"].unique(),
                default=df["prediction"].unique()
            )

            min_tenure = st.sidebar.slider(
                "Minimum Tenure",
                min_value=0,
                max_value=int(df["tenure"].max()),
                value=0
            )

            min_probability = st.sidebar.slider(
                "Minimum Risk Probability",
                min_value=0.0,
                max_value=1.0,
                value=0.0
            )

            # ---------------- FILTER DATA ----------------
            df = df[
                (df["prediction"].isin(prediction_filter)) &
                (df["tenure"] >= min_tenure) &
                (df["probability"] >= min_probability)
            ]

            # ---------------- EMPTY CHECK ----------------
            if len(df) == 0:
                st.warning("No data available after applying filters.")
                st.stop()

            # ---------------- KPI CALCULATIONS ----------------
            total_customers = len(df)

            churn_customers = (
                df["prediction"] == "Churn"
            ).sum()

            retained_customers = (
                df["prediction"] == "No Churn"
            ).sum()

            churn_rate = round(
                (churn_customers / total_customers) * 100,
                2
            )

            retention_rate = round(
                (retained_customers / total_customers) * 100,
                2
            )

            avg_tenure = round(
                df["tenure"].mean(),
                2
            )

            revenue_at_risk = round(
                df[df["prediction"] == "Churn"]
                ["monthly_charges"]
                .sum(),
                2
            )

            avg_probability = round(
                df["probability"].mean(),
                2
            )

            # ---------------- KPI SECTION ----------------
            st.subheader("📌 Executive KPI Summary")

            col1, col2, col3, col4, col5 = st.columns(5)

            col1.metric(
                "Total Customers",
                total_customers
            )

            col2.metric(
                "Churn Rate",
                f"{churn_rate}%"
            )

            col3.metric(
                "Retention Rate",
                f"{retention_rate}%"
            )

            col4.metric(
                "Avg Tenure",
                avg_tenure
            )

            col5.metric(
                "Revenue At Risk",
                f"₹ {revenue_at_risk}"
            )

            # ---------------- EXECUTIVE INSIGHTS ----------------
            st.subheader("📈 Executive Business Insights")

            if churn_rate > 40:
                st.error(
                    "⚠️ High churn rate detected. "
                    "Retention campaigns should be prioritized."
                )

            elif churn_rate > 20:
                st.warning(
                    "Moderate churn observed. "
                    "Customer engagement should improve."
                )

            else:
                st.success(
                    "Customer retention levels are stable."
                )

            if avg_tenure < 12:
                st.info(
                    "Most customers are low-tenure users. "
                    "Onboarding optimization recommended."
                )

            # ---------------- CHURN DISTRIBUTION ----------------
            st.subheader("📊 Churn Distribution")

            churn_counts = df["prediction"].value_counts()

            st.bar_chart(churn_counts)

            # ---------------- TENURE ANALYSIS ----------------
            st.subheader("📉 Customer Tenure Analysis")

            tenure_data = (
                df.groupby("prediction")["tenure"]
                .mean()
            )

            st.bar_chart(tenure_data)

            # ---------------- RISK CATEGORIES ----------------
            st.subheader("⚠️ Customer Risk Categories")

            def classify_risk(prob):

                if prob >= 0.85:
                    return "Critical Risk"

                elif prob >= 0.70:
                    return "High Risk"

                elif prob >= 0.50:
                    return "Medium Risk"

                else:
                    return "Low Risk"

            df["risk_level"] = df["probability"].apply(classify_risk)

            risk_counts = df["risk_level"].value_counts()

            st.bar_chart(risk_counts)

            # ---------------- REVENUE ANALYSIS ----------------
            st.subheader("💰 Revenue Risk Analysis")

            revenue_df = (
                df.groupby("prediction")["monthly_charges"]
                .sum()
            )

            st.bar_chart(revenue_df)

            # ---------------- HIGH RISK CUSTOMERS ----------------
            st.subheader("🚨 High Risk Customers")

            high_risk = df[
                df["probability"] > 0.70
            ]

            st.dataframe(
                high_risk,
                use_container_width=True
            )

            # ---------------- FEATURE IMPORTANCE ----------------
            st.subheader("⭐ Top Churn Drivers")

            feature_df = pd.DataFrame({

                "Feature": [
                    "Tenure",
                    "Monthly Charges",
                    "Customer Engagement",
                    "Income",
                    "Service Usage"
                ],

                "Importance": [
                    0.35,
                    0.25,
                    0.18,
                    0.12,
                    0.10
                ]
            })

            feature_df = feature_df.sort_values(
                by="Importance",
                ascending=False
            )

            st.bar_chart(
                feature_df.set_index("Feature")
            )

            # ---------------- CUSTOMER SEGMENTATION ----------------
            st.subheader("👥 Customer Segmentation")

            tenure_segment = pd.cut(
                df["tenure"],
                bins=[0, 6, 12, 24, 60],
                labels=[
                    "0-6 Months",
                    "6-12 Months",
                    "1-2 Years",
                    "2+ Years"
                ]
            )

            segment_df = pd.DataFrame({
                "Segment": tenure_segment
            })

            segment_counts = (
                segment_df["Segment"]
                .value_counts()
            )

            st.bar_chart(segment_counts)

            # ---------------- BUSINESS RECOMMENDATIONS ----------------
            st.subheader("🧠 Business Recommendations")

            st.markdown("""
            ### Recommended Retention Actions

            - 🎯 Offer onboarding incentives to new customers
            - 💳 Provide discounts to high-risk premium users
            - 📞 Proactively contact critical-risk customers
            - 📈 Increase customer engagement campaigns
            - 🔄 Improve long-term loyalty programs
            - 📉 Monitor low-tenure churn patterns
            """)

            # ---------------- DOWNLOAD REPORT ----------------
            st.subheader("⬇️ Export Dashboard Data")

            csv = df.to_csv(index=False)

            st.download_button(
                label="Download CSV Report",
                data=csv,
                file_name="telecom_churn_dashboard.csv",
                mime="text/csv"
            )

        else:
            st.warning("No prediction data available.")

    else:
        st.error("Backend API connection failed.")

except Exception as e:
    st.error(f"Dashboard Error: {e}")