import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import random

# Conexión local a la DB de la simulación
conn = sqlite3.connect("ventas.db")
cursor = conn.cursor()

# Creamos la tabla de transacciones de la empresa
cursor.execute("""
CREATE TABLE IF NOT EXISTS transacciones (
    id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT,
    id_cliente INTEGER,
    categoria_producto TEXT,
    monto_total REAL,
    metodo_pago TEXT,
    sucursal TEXT
)
""")

# Generamos 200 registros semi-aleatorios con duplicados y nulos estratégicos
categorias = ['Electrónica', 'Indumentaria', 'Hogar', 'Deportes']
metodos = ['Tarjeta de Crédito', 'Transferencia', 'Efectivo', None]
sucursales = ['Córdoba Centro', 'Buenos Aires Norte', 'Mendoza Plaza', 'Córdoba Centro']

base_date = datetime(2026, 1, 1)
registros = []

for i in range(200):
    fecha = (base_date + timedelta(days=random.randint(0, 90))).strftime('%Y-%m-%d')
    id_cliente = random.randint(1001, 1050)
    cat = random.choice(categorias)
    monto = round(random.uniform(1500, 85000), 2) if random.random() > 0.05 else None # 5% de nulos
    metodo = random.choice(metodos)
    sucursal = random.choice(sucursales)
    registros.append((fecha, id_cliente, cat, monto, metodo, sucursal))

cursor.executemany("""
INSERT INTO transacciones (fecha, id_cliente, categoria_producto, monto_total, metodo_pago, sucursal)
VALUES (?, ?, ?, ?, ?, ?)
""", registros)

# Duplicamos algunos registros a propósito para simular errores de sistema
cursor.execute("""
INSERT INTO transacciones (fecha, id_cliente, categoria_producto, monto_total, metodo_pago, sucursal)
SELECT fecha, id_cliente, categoria_producto, monto_total, metodo_pago, sucursal FROM transacciones LIMIT 10
""")

conn.commit()
conn.close()
print("Base de datos 'ventas.db' creada con éxito")