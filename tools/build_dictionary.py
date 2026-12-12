"""Genera data/dic.json: palabra inglesa, traducción y frase traducida por personas.

Uso: python3 tools/build_dictionary.py RUTA_spanish_data RUTA_en_50k.txt
Fuentes: https://github.com/doozan/spanish_data y https://github.com/hermitdave/FrequencyWords
"""
import collections, csv, json, math, re, sys

src, freq_path = sys.argv[1], sys.argv[2]
BAD_Q = re.compile(r"obsolete|archaic|rare|dated|slang|vulgar|derogatory|offensive|colloquial|historical|figurative|poetic|"
                   r"nonstandard|Spain|Mexico|Chile|Argentina|Cuba|Peru|Colombia|Venezuela|Rioplatense|Latin America|"
                   r"Central America|Caribbean|Philippines|Bolivia|Ecuador|Guatemala|Honduras|Uruguay|Paraguay|"
                   r"Puerto Rico|Dominican|Costa Rica|Nicaragua|Panama|Salvador|\b(Mx|CR|Bo)\b")
STOP = set("""the and that this these those you your yours him her his hers its our ours their theirs they them she
who whom whose what which when where why how there here then than also just not yes are was were been being has have had
does did done doing will would can could shall should may might must from with without for into onto about over under
some any all each every both few more most other such only own same too very one two three four five six seven eight
nine ten let get got gonna wanna okay hey yeah sir mrs miss mister""".split())
UNSAFE = re.compile(r"\b(sex\w*|suicid\w*|rape\w*|kill\w*|murder\w*|porn\w*|naked|die[ds]?|dead|death|drugs?|shit|fuck\w*|damn|bitch|"
                    r"hell|ass|nazi\w*|hitler|slave\w*|blood|gun|shot|shoot\w*|abortion|god|jesus|drunk|stupid|idiot|hate[ds]?|fat|ugly)\b", re.I)
VOSEO = re.compile(r"\b(vos|sos|tenés|podés|querés|sabés|hacés|vení|mirá|contame|decime|andá|che)\b", re.I)
IRREGULAR = dict(l.split(":") for l in """be:am,is,are,was,were,been,being
begin:began,begun
break:broke,broken
bring:brought
build:built
buy:bought
catch:caught
choose:chose,chosen
come:came
do:does,did,done
draw:drew,drawn
drink:drank,drunk
drive:drove,driven
eat:ate,eaten
fall:fell,fallen
feel:felt
fight:fought
find:found
fly:flew,flown
forget:forgot,forgotten
give:gave,given
go:goes,went,gone
grow:grew,grown
hear:heard
hold:held
keep:kept
know:knew,known
lead:led
leave:left
lend:lent
lose:lost
make:made
mean:meant
meet:met
pay:paid
run:ran
say:said
see:saw,seen
sell:sold
send:sent
sing:sang,sung
sit:sat
sleep:slept
speak:spoke,spoken
spend:spent
stand:stood
swim:swam,swum
take:took,taken
teach:taught
tell:told
think:thought
throw:threw,thrown
understand:understood
wear:wore,worn
win:won
write:wrote,written""".split("\n"))

def forms(w, pos):
    out = {w}
    if pos in ("v", "n"):
        out |= {w + "s", w + "es"}
        if w.endswith("y"): out.add(w[:-1] + "ies")
    if pos == "v":
        out |= {w + "ed", w + "d", w + "ing"}
        if w.endswith("e"): out.add(w[:-1] + "ing")
        if w.endswith("y"): out.add(w[:-1] + "ied")
        if re.search(r"[^aeiou][aeiou][bdgmnprt]$", w): out |= {w + w[-1] + "ed", w + w[-1] + "ing"}
        out |= set(IRREGULAR.get(w, "").split(",")) - {""}
    return out

# 1. frecuencia en español
es_freq = collections.Counter()
for row in csv.DictReader(open(f"{src}/frequency.csv", encoding="utf8")):
    es_freq[(row["spanish"], row["pos"])] += int(row["count"])

# 2. invertir el diccionario español -> inglés
POS = {"n", "v", "adj", "adv"}
cands = collections.defaultdict(dict)   # (inglés, pos) -> {español: penalización}
head = pos = gloss = None
n = 0
def flush(q):
    global gloss, n
    if gloss and pos in POS and not BAD_Q.search(q) and es_freq[(head, pos)] > 50 and re.fullmatch(r"[a-záéíóúüñ]+( [a-záéíóúüñ]+)?", head):
        text = re.sub(r"\([^)]*\)|\[[^\]]*\]", "", gloss)
        for i, item in enumerate(x.strip() for x in re.split(r"[,;]", text)):
            if pos == "v":
                if not item.startswith("to "): continue
                item = item[3:]
            item = re.sub(r"^(a|an|the) ", "", item)
            if re.fullmatch(r"[a-z]{3,}", item):
                p = n * 1.0 + i * 0.5
                if head not in cands[(item, pos)] or p < cands[(item, pos)][head]: cands[(item, pos)][head] = p
        n += 1
    gloss = None
q = ""
new = False
for line in open(f"{src}/es-en.data", encoding="utf8"):
    line = line.rstrip("\n")
    if line == "_____": flush(q); new = True; continue
    if new: head, pos, new, n, q = line, None, False, 0, ""; continue
    if line.startswith("pos: "): flush(q); pos, n, q = line[5:], 0, ""
    elif line.startswith("  gloss: "): flush(q); gloss, q = line[9:], ""
    elif line.startswith("    q: "): q = line[7:]
flush(q)

# 3. frases alineadas
sents, index = [], collections.defaultdict(list)
for line in open(f"{src}/sentences.tsv", encoding="utf8"):
    p = line.rstrip("\n").split("\t")
    if len(p) < 6: continue
    en, es = p[0], p[1]
    words = en.split()
    if not 4 <= len(words) <= 13 or UNSAFE.search(en) or re.search(r'[\[\]|_"]', en + es): continue
    if int(p[3] or 0) < 5 or int(p[4] or 0) < 5: continue
    # fuera el voseo y las frases mal puntuadas
    if VOSEO.search(es) or not en[0].isupper() or en[-1] not in ".?!" or es[-1] not in ".?!…": continue
    if re.search(r"\s[.,?!]|  ", en + " " + es) or es.count("?") != es.count("¿") or es.count("!") != es.count("¡"): continue
    lemmas = set()
    for tag in p[5].split(" :"):
        parts = tag.lstrip(":").split(",")
        kind = parts[0].split("-")[0]
        for x in parts[1:]:
            lemmas.add((x.split("|")[-1].lower(), kind))
    i = len(sents); sents.append((en, es, lemmas, len(words)))
    for t in set(re.findall(r"[a-z]+(?:'[a-z]+)?", en.lower())): index[t].append(i)

# correcciones revisadas a mano
FIX = dict(x.split(":") for l in """come:venir/v tired:cansado/adj crazy:loco/adj please:agradar/v look:mirar/v cold:frío/adj
miss:extrañar/v get:conseguir/v kid:niño/n fine:bien/adv pretty:bonito/adj leave:salir/v
hard:difícil/adj close:cerrar/v drink:beber/v wrong:equivocado/adj sleep:dormir/v""".split("\n") for x in l.split())
SKIP = {"don", "found", "rather", "lot", "while", "else", "god", "trying", "born", "daddy"}

# 4. elegir traducción y frase
out, seen = [], set()
ranked = [l.split(" ")[0] for l in open(freq_path, encoding="utf8")]
for w in ranked[:40000]:
    if len(w) < 3 or w in STOP or w in SKIP or w in seen or not w.isalpha(): continue
    best = None
    for p in ("v", "n", "adj", "adv"):
        if w in FIX:
            fixed, fp = FIX[w].split("/")
            if p != fp: continue
            options = {fixed: 0}
        else:
            options = cands.get((w, p))
        if not options: continue
        ids = [i for f in forms(w, p) for i in index.get(f, [])]
        for es, penalty in options.items():
            if es == w or penalty >= 5: continue
            hits = [i for i in ids if (es, p) in sents[i][2] or (w in FIX and any(x == es for x, _ in sents[i][2]))]
            need = 1 if penalty < 1 else 3
            if len(hits) < need: continue
            score = math.log(len(hits)) * 2 + math.log(es_freq[(es, p)] + 1) * 0.8 - penalty * 1.5
            if not best or score > best[0]: best = (score, p, es, hits)
    if not best: continue
    _, p, es, hits = best
    def rank(i):
        en, _, _, length = sents[i]
        names = len(re.findall(r"\b(Tom|Mary|John)\b", en))
        exact = not re.search(rf"\b{w}\b", en, re.I)
        return (names, abs(length - 7), exact, len(en), en)
    en, sp = sents[min(hits, key=rank)][:2]
    m = re.search(rf"(?<![\w'])({'|'.join(sorted(forms(w, p), key=len, reverse=True))})(?![\w'])", en, re.I)
    if not m: continue
    seen.add(w)
    out.append([w, f"{en[:m.start()]}[{m.group(0)}]{en[m.end():]}", es, sp, p])
# términos técnicos revisados a mano (sustituyen al automático)
import os
tech = []
for line in open(os.path.join(os.path.dirname(__file__), "tech_terms.txt"), encoding="utf8"):
    w, es, p, en, sp = line.rstrip("\n").split("|")
    if w != es: tech.append([w, en, es, sp, p])
have = {t[0] for t in tech}
out = [t for t in out if t[0] not in have]
rank_of = {w: i for i, w in enumerate(ranked)}
out = sorted(out + tech, key=lambda t: rank_of.get(t[0], len(ranked)))
json.dump(out, open("data/dic.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(len(out))
