from mini_tracker import iniciar_tarea, detener_tarea, consultar_total

iniciar_tarea("Desarrollo de API")
detener_tarea(2.5)
iniciar_tarea("Documentación")
detener_tarea(1.5)

total = consultar_total()
print(f"Tiempo total acumulado: {total} h") # Resultado esperado: 4.0 h