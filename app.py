import streamlit as st
import json
import matplotlib.pyplot as plt

#title
st.title("Simple Weather Dashboard")

#load JSON data
with open ("weather.json", "r") as f:
    data = json.load(f)

#exxtract temp info
city=data['nearest_area'][0]['areaName'][0]['value']
current_temp=data['current_condition'][0]['temp_F']
feels_like=data['current_condition'][0]['FeelsLikeF']
humidity=data['current_condition'][0]['humidity']

#display info
st.subheader(f"Current Weather in {city}")
st.write(f"Temperature: {current_temp} °F")
st.write(f"Feels Like: {feels_like} °F")
st.write(f"Humidity: {humidity} %")

#example 3 day temp chart
forcast=data['weather']
days =[day['date'] for day in forcast]
temps=[int(day['avgtempF']) for day in forcast]

fig, ax = plt.subplots()
ax.plot(days, temps, marker='o')
ax.set_title('3 Day Average Temperature Forecast')
ax.set_xlabel('Date')
ax.set_ylabel('Avg Temperature (°F)')
st.pyplot(fig)

st.success("Weather data loaded successfully!")

