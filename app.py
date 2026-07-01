import os

from flask import Flask, render_template, request, redirect, url_for

from db import get_db, init_db
from patterns.builder import ReporteBuilder
from patterns.observer import GestorAlertas
from patterns.factory_busqueda import crear_fuente
from patterns.factory_cuidador import crear_cuidador

UPLOAD_DIR = os.path.join("static", "uploads")

app = Flask(__name__)
os.makedirs(UPLOAD_DIR, exist_ok=True)


def guardar_foto(archivo):
    if archivo and archivo.filename:
        archivo.save(os.path.join(UPLOAD_DIR, archivo.filename))
        return archivo.filename
    return None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/reportar", methods=["GET", "POST"])
def reportar():
    if request.method == "POST":
        foto = guardar_foto(request.files.get("foto"))
        reporte = (
            ReporteBuilder()
            .con_datos(request.form["nombre"], request.form["especie"], request.form["raza"])
            .con_foto(foto)
            .con_descripcion(request.form["descripcion"])
            .con_ubicacion(
                float(request.form["lat"]),
                float(request.form["lng"]),
                float(request.form["radio"]),
            )
            .con_dueno(request.form["dueno"])
            .build()
        )

        conn = get_db()
        conn.execute(
            """INSERT INTO mascotas_perdidas
               (nombre, especie, raza, foto, descripcion, lat, lng, radio, dueno)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                reporte["nombre"], reporte["especie"], reporte["raza"], reporte["foto"],
                reporte["descripcion"], reporte["lat"], reporte["lng"],
                reporte["radio"], reporte["dueno"],
            ),
        )
        conn.commit()
        conn.close()

        notificados = GestorAlertas.instancia().notificar(reporte)
        return redirect(url_for("alertas", nuevos=notificados))

    return render_template("reportar.html")


@app.route("/avistamiento", methods=["GET", "POST"])
def avistamiento():
    if request.method == "POST":
        foto = guardar_foto(request.files.get("foto"))
        conn = get_db()
        conn.execute(
            "INSERT INTO avistamientos (foto, lat, lng, descripcion) VALUES (?, ?, ?, ?)",
            (foto, float(request.form["lat"]), float(request.form["lng"]), request.form["descripcion"]),
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("avistamiento.html")


@app.route("/alertas")
def alertas():
    conn = get_db()
    filas = conn.execute("SELECT * FROM alertas ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("alertas.html", alertas=filas, nuevos=request.args.get("nuevos"))


@app.route("/buscador", methods=["GET", "POST"])
def buscador():
    if request.method == "POST":
        guardar_foto(request.files.get("imagen"))
        fuente = crear_fuente(request.form["intencion"])
        return render_template("resultados.html", resultado=fuente.buscar())
    return render_template("buscador.html")


@app.route("/cuidadores", methods=["GET", "POST"])
def cuidadores():
    conn = get_db()
    if request.method == "POST":
        c = crear_cuidador(
            request.form["rol"],
            ",".join(request.form.getlist("especies")),
            ",".join(request.form.getlist("tamanos")),
            "medicamentos" in request.form,
        )
        conn.execute(
            """INSERT INTO cuidadores
               (nombre, rol, especies, tamanos, medicamentos, documento, alertas_activas, lat, lng, verificado)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                request.form["nombre"], c.rol, c.especies, c.tamanos,
                int(c.medicamentos), request.form["documento"],
                1 if "alertas_activas" in request.form else 0,
                float(request.form["lat"]), float(request.form["lng"]),
                1 if request.form["documento"] else 0,
            ),
        )
        conn.commit()

    filas = conn.execute("SELECT * FROM cuidadores ORDER BY id DESC").fetchall()
    promedios = {}
    for f in filas:
        r = conn.execute(
            "SELECT AVG(puntaje) AS prom FROM resenas WHERE cuidador_id = ?", (f["id"],)
        ).fetchone()
        promedios[f["id"]] = round(r["prom"], 1) if r["prom"] else None
    conn.close()
    return render_template("cuidadores.html", cuidadores=filas, promedios=promedios)


@app.route("/resena/<int:cuidador_id>", methods=["POST"])
def resena(cuidador_id):
    conn = get_db()
    conn.execute(
        "INSERT INTO resenas (cuidador_id, puntaje, comentario) VALUES (?, ?, ?)",
        (cuidador_id, int(request.form["puntaje"]), request.form["comentario"]),
    )
    conn.commit()
    conn.close()
    return redirect(url_for("cuidadores"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
