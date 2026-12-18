"""THE LAST NIGHT – 03:17 AM: das feste Universum (Single Source of Truth für Build, Tests und Doku).

Zeichnungen kommen aus videos/_serie/cast.py (Monster, Gegenstände) und outcast.py (THE OUTCAST, Protagonist).
Hier stehen nur Daten: Monster-Akten mit Schwäche, Gegenstände mit Funktion, Orte mit Karte, Staffel.
"""

# ------------------------------------------------------------------ Hauptfigur (feste Referenz) – THE OUTCAST
# Zentrale Charakterdefinition. Zeichnung: videos/_serie/outcast.py (einzige Quelle), Referenzblätter:
# _serie/outcast_reference.png, outcast_expressions.png, outcast_lighttest.png. Test: test_hero.py.
# THE SLEEPWALKER (film.sleepwalker) ist abgelöst und wird in keiner neuen Szene mehr benutzt.
HERO = dict(
    name="THE OUTCAST",
    draw="outcast.outcast",
    replaces="THE SLEEPWALKER",
    version="v3 (18.12.2026): minimalistischer 2D-Cartoon-Stil, ersetzt v1/v2 (halbrealistisch)",
    look="nahezu kreisrunder, blassgrauer Kopf (#d8d7dc) mit dicker schwarzer Kontur; zwei schwarze ovale Augen mit kleinem "
         "weißem Glanzpunkt; kurze dicke Brauen; kleiner Mund; keine Nase; drei kurze dunkle Stirnfransen unter dem Kapuzenrand; "
         "dunkelrote Kapuze (#7c1820), die den Kopf rahmt und das Gesicht ganz frei lässt; kompakter schlichter Kapuzenpulli "
         "mit Bauchtasche und dezenter Abnutzung; rote Ärmel bis zum Ellbogen, dünne schwarze Unterarme und Beine, "
         "schwarze Kugelhände, schlichte schwarze Schuhe",
    signature=["dunkelrote Kapuze, immer auf (wichtigstes Wiedererkennungsmerkmal)",
               "kleine Spitze hinten oben an der Kapuze und eine Kerbe im linken Kapuzenrand",
               "zwei ungleich lange helle Kordeln"],
    never=["andere Kopfform", "andere Augenform oder Augenfarbe", "andere Gesichtsfarbe", "andere Kapuzenform",
           "andere Kleidungsfarbe", "andere Körperproportionen", "andere Konturstärke", "Logos, Schriftzüge, Muster, Accessoires",
           "realistischer oder 3D-Stil", "übertriebene Cartoon-Verformungen"],
    style="minimalistischer 2D-Cartoon: saubere schwarze Konturen (einheitlich), flache Farbflächen, eine gezielte "
          "Schattenfläche pro Teil (Licht von links oben). Einfaches Aussehen, starke Ausdruckskraft.",
    personality=["ruhig und aufmerksam", "vorsichtig", "zeigt Gefühle deutlich, aber nie lächerlich", "gibt nicht auf"],
    behaviour="erst verstehen (umsehen, untersuchen), dann handeln. Gesicht und Körperhaltung zeigen immer dasselbe Gefühl.",
    attention="Er trägt die Geschichte, überstrahlt aber nie die Monster: Rangfolge Monster > Gefahr > Umgebung > Handlung > Held",
    scale_rule="nur als Ganzes skalieren, nie Proportionen ändern; Ducken nur über die Beine (Kopf nie stauchen)",
    expressions={"neutral": "entspannt, natürliche ovale Augen, kleiner neutraler Mund",
                 "unsure": "Brauen innen leicht hoch, Augen etwas größer, Wellenmund, Kopf neigt sich",
                 "fear": "Augen deutlich offen, Brauen hoch, Mund leicht offen, Schweißtropfen",
                 "panic": "weit aufgerissene Augen (Weiß um kleine Pupillen), Brauen hoch, Mund weit offen",
                 "surprise": "plötzlich runde Augen, kleiner runder Mund, Brauen kurz hoch",
                 "exhausted": "halb geschlossene Lider, gesenkte Brauen, müder Mund, Kopf hängt",
                 "relief": "entspannt geschlossene Augen, leichtes Lächeln, Schultern sinken",
                 "determined": "Brauen zusammengezogen, Lider gesenkt, Mund geschlossen, aufrecht",
                 "suspicious": "ein Auge schmal, eine Braue hoch", "focused": "Lider gesenkt, Mund gerade",
                 "shock": "runde Augen, Mund weit offen", "angry": "Brauen stark innen tief", "closed": "Blinzeln"},
    moves={"gehen/rennen": "K.walk", "vorsichtig gehen": "K.cautious_walk", "abrupt anhalten": "K.abrupt_stop",
           "sich umdrehen": "K.turn_around", "über die Schulter schauen": "K.look_over_shoulder",
           "erschrocken zurückweichen": "K.back_away", "erschrecken": "K.startle", "zittern": "K.tremble",
           "ducken": "K.hide", "nach etwas greifen": "K.reach", "zeigen": "K.point", "umsehen": "K.look_around",
           "erschöpft stehen": "K.exhausted_stand", "erleichtert aufatmen": "K.relief", "untersuchen": "K.inspect"},
    # NUR PROMPT für externe Bild-/Animations-Tools (damit wurde nichts erzeugt). Jeder neue Prompt beginnt mit diesem Block.
    prompt=("THE OUTCAST, the fixed protagonist of the series THE LAST NIGHT – 03:17 AM: minimalist 2D cartoon character, "
            "almost perfectly round pale grey head (#d8d7dc) with a thick even black outline, two black oval eyes with a small "
            "white highlight, short thick eyebrows, tiny mouth, no nose, three short dark fringe spikes under the hood rim, "
            "dark wine-red hood (#7c1820) framing the round head with a small point at the back and a notch in the left rim, "
            "compact plain hoodie with a front pocket and subtle wear, two uneven light drawstrings, red sleeves to the elbow, "
            "thin black forearms and legs, black round hands, plain black shoes. Flat colours, one shadow shape per part, "
            "light from the upper left, dark horror surroundings, 9:16. Same design in every shot. NOT realistic, NOT 3D, NOT chibi."),
    # Seine Vergangenheit: in jeder Folge EIN kleiner Hinweis, warum er mit dem Labor verbunden ist. Nie alles auf einmal.
    # Auflösung frühestens in Staffel 2. Folge 8 deutet nur an.
    past_clues={
        1: "Der Notausgang öffnet sich ohne Karte. Das Türpanel zeigt kurz: „WILLKOMMEN ZURÜCK“. (im Video, 30,25 s)",
        2: "Im fehlenden Raum hängt eine zweite dunkelrote Kapuzenjacke. Auf dem Etikett nur: „005“.",
        3: "Ein Überwachungsbild der Tankstelle, 10 Jahre alt: ein Kind mit derselben roten Kapuze, Kerbe im Rand.",
        4: "Das Ortungsgerät zeigt einen dritten Punkt – genau dort, wo er selbst steht.",
        5: "Akte SUBJECT 005: Foto einer roten Kapuze mit Kerbe, Name geschwärzt, Status „ENTKOMMEN – ERINNERUNG GELÖSCHT“.",
        6: "In der Stadt ein altes Vermisstenplakat. Das Gesicht ist abgerissen, die Kapuzenjacke nicht.",
        7: "Der Ranger: „Du bist schon einmal entkommen. Daher die Kerbe in deiner Kapuze.“",
        8: "In der Kerbe der Kapuze steckte einmal ein Chip. Wer ihn entfernt hat, bleibt offen (Staffel 2).",
    },
)

# ------------------------------------------------------------------ die vier Monster (Kuppeln 001-004)
MONSTERS = {
    "smiler": dict(
        id="001", name="THE SMILER", draw="grin", accent="#f2f2f2",
        look="schwarzer, sehr dünner Schatten-Mensch, überlange Arme und Finger, riesiges weißes Grinsen mit Zähnen, winzige weiße Augen",
        body="2,4 m, Strichglieder, leicht gebeugt", face="nur Grinsen und zwei Punkt-Augen", colors="Schwarz, Weiß",
        movement="Kopf zuckt ruckartig, Lächeln wird zu breit, lange Glieder schwanken; bewegt sich nur, wenn niemand hinsieht",
        sound="leises, zu langes Kichern, Bildschirm-Rauschen",
        ability="ERSCHEINT AUF KAMERAS, WO ER NICHT IST.",
        weakness="Er kann sich nicht bewegen, solange ihn ein Mensch mit eigenen Augen ansieht – nur Bildschirme lügen.",
        animations=["Grinsen wächst", "Kopf-Zucken", "Kamerabild-Glitch", "erstarrt im Licht"],
    ),
    "antler": dict(
        id="002", name="THE ANTLER", draw="wraith", accent="#4fd8ff",
        look="großer schwarzer Humanoid mit riesigem verzweigtem Geweih, leuchtend blaue Augen, lange Arme",
        body="2,5 m, schmal, tief geduckt", face="nur zwei blaue Augen", colors="Schwarz, Eisblau, Geweih Knochenbeige",
        movement="steht reglos, Geweihkopf schwenkt langsam, lauscht; schnellt bei Geräuschen vor",
        sound="Knacken von Ästen, tiefes Schnauben, Klicken",
        ability="HÖRT JEDE BEWEGUNG – AUCH AUS DER FERNE.",
        weakness="Er ist blind. Wer völlig still bleibt, existiert für ihn nicht – und jedes fremde Geräusch lenkt ihn ab.",
        animations=["Kopf schwenkt lauschend", "Geweih streift Äste", "Augen pulsieren blau", "Sprung zum Geräusch"],
    ),
    "faceless": dict(
        id="003", name="THE FACELESS", draw="hollow", accent="#ff2a2a",
        look="sehr großer, dünner Humanoid, glatter weißer Eikopf ohne Gesicht, schwarzer Anzug, weißes Hemd, schwarze Krawatte, überlange schwarze Finger",
        body="2,6 m, Arme bis zu den Knien", face="kein Gesicht; nur wenn er jagt, glühen zwei rote Augen", colors="Weiß, Schwarz, Rot",
        movement="kaum Bewegung, Kopf neigt sich sehr langsam, Finger krümmen sich; erscheint lautlos",
        sound="keine Schritte; vertraute Stimmen, die minimal falsch klingen; nasses Klicken",
        ability="AHMT VERTRAUTE STIMMEN NACH.",
        weakness="Er muss jeder Stimme folgen, die er hört – auch einer Aufnahme.",
        animations=["Kopf neigt sich", "Augen glühen auf", "Finger krümmen sich", "lautloses Erscheinen"],
    ),
    "crawler": dict(
        id="004", name="THE CRAWLER", draw="crawler", accent="#b6f06a",
        look="großer runder blasser Kopf, kleine schwarze Augen, sechs sehr lange dünne Spinnenbeine, Knie hoch über dem Kopf",
        body="1,8 m hoch, 3 m Beinspanne", face="kleine schwarze Augen, gezackter Mund", colors="Knochenweiß, Schwarz, Giftgrün",
        movement="Beine wellen nacheinander, Kopf wippt; zwängt sich durch Rohre, Lüftungsschächte, Spalten",
        sound="trockenes Trippeln vieler Beine, Kratzen in Rohren",
        ability="KRIECHT DURCH JEDE ENGSTELLE UND TAUCHT ÜBERALL AUF.",
        weakness="Er meidet offenes Wasser – seine Beine finden dort keinen Halt.",
        animations=["Beinwelle", "Kopf-Wippen", "aus Spalte quellen", "Blinzeln"],
    ),
}
LAB_ORDER = ["smiler", "antler", "faceless", "crawler"]

# ------------------------------------------------------------------ die vier Gegenstände (Notfallschrank)
ITEMS = {
    "flashlight": dict(tag="LICHT ZEIGT SPUREN. BLENDET.", name="TASCHENLAMPE", draw="flashlight", accent="#ffe28a",
                       function="Heller Lichtkegel, 3 Akku-Balken. Zeigt Spuren, blendet, hält Dunkel-Jäger auf Abstand."),
    "mirror": dict(tag="ZEIGT, WAS HINTER DIR STEHT.", name="DEFEKTER SPIEGEL", draw="mirror", accent="#9fd8ee",
                   function="Zeigt, was wirklich hinter dir steht. Jeder Blick kostet einen Riss (max. 3)."),
    "keycard": dict(tag="ÖFFNET JEDE LABOR-TÜR.", name="SCHLÜSSELMODUL", draw="keycard", accent="#5dff9a",
                    function="Sicherheitsschlüssel des Labors. Öffnet jede Labor-Tür, jedes Tor und jeden Notfallschrank im Gebiet."),
    "tracker": dict(tag="ZEIGT, WO ES WIRKLICH IST.", name="ORTUNGSGERÄT", draw="tracker", accent="#ff5a3a",
                    function="Empfängt den Chip jedes Versuchsobjekts: roter Punkt = wo es WIRKLICH ist. Piept bei Nähe."),
}
ITEM_ORDER = ["flashlight", "mirror", "keycard", "tracker"]

# Wie jeder Gegenstand gegen jedes Monster hilft (Pflicht: jede Kombination hat einen fairen Weg)
COUNTER = {
    ("faceless", "tracker"): "Der Punkt verrät, dass die Stimme lügt; Timing der Falle am Steg.",
    ("faceless", "mirror"): "Der Spiegel zeigt, dass hinter der Stimme kein Mensch steht.",
    ("faceless", "flashlight"): "Licht zeigt fehlende Fußspuren unter der Stimme; Blinken als Signal.",
    ("faceless", "keycard"): "Öffnet den Funkraum im Rangerhaus: Lautsprecher werden zur Köder-Stimme.",
    ("smiler", "tracker"): "Der Punkt widerspricht dem Kamerabild.",
    ("smiler", "mirror"): "Im Spiegel sieht man ihn mit eigenen Augen – er erstarrt.",
    ("smiler", "flashlight"): "Im Licht hinsehen, rückwärts gehen, nie wegschauen.",
    ("smiler", "keycard"): "Kamerasystem abschalten, damit er keine falschen Bilder mehr zeigen kann.",
    ("antler", "tracker"): "Gerät piepend wegwerfen: Köder-Geräusch.",
    ("antler", "mirror"): "Spiegelt Mondlicht als Signal ohne Geräusch.",
    ("antler", "flashlight"): "Lautlos leuchten statt rufen; Spuren lesen.",
    ("antler", "keycard"): "Alarmanlage eines Tors auslösen: lauter Köder.",
    ("crawler", "tracker"): "Zeigt, aus welchem Rohr er kommt.",
    ("crawler", "mirror"): "Zeigt Spalten hinter dir.",
    ("crawler", "flashlight"): "Leuchtet in Engstellen, bevor du vorbeigehst.",
    ("crawler", "keycard"): "Bootshaus-Tor öffnen: Flucht aufs Wasser.",
}

# ------------------------------------------------------------------ die Spielwelt (Karte 1000 x 1400, Norden oben)
LOCATIONS = {
    "lab":        dict(name="FORSCHUNGSLABOR B-7 (Kuppel-Halle)", xy=(500, 1300), lab=True),
    "exit":       dict(name="NOTAUSGANG (Betonbunker im Hang)", xy=(500, 1180), lab=True),
    "fog_forest": dict(name="NEBELWALD", xy=(470, 1020), lab=False),
    "road":       dict(name="VERLASSENE WALDSTRASSE", xy=(170, 900), lab=False),
    "ranger":     dict(name="ALTES RANGERHAUS", xy=(650, 900), lab=False),
    "hut":        dict(name="VERFALLENE HOLZHÜTTE", xy=(720, 720), lab=False),
    "fallen_tree": dict(name="UMGESTÜRZTER BAUM (Abkürzung)", xy=(620, 640), lab=False),
    "lake":       dict(name="DUNKLER SEE mit Steg und Bootshaus", xy=(560, 470), lab=False),
    "tower":      dict(name="ALTER BEOBACHTUNGSTURM", xy=(260, 420), lab=False),
    "gas":        dict(name="VERLASSENE TANKSTELLE", xy=(110, 560), lab=False),
    "complex":    dict(name="VERSTECKTER FORSCHUNGSKOMPLEX", xy=(820, 300), lab=True),
    "underground": dict(name="UNTERIRDISCHER ZUGANG", xy=(760, 420), lab=True),
    "zone":       dict(name="ZONE 03:17", xy=(560, 170), lab=False),
}
SHORT = {"lab": "LABOR B-7", "exit": "NOTAUSGANG", "fog_forest": "NEBELWALD", "road": "WALDSTRASSE", "ranger": "RANGERHAUS",
         "hut": "HÜTTE", "fallen_tree": "BAUM", "lake": "SEE", "tower": "TURM", "gas": "TANKSTELLE", "complex": "KOMPLEX",
         "underground": "ZUGANG", "zone": "ZONE 03:17"}       # Beschriftung auf der Karte / Minikarte
PATHS = [("lab", "exit"), ("exit", "fog_forest"), ("fog_forest", "road"), ("fog_forest", "ranger"), ("ranger", "hut"),
         ("hut", "fallen_tree"), ("fallen_tree", "lake"), ("lake", "tower"), ("tower", "gas"), ("gas", "road"),
         ("lake", "underground"), ("underground", "complex"), ("complex", "zone"), ("tower", "zone")]


def connected(a, b):
    return a == b or (a, b) in PATHS or (b, a) in PATHS


# ------------------------------------------------------------------ Staffel 1 (roter Faden 03:17)
SEASON = [
    dict(n=1, title="THE ESCAPE", where="Labor → Nebelwald → Rangerhaus → See",
         beat="Ein Monster bricht aus, du fliehst in den Wald, überlistest es am See.",
         clue="Logbuch des Rangers: letzter Eintrag 03:17; Karte mit ZONE 03:17; der Ausbruch war geplant (Notiz „Kuppel öffnen 03:17 – Befehl Dr. W.“).",
         next="Neuer Punkt auf dem Ortungsgerät: ANOTHER SUBJECT IS AWAKE."),
    dict(n=2, title="THE MISSING ROOM", where="Beobachtungsturm ODER See → unterirdischer Zugang (Kommentar-Entscheidung)",
         beat="Ein Raum, der auf keinem Bauplan steht. Darin: deine Kapuzenjacke. Die zweite.", clue="Bauplan mit Lücke bei Sektor 03."),
    dict(n=3, title="03:17 AM", where="Tankstelle, Waldstraße", beat="Alle Uhren bleiben stehen. Die Minute wiederholt sich.",
         clue="Kassenbon der Tankstelle: 03:17, Datum von vor 10 Jahren."),
    dict(n=4, title="THE SECOND MONSTER", where="Wald, Hütte", beat="Das Abstimmungs-Monster ist frei – jetzt jagen dich zwei.",
         clue="Beide Chips senden dieselbe Kennung: 0317."),
    dict(n=5, title="THE WRONG FILE", where="Versteckter Forschungskomplex", beat="Eine Akte mit deinem Gesicht: SUBJECT 005 – THE OUTCAST.",
         clue="Status: „ENTKOMMEN – ERINNERUNG GELÖSCHT“."),
    dict(n=6, title="THE CITY", where="Waldstraße → verlassene Stadt", beat="Eine Stadt, in der alle Uhren 03:17 zeigen.",
         clue="Plakat des Labors: „WIR SCHENKEN IHNEN EINE LETZTE NACHT.“"),
    dict(n=7, title="THE SURVIVOR", where="Beobachtungsturm", beat="Der Ranger lebt. Er kennt die Wahrheit über das Labor.",
         clue="Er nennt dich „Nummer fünf“."),
    dict(n=8, title="THE TRUTH", where="ZONE 03:17", beat="Jede Nacht um 03:17 wird ein Versuch neu gestartet – auch du.",
         clue="Neue Kuppel-Reihe: 005-012. Staffel 2 öffnet sich."),
]
