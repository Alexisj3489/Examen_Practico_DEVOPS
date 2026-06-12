import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

# Variables de entorno
APP_NAME = os.getenv('APP_NAME', 'MiAppDevOps')
APP_VERSION = os.getenv('APP_VERSION', '1.0.0')

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'db'),
            database=os.getenv('DB_NAME', 'devops_db'),
            user=os.getenv('DB_USER', 'usuario'),
            password=os.getenv('DB_PASSWORD', 'password')
        )
        return conn
    except Exception as e:
        return None

@app.route('/')
def index():
    conn = get_db_connection()
    status = "Conectado" if conn else "Error de conexión"
    if conn:
        conn.close()
    
    return jsonify({
        "nombre_aplicacion": APP_NAME,
        "version_actual": APP_VERSION,
        "estado_conexion_postgresql": status
    })

@app.route('/productos')
def productos():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "No hay conexión a la base de datos"}), 500
    
    cur = conn.cursor()
    cur.execute('SELECT * FROM productos;')
    rows = cur.fetchall()
    cur.close()
    conn.close()

    productos_list = []
    for row in rows:
        productos_list.append({
            "id": row[0],
            "nombre": row[1],
            "precio": float(row[2]),
            "stock": row[3]
        })

    return jsonify(productos_list)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)