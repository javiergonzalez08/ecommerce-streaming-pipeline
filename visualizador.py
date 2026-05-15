import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuraciones de estilo
sns.set(style="whitegrid")

# Ruta de los archivos CSV generados por el consumer
ruta_archivos = "C:/Users/Dell/Documents/proyectobigdata/batches/"
todos_los_csv = glob.glob(os.path.join(ruta_archivos, "*.csv"))

# Leer y combinar los CSV
df = pd.concat((pd.read_csv(f) for f in todos_los_csv), ignore_index=True)

# Procesamiento de fechas
df["event_time"] = pd.to_datetime(df["event_time"])
df["fecha"] = df["event_time"].dt.date
df["hora"] = df["event_time"].dt.hour


# Gráfico 1: Cantidad de eventos por tipo
plt.figure(figsize=(10, 5))
sns.countplot(data=df, x="event_type", order=df["event_type"].value_counts().index)
plt.title("Cantidad de eventos por tipo")
plt.xlabel("Tipo de evento")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig("eventos_por_tipo.png")
plt.close()

# Gráfico 2: Evolución diaria de eventos por tipo
df_por_dia = df.groupby(["fecha", "event_type"]).size().reset_index(name="cantidad")
plt.figure(figsize=(12, 6))
sns.lineplot(data=df_por_dia, x="fecha", y="cantidad", hue="event_type", marker="o")
plt.title("Evolución de eventos por día")
plt.xlabel("Fecha")
plt.ylabel("Cantidad")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("eventos_por_dia.png")
plt.close()

# Gráfico 3: Eventos por hora del día
plt.figure(figsize=(10, 5))
sns.histplot(data=df, x="hora", hue="event_type", multiple="stack", bins=24)
plt.title("Distribución de eventos por hora del día")
plt.xlabel("Hora")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig("eventos_por_hora.png")
plt.close()

# Gráfico 4: Top 10 usuarios con más eventos (si existe user_id)
if "user_id" in df.columns:
    top_users = df["user_id"].value_counts().head(10).index
    df_top_users = df[df["user_id"].isin(top_users)]
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df_top_users, y="user_id", order=top_users, hue="event_type")
    plt.title("Top 10 usuarios con más eventos")
    plt.xlabel("Cantidad de eventos")
    plt.ylabel("Usuario")
    plt.tight_layout()
    plt.savefig("eventos_por_usuario.png")
    plt.close()

# Gráfico 5: Top 10 productos con más interacción (si existe product_id)
if "product_id" in df.columns:
    top_products = df["product_id"].value_counts().head(10).index
    df_top_products = df[df["product_id"].isin(top_products)]
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df_top_products, y="product_id", order=top_products, hue="event_type")
    plt.title("Top 10 productos con más interacción")
    plt.xlabel("Cantidad de eventos")
    plt.ylabel("Producto")
    plt.tight_layout()
    plt.savefig("eventos_por_producto.png")
    plt.close()

print(" ¡Gráficos generados exitosamente!")

print("Cargando archivos de la carpeta ./batches/...")
print("Archivos encontrados:", todos_los_csv)

