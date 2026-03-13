# 📚 API de Registro de Estudiantes — Flask + SQLite

## Requisitos

```bash
pip install flask
```

---

## Cómo ejecutar

```bash
python app.py
```

La API quedará disponible en: `http://127.0.0.1:5000`

---

## Endpoints

### ➕ POST /estudiantes — Registrar un estudiante

**URL:** `http://127.0.0.1:5000/estudiantes`  
**Método:** `POST`  
**Content-Type:** `application/json`

**Body:**
```json
{
    "nombre":   "Ana López",
    "carrera":  "Ingeniería en Sistemas",
    "semestre": 4
}
```

**Respuesta exitosa (201):**
```json
{
    "mensaje": "Estudiante registrado correctamente.",
    "estudiante": {
        "id": 1,
        "nombre": "Ana López",
        "carrera": "Ingeniería en Sistemas",
        "semestre": 4
    }
}
```

---

### 📋 GET /estudiantes — Consultar todos los estudiantes

**URL:** `http://127.0.0.1:5000/estudiantes`  
**Método:** `GET`

**Respuesta exitosa (200):**
```json
{
    "total": 2,
    "estudiantes": [
        { "id": 1, "nombre": "Ana López",    "carrera": "Ingeniería en Sistemas", "semestre": 4 },
        { "id": 2, "nombre": "Luis Pérez",   "carrera": "Administración",          "semestre": 2 }
    ]
}
```

---

## Probar con cURL

```bash
# Agregar estudiante
curl -X POST http://127.0.0.1:5000/estudiantes \
     -H "Content-Type: application/json" \
     -d '{"nombre":"Ana López","carrera":"Ingeniería en Sistemas","semestre":4}'

# Consultar todos
curl http://127.0.0.1:5000/estudiantes
```

---

## Estructura del proyecto

```
proyecto/
├── app.py            ← API principal
├── estudiantes.db    ← Base de datos SQLite (se crea automáticamente)
└── README.md
```

---

## Conceptos que aprenderás

| Concepto | Dónde se aplica |
|---|---|
| Rutas Flask (`@app.route`) | Definición de endpoints GET y POST |
| `request.get_json()` | Leer el cuerpo JSON de la petición |
| `jsonify()` | Devolver respuestas en formato JSON |
| `sqlite3` | Conexión y operaciones con base de datos |
| SQL básico | `CREATE TABLE`, `INSERT INTO`, `SELECT` |
| Códigos HTTP | 200 OK, 201 Created, 400 Bad Request |
