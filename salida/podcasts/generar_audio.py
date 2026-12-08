"""Convierte los guiones de salida/podcasts/guiones/ en MP3 a dos voces.

Formato del guion: cada línea empieza con «A:» (Andrea) o «L:» (Luis);
«[PAUSA]» deja unos segundos de silencio para pensar la respuesta.

Uso:  python generar_audio.py            (todos los guiones sin MP3)
      python generar_audio.py 01 02      (solo esos episodios, aunque existan)
Requiere: pip install edge-tts  (voces neuronales de Microsoft; necesita internet)
"""
import asyncio
import pathlib
import sys

import edge_tts

BASE = pathlib.Path(__file__).parent
GUIONES = BASE / "guiones"
VOCES = {"A": "es-EC-AndreaNeural", "L": "es-EC-LuisNeural"}
VELOCIDAD = "+0%"
PAUSA_SEG = 4

# Trama MP3 silenciosa (MPEG-2 capa III, 24 kHz, 48 kbps, mono: el formato
# que entrega edge-tts). Cada trama dura 24 ms.
TRAMA_SILENCIO = bytes([0xFF, 0xF3, 0x64, 0xC4]) + bytes(140)


def silencio(segundos):
    return TRAMA_SILENCIO * int(segundos / 0.024)


async def sintetizar(texto, voz):
    audio = bytearray()
    async for parte in edge_tts.Communicate(texto, voz, rate=VELOCIDAD).stream():
        if parte["type"] == "audio":
            audio += parte["data"]
    return bytes(audio)


async def episodio(guion):
    destino = BASE / carpeta_materia(guion.stem) / (guion.stem + ".mp3")
    destino.parent.mkdir(exist_ok=True)
    audio = bytearray()
    for n, linea in enumerate(guion.read_text(encoding="utf-8").splitlines(), 1):
        linea = linea.strip()
        if not linea:
            continue
        if linea == "[PAUSA]":
            audio += silencio(PAUSA_SEG)
            continue
        quien, _, texto = linea.partition(":")
        if quien not in VOCES or not texto.strip():
            raise SystemExit(f"{guion.name}, línea {n}: no empieza con A: o L:")
        for intento in range(3):
            try:
                audio += await sintetizar(texto.strip(), VOCES[quien])
                break
            except Exception as error:  # cortes de red: reintentar
                if intento == 2:
                    raise
                print(f"  reintento línea {n}: {error}")
                await asyncio.sleep(3)
        audio += silencio(0.35)
    destino.write_bytes(audio)
    minutos = len(audio) * 8 / 48000 / 60
    print(f"{destino.relative_to(BASE)}  {minutos:.1f} min")


def carpeta_materia(stem):
    for clave, carpeta in [("medicina", "medicina_legal"), ("civil", "derecho_civil_II"),
                           ("penal", "derecho_penal"), ("procesal", "derecho_procesal_II_no_penal")]:
        if clave in stem:
            return carpeta
    return "otros"


async def main():
    pedidos = sys.argv[1:]
    for guion in sorted(GUIONES.glob("*.txt")):
        mp3 = BASE / carpeta_materia(guion.stem) / (guion.stem + ".mp3")
        if pedidos:
            if not any(guion.stem.startswith(p) for p in pedidos):
                continue
        elif mp3.exists():
            continue
        await episodio(guion)


if __name__ == "__main__":
    asyncio.run(main())
