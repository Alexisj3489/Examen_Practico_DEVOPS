from flask import Flask
import psycopg2
from psycopg2.errors import UndefinedTable

app = Flask(__name__)
VERSION = "1.0.0"

def get_db_connection():
    return psycopg2.connect(
        host="db",
        database="taller_db",
        user="admin",
        password="12345"
    )

@app.route("/")
def index():
    try:
        conexion = get_db_connection()
        cursor = conexion.cursor()
        
        # Verificar versión de PostgreSQL
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()[0]

        # Consultar la tabla de productos (exigido en el examen)
        html_productos = ""
        try:
            cursor.execute("SELECT id, nombre, precio, stock FROM productos;")
            productos = cursor.fetchall()
            html_productos = "<h3>Productos en Base de Datos:</h3><ul class='user-list'>"
            for p in productos:
                html_productos += f"""
                <li class='user-item'>
                    <span class='user-name'>{p[1]} (Stock: {p[3]})</span>
                    <span class='user-id'>${p[2]}</span>
                </li>
                """
            html_productos += "</ul>"
        except UndefinedTable:
            conexion.rollback()
            html_productos = "<p class='no-table'><em>⚠️ La tabla 'productos' aún no existe. Verifica tu init.sql.</em></p>"

        cursor.close()
        conexion.close()

        return f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Examen DevOps - Flask</title>
            <link href="https://fonts.googleapis.com/css2?family=Segoe+UI:wght@400;600;700&display=swap" rel="stylesheet">
            <style>
                body {{ font-family: 'Segoe UI', sans-serif; background-color: #f4f6f9; margin: 0; padding: 40px; display: flex; justify-content: center; }}
                .container {{ background: white; max-width: 550px; width: 100%; padding: 35px; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,0.07); border: 1px solid #e1e8ed; }}
                h1 {{ color: #1e293b; margin: 0; font-size: 26px; }}
                h2 {{ font-size: 14px; background: #e2e8f0; color: #475569; padding: 5px 12px; border-radius: 20px; display: inline-block; margin: 10px 0 20px 0; }}
                .status-box {{ padding: 12px 15px; border-radius: 10px; font-weight: 600; background-color: #ecfdf5; color: #059669; border: 1px solid #a7f3d0; }}
                .db-version {{ font-size: 11px; color: #64748b; background: #f8fafc; padding: 8px 12px; border-radius: 8px; margin-top: 10px; word-break: break-all; }}
                hr {{ border: 0; border-top: 2px solid #f1f5f9; margin: 20px 0; }}
                .user-list {{ list-style: none; padding: 0; }}
                .user-item {{ background: #f8fafc; padding: 12px 16px; border-radius: 8px; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; border: 1px solid #e2e8f0; }}
                .user-name {{ color: #1e293b; font-weight: 600; }}
                .user-id {{ background: #10b981; color: white; font-size: 12px; font-weight: bold; padding: 4px 10px; border-radius: 6px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🚀 Examen DevOps - Flask</h1>
                <h2>Versión de la App: {VERSION}</h2>
                <div class="status-box">✅ Conexión a Base de Datos Exitosa</div>
                <div class="db-version">{db_version}</div>
                <hr>
                {html_productos}
            </div>
        </body>
        </html>
        """
    except Exception as e:
        return f"<html><body><h1>❌ Error de Conexión:</h1><p>{str(e)}</p></body></html>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)