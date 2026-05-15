from kafka import KafkaConsumer
from cassandra.cluster import Cluster
import json
import csv
import os
from datetime import datetime

# === Conexión a Cassandra ===
cluster = Cluster(['localhost'])
session = cluster.connect()
session.set_keyspace('ecommerce')

# === Preparar carpeta para guardar CSVs ===
output_folder = "batches"
os.makedirs(output_folder, exist_ok=True)

# === Inicializar archivo CSV por sesión de consumo ===
csv_filename = f"{output_folder}/batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
csv_file = open(csv_filename, mode='w', newline='', encoding='utf-8')
csv_writer = csv.DictWriter(csv_file, fieldnames=[
    "event_time", "event_type", "product_id", "category_id", "user_id", "user_session"
])
csv_writer.writeheader()

# === Conexión al tópico de Kafka ===
consumer = KafkaConsumer(
    'ecommerce_events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='grupo_ecommerce'
)

print("🟢 Esperando mensajes de Kafka...")

# === Procesar los mensajes y guardarlos ===
for mensaje in consumer:
    evento = mensaje.value
    print(f"📝 Recibido: {evento}")

    # Extraer campos
    event_time = evento.get('event_time')
    event_type = evento.get('event_type')
    product_id = evento.get('product_id')
    category_id = evento.get('category_id')
    user_id = evento.get('user_id')
    user_session = evento.get('user_session')

    # Insertar en Cassandra
    session.execute("""
        INSERT INTO eventos (event_time, event_type, product_id, category_id, user_id, user_session)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (event_time, event_type, product_id, category_id, user_id, user_session))

    # Guardar en CSV
    csv_writer.writerow({
        "event_time": event_time,
        "event_type": event_type,
        "product_id": product_id,
        "category_id": category_id,
        "user_id": user_id,
        "user_session": user_session
    })
