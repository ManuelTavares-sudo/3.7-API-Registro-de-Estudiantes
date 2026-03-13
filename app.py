from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

# ─────────────────────────────────────────
# Configuración de la base de datos
# ─────────────────────────────────────────
DB_NAME = "estudiantes.db"

def get_db():
    """Abre una conexión a la base de datos."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Para obtener filas como diccionarios
    return conn

def init_db():
    """Crea la tabla si no existe."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre    TEXT    NOT NULL,
            carrera   TEXT    NOT NULL,
            semestre  INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Base de datos lista.")

# ─────────────────────────────────────────
# Endpoints
# ─────────────────────────────────────────

@app.route("/estudiantes", methods=["POST"])
def agregar_estudiante():
    """
    Registra un nuevo estudiante.

    Body JSON esperado:
    {
        "nombre":   "Ana López",
        "carrera":  "Ingeniería en Sistemas",
        "semestre": 4
    }
    """
    datos = request.get_json()

    # Validación básica
    if not datos:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON."}), 400

    nombre   = datos.get("nombre")
    carrera  = datos.get("carrera")
    semestre = datos.get("semestre")

    if not nombre or not carrera or semestre is None:
        return jsonify({"error": "Los campos 'nombre', 'carrera' y 'semestre' son obligatorios."}), 400

    if not isinstance(semestre, int) or semestre < 1:
        return jsonify({"error": "'semestre' debe ser un número entero mayor a 0."}), 400

    # Insertar en la base de datos
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO estudiantes (nombre, carrera, semestre) VALUES (?, ?, ?)",
        (nombre, carrera, semestre)
    )
    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "mensaje": "Estudiante registrado correctamente.",
        "estudiante": {
            "id":       nuevo_id,
            "nombre":   nombre,
            "carrera":  carrera,
            "semestre": semestre
        }
    }), 201


@app.route("/estudiantes", methods=["GET"])
def obtener_estudiantes():
    """
    Devuelve la lista completa de estudiantes registrados.

    Respuesta JSON:
    {
        "total": 2,
        "estudiantes": [ { "id": 1, "nombre": "...", ... }, ... ]
    }
    """
    conn = get_db()
    filas = conn.execute("SELECT * FROM estudiantes ORDER BY id").fetchall()
    conn.close()

    estudiantes = [dict(fila) for fila in filas]

    return jsonify({
        "total": len(estudiantes),
        "estudiantes": estudiantes
    }), 200


# ─────────────────────────────────────────
# Punto de entrada
# ─────────────────────────────────────────
if __name__ == "__main__":
    init_db()
    print("🚀 API corriendo en http://127.0.0.1:5000")
    app.run(debug=True)
