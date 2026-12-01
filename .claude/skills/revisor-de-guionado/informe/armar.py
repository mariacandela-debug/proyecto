#!/usr/bin/env python3
"""Arma el informe HTML del revisor a partir de un JSON de datos.

Uso:  python3 armar.py datos.json salida.html

Solo pone los datos en la plantilla: el diseño no lo escribe el modelo,
así el informe sale siempre igual y casi no gasta tokens de más.
"""
import json
import pathlib
import sys

ESTADOS = {"robusta", "tener", "ok", "provisoria", "organico"}


def validar(d):
    errores = []
    if not isinstance(d.get("guiones"), list) or not d["guiones"]:
        errores.append("falta la lista 'guiones'")
    for i, g in enumerate(d.get("guiones") or []):
        if not g.get("num"):
            errores.append(f"guion {i + 1}: falta 'num'")
        if g.get("estado") not in ESTADOS:
            errores.append(f"guion {g.get('num', i + 1)}: 'estado' tiene que ser uno de {sorted(ESTADOS)}")
        if g.get("estado") == "robusta" and not g.get("robustas"):
            errores.append(f"guion {g.get('num')}: estado 'robusta' sin alertas en 'robustas'")
        for a in g.get("robustas") or []:
            if a.get("tipo") == "DURACIÓN":
                errores.append(f"guion {g.get('num')}: la duración no es robusta; ponela en 'tener' (sin números)")
            if not a.get("accion"):
                errores.append(f"guion {g.get('num')}: falta 'accion' en una alerta robusta (qué cambiar y dónde)")
    return errores


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 armar.py datos.json salida.html")
    aqui = pathlib.Path(__file__).resolve().parent
    datos = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    errores = validar(datos)
    if errores:
        sys.exit("No armé el informe:\n- " + "\n- ".join(errores))
    plantilla = (aqui / "plantilla.html").read_text(encoding="utf-8")
    marca = "const DATOS = null; /*DATOS*/"
    if marca not in plantilla:
        sys.exit("La plantilla no tiene la marca de datos.")
    js = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    salida = pathlib.Path(sys.argv[2])
    salida.write_text(plantilla.replace(marca, f"const DATOS = {js};"), encoding="utf-8")
    print(f"Informe listo: {salida.resolve()}")


if __name__ == "__main__":
    main()
