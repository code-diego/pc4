class ReporteBuilder:
    def __init__(self):
        self.reporte = {
            "nombre": None,
            "especie": None,
            "raza": None,
            "foto": None,
            "descripcion": None,
            "lat": None,
            "lng": None,
            "radio": 1.0,
            "dueno": None,
        }

    def con_datos(self, nombre, especie, raza):
        self.reporte["nombre"] = nombre
        self.reporte["especie"] = especie
        self.reporte["raza"] = raza
        return self

    def con_foto(self, foto):
        self.reporte["foto"] = foto
        return self

    def con_descripcion(self, descripcion):
        self.reporte["descripcion"] = descripcion
        return self

    def con_ubicacion(self, lat, lng, radio):
        self.reporte["lat"] = lat
        self.reporte["lng"] = lng
        self.reporte["radio"] = radio
        return self

    def con_dueno(self, dueno):
        self.reporte["dueno"] = dueno
        return self

    def build(self):
        return self.reporte
