import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random



# Diccionario de palabras
words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

translations = {
    "gato": "cat",
    "perro": "dog",
    "manzana": "apple",
    "leche": "milk",
    "sol": "sun",

    "banano": "banana",
    "escuela": "school",
    "amigo": "friend",
    "ventana": "window",
    "amarillo": "yellow",

    "tecnologia": "technology",
    "universidad": "university",
    "informacion": "information",
    "pronunciacion": "pronunciation",
    "imaginacion": "imagination"
}

# Variables del juego
score = 0
mistakes = 0

print("=== JUEGO DE TRADUCCIÓN POR VOZ ===")
print("Niveles disponibles: facil, medio, dificil")     

level = input("Selecciona un nivel: ").lower()  #Dificultad

if level not in words_by_level:
    print("Nivel incorrecto")
    exit()

while mistakes < 3:

    spanish_word = random.choice(words_by_level[level])

    correct_word = translations[spanish_word]
    
    

    print("Palabra:", spanish_word)
    print("Habla en ingles...")

    duration = 4
    sample_rate = 44100

    audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

    sd.wait()

    wav.write("audio.wav", sample_rate, audio)
    recognizer = sr.Recognizer()

    with sr.AudioFile("audio.wav") as source:
        audio_data = recognizer.record(source)

    try:
        recognized = recognizer.recognize_google(
            audio_data,
            language="en-US"
        )

        recognized = recognized.lower()
        
        print("Dijiste: ", recognized)

        if recognized == correct_word:
            print("Correcto")
            score += 1
        
        else:

            print("Incorrecto")
            print("La respuesta correcta es: ", correct_word)

            mistakes += 1
        
    except:
        print("No se esntendio el audio")

        mistakes +=1

    print("Puntaje:", score)
    print("Errores:", mistakes)


print("Game over")
print("Puntaje final: ", score)
