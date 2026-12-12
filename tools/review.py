"""Revisor de frases: quita de data/dic.json las tarjetas con errores de gramática u ortografía.

Usa LanguageTool (libre y gratuito). Lo ejecuta GitHub Actions; ver .github/workflows/revisar.yml
"""
import json, sys

SERIOUS = {"GRAMMAR", "TYPOS", "CONFUSED_WORDS"}

def problems(tool, text):
    found = []
    for m in tool.check(text):
        if m.category not in SERIOUS and m.ruleIssueType not in ("grammar", "misspelling"):
            continue
        bad = text[m.offset:m.offset + m.errorLength]
        # los nombres propios no son faltas de ortografía
        if m.ruleIssueType == "misspelling" and bad[:1].isupper() and m.offset > 0:
            continue
        found.append(f"{m.ruleId}: «{bad}»")
    return found

def review(rows, en_us, en_gb, es):
    kept, rejected = [], []
    for row in rows:
        word, marked, translation, spanish, pos = row
        english = marked.replace("[", "").replace("]", "")
        errors = problems(en_us, english)
        if errors and not problems(en_gb, english):   # grafía británica válida
            errors = []
        errors += problems(es, spanish)
        if errors:
            rejected.append({"palabra": word, "frase": english, "traduccion": spanish, "errores": errors})
        else:
            kept.append(row)
    return kept, rejected

if __name__ == "__main__":
    import language_tool_python as lt
    rows = json.load(open("data/dic.json", encoding="utf8"))
    kept, rejected = review(rows, lt.LanguageTool("en-US"), lt.LanguageTool("en-GB"), lt.LanguageTool("es"))
    if len(rejected) > len(rows) * 0.25:
        sys.exit(f"Demasiados rechazos ({len(rejected)} de {len(rows)}): no se cambia nada, revisa las reglas.")
    if rejected:
        json.dump(kept, open("data/dic.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
        json.dump(rejected, open("data/revision.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print(f"Revisadas {len(rows)} tarjetas. Retiradas {len(rejected)}.")
