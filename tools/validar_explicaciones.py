"""Comprueba que cada frase tiene trozos que la reconstruyen y explicaciones no vacías.
Uso: python3 tools/validar_explicaciones.py entrada.json salida.json"""
import json, sys
entrada = {r["id"]: r["sentence"] for r in json.load(open(sys.argv[1]))}
salida = json.load(open(sys.argv[2]))
errores = []
for id_, frase in entrada.items():
    trozos = salida.get(id_)
    if not trozos:
        errores.append(f"{id_}: falta"); continue
    if any(len(t) != 2 or not t[0].strip() or len(t[1].strip()) < 8 for t in trozos):
        errores.append(f"{id_}: trozo o explicación vacía"); continue
    if " ".join(t[0] for t in trozos) != frase:
        errores.append(f"{id_}: no reconstruye «{frase}»")
for e in errores: print(e)
print(f"{len(entrada) - len(errores)} de {len(entrada)} correctas")
sys.exit(1 if errores else 0)
