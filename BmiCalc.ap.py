import streamlit as st

def calculate_bmi(weight_kg, height_cm):
    return weight_kg / ((height_cm / 100) ** 2)

def get_bmi_category(bmi):
    if bmi < 18.5:   return "Underweight",    "#4a90d9"
    elif bmi < 25:   return "Normal weight",  "#3aa76d"
    elif bmi < 30:   return "Overweight",     "#e0a800"
    elif bmi < 35:   return "Obese",          "#e07b00"
    elif bmi < 40:   return "Severely Obese", "#d9534f"
    else:            return "Morbidly Obese", "#a30000"

st.set_page_config(page_title="BMI Calculator", page_icon="🐇")
st.title("𓂃 ࣪˖ ִֶָ🐇་༘࿐ BMI Calculator")

name = st.text_input("Your name", "friend")
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0, step=0.5)
height = st.number_input("Height (cm)", min_value=50.0, value=170.0, step=1.0)

if st.button("Calculate"):
    bmi = calculate_bmi(weight, height)
    category, color = get_bmi_category(bmi)
    st.metric("Your BMI", f"{bmi:.2f}")
    st.markdown(
        f"<div style='padding:14px;border-radius:10px;background:{color}22;"
        f"border-left:6px solid {color};'>"
        f"<b>{name}</b>, your category is "
        f"<span style='color:{color};font-weight:700;'>{category}</span>.</div>",
        unsafe_allow_html=True,
    )
    st.info("Worthy of love and care at every size ૮꒰ ˶• ༝ •˶꒱ა ♡🧁")
