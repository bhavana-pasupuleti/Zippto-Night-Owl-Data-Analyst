import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Late Night Delivery Business Analytics")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Analysis",
    ["Overview", "City Analysis", "Economics", "Daily Trends", "Business Questions"]
)

@st.cache_data
def load_data():
    city = pd.read_csv("dashboard_data/city.csv")
    econ = pd.read_csv("dashboard_data/economics.csv")
    daily = pd.read_csv("dashboard_data/daily.csv")
    answers = pd.read_csv("dashboard_data/answer_table.csv")
    return city, econ, daily, answers

city, econ, daily, answers = load_data()

if page == "Overview":
    st.header("Business Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Delivered Orders", "316,981")
    c2.metric("Night Orders", "29,343")
    c3.metric("Night Order Share", "16.89%")

    st.info("Night deliveries have negative contribution margins.")

elif page == "City Analysis":
    st.header("City-wise Night Economics")
    st.dataframe(city, use_container_width=True)

    st.bar_chart(city.set_index("city")["cm_per_order"])

elif page == "Economics":
    st.header("Contribution Margin")
    st.dataframe(econ, use_container_width=True)

elif page == "Daily Trends":
    st.header("Daily Order Trends")
    st.dataframe(daily, use_container_width=True)

    st.line_chart(daily.select_dtypes(include="number"))

elif page == "Business Questions":
    st.header("12 Business Questions")
    st.dataframe(answers, use_container_width=True)

st.caption("Zippto Night Owl | Data Analyst Project")
