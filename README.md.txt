# Mini Tracker - Versión Funcional

Este paquete permite rastrear el tiempo de tareas utilizando un enfoque de programación funcional en Python.

## Flujo de Trabajo
El paquete expone funciones para iniciar y detener tareas, acumulando el tiempo en un contador central.

## Implementación Técnica
Se utiliza una **variable de estado global** llamada `tiempo_total_acumulado` para almacenar el progreso.
- La función `detener_tarea` hace uso de la palabra clave `global` para modificar este estado.
- La interfaz pública (`__init__.py`) protege la variable global, exponiendo solo las funciones de lógica de negocio.