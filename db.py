import sqlite3

DB_NAME = "pc4.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            lat REAL,
            lng REAL,
            alertas_activas INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS mascotas_perdidas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            especie TEXT,
            raza TEXT,
            foto TEXT,
            descripcion TEXT,
            lat REAL,
            lng REAL,
            radio REAL DEFAULT 1.0,
            dueno TEXT
        );

        CREATE TABLE IF NOT EXISTS avistamientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            foto TEXT,
            lat REAL,
            lng REAL,
            descripcion TEXT
        );

        CREATE TABLE IF NOT EXISTS alertas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            mensaje TEXT
        );

        CREATE TABLE IF NOT EXISTS cuidadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            rol TEXT,
            especies TEXT,
            tamanos TEXT,
            medicamentos INTEGER DEFAULT 0,
            documento TEXT,
            alertas_activas INTEGER DEFAULT 1,
            lat REAL,
            lng REAL,
            verificado INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS resenas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cuidador_id INTEGER,
            puntaje INTEGER,
            comentario TEXT
        );
        """
    )

    conn.commit()
    conn.close()
