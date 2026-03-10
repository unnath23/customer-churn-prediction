import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("app/churn_model.pkl", "rb"))
model_columns = pickle.load(open("app/model_columns.pkl", "rb"))

st.title("Customer Churn Prediction")

tenure = st.slider("Tenure (months)", 1, 72)

monthly = st.number_input("Monthly Charges", min_value=0.0)

contract = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

internet = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

payment = st.selectbox(
    "Payment Method",
    ["Electronic check", "Mailed check", "Bank transfer", "Credit card"]
)

if st.button("Predict Churn"):

    # create dataframe first
    data = pd.DataFrame([[0]*len(model_columns)], columns=model_columns)

    # fill values
    if "tenure" in data.columns:
        data["tenure"] = tenure

    if "MonthlyCharges" in data.columns:
        data["MonthlyCharges"] = monthly

    # Contract encoding
    if contract == "One year" and "Contract_One year" in data.columns:
        data["Contract_One year"] = 1

    if contract == "Two year" and "Contract_Two year" in data.columns:
        data["Contract_Two year"] = 1

    # Internet service
    if internet == "Fiber optic" and "InternetService_Fiber optic" in data.columns:
        data["InternetService_Fiber optic"] = 1

    if internet == "DSL" and "InternetService_DSL" in data.columns:
        data["InternetService_DSL"] = 1

    # Payment method
    if payment == "Electronic check" and "PaymentMethod_Electronic check" in data.columns:
        data["PaymentMethod_Electronic check"] = 1

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Customer will churn")
    else:
        st.success("Customer will stay")