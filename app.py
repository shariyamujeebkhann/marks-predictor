import streamlit as st
from sklearn.linear_model import LinearRegression

data = [[1, 60], [2, 65], [3, 80], [4, 75], [5, 90]]
marks = [38, 42, 58, 61, 76]

model = LinearRegression()
model.fit(data, marks)

st.title("📚 Marks Predictor")
st.caption("Student project trained on made-up practice data.")

h = st.number_input("Study hours", 0.0, 12.0, 3.0)
a = st.number_input("Attendance %", 0.0, 100.0, 75.0)

if st.button("Predict"):
    prediction = model.predict([[h, a]])[0]
    prediction = max(0, min(prediction, 100))
    st.success(f"Predicted marks: {prediction:.1f}")
