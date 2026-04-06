# Tokyo Station Data Real-Time Monitoring System

Sistema de monitorización en tiempo real para la línea Tokaido Shinkansen (Estación de Tokio).

## Arquitectura
- **Python Exporter**: Script que extrae datos reales de la API de Open-Meteo y calcula métricas ferroviarias.
- **Prometheus**: Base de datos de series temporales que recolecta las métricas cada 15s.
- **Grafana**: Dashboard visual para la monitorización de velocidad, consumo y clima.

## Cómo ejecutar
1. Iniciar contenedores: `docker-compose up -d`
2. Ejecutar el exportador: `python3 shinkansen_exporter.py`
