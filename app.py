tareas = ["Revisar los apuntes de clase", "Organizar las actividades de la semana"]

print("Gestor de tareas")
for numero, tarea in enumerate(tareas, start=1):
    print(f"{numero}. {tarea}")