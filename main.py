from flask import Flask, render_template, request, jsonify
import random
import time

app = Flask(__name__)

# 🧠 15 acertijos
acertijos = [
    {"pregunta":"Un tren eléctrico va hacia el norte. ¿Hacia dónde va el humo?","respuestas":["no hay humo","no existe humo","no hay","a ningun lado"],"pista":"Es eléctrico."},
    {"pregunta":"Un hombre muere y el cirujano dice: 'No puedo operarlo, es mi hijo'. ¿Quién es?","respuestas":["madre","la madre","mamá","su mamá","su madre"],"pista":"No todos los cirujanos son hombres."},
    {"pregunta":"Dos padres y dos hijos van a pescar y solo hay 3 personas. ¿Cómo es posible?","respuestas":["abuelo padre hijo","3 generaciones","el abuelo el padre y el hijo"],"pista":"Generaciones."},
    {"pregunta":"¿Qué sube pero nunca baja?","respuestas":["edad","la edad"],"pista":"Tiempo."},
    {"pregunta":"Si me nombras, desaparezco. ¿Qué soy?","respuestas":["silencio"],"pista":"No se escucha."},
    {"pregunta":"Cuanto más quitas, más grande se vuelve. ¿Qué es?","respuestas":["agujero","un agujero"],"pista":"Vacío."},
    {"pregunta":"¿Qué tiene agujas pero no cose?","respuestas":["reloj","un reloj"],"pista":"Tiempo."},
    {"pregunta":"Blanco por dentro, verde por fuera. ¿Qué es?","respuestas":["pera","una pera"],"pista":"Fruta."},
    {"pregunta":"¿Qué puedes romper sin tocarlo?","respuestas":["promesa","una promesa"],"pista":"Palabra."},
    {"pregunta":"Corre pero no tiene piernas. ¿Qué es?","respuestas":["agua","el agua"],"pista":"Fluye."},
    {"pregunta":"Tiene ciudades pero no casas. ¿Qué es?","respuestas":["mapa","un mapa"],"pista":"Representación."},
    {"pregunta":"¿Qué se llena pero no pesa?","respuestas":["globo","un globo"],"pista":"Inflable."},
    {"pregunta":"¿Qué tiene llave pero no abre puerta?","respuestas":["piano","un piano"],"pista":"Música."},
    {"pregunta":"¿Qué animal duerme con una sola pierna?","respuestas":["flamenco"],"pista":"Rosa."},
    {"pregunta":"¿Qué siempre sube y nunca baja?","respuestas":["edad","la edad"],"pista":"Tiempo humano."}
]

# 💻 frases de programación
frases_programacion = [
    "💻 El mejor código es el que no necesitas escribir.",
    "🧠 Si lo entiendes, lo puedes programar.",
    "⚡ Primero hazlo funcionar, luego optimiza.",
    "🐞 Un bug es una lección disfrazada.",
    "🔥 Código simple > código complicado.",
    "🚀 Siempre deja el código mejor de lo que estaba.",
    "⌛ No optimices antes de tiempo.",
    "🧩 Divide el problema en partes pequeñas.",
    "💡 Programar es resolver problemas.",
    "🛠️ Debugging = ser detective."
]

# Estado global
puntos = 0
vidas = 5
racha = 0
inicio_juego = time.time()
acertijo_actual = random.choice(acertijos)

def obtener_frase_programacion():
    return random.choice(frases_programacion)

def reiniciar_juego():
    global puntos, vidas, racha, inicio_juego, acertijo_actual

    puntos = 0
    vidas = 5
    racha = 0
    inicio_juego = time.time()
    acertijo_actual = random.choice(acertijos)

@app.route("/")
def home():
    reiniciar_juego()

    return render_template(
        "index.html",
        pregunta=acertijo_actual["pregunta"],
        puntos=puntos,
        vidas=vidas
    )

@app.route("/reset")
def reset():
    reiniciar_juego()
    return jsonify({"ok": True})

@app.route("/responder", methods=["POST"])
def responder():

    global puntos, vidas, racha, acertijo_actual

    respuesta = request.json["respuesta"].lower().strip()

    # tiempo agotado
    if time.time() - inicio_juego >= 300:
        return jsonify({
            "fin": True,
            "mensaje": "⏰ Tiempo terminado",
            "puntos": puntos,
            "vidas": vidas,
            "racha": racha
        })

    correcto = any(
        respuesta == r.lower()
        for r in acertijo_actual["respuestas"]
    )

    if correcto:
        puntos += 10
        racha += 1
        mensaje = "✔ Correcto 🔥"
    else:
        vidas -= 1
        racha = 0
        mensaje = "❌ Incorrecto. Pista: " + acertijo_actual["pista"]

    if vidas <= 0:
        return jsonify({
            "fin": True,
            "mensaje": "💀 Sin vidas",
            "puntos": puntos,
            "vidas": vidas,
            "racha": racha
        })

    acertijo_actual = random.choice(acertijos)

    return jsonify({
        "fin": False,
        "mensaje": mensaje,
        "puntos": puntos,
        "vidas": vidas,
        "racha": racha,
        "pregunta": acertijo_actual["pregunta"],
        "dato_curioso": obtener_frase_programacion()
    })

if __name__ == "__main__":
    app.run(debug=True)