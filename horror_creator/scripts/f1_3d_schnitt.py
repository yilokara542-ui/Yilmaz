"""Folge 1 THE ESCAPE im Stil „3D-HORROR“: Schnitt, Untertitel, Bildtexte, Ton.  bvenv/bin/python scripts/f1_3d_schnitt.py [--entwurf] [--plan] [--nur-ton]
Bild und Geräusch hängen an denselben Bildnummern; die Stimme ist eine Aufnahme, geschnitten nur in gemessenen Atempausen."""
import json
import math
import os
import re
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1_schnitt as F  # noqa: E402
import f1_3d_takt as TK_  # noqa: E402

sys.path.insert(0, os.path.join(F.ROOT, "stories"))
import f1_3d as ST  # noqa: E402

T = ST.T; SR, FPS, draft = 48000, 30, "--entwurf" in sys.argv
OUT, TEST = os.path.join(F.ROOT, "renders", "f1_3d"), os.path.join(F.ROOT, "renders", "stil3d")
ROU, BLENDE = 248, 11
# Länge jeder Einstellung und Beginn jedes Satzes kommen aus f1_3d_takt.py (Pausen); gedehnte Einstellungen aus f1_3d_dehnen.py
CLIPS, SPRECH = TK_.takt()
START, AB, DEHN, MEHR, t = {}, {}, {}, {}, 0
for n_, _, a_, r_n, c_n in CLIPS:
    START[n_], AB[n_], DEHN[n_], MEHR[n_] = t, a_, c_n / r_n, c_n - r_n; t += c_n
GES = t
at = lambda s, x=0.0: START[s] / FPS + x * DEHN[s]  # noqa: E731
fr = lambda s, f: (START[s] + TK_.lage(s, f - AB[s], MEHR[s])) / FPS  # noqa: E731
K1, K2, K_3 = ST.KLOPF
F.STUECKE = [(TK_.SATZ[i]["start"] - .03, TK_.SATZ[i]["end"] + .10, z - .03) for i, z in SPRECH]      # Stille reicht auf beiden Seiten, kein Laut wird angeschnitten
F.FEST = [x.split() for x in ("in fadenau|brennt jedes licht|aber niemand|ist mehr da|nur ihre netze|von haus zu haus|hinter einem fenster|steht eine tasse tee|sie ist noch warm|und auch hier ist|es drei uhr siebzehn|drei uhr siebzehn|draußen hängt|eine notfallkiste|sie gibt dir|genau eine sache|"
          "drehst du sie um|steht drei sekunden lang|alles still|aber nur|ein einziges mal|dann streifst du|einen faden|das zittern läuft|von haus zu haus|bis zu ihr|sie muss dich|nicht sehen|sie fühlt jede berührung|ein loser|fensterladen reicht|und sie spannt|schon neue fäden|direkt hinter dir|"
          "du drehst|die sanduhr um|alles steht still|sogar der wind|nur die turmuhr nicht|sie läuft zum|ersten mal weiter|dann ist|die sanduhr leer|und jeder faden|hinter dir|zittert auf einmal|jetzt weiß sie|genau wo du bist|du ziehst|am glockenseil|im dorf führt sie|zum turm|sie kommt zurück|"
          "aber sie greift|nicht an|sie versperrt|das tor|die fäden sollten|dich nie fangen|sie sollten|diese tür zuhalten|seit drei uhr siebzehn|und dein glockenschlag|hat sie zerrissen|das labor hat|zwanzig kammern|auf dieser hier steht|und etwas klopft").split("|")]
F.FARBE[F.ORA] += ["netze", "berührung", "notfallkiste"]; F.FARBE[F.GRU] += ["warm", "umgedreht"]; F.FARBE[F.VIO] += ["turmuhr"]


def worte():
    return [(w["text"], w["start"], w["end"]) for q in TK_.SATZ for w in q["words"]]


F.worte = worte
TK = [fr("m_nah", f) for f in ST.TICK]
BILDTEXT = [
    ([("MONSTER WORLD", "#ffffff"), ("FOLGE 1", F.ROT)], 50, 215, at("a_uhr", .25), at("s_dorf", 1.9), "blende"),
    ([("WELCHER", "#ffffff"), ("GEGENSTAND?", F.GRU)], 92, 250, at("d_kiste", .08), fr("d_kiste", T.REEL_STOP), "pop"),
    ([("SANDUHR", F.GRU)], 150, 250, fr("d_kiste", T.REEL_STOP) + .05, at("e_sanduhr", .9), "schlag"),
    ([("EINS", "#ffd27a")], 110, 1510, TK[0] + .04, TK[1] - .1, "pop"), ([("ZWEI", "#ffd27a")], 110, 1510, TK[1] + .04, TK[2] - .1, "pop"), ([("DREI", F.ROT)], 110, 1510, TK[2] + .04, TK[2] + .85, "pop"),
    ([("WER IST IN", "#ffffff")], 110, 720, at("karte", .40), at("karte", 3.6), "pop"), ([("KAMMER 00?", F.ROT)], 190, 890, at("karte", .75), at("karte", 3.6), "schlag"), ([("FORTSETZUNG FOLGT.", "#ffffff")], 66, 1075, at("karte", 2.05), at("karte", 3.6), "blende")]


def ton(wav):
    n = int(GES / FPS * SR); fx, bg, vo = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros(n); r = np.random.default_rng(317); norm, filt, datei = F.norm, F.filt, F.datei
    c_ = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731

    def add(x, z, g=1.0, pan=0.0, ziel=None, ein=.003, aus=.03):
        i = max(0, int(z * SR)); x = x[:max(0, n - i)].copy()
        if len(x) < 2:
            return
        k, j = min(len(x), int(ein * SR)), min(len(x), int(aus * SR)); x[:k] *= np.linspace(0, 1, k); x[-j:] *= np.linspace(1, 0, j); m = fx if ziel is None else ziel
        m[i:i + len(x), 0] += x * g * math.sqrt((1 - pan) / 2) * 1.35; m[i:i + len(x), 1] += x * g * math.sqrt((1 + pan) / 2) * 1.35
    S = lambda name, a=0.0, d=99.0: norm(datei(f"{F.K3 if os.path.exists(f'{F.K3}/{name}') else F.PI}/{name}"))[int(a * SR):int((a + d) * SR)]  # noqa: E731

    def bass(z, g=1.0, f0=85, f1=28, d=1.4):
        c = c_(d); add(np.tanh(np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-c * 10)) / SR) * np.exp(-c * 2.8) * 2.4) + .35 * filt(r.standard_normal(len(c)), 40, 700) * np.exp(-c * 18), z, g * .8)

    def saite(z, f=220, g=.4, d=1.2, pan=0.0):
        c = c_(d); add(norm(sum(np.sin(2 * np.pi * f * k * c * (1 + .0006 * k * k) + k) * np.exp(-c * (3.5 + 1.6 * k)) / k for k in range(1, 9))), z, g, pan)

    def riss(z, g=.5, pan=0.0):
        c = c_(.35); add(norm(r.standard_normal(len(c)) * np.exp(-c * 70) + np.sin(2 * np.pi * np.cumsum(900 * np.exp(-c * 9) + 120) / SR) * np.exp(-c * 14)), z, g, pan)

    def glocke(z, g=1.0, d=5.0):
        c = c_(d); add(norm(sum(a * np.sin(2 * np.pi * 172 * k * c + k) * np.exp(-c * q) for k, a, q in ((.5, .7, .5), (1, 1, .7), (1.19, .8, 1.0), (1.5, .5, 1.3), (2, .9, 1.5), (2.52, .4, 2.4), (3.01, .35, 3.2), (4.1, .22, 5))) + .25 * r.standard_normal(len(c)) * np.exp(-c * 50)), z, g)

    def klopf(z, g=1.0):                                    # Faust gegen dicken Stahl: harter Anschlag, langer Nachhall
        c = c_(2.4); add(norm(sum(a * np.sin(2 * np.pi * q * c) * np.exp(-c * w) for q, a, w in ((41, 1.2, 5), (73, 1, 5), (131, .8, 7), (223, .6, 8), (391, .45, 9), (677, .3, 12), (1130, .15, 16))) + .7 * filt(r.standard_normal(len(c)), 60, 2600) * np.exp(-c * 34)), z, g); bass(z, g * .8, 70, 26, 1.6)

    def herz(z, g=.8):
        for dz, q in ((0, 1), (.19, .7)):
            c = c_(.28); add(np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-c * 30)) / SR) * np.exp(-c * 15), z + dz, g * q)

    def wusch(z, d=.6, g=.5, lo=200, hi=3000, pan=0.0):
        k = int(d * SR); q = np.arange(k) / k; add(norm(filt(r.standard_normal(k), lo, hi)) * np.sin(np.pi * q ** .7) ** 2, z, g, pan)

    def knack(z, g=.5, pan=0, k=6):                           # Genick, Holz, Kiefer
        for _ in range(k):
            c = c_(.09); f = r.uniform(500, 1900); add(norm((np.sin(2 * np.pi * f * c) + .8 * r.standard_normal(len(c))) * np.exp(-c * r.uniform(60, 130))), z + r.uniform(0, .10), g * r.uniform(.4, 1), pan)

    def grollen(z, d, g=.6, f=46):
        c = c_(d); h = np.sin(np.pi * np.clip(c / d, 0, 1)) ** .6; p = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(2 * np.pi * .7 * c))) / SR
        x = np.tanh(sum(np.sin(p * k + k) / k for k in range(1, 14)) * 1.4) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 23 * c))) + .8 * filt(r.standard_normal(len(c)), 150, 1500) * (.5 + .5 * np.sin(2 * np.pi * 23 * c)); add(norm(filt(x, 35, 1700)) * h, z, g, 0, None, .05, .1)

    def knarren(z, d, g=.3, pan=0, f0=95):
        c = c_(d); p = np.cumsum(f0 + .6 * f0 * np.sin(2 * np.pi * .8 * c + 1)) / SR; add(norm(filt((np.mod(p, 1) < .08).astype(float) - .08, 250, 2600)) * np.sin(np.pi * c / d), z, g, pan)
    sand = lambda z, d, g=.10: add(norm(filt(r.standard_normal(int(d * SR)), 3200, 9500)) * (.75 + .25 * np.sin(2 * np.pi * 7 * c_(d))), z, g, 0, None, .08, .10)  # noqa: E731
    tick = lambda z, g=.8: add(norm(datei(f"{F.K3}/tick.wav")), z, g)  # noqa: E731
    beine = lambda z, d, g=.5, pan=0.0, a=0.0: add(S("sfx_legs.mp3", a, d), z, g, pan, None, .003, .12)  # noqa: E731
    schritte = lambda z, d, g=.35, a=0.0: add(S("sfx_snowsteps.mp3", a, d), z, g, 0, None, .003, .1)  # noqa: E731
    # Roulette: eigener fertiger Ton, unverändert
    ro = os.path.join(F.ROOT, "renders/roulette/k3d_e1/roulette_fertig.mp4"); q = datei(ro, False).reshape(-1, 2) * .92; du = np.ones(len(q)); du[int(.2 * SR):int(3.65 * SR)] = .42; du[int(4.6 * SR):int(6.75 * SR)] = .5; q = q * np.convolve(du, np.ones(4800) / 4800, "same")[:, None]; k = min(len(q), n); q[-9000:] *= np.linspace(1, 0, 9000)[:, None]; fx[:k] += q[:k]
    # Grund: Wind und Brummen; in der angehaltenen Zeit und vor den Schlägen völlig weg
    a0, a1 = at("a_uhr", -.4), at("karte"); L = int((a1 - a0) * SR); add(np.resize(norm(datei(f"{F.PI}/amb_wind.mp3")), L), a0, .24, 0, bg, .6, .1); u = c_(L / SR); u = u / u[-1]; L = len(u); add(np.resize(norm(datei(f"{F.PI}/music_drone.mp3")), L) * (.6 + .5 * u), a0, .31, 0, bg, 1.2, .1)
    add(norm(filt(r.standard_normal(L), 28, 80)) * (.4 + .6 * u), a0, .22, 0, bg, 1, .1); STOP, WEITER = fr("k_dreht", T.DREH[1]), fr("n_leer", ST.LEER + 4); env = np.ones(n)
    for x0, x1, g in ((at("c_fenster"), at("d_kiste"), .45), (fr("s_gesicht", 24), fr("s_gesicht", 33), .25), (fr("i_laden", T.LADEN[1] - 14), fr("i_laden", T.LADEN[1]), .15), (fr("s_beide", 46), fr("s_beide", 54), .18), (STOP, WEITER, .0), (fr("t_null", 14), at("karte"), .06), (fr("r_held", 1), at("r_held", 1.5), .5)):
        env[int(x0 * SR):int(x1 * SR)] = g
    bg *= np.convolve(env, np.ones(1920) / 1920, "same")[:, None]
    # Dorf
    beine(at("a_uhr", .1), 2.0, .34, .2); knack(fr("a_uhr", 34), .5, .2); saite(at("a_uhr", 1.4), 96, .14, 1.2)
    schritte(at("s_dorf", .05), 1.9, .34); knarren(at("s_dorf", .35), .9, .16, -.6); knarren(at("s_dorf", 1.3), .7, .12, .6)
    knack(fr("s_gesicht", 9), .45, .7, 3); knack(fr("s_gesicht", 21), .5, -.7, 4); [herz(fr("s_gesicht", f), .7) for f in (24, 34, 44, 53)]; bass(fr("s_gesicht", 34), .5, 60, 30); knarren(fr("s_gesicht", 44), .55, .22, -.4); bass(fr("s_gesicht", 57), .75, 130, 40, .7); beine(fr("s_gesicht", 50), .5, .25, -.6)
    knarren(at("b_netze", .2), 1.2, .26, .3, 70); saite(at("b_netze", .3), 82, .26, 1.8, -.4); saite(at("b_netze", 1.4), 110, .20, 1.6, .5)
    # Haus: ruhig, dann setzt draußen das Bein auf
    for i in range(3):
        tick(at("c_fenster", .4 + i * .9), .10)
    knarren(at("c_fenster", 1.4), .8, .12, .5); z = fr("c_wanduhr", 37); wusch(z - .28, .35, .35, 150, 1800, -.5); bass(z, .95, 95, 32, 1.1); add(S("sfx_crack.mp3", 0, .5), z, .5, -.4); knarren(z + .25, .8, .26, -.3)
    letzte = 0
    for f in range(2, T.REEL_STOP + 1):
        k = int(T.rolle(f))
        if k != letzte:
            letzte = k; tick(fr("d_kiste", f), .3 + .4 * f / T.REEL_STOP)
    z = fr("d_kiste", T.REEL_STOP); bass(z, .75, 120, 48, .7); add(S("sfx_scanner.mp3", 0, 1.0), z + .05, .16); c = c_(1.8); add(norm(sum(np.sin(2 * np.pi * q * c) * np.exp(-c * 3) for q in (660, 990, 1320))), z + .06, .16); beine(at("d_kiste", 2.2), .9, .16, -.6)
    sand(at("e_sanduhr", .3), 2.4, .04); knack(fr("e_sanduhr", 62), .3, -.5, 4); beine(at("e_sanduhr", 2.0), .9, .2, -.5)
    # Faden
    schritte(at("f_arm", 0), .9, .32); z = fr("f_arm", 24); saite(z, 262, .7, 1.6); herz(at("f_arm", 1.2), .5)
    for i in range(4):
        saite(fr("f_faden", 4 + 14 * i), (247, 208, 165, 123)[i], .46 + .05 * i, 1.3, .6 * (-1) ** i)
    z = fr("f_faden", 60); knack(z + .05, .7, -.5, 8); bass(z + .06, .7, 80, 32, 1.4); beine(z, .9, .35, -.4); knack(fr("f_faden", 74), .6, -.5, 6)
    beine(fr("s_dach", 1), .5, .22, -.3); beine(fr("s_dach", 26), .75, .95, 0, .5); bass(fr("s_dach", 35), .85, 110, 36, .8); add(S("sfx_crack.mp3", 0, .5), fr("s_dach", 35), .5); knack(fr("s_dach", 15), .4); knack(fr("s_dach", 42), .7); grollen(fr("s_dach", 38), .7, .4)
    [knack(fr("s_maske", f), g, 0, 8) for f, g in ((9, .6), (19, .75), (31, .9))]; knarren(fr("s_maske", 14), .6, .30); grollen(fr("s_maske", 14), 1.0, .55, 40); bass(fr("s_maske", 38), .7, 140, 45, .4)
    A_, B_ = T.LADEN; c = c_(.8); add(norm(filt(r.standard_normal(len(c)), 700, 1500)) * np.sin(2 * np.pi * (5 + 4 * c) * c) ** 8 * .5, at("i_laden", .03), .16); z = fr("i_laden", A_); add(S("sfx_door.mp3", 0, .5), z, .35); bass(z, .35, 150, 70, .35); saite(z, 294, .5, 1.2); knack(z + .08, .5); beine(fr("i_laden", A_ + 3), .9, .5); wusch(fr("i_laden", B_ - 12), .42, .55)
    z = fr("i_laden", B_); bass(z, 1.15); add(S("sfx_breakout.mp3", 0, .85), z, .8, 0, None, .003, .2); add(S("sfx_crack.mp3", 0, .8), z, .8)
    for i, f in enumerate(T.WEBT):
        saite(fr("j_weben", f + 4), 150 * 2 ** (i / 12), .24 + .03 * i, .9, .6 * (-1) ** i); wusch(fr("j_weben", f - 1), .2, .12 + .02 * i, 900, 6000, .5 * (-1) ** i)
    herz(at("j_weben", 1.2), .5); herz(at("j_weben", 1.75), .7); knack(fr("j_weben", 54), .6)
    beine(fr("s_beide", 1), 1.3, .7)
    for f, p in ((32, .5), (39, -.5)):
        bass(fr("s_beide", f), 1.0, 115, 33, .9); add(S("sfx_crack.mp3", .05, .5), fr("s_beide", f), .6, p)
    knack(fr("s_beide", 52), .8, 0, 8); grollen(fr("s_beide", 55), .55, .9, 42); knarren(fr("s_beide", 56), .45, .35)
    z = fr("k_sprung", 14); bass(z, .8, 110, 40, .8); wusch(z, .95, .85, 150, 2600); grollen(z, .85, .7, 55); add(S("sfx_breakout.mp3", .1, .8), z, .4, 0, None, .003, .1)
    # Zeitstopp: alles reißt ab, nur Sand und Herz bleiben
    z = fr("k_dreht", T.DREH[0]); wusch(z - .05, .4, .5, 300, 4000); tick(z, .7); fx[int(STOP * SR):int(WEITER * SR)] = 0; bass(STOP, .55, 90, 34, .7); tick(STOP, 1.0); add(S("sfx_freeze.mp3", 0, 1.1), STOP, .5, 0, None, .003, .5); c = c_(1.6); add(norm(sum(np.sin(2 * np.pi * q * c) * np.exp(-c * 2.8) for q in (1244, 1865, 2489))), STOP, .10)
    sand(STOP + .1, at("v_netze") - STOP - .1, .22); sand(at("v_netze"), at("m_uhr") - at("v_netze"), .07); [herz(at("v_netze", .1 + i * 1.0), .55) for i in range(7)]; schritte(at("l_frei", .05), 2.0, .12, 2.0)
    for i, f in enumerate(ST.TICK):
        z = fr("m_nah", f); tick(z, 1.2); c = c_(.16); add(np.sin(2 * np.pi * 310 * c) * np.exp(-c * 38), z, .55); bass(z, .16 + .08 * i, 60, 40, .4)
    sand(at("n_leer"), .5, .22); bass(WEITER, .7, 40, 90, .5); wusch(WEITER - .1, .6, .5, 100, 2500)
    z = fr("n_zurueck", 9); bass(z, 1.2); add(S("sfx_breakout.mp3", 0, 1.2), z, .7, 0, None, .003, .4); knack(fr("n_zurueck", 17), .5); knack(fr("n_zurueck", 47), .8, 0, 8); grollen(fr("n_zurueck", 50), 1.3, .55, 48)
    for i in range(14):
        saite(fr("n_zurueck", 40 + i * 4), 180 + 23 * ((i * 7) % 11), .18 + .012 * i, .8, .8 * math.sin(i * 2.1))
    beine(fr("n_zurueck", 48), 1.6, .5)
    add(S("sfx_run.mp3", 0, 1.95), at("o_jagd"), .5, 0, None, .003, .1); beine(at("o_jagd"), 1.95, .8); grollen(at("o_jagd", .8), 1.1, .6, 52); [bass(fr("o_jagd", f), .32, 80, 42, .28) for f in range(9, 60, 9)]
    z = fr("p_zug", T.ZUG + 2); knarren(fr("p_zug", 22), .5, .3, 0, 60); glocke(z, 1.05); glocke(z + .62, .3, 4); bass(z, .5); [saite(z + .12 + i * .06, 330 - 15 * i, .16, .8, .8 * math.sin(i * 1.7)) for i in range(14)]
    beine(at("p_turm", .0), 2.2, .9, .2); wusch(fr("p_turm", 66), .6, .55); [bass(fr("p_turm", f), .5, 90, 40, .4) for f in (74, 88, 100)]; add(S("sfx_crack.mp3", 0, .8), fr("p_turm", 90), .35)
    beine(at("q_tor_a"), 1.2, .5); bass(fr("q_tor_a", 48), .9); add(S("sfx_crack.mp3", 0, .4), fr("q_tor_a", 48), .35); knack(fr("q_nah", 13), .9, 0, 8); add(S("sfx_sigh.mp3"), fr("q_nah", 24), .7); bass(at("q_tor_b"), .4, 60, 28, 1.6)
    # Tor
    for i, f in enumerate(T.RISSE):
        s = "r_riss_a" if f < 60 else "r_riss_b"
        if f != 61:
            riss(fr(s, f), .36 + .02 * i, .6 * (-1) ** i); saite(fr(s, f), 330 - 14 * i, .22, .5, .5 * (-1) ** i)
    for s, f, g in (("r_riss_a", 36, .5), ("r_riss_a", 60, .65), ("r_riss_b", 82, .85)):
        bass(fr(s, f), g, 90, 36, .9); add(S("sfx_door.mp3", 0, .8), fr(s, f), g * .5)
    herz(at("r_held", .4), .6); herz(at("r_held", 1.2), .75); [(riss(fr("m_seit", f), .45, p), saite(fr("m_seit", f), 300, .25, .6, p)) for f, p in ((13, -.5), (22, .5), (30, 0))]; tick(fr("m_seit", 6), .5)
    z = fr("s_auf", 9); bass(z, 1.15); add(S("sfx_door.mp3"), z, .8); add(S("sfx_breakout.mp3", 0, 1.2), z, .4, 0, None, .003, .4); grollen(fr("s_auf", 13), .7, .5, 60); beine(fr("s_auf", 26), 1.7, .7, -.4)
    al = filt(datei(f"{F.K3}/sfx_alarm.mp3"), 60, 750); al = norm(np.concatenate([al, al])); add(al[:int((fr("t_null", 16) - at("s_auf", .5)) * SR)], at("s_auf", .5), .12, 0, None, .5, .3); herz(at("t_held", .3), .5); herz(at("t_held", 1.2), .6); knack(fr("t_held", 34), .25, -.3, 4)
    for f, g in ((K1, 1.0), (K2, 1.1), (K_3, 1.3)):
        klopf(fr("t_null", f), g)
    z = fr("t_null", ST.SPALT); add(S("sfx_door.mp3", 0, .3), z, .45); bass(z, .5, 60, 34, .5); knarren(z + .35, .95, .45, .4, 48); add(norm(filt(r.standard_normal(int(1.0 * SR)), 90, 620)) * np.linspace(.2, 1, int(1.0 * SR)), z + .38, .30, .3, None, .05, .05)
    bass(at("karte"), .9, 70, 24, 2.4); bass(at("karte", .75), .5, 50, 24, 2.0)
    # Stimme
    # [FB 25.12.] nicht mehr in die Begrenzung fahren (klang gequetscht): Sätze nur vorsichtig angleichen, sanft verdichten, Musik macht Platz
    qu = datei(f"{F.F1}/vo5.mp3"); laut = lambda x: np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); ziel = np.median([laut(qu[int(a * SR):int(b * SR)]) for a, b, _ in F.STUECKE])  # noqa: E731
    for a, b, z in F.STUECKE:
        x = qu[int(max(0, a) * SR):int(b * SR)].copy(); x *= np.clip((ziel / laut(x)) ** .7, .7, 1.6); x[:480] *= np.linspace(0, 1, 480); x[-1440:] *= np.linspace(1, 0, 1440); i = int(z * SR); x = x[:n - i]; vo[i:i + len(x)] += x
    vo = vo / laut(vo) * .10; vo = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "acompressor=threshold=0.10:ratio=2.2:attack=15:release=220:knee=6:makeup=1.25", "-f", "f64le", "-"], input=vo.astype("<f8").tobytes(), capture_output=True, check=True).stdout, "<f8").copy(); vo = np.pad(vo, (0, max(0, n - len(vo))))[:n]
    h = np.convolve(np.abs(vo), np.ones(14400) / 14400, "same"); du = 1 - .70 * np.clip(h / .030, 0, 1); du[:int(at("a_uhr") * SR)] = np.minimum(1, du[:int(at("a_uhr") * SR)] + .25)
    k0 = int(at("a_uhr") * SR); lei = np.where(np.arange(n) < k0, .60, .46); lei = np.convolve(np.pad(lei, 4800, "edge"), np.ones(4801) / 4801, "same")[4800:-4800]      # Roulette behält seinen Druck
    np.save(os.path.join(OUT, "_stimme.npy"), vo.astype("<f4"))
    m = lei[:, None] * (.8 * bg * du[:, None] + np.tanh(fx * .62) * (.20 + .80 * du)[:, None]) + vo[:, None]; m[-7200:] *= np.linspace(1, 0, 7200)[:, None]
    roh = m.astype("<f8").tobytes(); kopf = ["-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-"]
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner"] + kopf + ["-af", "ebur128", "-f", "null", "-"], input=roh, capture_output=True).stderr.decode())[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + kopf + ["-af", f"volume={-14 - lufs:.2f}dB,alimiter=limit=0.82:level=0:attack=4:release=120", "-ar", str(SR), wav], input=roh, check=True); print(f"Ton {n / SR:.2f} s, vorher {lufs} LUFS", flush=True)


def film():
    W, H = (540, 960) if draft else (1080, 1920); alt = []
    for name, quelle, ab, roh_n, anz in CLIPS:
        if quelle == "karte":
            for _ in range(anz):
                yield np.zeros((H, W, 3), np.uint8)
            continue
        q = quelle if isinstance(quelle, str) else name; e = "_entwurf" if draft else ""; p = os.path.join(F.ROOT, "renders/roulette/k3d_e1/roulette_fertig.mp4") if q == "roulette" else os.path.join(TEST if quelle == 1 else OUT, f"{q}{'' if quelle == 1 else e}.mp4")
        if roh_n != anz:                                    # verlängerte Fassung, beginnt schon beim richtigen Bild
            p, ab = os.path.join(OUT, "dehnung", f"{name}.mp4"), 1
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); k = 0; m = anz + (BLENDE if q == "roulette" else 0)
        while k < ab - 1 + m:
            b = pr.stdout.read(W * H * 3)
            if len(b) < W * H * 3:
                raise SystemExit(f"{name}: {p} hat nur {k} Bilder")
            k += 1; x = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            if k < ab:
                continue
            if q == "roulette" and k > anz:
                alt.append(x.copy()); continue
            if name == "a_uhr" and k <= BLENDE:
                a = k / (BLENDE + 1); x = (alt[k - 1] * (1 - a) + x * a).astype(np.uint8)
            yield x
        pr.kill()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); UT = [(a, b, min(c, TK[0]) if b < TK[0] else c) for a, b, c in F.untertitel() if b < at("karte")]
    json.dump(dict(gesamt=GES / FPS, start={k: round(v / FPS, 3) for k, v in START.items()}, untertitel=UT), open(os.path.join(OUT, "schnitt.json"), "w"), ensure_ascii=False, indent=0)
    print(f"Länge {GES / FPS:.2f} s, {len(CLIPS)} Einstellungen, {len(UT)} Untertitel, längster {max(len(u[0].split()) for u in UT)} Wörter")
    if "--plan" in sys.argv:
        for u in UT:
            print(f"{u[1]:6.2f}-{u[2]:6.2f} {u[0]}")
        sys.exit()
    wav = os.path.join(OUT, "_ton.wav"); ton(wav)
    if "--nur-ton" in sys.argv:
        sys.exit()
    W, H = (540, 960) if draft else (1080, 1920); ziel = os.path.join(OUT, f"folge1{'_entwurf' if draft else ''}.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "22", "-preset", "medium", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", ziel], stdin=subprocess.PIPE)
    for f, x in enumerate(film()):
        x = x.copy(); z = f / FPS
        for s, a, b in UT:
            if a <= z < b:
                F.male(x, F.text(s), 540, 1510 if z >= at("a_uhr", -.3) else 1095, 1 + .08 * max(0, 1 - (z - a) / .1))
        for teile, px, y, a, b, art in BILDTEXT:
            if a <= z < b:
                u = z - a; al = min(1, u / .25, (b - z) / .25) if art == "blende" else min(1, u / .06, (b - z) / .08); sk = 1 + (.5 * math.exp(-u * 16) if art == "schlag" else .1 * math.exp(-u * 20) if art == "pop" else 0); F.male(x, F.text("".join(t for t, _ in teile), px, teile), 540, y, sk, max(0, al))
        enc.stdin.write(x.tobytes())
    enc.stdin.close(); enc.wait(); os.remove(wav); print("fertig:", ziel, f + 1, "Bilder")
