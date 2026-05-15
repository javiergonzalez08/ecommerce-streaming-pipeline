import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import streamlit as st

# === CARGA DE DATOS ===
df = pd.read_csv("ecommerce_clean_sample.csv")
df["event_time"] = pd.to_datetime(df["event_time"])
df["event_type"] = df["event_type"].astype(str)
df["user_id"] = df["user_id"].astype(str)
df["user_session"] = df["user_session"].astype(str)

# === KPIs ===
total_eventos = len(df)
usuarios_unicos = df["user_id"].nunique()
sesiones_unicas = df["user_session"].nunique()
total_views = df[df["event_type"] == "view"].shape[0]
total_purchases = df[df["event_type"] == "purchase"].shape[0]
conversion_rate = (total_purchases / total_views * 100) if total_views else 0

# === DISEÑO DEL DASHBOARD ===
st.set_page_config(layout="wide")
st.title("📦 Dashboard de E-Commerce Simulado con Kafka")
st.markdown("Simulación de eventos de e-commerce procesados en tiempo real con Apache Kafka y almacenados en Cassandra.")

# === KPIs Visuales ===
st.markdown("### 🔢 KPIs")
col1, col2, col3 = st.columns(3)
col1.metric("Eventos Totales", total_eventos)
col2.metric("Usuarios Únicos", usuarios_unicos)
col3.metric("Sesiones Únicas", sesiones_unicas)

col4, col5 = st.columns(2)
col4.metric("Productos Vistos", total_views)
col5.metric("Productos Comprados", total_purchases)

st.metric("Tasa de Conversión", f"{conversion_rate:.2f}%")

# === GRÁFICO DE BARRAS ===
st.markdown("### 📊 Distribución de Eventos por Tipo")
event_counts = df["event_type"].value_counts()
fig1, ax1 = plt.subplots()
event_counts.plot(kind="bar", ax=ax1, color="steelblue")
ax1.set_ylabel("Cantidad")
ax1.set_xlabel("Tipo de Evento")
ax1.set_title("Cantidad de eventos por tipo")
st.pyplot(fig1)

# === WORDCLOUD DE SESIONES ===
st.markdown("### ☁️ Wordcloud de Sesiones")
text = " ".join(df["user_session"].tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
fig2, ax2 = plt.subplots()
ax2.imshow(wordcloud, interpolation="bilinear")
ax2.axis("off")
st.pyplot(fig2)

# === CONCLUSIONES ===
st.markdown("### 📌 Conclusiones")
st.markdown("""
- Se observan muchos eventos de tipo **view**, lo cual refleja que los usuarios exploran bastante.
- La **tasa de conversión** es un punto clave a monitorear para tomar decisiones de marketing.
- La **distribución de sesiones** indica buena actividad de navegación.
- La visualización ayuda a comprender el comportamiento general de los usuarios en la tienda.
""")

# === BOTÓN DE DESCARGA ===
st.markdown("### 💾 Descargar Dataset")
st.download_button(
    label="📥 Descargar CSV",
    data=df.to_csv(index=False),
    file_name="ecommerce_clean_sample.csv",
    mime="text/csv"
)
