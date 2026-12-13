"""Bloques de gramática por tiempo verbal. Los usa levels_grammar.py."""
T = []
def tense(level, name, tip, rows):
    T.append((level, name, tip, rows))

tense("int", "Present simple", "Hábitos, hechos y horarios. Con he, she, it se añade -s. Preguntas y negaciones con do/does.", """
My brother ___ in a bank.|works|work,is work,working|Con he, she, it el verbo lleva -s.
We ___ to the gym on Mondays.|go|goes,are go,going|Rutina con we: verbo base.
Water ___ at 100 degrees.|boils|boil,is boil,boiling|Hecho general: presente simple.
She ___ like spicy food.|doesn't|don't,isn't,hasn't|Negación con she: doesn't + verbo base.
___ your parents live nearby?|Do|Does,Are,Is|Pregunta con sujeto plural: do.
What time ___ the shop open?|does|do,are,has|Horario, sujeto singular: does.
He ___ his teeth twice a day.|brushes|brush,brushs,brushing|Verbos en -sh añaden -es.
My sister ___ biology at university.|studies|study,studys,studying|Consonante + y: cambia a -ies.
I ___ understand this word.|don't|doesn't,am not,haven't|Con I: don't + verbo base.
How often ___ you visit your grandparents?|do|does,are,have|Frecuencia: presente simple.
The sun ___ in the west.|sets|set,is set,setting|Hecho que siempre se cumple.
They never ___ TV in the morning.|watch|watches,are watch,watching|Never ya niega: verbo sin don't.""")
tense("int", "Present continuous", "am/is/are + -ing: lo que pasa ahora, situaciones temporales y citas ya acordadas.", """
Look! The baby ___ .|is walking|walk,is walk,walking|Look! indica que ocurre ahora.
I can't talk, I ___ .|am driving|drive,drives,driving|Acción en este momento.
They ___ with friends this week.|are staying|stays,staying,is staying|Situación temporal: are + -ing.
___ you listening to me?|Are|Do,Is,Have|Pregunta: are + sujeto + -ing.
She ___ working today; it's her day off.|isn't|doesn't,don't,hasn't|Negación: isn't + -ing.
Why ___ he crying?|is|does,do,has|Pregunta en presente continuo: is.
We ___ lunch right now.|are having|have,has,having|Right now pide continuo.
The prices ___ up these days.|are going|goes,are go,is going|Cambio en curso: are + -ing.
Shh! The children ___ .|are sleeping|sleep,sleeps,sleeping|Ocurre en este momento.
He ___ on the floor at the moment.|is lying|lies,lie,lying|Lie pasa a lying.
I ___ for my keys. Have you seen them?|am looking|look,looks,looking|Búsqueda que está ocurriendo ahora.
What are you ___ this evening?|doing|do,did,done|Plan acordado: are + -ing.""")
tense("int", "Past simple", "Hechos terminados en un momento pasado: -ed o forma irregular. Preguntas y negaciones con did + verbo base.", """
I ___ to London last year.|went|go,have gone,was go|Go es irregular: went.
She ___ a new phone yesterday.|bought|buyed,has bought,buys|Buy es irregular: bought.
We ___ see the film last night.|didn't|don't,weren't,haven't|Negación en pasado: didn't.
Where ___ you born?|were|did,was,are|Be born en pasado: were con you.
He ___ his homework two hours ago.|finished|has finished,finishes,finishing|Ago pide past simple.
They ___ at home on Sunday.|were|was,did,are|Be en pasado con plural: were.
I ___ him an email this morning, before lunch.|sent|send,sended,was send|Send es irregular: sent.
When did you ___ her?|meet|met,meeting,meets|Tras did va el verbo base.
She ___ the window and looked out.|opened|opens,has opened,opening|Acciones seguidas en pasado.
It ___ very cold in January.|was|were,did,has|Be con it: was.
We ___ a great time at the party last Saturday.|had|have had,haved,has|Have es irregular: had.
My grandfather ___ this house in 1960.|built|has built,builded,builds|Año terminado: past simple.""")
tense("int", "Past continuous", "was/were + -ing: una acción en curso en el pasado, a menudo interrumpida por otra.", """
I ___ when the phone rang.|was sleeping|slept,am sleeping,sleep|Acción en curso interrumpida.
They ___ football at five o'clock yesterday.|were playing|were play,are playing,was playing|En curso a una hora concreta.
While she ___ , I set the table.|was cooking|was cook,is cooking,cooks|While introduce la acción en curso.
What ___ you doing at midnight?|were|did,was,are|Pregunta: were con you.
He ___ paying attention, so he missed it.|wasn't|didn't,weren't,hasn't|Negación con he: wasn't + -ing.
It ___ when we left the house.|was raining|was rain,rains,is raining|Ya estaba lloviendo al salir.
I saw her while I ___ for the bus.|was waiting|was wait,wait,am waiting|Acción larga de fondo.
We ___ about you when you walked in.|were talking|talk,are talking,have talked|En curso al ocurrir otra cosa.
The sun ___ and the birds were singing.|was shining|was shine,shines,is shining|Descripción del ambiente en pasado.
She cut herself while she ___ onions.|was chopping|chops,is chopping,has chopped|Chop dobla la p: chopping.
___ it snowing when you arrived?|Was|Did,Were,Has|Pregunta con it: was.
As I ___ home, I found a wallet.|was walking|walk,am walking,have walked|As + acción en curso.""")
tense("int", "Futuro con will", "will + verbo base: decisiones del momento, promesas, predicciones y ofrecimientos.", """
I promise I ___ tell anyone.|won't|doesn't,am not,haven't|Promesa negativa: won't.
That bag looks heavy. I ___ help you.|will|am,going to,have|Ofrecimiento espontáneo.
I think it ___ be a good year.|will|is,does,has|Opinión sobre el futuro: I think + will.
Don't worry, you ___ the exam.|will pass|passing,are pass,will passed|Predicción para animar.
___ you open the window, please?|Will|Are,Do,Have|Petición con will.
She'll ___ here in ten minutes.|be|is,being,been|Tras will va el verbo base.
We're out of bread. Really? I ___ get some.|will|am,going to,have|Decisión tomada al hablar.
In 2050 people ___ live on Mars.|will probably|probably are,are probably,probably will to|Probably va detrás de will.
If you ask him, he ___ you.|will help|helping,helped,is help|Primer condicional.
I'm sure they ___ mind.|won't|don't to,aren't,haven't|I'm sure + predicción.
Wait, I ___ the door for you.|will hold|holding,am hold,will holding|Ofrecimiento en el momento.
___ I carry that for you?|Shall|Will to,Do,Am|Ofrecerse con I: Shall I...?""")
tense("int", "Futuro con going to", "am/is/are + going to + verbo: planes ya pensados y predicciones con pruebas a la vista.", """
I ___ to study medicine next year.|am going|will going,go,going|Plan decidido: am going to.
She ___ going to have a baby.|is|will,does,has|Con she: is going to.
Be careful! You're ___ to fall.|going|will,go,gone|Predicción con pruebas delante.
___ you going to call him?|Are|Do,Will,Have|Pregunta: are + going to.
We ___ going to move house after all.|aren't|don't,won't,haven't|Negación: aren't going to.
What are you going to ___ ?|wear|wearing,wore,worn|Tras going to va el verbo base.
They are going ___ a new shop.|to open|open,opening,opened|La estructura es going to + verbo.
I've bought the paint; I ___ paint the kitchen.|am going to|will to,go to,going|Intención preparada de antes.
The sky is black. There ___ be a storm.|is going to|will to,going to,goes to|Hay pruebas: is going to.
He ___ going to like this surprise.|isn't|doesn't,won't,don't|Negación con he: isn't.
When ___ they going to arrive?|are|do,will,have|Pregunta con they: are.
I ___ going to tell her yesterday, but I forgot.|was|am,did,had|Intención pasada: was going to.""")
tense("int", "Present perfect", "have/has + participio: experiencias, cambios y acciones que siguen afectando al presente.", """
I ___ been to Japan.|have|am,was,did|Experiencia vital: have been.
She ___ just arrived.|has|is,was,did|Just: algo recién ocurrido.
___ you ever tried sushi?|Have|Did,Are,Do|Ever pregunta por experiencias.
We have already ___ lunch.|had|have,has,having|Participio de have: had.
He has ___ his wallet. He can't pay.|lost|lose,losing,loses|Consecuencia en el presente.
They haven't called me ___ .|yet|already,just now ago,ago|Yet al final en negativa.
I have known her ___ 2020.|since|for,from,during|Since + punto de inicio.
We've lived here ___ ten years.|for|since,from,during the|For + duración.
Have you ___ my sister?|seen|saw,see,seeing|Participio de see: seen.
This is the first time I ___ flown.|have|am,did,was|The first time + present perfect.
She's ___ three emails this morning.|written|wrote,write,writed|La mañana no ha terminado.
How long have you ___ a car?|had|have,having,has|Posesión que continúa.""")

tense("adv", "Present perfect continuous", "have/has been + -ing: acción que empezó antes y sigue, o acaba de dejar huella.", """
I ___ been waiting for an hour.|have|am,was,had be|Acción que continúa hasta ahora.
She has been ___ all day.|working|worked,work,works|Tras been va -ing.
Your eyes are red. ___ you been crying?|Have|Did,Are,Do|Actividad reciente con huella visible.
It ___ raining since last night.|has been|is,was being,have been|Con it: has been + -ing.
How long have you ___ English?|been learning|learning,been learn,be learning|Duración hasta hoy.
We ___ sleeping well lately.|haven't been|aren't been,don't,weren't been|Negación: haven't been + -ing.
He's out of breath because he ___ .|has been running|is run,had run,runs|Causa de un efecto presente.
They have been arguing ___ breakfast.|since|for,from,ago|Since + momento de inicio.
I've been reading this book ___ weeks.|for|since,from,ago|For + duración.
Sorry about the mess; I ___ cooking.|have been|am been,was been,had being|Actividad recién terminada.
What have you ___ doing lately?|been|be,being,was|What have you been doing?
She ___ here for long, only since Monday.|hasn't been working|isn't work,doesn't working,wasn't work|Negación del continuo.""")
tense("adv", "Past perfect", "had + participio: algo ocurrido antes de otra acción pasada.", """
The train ___ already left when we got there.|had|has,was,did|Anterior a otro hecho pasado.
I didn't eat because I had ___ eaten.|already|yet,still,ever since|Already entre had y el participio.
She was nervous because she ___ never flown before.|had|has,was,did|Experiencia anterior a ese momento.
By the time he arrived, the film ___ .|had started|has started,starts,was start|By the time + past perfect.
After they had ___ , they left.|finished|finish,finishing,to finish|Had + participio.
___ you met him before that day?|Had|Have,Did,Were|Pregunta en past perfect.
I couldn't get in because I ___ my key.|had forgotten|have forgotten,forget,was forget|La causa fue anterior.
He ___ seen the sea until he was twenty.|had never|has never,never has,was never|Hasta un momento pasado.
The house was a mess: someone had ___ in.|broken|broke,break,breaking|Participio de break: broken.
As soon as she had ___ the news, she phoned me.|heard|hear,hearing,hears|Primero oyó, luego llamó.
I ___ breakfast when the taxi arrived, so I left hungry.|hadn't had|haven't had,didn't had,wasn't have|Antes de otro hecho pasado: hadn't + participio.
When I got home, I realised I ___ my bag on the train.|had left|have left,leave,was leave|Se dejó antes de darse cuenta.""")
tense("adv", "Used to y would", "used to + verbo: hábitos o estados del pasado que ya no son. would: solo acciones repetidas. Aparte, be/get used to + -ing: estar o acostumbrarse.", """
I ___ to have long hair.|used|use,was used,would|Estado pasado: used to, no would.
Did you ___ to live here?|use|used,using,uses|Tras did: use to.
We didn't ___ to have internet.|use|used,using,uses|Negación: didn't use to.
Every summer we ___ swim in the river.|would|used,were used,use|Acción repetida: would + verbo base.
She ___ be very shy, but not any more.|used to|would,use to,was used|Ser tímida es un estado: used to.
I'm used to ___ early now.|getting up|get up,got up,gets up|Be used to + -ing: estar acostumbrado.
You'll soon get used to ___ on the left.|driving|drive,drove,drives|Get used to + -ing.
There ___ be a cinema on this corner.|used to|would,use,was used|Existencia pasada: used to.
My dad ___ tell me stories every night.|would|was use to,used,is used to|Costumbre repetida del pasado.
He didn't use to ___ coffee.|like|liked,liking,likes|Tras use to va el verbo base.
They are not used to ___ so much noise.|hearing|hear,heard,hears|Be used to + -ing.
This street ___ to be much quieter.|used|use,was used,would|Estado pasado que ya no es: used to.""")
tense("adv", "Future continuous", "will be + -ing: acción en curso en un momento futuro, o algo previsto de forma natural.", """
This time tomorrow I ___ on the beach.|will be lying|will lie to,am lie,lay|En curso en un momento futuro.
Don't call at nine; we'll be ___ dinner.|having|have,had,has|Will be + -ing.
She will ___ working all weekend.|be|is,been,being|Estructura: will be + -ing.
___ you be using the car tonight?|Will|Are,Do,Have|Pregunta educada sobre planes.
At 10 a.m. I ___ an exam.|will be taking|will taken,am took,will to take|A esa hora estará en curso.
We won't be ___ to the office next week.|coming|come,came,comes|Negación: won't be + -ing.
In an hour, they will be ___ over the Alps.|flying|fly,flew,flies|Acción en desarrollo.
I'll be ___ him anyway, so I can tell him.|seeing|see,saw,seen|Algo que ocurrirá de todos modos.
What will you be doing ___ this time next year?|at|in the,on,for|At this time: a estas alturas.
He will still ___ sleeping when we leave.|be|is,been,being|Still entre will y be.
Soon robots ___ many of these jobs.|will be doing|will done,are do,will doing|Proceso en marcha en el futuro.
Please don't be late: we ___ for you.|will be waiting|will waiting,are waited,will waited|Estará en curso entonces.""")
tense("adv", "Future perfect", "will have + participio: algo que estará terminado antes de un momento futuro.", """
By Friday I ___ finished the report.|will have|will,am,would be|Terminado antes del viernes.
By 2030 she will have ___ her degree.|completed|complete,completing,completes|Will have + participio.
They ___ have arrived by now.|will|are,do,has|Suposición sobre algo ya ocurrido.
___ you have done it by tomorrow?|Will|Are,Do,Have|Pregunta en future perfect.
We won't have ___ by then.|left|leave,leaving,leaves|Participio de leave: left.
In May we will have ___ married for ten years.|been|be,being,was|Duración cumplida en el futuro.
By the end of the month I'll have ___ all my money.|spent|spend,spending,spends|Participio de spend: spent.
The meeting will ___ ended before lunch.|have|has,had,be have|En el futuro perfecto es will have, nunca will has.
By the time you wake up, I ___ .|will have gone|will gone,have will go,am gone to|Anterior a otro hecho futuro.
He'll have ___ three books by December.|written|wrote,write,writing|Participio de write: written.
___ the time we get there, the shop will have closed.|By|Until,For,Since|By: para cuando.
Next week she ___ here for a year.|will have been|will been,will have being,has will be|Cumplirá un año.""")

tense("pro", "Past perfect continuous", "had been + -ing: acción que llevaba un tiempo en marcha antes de otro momento pasado.", """
I ___ been working there for years when it closed.|had|have,was,did|Duración anterior a un hecho pasado.
She was tired because she had been ___ all night.|studying|studied,study,studies|Had been + -ing.
How long had you ___ waiting when he arrived?|been|be,being,was|Pregunta de duración.
The ground was wet; it ___ raining.|had been|has been,was been,had being|Causa anterior visible entonces.
They had been driving ___ six hours when the car broke down.|for|since,during,from|For + duración.
He ___ sleeping well, so he saw a doctor.|hadn't been|hasn't been,wasn't been,didn't been|Negación: hadn't been.
We had been talking ___ noon.|since|for,from,during|Since + punto de inicio.
His hands were dirty because he had been ___ the car.|repairing|repaired,repair,repairs|Actividad que dejó huella.
___ she been living abroad before she joined you?|Had|Has,Was,Did|Pregunta con had been.
By then, the team ___ on it for months.|had been working|has working,was been work,had be working|By then + duración previa.
I realised I ___ talking to myself.|had been|have been,was been,had being|Anterior al momento de darse cuenta.
The company had been ___ money long before the crisis.|losing|lost,lose,loses|Proceso previo y prolongado.""")
tense("pro", "Future perfect continuous", "will have been + -ing: cuánto llevará en marcha una acción al llegar un momento futuro.", """
By June I will have ___ working here for five years.|been|be,being,was|Will have been + -ing.
In an hour we'll have been ___ for a whole day.|travelling|travelled,travel,travels|Duración acumulada.
She will ___ been teaching for 30 years when she retires.|have|has,had,be|Will have been + -ing: tras will va have, no has.
How long will you have been ___ English by then?|studying|studied,study,studies|Pregunta de duración futura.
___ next month, he will have been running the firm for a decade.|By|Until,Since,For|By marca el momento de referencia.
By midnight they will have been arguing ___ four hours.|for|since,from,during|For + duración.
He'll be exhausted: he ___ driving all day.|will have been|will been,will have being,would been|Causa que se verá entonces.
When the bus comes, I will have been ___ forty minutes.|waiting|waited,wait,waits|Tiempo que llevará esperando.
By 2030 the factory will have been ___ cars for a century.|making|made,make,makes|Actividad continuada.
Next week we will have been ___ together for a year.|living|lived,live,lives|Aniversario de una situación.
___ she have been working for two years by April?|Will|Has,Does,Is|Pregunta en este tiempo.
By Christmas I ___ learning Japanese for a year.|will have been|will have be,will being,have will been|Orden: will have been.""")
tense("pro", "Futuro en el pasado", "was going to, would, was about to: lo que se veía venir desde un momento pasado.", """
I knew you ___ like it.|would|will to,are going,had to will|Will pasa a would en pasado.
We were ___ to leave when it started to snow.|about|near,ready for,point|Be about to: estar a punto de.
She said she ___ call me later.|would|will to,shall to,is going|Estilo indirecto: would.
He was ___ to ring you, but his phone died.|going|go,gone,will|Intención frustrada.
I ___ going to say the same thing.|was|would,had,did|Was going to: iba a.
They promised they ___ be late.|wouldn't|won't to,don't,hadn't|Promesa contada en pasado.
The president was ___ visit the city the next day.|to|for,about,going|Was to: estaba previsto.
Little did we know it ___ change our lives.|would|will to,was,had|Narrador que sabe lo que vino después.
I was just about ___ you.|to email|emailing,for email,email|About to + verbo.
We thought the trip ___ going to be boring.|was|would,will,had|Opinión pasada sobre el futuro.
The meeting was ___ to start at nine, but it was delayed.|due|owed,must,about of|Be due to: estar programado.
I was on the ___ of giving up when it worked.|point|edge to,limit,moment|On the point of + -ing.""")
tense("pro", "Tiempos para narrar", "En un relato: past simple para los hechos, past continuous para el fondo, past perfect para lo anterior.", """
The lights went out while we ___ dinner.|were having|have had,had had,are having|Fondo en curso: past continuous.
When the police arrived, the thief ___ .|had escaped|has escaped,escapes,was escape|Escapó antes de que llegaran.
I opened the door and ___ inside.|stepped|was step,had stepping,have stepped|Hechos en secuencia: past simple.
It was a cold night and the wind ___ .|was howling|howls,has howled,is howling|Descripción de ambiente.
She recognised him because they ___ before.|had met|have met,were meet,meet|Encuentro anterior.
He ___ for hours, so his legs ached.|had been walking|has been walking,walks,is walking|Duración previa con consecuencia.
No sooner had I sat down ___ the phone rang.|than|that,when than,as|No sooner... than.
Hardly had we started ___ it began to rain.|when|than,that,as soon|Hardly... when.
As the train pulled out, she ___ goodbye.|waved|has waved,had been wave,waves|Hecho puntual del relato.
By the time the fire was out, it ___ everything.|had destroyed|has destroyed,destroys,was destroy|Anterior a ese momento.
He was about to speak when someone ___ him.|interrupted|had been interrupting,has interrupted,interrupts|Hecho que corta la acción.
I ___ the letter three times before I understood it.|had read|have read,am reading,was read|Las lecturas fueron antes de entender.""")
