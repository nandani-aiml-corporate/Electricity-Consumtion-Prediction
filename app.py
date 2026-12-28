import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Electricity Prediction Dashboard",
    page_icon="⚡",
    layout="wide"
)

@st.cache_resource
def load_model():
    return joblib.load("/content/model.pkl")

model = load_model()

if "history" not in st.session_state:
    st.session_state.history = []

st.title("⚡ Electricity Consumption Prediction")
st.write("Smart household electricity consumption prediction using Machine Learning.")

st.divider()

st.subheader("🏠 Household Information")

col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.number_input("Temperature (°C)", 15, 45, 30)

with col2:
    hour = st.slider("Hour of the Day", 0, 23, 18)

with col3:
    people = st.number_input("Number of People", 1, 6, 4)

col4, col5 = st.columns(2)

with col4:
    appliances = st.number_input("Number of Appliances", 2, 15, 8)

with col5:
    weekend = st.selectbox("Is it Weekend?", ["No", "Yes"])

if st.button("Predict Electricity Consumption", type="primary"):

    new_data = pd.DataFrame({
        "Temperature": [temperature],
        "Hour": [hour],
        "People": [people],
        "Appliances": [appliances],
        "Weekend": [1 if weekend == "Yes" else 0]
    })

    prediction = float(model.predict(new_data)[0])

    st.success(f"Predicted Consumption: {prediction:.2f} kWh")

    st.session_state.history.append({
        "Temperature": temperature,
        "Hour": hour,
        "People": people,
        "Appliances": appliances,
        "Weekend": weekend,
        "Consumption (kWh)": round(prediction, 2)
    })

st.divider()
st.subheader("📊 Dashboard Overview")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    total = len(history_df)
    average = history_df["Consumption (kWh)"].mean()
    highest = history_df["Consumption (kWh)"].max()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Predictions", total)
    c2.metric("Average Consumption", f"{average:.2f} kWh")
    c3.metric("Highest Consumption", f"{highest:.2f} kWh")

    st.subheader("📈 Consumption Analysis")
    st.line_chart(history_df["Consumption (kWh)"])

    st.subheader("📋 Prediction History")
    st.dataframe(history_df, use_container_width=True)

    st.download_button(
        "Download Prediction History",
        history_df.to_csv(index=False),
        "electricity_prediction_history.csv",
        "text/csv"
    )

else:
    st.info("Make your first prediction to view dashboard statistics.")

st.divider()
st.caption("Developed using Python, Machine Learning and Streamlit.")
