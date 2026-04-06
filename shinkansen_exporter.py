import time
import requests
import random
from prometheus_client import start_http_server, Gauge

# Definición de las 6 métricas
VELOCIDAD = Gauge('shinkansen_velocidad_kmh', 'Velocidad real del tren', ['estacion'])
VIENTO = Gauge('shinkansen_viento_kmh', 'Velocidad del viento en la via', ['estacion'])
TEMP = Gauge('shinkansen_temperatura_c', 'Temperatura ambiente en la estacion', ['estacion'])
HUMEDAD = Gauge('shinkansen_humedad_pct', 'Humedad relativa en la via', ['estacion'])
CLIMA_CODE = Gauge('shinkansen_clima_code', 'Codigo de estado del tiempo (WMO)', ['estacion'])
CONSUMO = Gauge('shinkansen_consumo_mw', 'Consumo energetico estimado del tren', ['estacion'])

def collect_data():
    # URL con todos los parámetros necesarios para Tokio
    url = "https://api.open-meteo.com/v1/forecast?latitude=35.6812&longitude=139.7671&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&timezone=Asia%2FTokyo"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()['current']
        
        # Extracción de datos reales de la API
        v_viento = data['wind_speed_10m']
        t_ambiente = data['temperature_2m']
        h_relativa = data['relative_humidity_2m']
        c_weather = data['weather_code']
        
        # Lógica de simulación basada en datos reales
        # 1. Velocidad: Base 300km/h - penalización por viento + oscilación natural
        vel_final = (300 - (v_viento * 1.5)) + random.uniform(-1.2, 1.2)
        
        # 2. Consumo: A más frío y más viento, el tren consume más (calefacción + resistencia)
        consumo_est = 12 + (v_viento * 0.1) - (t_ambiente * 0.05)
        
        # ASIGNACIÓN DE MÉTRICAS A PROMETHEUS
        VELOCIDAD.labels(estacion='Tokyo').set(round(vel_final, 2))
        VIENTO.labels(estacion='Tokyo').set(v_viento)
        TEMP.labels(estacion='Tokyo').set(t_ambiente)
        HUMEDAD.labels(estacion='Tokyo').set(h_relativa)
        CLIMA_CODE.labels(estacion='Tokyo').set(c_weather)
        CONSUMO.labels(estacion='Tokyo').set(round(consumo_est, 2))
        
        print(f"Propagando datos de Tokio: {vel_final:.2f} km/h | Viento: {v_viento} km/h")
        
    except Exception as e:
        print(f"Error en la conexión: {e}")

if __name__ == '__main__':
    start_http_server(8000)
    print("Servidor de métricas Shinkansen iniciado en puerto 8000")
    while True:
        collect_data()
        time.sleep(15) # Actualizamos cada 15 segundos para dar dinamismo
