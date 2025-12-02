import random

preguntas_realizadas = int(input("Ingrese la cantidad de preguntas realizadas: "))
preguntas_correctas = random.randint(0, preguntas_realizadas)
porcentaje = (preguntas_correctas / preguntas_realizadas) * 100

if porcentaje >= 90:
    print(f"Nivel maximo obtenido\nEl numero de respuestas correctas es: {preguntas_correctas}\nEl porcentaje obtenido es: {porcentaje:.2f}%")
elif 75 <= porcentaje <90:
    print(f"Nivel medio obtenido\nEl numero de respuestas correctas es: {preguntas_correctas}\nEl porcentaje obtenido es: {porcentaje:.2f}%")
elif 50 <= porcentaje <75:
    print(f"Nivel regular obtenido\nEl numero de respuestas correctas es: {preguntas_correctas}\nEl porcentaje obtenido es: {porcentaje:.2f}%")
elif porcentaje < 50:
    print(f"Fuera de nivel\nEl numero de respuestas correctas es: {preguntas_correctas}\nEl porcentaje obtenido es: {porcentaje:.2f}%")
    