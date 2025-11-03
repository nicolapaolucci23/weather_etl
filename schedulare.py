#simulazione di schedulazione quotidiana 
import schedule
import time
import subprocess

def run_weather_etl():
    subprocess.run(["python", "main.py"])

# Esegui ogni giorno alle 08:00
schedule.every().day.at("08:00").do(run_weather_etl)

print("✅ Scheduler attivo. Attendo l’orario previsto...")

while True:
    schedule.run_pending()
    time.sleep(60)
