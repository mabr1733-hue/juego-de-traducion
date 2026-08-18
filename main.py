import random
import speech_recognition as sr

# Palabras por nivel
niveles = {
    "facil": {
        "casa": "house",
        "perro": "dog",
        "gato": "cat",
        "agua": "water",
        "sol": "sun"
    },
    "medio": {
        "escuela": "school",
        "amigo": "friend",
        "comida": "food",
        "familia": "family",
        "ventana": "window"
    },
    "dificil": {
        "montaña": "mountain",
        "biblioteca": "library",
        "computadora": "computer",
        "mariposa": "butterfly",
        "aventura": "adventure"
    }
}

reconocedor = sr.Recognizer()

puntaje_total = 0

print("====================================")
print("      JUEGO DE TRADUCCIÓN")
print("====================================")
print("Pronuncia la traducción en inglés.")
print()

# Elegir nivel
print("Selecciona un nivel:")
print("1. Fácil")
print("2. Medio")
print("3. Difícil")

opcion = input("Escribe 1, 2 o 3: ")

if opcion == "1":
    nivel = "facil"
elif opcion == "2":
    nivel = "medio"
else:
    nivel = "dificil"

palabras = niveles[nivel]

print()
print("Nivel seleccionado: " + nivel.upper())
print("Tienes 5 palabras.")
print()

for ronda in range(1, 6):

    palabra_espanol = random.choice(list(palabras.keys()))
    respuesta_correcta = palabras[palabra_espanol]

    print("Ronda " + str(ronda) + " de 5")
    print("Traduce: " + palabra_espanol)
    print("Habla ahora...")

    try:
        with sr.Microphone() as fuente:

            reconocedor.adjust_for_ambient_noise(
                fuente,
                duration=1
            )

            audio = reconocedor.listen(fuente)

        print("Reconociendo...")

        respuesta = reconocedor.recognize_google(
            audio,
            language="en-US"
        )

        respuesta = respuesta.lower().strip()

        print("Dijiste: " + respuesta)

        if respuesta == respuesta_correcta:
            print("¡Correcto!")
            puntaje_total = puntaje_total + 1
        else:
            print("Incorrecto.")
            print("La respuesta era: " + respuesta_correcta)

    except sr.UnknownValueError:
        print("No pude entender tu voz.")

    except sr.RequestError:
        print("Error de conexión con el reconocimiento de voz.")

    print("--------------------------------")

print()
print("============= RESULTADO =============")
print("Nivel: " + nivel.upper())
print("Puntaje: " + str(puntaje_total) + "/5")

if puntaje_total == 5:
    print("¡Perfecto!")

elif puntaje_total >= 3:
    print("¡Muy bien!")

else:
    print("Sigue practicando.")

print("======================================")
