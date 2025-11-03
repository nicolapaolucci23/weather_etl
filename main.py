import requests
import pandas as pd
from datetime import datetime, timedelta
import os

# ETL Meteo Giornaliero - Roma

# Calcola la data di domani
tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

# Costruisce la URL con i parametri per Roma
url = (
    "https://api.open-meteo.com/v1/forecast?"
    "latitude=41.9028&longitude=12.4964&"
    "hourly=temperature_2m,relative_humidity_2m,windspeed_10m&"
    f"start_date={tomorrow}&end_date={tomorrow}"
)

# Esegui la chiamata API
response = requests.get(url)
response.raise_for_status()  # genera errore se la richiesta fallisce
data = response.json()

# Converto in DataFrame
df = pd.DataFrame({
    "time": data["hourly"]["time"],
    "temperature_2m": data["hourly"]["temperature_2m"],
    "relative_humidity_2m": data["hourly"]["relative_humidity_2m"],
    "windspeed_10m": data["hourly"]["windspeed_10m"]
})

# Aggiungo una colonna con la città e la data
df["city"] = "Rome"
df["date"] = tomorrow

# Creo la cartella se non esiste
os.makedirs("data", exist_ok=True)

# Salvo in CSV
output_path = f"data/weather_rome_{tomorrow}.csv"
df.to_csv(output_path, index=False)

print(f"✅ Dati salvati con successo in: {output_path}")
print(df.head())
