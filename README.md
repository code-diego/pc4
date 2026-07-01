# PatitasApp — PC4

Plataforma de reporte de mascotas perdidas, buscador por imagen y red de cuidadores.
Proyecto en Flask + SQLite que aplica patrones de diseño.

## Ejecutar
```
pip install flask
python app.py
```
Abrir http://127.0.0.1:5000

## Patrones de diseño usados
- **Singleton** (`patterns/observer.py` → `GestorAlertas`): única instancia que centraliza el envío de alertas.
- **Observer** (`patterns/observer.py`): al reportar una mascota perdida, se notifica a los usuarios/cuidadores suscritos dentro del radio.
- **Builder** (`patterns/builder.py` → `ReporteBuilder`): construye el reporte de mascota paso a paso.
- **Factory** (`patterns/factory_busqueda.py`): crea la fuente de resultados según la intención (Adopción/Venta/Verificar).
- **Factory** (`patterns/factory_cuidador.py`): crea el tipo de cuidador según el rol.

## Módulos
1. Reporte de mascotas perdidas + avistamientos + alertas.
2. Buscador por imagen (solo interfaz; el algoritmo de matching no se implementa).
3. Red de cuidadores con roles, restricciones y reseñas.
