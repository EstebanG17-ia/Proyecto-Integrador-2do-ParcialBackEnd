from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API FC Barcelona",
    description="API REST para el Proyecto Integrador - Desarrollo Frontend y Backend",
    version="1.0"
)

# Permitir conexiones desde el Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===========================
# HISTORIA
# ===========================

historia = {
    "titulo": "Historia del FC Barcelona",
    "secciones": [
        {
            "titulo": "Orígenes del Club",
            "descripcion": "El Fútbol Club Barcelona fue fundado el 29 de noviembre de 1899 por un grupo de jóvenes futbolistas liderados por el suizo Joan Gamper. Desde sus inicios desarrolló una identidad estrechamente vinculada a Cataluña y adoptó el lema 'Més que un club', representando valores deportivos, sociales y culturales."
        },
        {
            "titulo": "Fundación e Inicios (1899 - 1920)",
            "descripcion": "El club nació gracias a un anuncio publicado por Joan Gamper en una revista local. Durante sus primeras décadas destacó en competiciones regionales y en la temporada 1928-1929 conquistó la primera Liga de su historia."
        },
        {
            "titulo": "Supervivencia y Catalanismo (1930 - 1970)",
            "descripcion": "Durante la Guerra Civil Española el club atravesó momentos difíciles. A pesar de la represión política, el Barcelona se convirtió en un símbolo de la identidad catalana y consiguió importantes éxitos deportivos."
        },
        {
            "titulo": "El Dream Team (1988 - 2008)",
            "descripcion": "Con Johan Cruyff como entrenador el club conquistó cuatro Ligas consecutivas y obtuvo su primera Copa de Europa en Wembley en 1992. Posteriormente Ronaldinho devolvió la ilusión al barcelonismo."
        },
        {
            "titulo": "La Era de Messi",
            "descripcion": "Con Lionel Messi el Barcelona consiguió el histórico Sextete en 2009 y se consolidó como una referencia mundial gracias a su estilo de juego y filosofía deportiva."
        },
        {
            "titulo": "Un Club de sus Socios",
            "descripcion": "Actualmente el FC Barcelona sigue perteneciendo a más de 100,000 socios, manteniendo un modelo único entre los grandes clubes del mundo."
        }
    ]
}

# ===========================
# TROFEOS
# ===========================

trofeos = {
    "titulo": "Palmarés Oficial del FC Barcelona",
    "nacionales": [
        "29 Ligas de España",
        "32 Copas del Rey",
        "16 Supercopas de España",
        "2 Copas de la Liga",
        "3 Copas Eva Duarte"
    ],
    "internacionales": [
        "5 UEFA Champions League (1992, 2006, 2009, 2011 y 2015)",
        "5 Supercopas de la UEFA",
        "4 Recopas de Europa",
        "3 Mundiales de Clubes FIFA",
        "3 Copas de Ferias",
        "2 Copas Latinas"
    ]
}

# ===========================
# LEYENDAS
# ===========================

leyendas = {
    "titulo": "Leyendas del FC Barcelona",
    "introduccion": "El FC Barcelona ha contado con algunos de los mejores futbolistas de la historia, quienes marcaron distintas épocas y ayudaron a convertir al club en una referencia mundial.",

    "jugadores": [

        {
            "nombre": "Lionel Messi",
            "descripcion": "Máximo goleador histórico del club con 672 goles, 778 partidos y ganador de 35 títulos."
        },

        {
            "nombre": "Andrés Iniesta",
            "descripcion": "Figura del mediocampo azulgrana. Ganó 32 títulos y fue pieza clave en el éxito del equipo."
        },

        {
            "nombre": "Xavi Hernández",
            "descripcion": "Maestro del control del balón y referente del estilo de posesión del Barcelona."
        },

        {
            "nombre": "Carles Puyol",
            "descripcion": "Capitán histórico, símbolo de liderazgo, entrega y compromiso."
        },

        {
            "nombre": "Johan Cruyff",
            "descripcion": "Leyenda como jugador y entrenador. Revolucionó la filosofía futbolística del club."
        },

        {
            "nombre": "Ladislao Kubala",
            "descripcion": "La primera gran estrella del Barcelona y uno de los jugadores más importantes de la década de los cincuenta."
        },

        {
            "nombre": "Ronaldinho",
            "descripcion": "Revivió al Barcelona en los años 2000 conquistando la Champions League de 2006."
        },

        {
            "nombre": "Hristo Stoichkov",
            "descripcion": "Delantero búlgaro, Balón de Oro y figura del Dream Team."
        }

    ]
}

# ===========================
# ENDPOINTS
# ===========================

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API REST del FC Barcelona",
        "endpoints": [
            "/historia",
            "/trofeos",
            "/leyendas"
        ]
    }


@app.get("/historia")
def obtener_historia():
    return historia


@app.get("/trofeos")
def obtener_trofeos():
    return trofeos


@app.get("/leyendas")
def obtener_leyendas():
    return leyendas