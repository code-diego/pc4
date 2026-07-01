class Cuidador:
    rol = "Cuidador"
    requiere_certificacion = False

    def __init__(self, especies, tamanos, medicamentos):
        self.especies = especies
        self.tamanos = tamanos
        self.medicamentos = medicamentos

    def descripcion(self):
        return self.rol


class CuidadorSolidario(Cuidador):
    rol = "Cuidador Solidario"


class CuidadorProfesional(Cuidador):
    rol = "Cuidador Profesional"
    requiere_certificacion = True


class CuidadorEspecializado(Cuidador):
    rol = "Cuidador Especializado"
    requiere_certificacion = True

    def __init__(self, especies, tamanos, medicamentos):
        super().__init__(especies, tamanos, True)


def crear_cuidador(rol, especies, tamanos, medicamentos):
    clases = {
        "solidario": CuidadorSolidario,
        "profesional": CuidadorProfesional,
        "especializado": CuidadorEspecializado,
    }
    return clases[rol](especies, tamanos, medicamentos)
