"""Genera el audio de cada lección (MP3) a partir de su guion.md, un fichero por sección (## ...).

El guion es el texto que "dice" el profesor: frases cortas, sin código, escrito para oírse.
Sirve para la pestaña Audio de la app y como voz en off de los vídeos de YouTube.

Uso (en el PC, una sola vez):  pip install edge-tts
Después:                        python src\\generar_audio.py            (todas las lecciones)
                                python src\\generar_audio.py 01_       (solo las que empiecen así)

Motores de voz, por orden de preferencia:
  1. OpenAI (la voz más natural). Se usa si existe la variable de entorno OPENAI_API_KEY.
     De pago por uso. La clave NUNCA se escribe en el código.
  2. edge-tts: voces neuronales de Microsoft, gratis (pip install edge-tts).
  3. pyttsx3: la voz de Windows, sin Internet, genera WAV (pip install pyttsx3).
Para forzar uno:  python src\\generar_audio.py --motor edge   (openai | edge | pyttsx3)
Con --rehacer vuelve a generar los audios que ya existen.
"""
import asyncio
import json
import os
import re
import sys
import urllib.request

from banco import DATA_DIR

VOZ = "es-ES-AlvaroNeural"   # otras: es-ES-ElviraNeural, es-ES-XimenaNeural
VELOCIDAD = "-5%"            # un poco más pausado, para seguir la explicación

OPENAI_MODELO = "gpt-4o-mini-tts"
OPENAI_VOZ = "onyx"          # otras: alloy, ash, ballad, coral, echo, fable, nova, sage, shimmer
OPENAI_INSTRUCCIONES = ("Habla en español de España, con tono cercano y claro de profesor de automatización "
                        "industrial que explica paso a paso. Haz una pequeña pausa entre apartados.")
OPENAI_MAX = 3500            # caracteres por petición (el límite de la API es 4096)

# Cómo debe pronunciar la voz los términos técnicos. Añade aquí los que suenen mal.
PRONUNCIACION = {
    r"\bTwinCAT\b": "Tuin Cat", r"\bTwinCademy\b": "Tuin Cademi", r"\bEtherCAT\b": "Éter Cat",
    r"\bBeckhoff\b": "Bekof", r"\bXAE\b": "equis a e", r"\bXAR\b": "equis a erre",
    r"\bPLC\b": "pe ele ce", r"\bST\b": "ese te", r"\bIEC\b": "i e ce", r"\bADS\b": "a de ese",
    r"\bHMI\b": "hache eme i", r"\bFB\b": "efe be", r"\bTON\b": "te o ene", r"\bBOOL\b": "bul",
    r"\bMAIN\b": "mein", r"\bms\b": "milisegundos", r"\bOPC UA\b": "o pe ce u a",
    r"\bVisual Studio\b": "Visual Estudio", r"\bRun\b": "Ran",
    r"\bUDINT\b": "u de int", r"\bDINT\b": "de int", r"\bLREAL\b": "ele real", r"\bTO\b": "tu",
    r"\bDUTs?\b": "dut", r"\bGVL\b": "ge uve ele", r"\bPOUs?\b": "pe o u", r"\bR TRIG\b": "erre trig",
    r"\bTOF\b": "te o efe", r"\bTP\b": "te pe", r"\bCTU\b": "ce te u", r"\bCTD\b": "ce te de",
    r"\bF TRIG\b": "efe trig", r"\bCASE\b": "keis", r"\bWHILE\b": "guail", r"\bREPEAT\b": "ripit",
    r"\bEND IF\b": "end if", r"\bFOR\b": "for", r"\bIF\b": "if", r"\bMermaid\b": "Mérmeid",
    r"\bTwinSAFE\b": "Tuin Seif", r"\bGit\b": "Guit", r"\bAT\b": "at",
}


def texto_para_voz(texto: str) -> str:
    texto = re.sub(r"^#+\s*", "", texto, flags=re.M)
    texto = re.sub(r"[*_`]", "", texto)  # negritas, cursivas y código de markdown
    for patron, sustituto in PRONUNCIACION.items():
        texto = re.sub(patron, sustituto, texto)
    return texto


def trocear_por_seccion(guion: str) -> list[tuple[str, str]]:
    """Devuelve [(nombre_fichero, texto)]: un trozo por cada sección '## ...' del guion."""
    partes = re.split(r"(?=^## )", guion, flags=re.M)
    trozos = []
    n = 0
    for parte in partes:
        if not parte.startswith("## "):
            continue  # el título '# ...' y notas previas no se leen
        n += 1
        trozos.append((f"sec_{n:02d}", texto_para_voz(parte).strip()))
    return [t for t in trozos if t[1]]


async def generar_edge(texto: str, destino) -> None:
    import edge_tts
    await edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD).save(str(destino))


def trocear_texto(texto: str, maximo: int) -> list[str]:
    """Parte un texto largo por párrafos para no superar el límite de la API."""
    trozos, actual = [], ""
    for parrafo in texto.split("\n\n"):
        if actual and len(actual) + len(parrafo) + 2 > maximo:
            trozos.append(actual)
            actual = ""
        while len(parrafo) > maximo:  # párrafo enorme: cortar por frases
            corte = parrafo.rfind(". ", 0, maximo) + 1 or maximo
            trozos.append(parrafo[:corte])
            parrafo = parrafo[corte:].lstrip()
        actual = f"{actual}\n\n{parrafo}" if actual else parrafo
    if actual:
        trozos.append(actual)
    return trozos


def generar_openai(texto: str, destino) -> None:
    clave = os.environ["OPENAI_API_KEY"]
    audio = b""
    for trozo in trocear_texto(texto, OPENAI_MAX):
        cuerpo = json.dumps({"model": OPENAI_MODELO, "voice": OPENAI_VOZ, "input": trozo,
                             "instructions": OPENAI_INSTRUCCIONES, "response_format": "mp3"}).encode()
        req = urllib.request.Request("https://api.openai.com/v1/audio/speech", data=cuerpo, method="POST",
                                     headers={"Authorization": f"Bearer {clave}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            audio += r.read()  # los MP3 se pueden concatenar tal cual
    destino.write_bytes(audio)


def elegir_motor(pedido: str | None) -> str:
    if pedido:
        return pedido
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    try:
        import edge_tts  # noqa: F401
        return "edge"
    except ImportError:
        return "pyttsx3"


def main() -> None:
    args = sys.argv[1:]
    pedido = args[args.index("--motor") + 1] if "--motor" in args else None
    rehacer = "--rehacer" in args
    filtro = next((a for a in args if not a.startswith("--") and a != pedido), "")
    motor = elegir_motor(pedido)
    engine = None
    if motor == "pyttsx3":
        import pyttsx3
        engine = pyttsx3.init()
        for v in engine.getProperty("voices"):
            if "spanish" in v.name.lower() or "es-" in v.id.lower() or "es_" in v.id.lower():
                engine.setProperty("voice", v.id)
                break
    print("Motor de voz:", motor)

    for guion in sorted(DATA_DIR.glob(f"{filtro}*/guion.md")):
        if guion.parent.name.startswith(("_", "00_")):
            continue
        carpeta = guion.parent / "audio"
        carpeta.mkdir(exist_ok=True)
        print(guion.parent.name)
        for nombre, texto in trocear_por_seccion(guion.read_text(encoding="utf-8")):
            destino = carpeta / f"{nombre}.{'wav' if motor == 'pyttsx3' else 'mp3'}"
            if destino.exists() and not rehacer:
                print("   ya existe:", destino.name)
                continue
            if motor == "openai":
                generar_openai(texto, destino)
            elif motor == "edge":
                asyncio.run(generar_edge(texto, destino))
            else:
                engine.save_to_file(texto, str(destino))
                engine.runAndWait()
            print("   ", destino.name)


if __name__ == "__main__":
    main()
