import csv
import json
import time
from kafka import KafkaProducer

# === CONFIGURACIÓN DEL PRODUCTOR ===
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# === NOMBRE DEL TÓPICO DE KAFKA ===
TOPICO = 'ecommerce_events'

# === ARCHIVO CSV LIMPIO ===
archivo_csv = 'ecommerce_clean_sample.csv'

# === ENVIAR EVENTOS UNO POR UNO SIMULANDO TIEMPO REAL ===
with open(archivo_csv, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for fila in reader:
        evento = {
            "event_time": fila["event_time"],
            "event_type": fila["event_type"],
            "product_id": fila["product_id"],
            "category_id": fila["category_id"],
            "user_id": fila["user_id"],
            "user_session": fila["user_session"]
        }
        
        # Enviar a Kafka
        producer.send(TOPICO, evento)
        print(f"🚀 Evento enviado: {evento}")
        
        # Esperar un poco para simular flujo en tiempo real
        time.sleep(0.1)  # puedes ajustar la velocidad

producer.flush()
print(" Envío completo.")
