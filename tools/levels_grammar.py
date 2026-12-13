"""Genera data/grammar.json con las unidades de gramática de cada nivel. Uso: python3 tools/levels_grammar.py"""
import json
from tenses import T
U = {}
def unit(level, name, tip, rows):
    cards = []
    for line in rows.strip().split("\n"):
        q, a, wrong, why = line.split("|")
        wrong = wrong.split(",")
        assert "___" in q and len(wrong) == 3 and a not in wrong, line
        cards.append([q, a, wrong, why])
    U.setdefault(level, []).append({"n": name, "tip": tip, "c": cards})

unit("int", "Cantidad", "Contables: many, a few. Incontables: much, a little. A lot of sirve para ambos.", """
There aren't ___ chairs in the room.|many|much,a little,any of|Chairs es contable: many.
We don't have ___ time.|much|many,few,a few|Time es incontable: much.
I have ___ friends in Madrid.|a few|a little,much,any|Contable en plural y afirmativo: a few.
Add ___ salt to the soup.|a little|a few,many,few|Salt es incontable: a little.
Is there ___ milk in the fridge?|any|many,a few,some of the|En preguntas se usa any.
She has ___ of experience.|a lot|much,many,few|A lot of vale para contables e incontables.""")
unit("int", "Artículos", "A/an para algo no concreto, the para algo conocido, sin artículo en generalidades.", """
She is ___ engineer.|an|a,the,one|Profesiones con a/an; an ante sonido vocálico.
___ sun rises in the east.|The|A,An,One|Lo único en su especie lleva the.
I love ___ music.|(nada)|the,a,an|Al hablar en general no se usa artículo.
He waited for ___ hour.|an|a,the,one of|La h de hour es muda: an.
This is ___ best day of my life.|the|a,an,(nada)|Los superlativos llevan the.
It's ___ useful tool.|a|an,the one,(nada)|Useful empieza con sonido /y/: a.""")
unit("int", "Preguntas y respuestas", "Orden en preguntas: palabra interrogativa, auxiliar, sujeto, verbo.", """
Where ___ you live?|do|are,does,is|Presente simple con you: do.
How long ___ you been here?|have|are,do,did|How long con present perfect.
Who ___ the window?|broke|did broke,did break,does broke|Cuando who es el sujeto no se usa auxiliar.
What ___ she doing?|is|does,do,has|Present continuous: is + -ing.
I like coffee, and so ___ my brother.|does|is,do,has|So + auxiliar + sujeto: yo también.
You're coming, ___ you?|aren't|don't,isn't,won't|La coletilla repite el auxiliar en negativo.""")

unit("adv", "Condicionales mixtos", "Se mezcla la condición en un tiempo con el resultado en otro.", """
If I had studied medicine, I ___ a doctor now.|would be|will be,had been,would have been|Condición pasada, resultado presente: would + verbo.
If she weren't so shy, she ___ to him yesterday.|would have spoken|would speak,will have spoken,had spoken|Rasgo presente, resultado pasado: would have + participio.
I ___ the job if I spoke German.|would have got|would get to,will get,had got|Condición general, resultado pasado.
If we ___ left earlier, we wouldn't be stuck now.|had|have,would have,did|Condición en pasado: had + participio.
If he had saved money, he ___ broke today.|wouldn't be|won't be,hadn't been,isn't|Resultado presente: wouldn't + verbo.
___ I known, I would have helped.|Had|If,Have,Would|Inversión formal: Had I known = If I had known.""")
unit("adv", "Estilo indirecto", "Al contar lo que alguien dijo, el tiempo suele dar un paso hacia el pasado.", """
He said he ___ the report the day before.|had finished|has finished,finishes,was finish|Past simple pasa a past perfect.
She asked me where I ___ .|worked|did work,do I work,am work|En preguntas indirectas no hay auxiliar ni inversión.
They told us ___ wait.|to|that,for,of|Tell + persona + to + verbo.
He suggested ___ a taxi.|taking|to take,take to,took to|Suggest va seguido de -ing.
She warned me ___ touch it.|not to|to not to,don't,not for|Warn + persona + not to.
He denied ___ the money.|taking|to take,take,taken|Deny va seguido de -ing.""")
unit("adv", "Pasiva avanzada", "La pasiva también se usa con infinitivos, modales y verbos de opinión.", """
He is said ___ very rich.|to be|being,that is,be|Is said to + infinitivo: se dice que.
The work must ___ by Friday.|be finished|finish,been finished,be finishing|Modal + be + participio.
I had my car ___ .|repaired|repair,repairing,to repair|Have something done: encargar que te lo hagan.
She hates ___ told what to do.|being|to been,been,be to|Pasiva en -ing: being + participio.
The bridge is believed to ___ in 1850.|have been built|be built,been built,have built|Hecho anterior: to have been + participio.
I was made ___ for an hour.|to wait|wait,waiting,waited|Make en pasiva lleva to.""")
unit("adv", "Deducción y reproche", "Modal + have + participio para hablar del pasado.", """
The lights are off. They ___ gone out.|must have|should have,can have,would|Deducción segura: must have.
You ___ told me! I was worried.|should have|must have,would to,can have|Reproche: should have + participio.
He ___ done it; he was with me.|can't have|mustn't have,shouldn't,won't to|Imposibilidad en el pasado: can't have.
I'm not sure, but she ___ missed the train.|might have|must to have,should,can to|Posibilidad: might have.
You ___ bought bread; we had plenty.|needn't have|mustn't have,can't have,wouldn't|Hiciste algo innecesario: needn't have.
We ___ have arrived earlier, but we didn't.|could|must,can,may to|Algo posible que no ocurrió: could have.""")
unit("adv", "Verbos con -ing o to", "Algunos verbos cambian de significado según lo que les sigue.", """
Remember ___ the door when you leave.|to lock|locking,lock,locked|Remember to: acordarse de hacer algo.
I remember ___ him at a party.|meeting|to meet,meet,met to|Remember + -ing: recordar algo ya hecho.
He stopped ___ because it was bad for him.|smoking|to smoke,smoke,smoked|Stop + -ing: dejar de.
We stopped ___ some petrol.|to get|getting,get,got|Stop to: parar para hacer algo.
I regret ___ you that your application was rejected.|to inform|informing,inform,informed|Regret to: fórmula formal para dar malas noticias.
Try ___ the computer off and on.|turning|to turning,turn to,turned|Try + -ing: probar una solución.""")
unit("adv", "Relativos", "Who personas, which cosas, whose posesión, where lugares.", """
The man ___ car was stolen called the police.|whose|who,which,that|Whose indica posesión.
My sister, ___ lives in Rome, is visiting.|who|that,which,what|En oraciones con comas no se usa that.
This is the town ___ I grew up.|where|which,that,what|Where para lugares.
He arrived late, ___ annoyed everyone.|which|what,that,who|Which puede referirse a toda la frase anterior.
The person to ___ I spoke was helpful.|whom|who,which,whose|Tras preposición se usa whom.
I don't understand ___ you mean.|what|that,which,whose|What: lo que.""")
unit("adv", "Wish y preferencias", "Para deseos se retrocede un tiempo verbal.", """
I wish I ___ more free time.|had|have,would have had,will have|Deseo sobre el presente: past simple.
I wish I ___ that email.|hadn't sent|didn't send,don't send,wouldn't send|Arrepentimiento del pasado: past perfect.
I wish you ___ stop interrupting.|would|will,did,are|Wish + would: queja sobre otra persona.
It's time we ___ home.|went|go to,will go,gone|It's time + sujeto + pasado.
I'd rather you ___ smoke here.|didn't|don't,won't,not to|Would rather + otra persona + pasado.
If only she ___ here now.|were|is,will be,has been|If only + pasado para deseos.""")

unit("pro", "Inversión enfática", "Tras una expresión negativa inicial se invierte como en una pregunta.", """
Never ___ such a mess.|have I seen|I have seen,I saw,did I seen|Never al principio: auxiliar + sujeto.
Not only ___ late, but he also forgot the files.|was he|he was,did he,he did|Not only + inversión.
Hardly had we started ___ the power went out.|when|than,that,then|Hardly ... when.
No sooner had he arrived ___ the phone rang.|than|when,that,as|No sooner ... than.
Under no circumstances ___ share your password.|should you|you should,you must,must to you|Expresión negativa + modal + sujeto.
Only after the meeting ___ the problem.|did I understand|I understood,I did understand,understood I|Only after + inversión en la principal.""")
unit("pro", "Subjuntivo y formalidad", "En registro formal, tras demand, suggest o essential se usa el verbo base.", """
We require that every employee ___ the training.|complete|completes,completed,will complete|Subjuntivo: verbo base también con he, she, it.
It is essential that he ___ informed.|be|is being,was,will be|Essential that + be.
The board recommended that the plan ___ postponed.|be|is,was being,will|Recommend that + verbo base.
___ you need further information, please contact us.|Should|Would,If would,Must|Condicional formal: Should you need.
___ it not been for your help, we would have failed.|Had|If,Were,Has|Had it not been for: de no haber sido por.
Were the price ___ rise, we would cancel.|to|for,of,at|Were + sujeto + to: hipótesis formal.""")
unit("pro", "Estructuras de énfasis", "Las cleft sentences destacan una parte de la frase.", """
___ I need is a long holiday.|What|That,Which,It|What ... is: lo que necesito es.
It was Ana ___ solved the problem.|who|which,what,whom she|It was X who.
The reason ___ I called is the deadline.|why|because,for which is,what|The reason why.
All ___ did was complain.|he|that him,him,his|All + sujeto + did was.
It's the noise ___ I can't stand.|that|what,whose,who|It's X that.
What surprised me ___ how calm she was.|was|it was,were it,being|La oración con what funciona como sujeto singular.""")
unit("pro", "Conectores formales", "Ordenan argumentos en informes, correos y presentaciones.", """
The data is limited; ___, the trend is clear.|nevertheless|whereas,despite,unless|Nevertheless: aun así.
___ the delay, the project was a success.|Notwithstanding|Although,Even,However|Notwithstanding + sustantivo: a pesar de.
Sales fell, ___ prompted a review.|which|what,that it,so that|Which recoge toda la idea anterior.
We will proceed ___ you agree.|provided that|in spite of,as well as,due|Provided that: siempre que.
___ to the report, costs have doubled.|According|Regarding,Concerning,Following|According to: según.
The offer is valid ___ further notice.|until|by,since,while|Until further notice: hasta nuevo aviso.""")
unit("pro", "Participios y reducciones", "El participio permite unir ideas sin repetir el sujeto.", """
___ finished the report, she went home.|Having|Have,Being,Had|Having + participio: acción anterior.
___ in 1900, the building is still in use.|Built|Building,Having build,To built|Participio pasado con sentido pasivo.
___ not knowing what to do, he called me.|(nada)|Since to,For,By|La reducción con -ing no necesita conector.
The people ___ in the hall are waiting.|standing|stand,stood to,are standing|Relativa reducida activa: -ing.
___ all things into account, it was fair.|Taking|Taken,Take,Having take|Taking into account: teniendo en cuenta.
When ___ about it, he refused to comment.|asked|asking,ask,was ask|When + participio pasado.""")
unit("pro", "Phrasal verbs profesionales", "Frecuentes en reuniones y gestión de proyectos.", """
We need to ___ out the details before Monday.|iron|wash,press,clean|Iron out: resolver detalles.
The meeting was ___ off until next week.|put|taken,made,gone|Put off: aplazar.
Can you ___ up on that email?|follow|go,run,keep on|Follow up: dar seguimiento.
We've ___ into a few problems.|run|walked over,driven,jumped|Run into: toparse con.
Let's ___ down the options to three.|narrow|shorten,thin out of,small|Narrow down: reducir opciones.
The team will ___ out the new system in May.|roll|turn over,spin,push of|Roll out: implantar.""")
unit("pro", "Colocaciones de trabajo", "Palabras que van juntas de forma natural.", """
We need to ___ a decision today.|make|do,take out,create|Make a decision.
She will ___ responsibility for the launch.|take|make,do,get up|Take responsibility.
Can you ___ me a favour?|do|make,take,give out|Do a favour.
The changes will ___ effect in June.|take|make,do,have got|Take effect: entrar en vigor.
We must ___ attention to the figures.|pay|put,give out,do|Pay attention.
They ___ an agreement after long talks.|reached|arrived,made up to,got at|Reach an agreement.""")
# Tarjetas de las lecciones base (index.html) que pasan a un bloque; conservan su id y su progreso.
MOVE = {"Present simple": "u1g0 u1g2 u1g3", "Present continuous": "u1g1 u4g2", "Past simple": "u2g0 u2g3",
        "Past continuous": "u2g1", "Past perfect": "u2g2", "Present perfect": "u3g0 u3g1 u3g2 u3g3",
        "Futuro con will": "u4g1", "Futuro con going to": "u4g0", "Future perfect": "u4g3",
        "Pasiva": "u5g0 u5g1 u5g2 u5g3", "Modales": "u6g0 u6g1 u6g2 u6g3",
        "Condicionales": "u7g0 u7g1 u7g2 u7g3", "Gerundio o infinitivo": "u8g0 u8g1 u8g2 u8g3"}
tenses = {}
for level, name, tip, rows in T:
    unit(level, name, tip, rows)
    u = U[level].pop()
    u["t"] = 1
    tenses.setdefault(level, []).append(u)
for level, list_ in tenses.items():
    U[level] = list_ + U[level]
for name, tip in (("Pasiva", "be en el tiempo que toque + participio."), ("Modales", "can, should, must, might + verbo base, sin to."),
                  ("Condicionales", "1º if + presente, will. 2º if + pasado, would. 3º if + had + participio, would have."),
                  ("Gerundio o infinitivo", "Tras enjoy y preposiciones va -ing; tras decide o want, to + verbo.")):
    U["int"].append({"n": name, "tip": tip, "c": []})
for level in U.values():
    for u in level:
        if u["n"] in MOVE:
            u["base"] = MOVE[u["n"]].split()
json.dump(U, open("data/grammar.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print({k: sum(len(u["c"]) for u in v) for k, v in U.items()})
