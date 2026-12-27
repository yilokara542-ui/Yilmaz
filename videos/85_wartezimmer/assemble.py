#!/usr/bin/env python3
"""Video 85: Take an festen Satzgrenzen schneiden, Pausen ~0,1 s, Tempo 1,2 -> voiceover.mp3 + words.json"""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../../audio/85_Wartezimmer_N.mp3"); TEMPO = 1.2
CL = [(.09, 1.29, "Du gehst kurz zum Arzt?"), (1.55, 2.20, "Freu dich."), (2.42, 3.80, "Dein Termin ist um 9 Uhr.", .12), (4.18, 4.85, "Süß."), (5.05, 6.47, "Nur 5 Minuten,|sagt sie.", .15), (6.87, 7.90, "Die Frau hat Humor."),
 (8.43, 9.81, "Das Wartezimmer ist voll.", .15), (10.12, 11.59, "30 neue Freunde."), (12.03, 13.79, "Der Bastard links|niest dich an.", .15), (14.20, 15.06, "Gratis Dusche.", .2), (15.44, 16.84, "Rechts sitzt ein Opa.", .15), (17.10, 18.18, "Der kam als Kind rein.", .15), (18.49, 19.23, "Wegen Schnupfen.", .45),
 (19.64, 21.91, "Sein Bart hat eine|eigene Postleitzahl.", .15), (22.33, 23.45, "Er hat hier geheiratet.", .15), (23.78, 25.42, "Seine Braut saß|auf Stuhl 4."), (25.79, 27.68, "Seine Enkel sitzen|auf Stuhl 10."), (28.12, 29.57, "In der Ecke|wartet ein Ritter.", .15), (29.87, 30.62, "Pfeil im Knie."), (30.89, 32.34, "Seit 800 Jahren."),
 (32.70, 34.07, "Daneben sitzt ein Skelett.", .15), (34.41, 35.59, "Das ist als Nächstes dran.", .15), (35.98, 37.53, "Die Zeitschrift ist aus Stein.", .25), (37.96, 40.15, "Titelseite:|Das Rad ist da."), (40.57, 41.48, "Die Tür geht auf.", .2), (41.69, 42.83, "Alle springen auf.", .12), (43.13, 44.04, "Falscher Alarm.", .2),
 (44.31, 45.72, "Ein Privatpatient|kommt rein.", .15), (46.03, 46.86, "Zack, dran."), (47.15, 48.65, "Der Wichser|musste nie sitzen.", .12), (49.07, 49.99, "Dein Handy ist leer.", .15), (50.37, 51.61, "Du liest den Feuerlöscher.", .12), (51.93, 53.05, "Spannendes Ende."),
 (53.47, 54.73, "Draußen wird es Winter.", .15), (55.12, 55.51, "Sommer.", .2), (55.84, 56.56, "Wieder Winter.", .2), (56.91, 57.71, "Du kriegst Post.", .15), (58.00, 58.88, "An Stuhl 7."), (59.24, 60.79, "Endlich, dein Name.", .3), (61.16, 62.07, "Du rennst los."), (62.35, 63.95, "Der Arzt guckt|2 Sekunden.", .15), (64.32, 65.30, "Trinken Sie mehr Wasser.", .3),
 (65.61, 66.68, "Rezept gibt es vorne.", .12), (66.99, 67.77, "Setzen Sie sich."), (68.08, 69.05, "Nur 5 Minuten.", .15), (69.45, 70.87, "50 Jahre später.", .35), (71.30, 72.70, "Dein Bart hat|eine Hausnummer.", .15), (73.10, 75.09, "Der Bastard von Arzt|macht Urlaub.", .12), (75.42, 76.90, "Ein Kind setzt sich|neben dich.", .2), (77.19, 78.99, "Es fragt:|Dauert das lange?"), (79.38, 80.31, "Nur 5 Minuten.", .45)]
f, W, lab, t = [], [], "", 0
for i, c in enumerate(CL):
    a, b, tx = c[:3]; gp = c[3] if len(c) > 3 else (.1 if i else 0)
    if gp: f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gp}[g{i}]"); lab += f"[g{i}]"; t += gp
    a = max(0, a - .03); b += .05; d = (b - a) / TEMPO
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,atempo={TEMPO}[s{i}]"); lab += f"[s{i}]"
    ph = tx.split("|"); n = sum(map(len, ph)); x = t
    for p in ph: e = x + d * len(p) / n; W.append(dict(t=p, s=round(x, 3), e=round(e, 3), i=i)); x = e
    t += d
f.append(f"{lab}concat=n={lab.count('[')}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-filter_complex", ";".join(f), "-map", "[o]", "-b:a", "192k", os.path.join(H, "assets/voiceover.mp3")], check=True)
json.dump(W, open(os.path.join(H, "assets/words.json"), "w"), ensure_ascii=False, indent=0); print(len(W), round(t, 2))
