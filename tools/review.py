"""Revisor de frases: quita de data/dic.json las tarjetas con errores de gramática u ortografía.

Usa LanguageTool (libre y gratuito). Lo ejecuta GitHub Actions; ver .github/workflows/revisar.yml
"""
import bisect, json, sys

SERIOUS = {"GRAMMAR", "TYPOS", "CONFUSED_WORDS"}

def problems(tool, texts):
    """Revisa varias frases de una vez y devuelve los errores de cada una."""
    found = [[] for _ in texts]
    for start in range(0, len(texts), 50):
        block = texts[start:start + 50]
        joined = "\n\n".join(block)
        offsets, at = [], 0
        for t in block:
            offsets.append(at)
            at += len(t) + 2
        try:
            matches = tool.check(joined)
        except Exception as error:  # se deja el bloque sin revisar y se sigue
            print(f"  bloque {start} sin revisar: {error}", flush=True)
            continue
        for m in matches:
            if m.category not in SERIOUS and m.ruleIssueType not in ("grammar", "misspelling"):
                continue
            i = bisect.bisect_right(offsets, m.offset) - 1
            bad = joined[m.offset:m.offset + m.errorLength]
            # los nombres propios no son faltas de ortografía
            if m.ruleIssueType == "misspelling" and bad[:1].isupper() and m.offset > offsets[i]:
                continue
            found[start + i].append(f"{m.ruleId}: «{bad}»")
        print(f"  {start + len(block)} de {len(texts)}", flush=True)
    return found

def review(rows, open_tool):
    """Abre un solo corrector cada vez y lo cierra al terminar cada idioma."""
    def run(language, texts):
        tool = open_tool(language)
        try:
            return problems(tool, texts)
        finally:
            getattr(tool, "close", lambda: None)()

    english = [r[1].replace("[", "").replace("]", "") for r in rows]
    errors = run("en-US", english)
    doubtful = [i for i, e in enumerate(errors) if e]
    for i, british in zip(doubtful, run("en-GB", [english[i] for i in doubtful])):
        if not british:  # grafía británica válida
            errors[i] = []
    for i, e in enumerate(run("es", [r[3] for r in rows])):
        errors[i] += e
    kept = [r for r, e in zip(rows, errors) if not e]
    rejected = [{"palabra": r[0], "frase": s, "traduccion": r[3], "errores": e}
                for r, s, e in zip(rows, english, errors) if e]
    return kept, rejected

def main():
    import language_tool_python as lt
    rows = json.load(open("data/dic.json", encoding="utf8"))
    kept, rejected = review(rows, lambda language: lt.LanguageTool(language, language_tool_download_version="6.5"))
    if len(rejected) > len(rows) * 0.25:
        return f"Sin cambios: demasiados rechazos ({len(rejected)} de {len(rows)}), hay que revisar las reglas."
    if rejected:
        json.dump(kept, open("data/dic.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
        json.dump(rejected, open("data/revision.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    return f"Revisadas {len(rows)} tarjetas. Retiradas {len(rejected)}."

if __name__ == "__main__":
    print(main())
