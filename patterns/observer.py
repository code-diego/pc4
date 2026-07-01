from math import sqrt

from db import get_db


def distancia_km(lat1, lng1, lat2, lng2):
    dx = lat1 - lat2
    dy = lng1 - lng2
    return sqrt(dx * dx + dy * dy) * 111


class Observador:
    def notificar(self, reporte):
        raise NotImplementedError


class UsuarioObservador(Observador):
    def __init__(self, id, nombre, lat, lng):
        self.id = id
        self.nombre = nombre
        self.lat = lat
        self.lng = lng

    def notificar(self, reporte):
        d = distancia_km(self.lat, self.lng, reporte["lat"], reporte["lng"])
        if d <= reporte["radio"]:
            conn = get_db()
            conn.execute(
                "INSERT INTO alertas (usuario_id, mensaje) VALUES (?, ?)",
                (self.id, f"Mascota perdida cerca: {reporte['nombre']} ({reporte['especie']}) a {d:.1f} km"),
            )
            conn.commit()
            conn.close()
            return True
        return False


class GestorAlertas:
    _instancia = None

    @classmethod
    def instancia(cls):
        if cls._instancia is None:
            cls._instancia = GestorAlertas()
        return cls._instancia

    def observadores(self):
        conn = get_db()
        obs = []
        for f in conn.execute(
            "SELECT id, nombre, lat, lng FROM usuarios WHERE alertas_activas = 1 AND lat IS NOT NULL"
        ):
            obs.append(UsuarioObservador(f["id"], f["nombre"], f["lat"], f["lng"]))
        for f in conn.execute(
            "SELECT id, nombre, lat, lng FROM cuidadores WHERE alertas_activas = 1 AND lat IS NOT NULL"
        ):
            obs.append(UsuarioObservador(f["id"], f["nombre"], f["lat"], f["lng"]))
        conn.close()
        return obs

    def notificar(self, reporte):
        notificados = 0
        for obs in self.observadores():
            if obs.notificar(reporte):
                notificados += 1
        return notificados
