import streamlit as st
import requests

# streamlit run src/ui.py --server.port=8501 --server.address=localhost   ui run command

st.title("Flat Price Prediction")
st.markdown("""
This application predicts the price of a flat based on various features.
""")

with st.form("house_form"):
    kitchen_area = st.number_input("Kitchen Area", min_value=0.0)
    bath_area = st.number_input("Bath Area", min_value=0.0)
    other_area = st.number_input("Other Area", min_value=0.0)
    extra_area = st.number_input("Extra Area", min_value=0.0)
    ceil_height = st.number_input("Ceil Height", min_value=0.0)
    total_area = st.number_input("Total Area", min_value=0.0)

    extra_area_count = st.number_input("Extra Area Count", min_value=0, step=1)
    year = st.number_input("Year Built", min_value=1800, max_value=2024, step=1)
    floor_max = st.number_input("Max Floors in Building", min_value=1, step=1)
    floor = st.number_input("Floor of Apartment", min_value=0, step=1)
    bath_count = st.number_input("Number of Bathrooms", min_value=0, step=1)
    rooms_count = st.number_input("Number of Rooms", min_value=1, step=1)

    gas = st.selectbox("Gas", ['No', 'Yes'], index=1)
    hot_water = st.selectbox("Hot Water", ['No', 'Yes'], index=1)
    central_heating = st.selectbox("Central Heating", ['No', 'Yes'], index=1)

    extra_area_type_name = st.selectbox("Extra Area Type", ['Balcony', 'Loggia', 'None'], index=1)
    district_name = st.selectbox("District", [
        "Moskovskij", "Nevskij", "Kirovskij", "Krasnoselskij",
        "Vyborgskij", "Centralnyj", "Petrogradskij"
    ])

    submitted = st.form_submit_button("Predict Price", type='primary')

if submitted:
    data = {
        "kitchen_area": kitchen_area,
        "bath_area": bath_area,
        "other_area": other_area,
        "extra_area": extra_area,
        "ceil_height": ceil_height,
        "total_area": total_area,
        "extra_area_count": extra_area_count,
        "year": year,
        "floor_max": floor_max,
        "floor": floor,
        "bath_count": bath_count,
        "rooms_count": rooms_count,
        "gas": 1 if gas == 'Yes' else 0,
        "hot_water": 1 if hot_water == 'Yes' else 0,
        "central_heating": 1 if central_heating == 'Yes' else 0,
        "extra_area_type_name": 1 if extra_area_type_name == 'Balcony'
                                else 2 if extra_area_type_name == 'Loggia'
                                else 0,
        "district_name": district_name
    }

    response = requests.post("http://localhost:8001/predict", json=data)

    if response.status_code == 200:
        price = response.json()["predicted_price"]
        st.success(f"Predicted Flat Price: {price:,.0f} ₽ (RUB)")
        st.balloons()
    else:
        st.error("Prediction failed!")
