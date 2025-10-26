from flask import Flask
import random

app = Flask(__name__)

dep_tecknologies = ["Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas",
    "Elon Musk también aboga por la regulación de las redes sociales y la protección de los datos personales de los usuarios. Afirma que las redes sociales recopilan una enorme cantidad de información sobre nosotros, que luego puede utilizarse para manipular nuestros pensamientos y comportamientos",
    "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, para que pasemos el mayor tiempo posible viendo contenidos",
    "Una forma de combatir la dependencia tecnológica es buscar actividades que aporten placer y mejoren el estado de ánimo",
    "Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo",
    "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna",
    "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos"
]

@app.route("/")
def index():
    return f"""
    <div style="text-align:center; font-family:sans-serif; background-color:#e6f0ff; padding:30px;">
        <h1>¡Bienvenidos a mi sitio web!</h1>
        <ul style="list-style:none; padding:0;">
            <li><a href="/random_fact">¡Ver un dato aleatorio!</a></li>
            <li><a href="/coin">¡Lanzar una moneda!</a></li>
            <li><a href="/password">Generar una contraseña segura</a></li>
            <li><a href="/random_image">Mostrar una imagen aleatoria</a></li>
        </ul>
    </div>
    """
    
@app.route("/random_fact")
def random_fact():
    return f"<p>{random.choice(dep_tecknologies)}</p><a href='/'>Volver al inicio</a>"

@app.route("/coin")
def coin():
    result = random.choice(["Cara", "Cruz"])
    return f"<h2>El resultado del lanzamiento de la moneda es: {result}</h2><a href='/'>Volver al inicio</a>"

@app.route("/password")
def password():
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    contraseña = "".join(random.choice(caracteres) for _ in range(12))
    return f"<h2>Contraseña generada: {contraseña}</h2><a href='/'>Volver al inicio</a>"

@app.route("/random_image")
def random_image():
    imagenes = ["https://picsum.photos/300/200?random=1",
        "https://picsum.photos/300/200?random=2",
        "https://picsum.photos/300/200?random=3",
        "https://picsum.photos/300/200?random=4"
    ]
    imagen_selecc = random.choice(imagenes)
    return f"<img src='{imagen_selecc}' alt='Imagen aleatoria'><br><a href='/'>Volver al inicio</a>"

app.run(debug=True)
