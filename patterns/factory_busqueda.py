from db import get_db


class FuenteResultados:
    def buscar(self):
        raise NotImplementedError


class FuenteAdopcion(FuenteResultados):
    def buscar(self):
        return {
            "intencion": "Adopcion",
            "origen": "Catalogo de protectoras/ONGs",
            "items": [
                {"nombre": "Firulais", "detalle": "ONG Patitas Felices"},
                {"nombre": "Michi", "detalle": "Refugio Esperanza Animal"},
            ],
        }


class FuenteVenta(FuenteResultados):
    def buscar(self):
        return {
            "intencion": "Venta",
            "origen": "Criaderos comerciales certificados",
            "items": [
                {"nombre": "Labrador cachorro", "detalle": "Criadero Los Andes (Cert. 001)"},
                {"nombre": "Bulldog cachorro", "detalle": "Criadero Real Can (Cert. 045)"},
            ],
        }


class FuenteVerificar(FuenteResultados):
    def buscar(self):
        conn = get_db()
        filas = conn.execute(
            "SELECT nombre, especie, raza FROM mascotas_perdidas"
        ).fetchall()
        conn.close()
        return {
            "intencion": "Verificar Perdida",
            "origen": "Base de datos de alertas activas",
            "items": [
                {"nombre": f["nombre"], "detalle": f"{f['especie']} - {f['raza']}"}
                for f in filas
            ],
        }


def crear_fuente(intencion):
    fuentes = {
        "adopcion": FuenteAdopcion,
        "venta": FuenteVenta,
        "verificar": FuenteVerificar,
    }
    return fuentes[intencion]()
