# 📦 Real-Time E-Commerce Event Pipeline — Kafka · Cassandra · Spark · Streamlit

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Cassandra](https://img.shields.io/badge/Cassandra-1287B1?style=for-the-badge&logo=apachecassandra&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

> **Final project for the Big Data course** — MSc. Data Analytics, Universidad Tecnológica de Panamá.  
> End-to-end real-time data pipeline simulating e-commerce event streaming over a dataset of **67.5 million rows**.

---

## 📌 Overview

This project implements a full streaming data architecture to process and analyze e-commerce behavioral events (views, cart additions, purchases) in real time. Events are produced row-by-row to simulate live traffic, consumed and persisted in a NoSQL database, processed with Spark, and visualized through an interactive Streamlit dashboard.

---

## 🏗️ Architecture

```
CSV Dataset (67.5M rows)
        │
        ▼
  [ producer.py ]         ← Simulates real-time event stream
  Apache Kafka Topic       ← Message broker (Dockerized)
        │
        ▼
  [ consumer.py ]         ← Reads from Kafka, writes to Cassandra + CSV batches
  Apache Cassandra         ← NoSQL persistence (Dockerized)
        │
        ▼
  [ etl_spark.py ]        ← PySpark ETL on clean sample
  [ visualizador.py ]     ← Batch chart generation from CSV batches
  [ streamlit_app.py ]    ← Interactive dashboard
```

---

## 📂 Repository Structure

| File | Description |
|------|-------------|
| `producer.py` | Reads CSV row-by-row and sends events to Kafka topic at 0.1s intervals |
| `consumer.py` | Consumes Kafka messages, inserts into Cassandra, saves CSV batches |
| `etl_spark.py` | PySpark ETL — reads and schemas the clean sample |
| `visualizador.py` | Generates 5 analysis charts from consumed batch CSVs |
| `streamlit_app.py` | Interactive Streamlit dashboard with KPIs and visualizations |
| `proyecto_bigdata.ipynb` | Data cleaning notebook — 67.5M → 100K row sample |
| `docker-compose.yml` | Zookeeper + Kafka + Cassandra infrastructure |
| `ecommerce_clean_sample.csv` | Cleaned 100K-row sample used for streaming simulation |

---

## 📊 Dashboard & Visualizations

| Chart | Description |
|-------|-------------|
| Events by type | view · cart · purchase distribution |
| Daily event evolution | Time series by event type (Nov 2019) |
| Hourly distribution | Stacked histogram — peak hours analysis |
| Top 10 products | Most interacted products by event type |
| Top 10 users | Most active users by session behavior |

**KPIs tracked:** Total events · Unique users · Unique sessions · Total views · Total purchases · Conversion rate

---

## 🧪 Key Technical Details

- **Dataset:** REES46 E-Commerce behavior data — November 2019 (Kaggle)
  - Original: **67,501,979 rows** · 9 columns
  - Sampled: **100,000 rows** (stratified random, `random_state=42`)
- **Kafka topic:** `ecommerce_events` — JSON serialized, single broker
- **Cassandra keyspace:** `ecommerce` · table: `eventos`
- **Docker services:** `confluentinc/cp-zookeeper:7.3.0` · `confluentinc/cp-kafka:7.3.0` · `cassandra:4.1`
- **Spark session:** local mode with `findspark` for Windows compatibility

---

## ⚙️ How to Run

```bash
# 1. Start infrastructure
docker-compose up -d

# 2. Produce events (simulates real-time stream)
python producer.py

# 3. Consume events → Cassandra + CSV
python consumer.py

# 4. Generate charts from batches
python visualizador.py

# 5. Launch Streamlit dashboard
streamlit run streamlit_app.py
```

---

## 🛠️ Tech Stack

`Python` · `Apache Kafka` · `Apache Cassandra` · `Apache Spark (PySpark)` · `Docker` · `Streamlit` · `pandas` · `matplotlib` · `seaborn`

---
---

# 📦 Pipeline de Eventos E-Commerce en Tiempo Real — Kafka · Cassandra · Spark · Streamlit

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Cassandra](https://img.shields.io/badge/Cassandra-1287B1?style=for-the-badge&logo=apachecassandra&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

> **Proyecto Final del curso de Big Data** — Maestría en Analítica de Datos, Universidad Tecnológica de Panamá.  
> Pipeline de datos en tiempo real de extremo a extremo que simula streaming de eventos de e-commerce sobre un dataset de **67.5 millones de filas**.

---

## 📌 Descripción

Este proyecto implementa una arquitectura completa de streaming para procesar y analizar eventos de comportamiento en e-commerce (vistas, carritos, compras) en tiempo real. Los eventos se producen fila por fila para simular tráfico en vivo, se consumen y persisten en una base de datos NoSQL, se procesan con Spark y se visualizan en un dashboard interactivo con Streamlit.

---

## 🏗️ Arquitectura

```
Dataset CSV (67.5M filas)
        │
        ▼
  [ producer.py ]         ← Simula flujo de eventos en tiempo real
  Apache Kafka Topic       ← Broker de mensajes (Dockerizado)
        │
        ▼
  [ consumer.py ]         ← Lee de Kafka, escribe en Cassandra + batches CSV
  Apache Cassandra         ← Persistencia NoSQL (Dockerizado)
        │
        ▼
  [ etl_spark.py ]        ← ETL con PySpark sobre la muestra limpia
  [ visualizador.py ]     ← Generación de gráficos desde los batches CSV
  [ streamlit_app.py ]    ← Dashboard interactivo
```

---

## 📂 Estructura del Repositorio

| Archivo | Descripción |
|---------|-------------|
| `producer.py` | Lee el CSV fila por fila y envía eventos al tópico de Kafka cada 0.1 segundos |
| `consumer.py` | Consume mensajes de Kafka, inserta en Cassandra y guarda batches CSV |
| `etl_spark.py` | ETL con PySpark — lectura y esquema del dataset limpio |
| `visualizador.py` | Genera 5 gráficos de análisis a partir de los batches consumidos |
| `streamlit_app.py` | Dashboard Streamlit interactivo con KPIs y visualizaciones |
| `proyecto_bigdata.ipynb` | Notebook de limpieza de datos — de 67.5M a 100K filas |
| `docker-compose.yml` | Infraestructura: Zookeeper + Kafka + Cassandra |
| `ecommerce_clean_sample.csv` | Muestra limpia de 100K filas usada para la simulación |

---

## 📊 Dashboard y Visualizaciones

| Gráfico | Descripción |
|---------|-------------|
| Eventos por tipo | Distribución de view · cart · purchase |
| Evolución diaria | Serie temporal por tipo de evento (noviembre 2019) |
| Distribución por hora | Histograma apilado — análisis de horas pico |
| Top 10 productos | Productos con más interacciones por tipo de evento |
| Top 10 usuarios | Usuarios más activos por comportamiento de sesión |

**KPIs monitoreados:** Total de eventos · Usuarios únicos · Sesiones únicas · Total vistas · Total compras · Tasa de conversión

---

## 🧪 Detalles Técnicos

- **Dataset:** REES46 E-Commerce behavior data — Noviembre 2019 (Kaggle)
  - Original: **67,501,979 filas** · 9 columnas
  - Muestra: **100,000 filas** (aleatorio estratificado, `random_state=42`)
- **Tópico Kafka:** `ecommerce_events` — serialización JSON, broker único
- **Cassandra keyspace:** `ecommerce` · tabla: `eventos`
- **Docker:** `confluentinc/cp-zookeeper:7.3.0` · `confluentinc/cp-kafka:7.3.0` · `cassandra:4.1`
- **Spark:** modo local con `findspark` para compatibilidad en Windows

---

## ⚙️ Cómo Ejecutar

```bash
# 1. Levantar infraestructura
docker-compose up -d

# 2. Producir eventos (simula flujo en tiempo real)
python producer.py

# 3. Consumir eventos → Cassandra + CSV
python consumer.py

# 4. Generar gráficos desde los batches
python visualizador.py

# 5. Lanzar dashboard Streamlit
streamlit run streamlit_app.py
```

---

## 🛠️ Stack Tecnológico

`Python` · `Apache Kafka` · `Apache Cassandra` · `Apache Spark (PySpark)` · `Docker` · `Streamlit` · `pandas` · `matplotlib` · `seaborn`
