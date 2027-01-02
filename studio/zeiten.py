"""Wortzeiten aus dem ElevenLabs-Status ziehen:  python studio/zeiten.py STATUS.json FOLGE/audio NAME1 NAME2 …   (Reihenfolge wie die Aufnahmen)"""
import json, sys
d = json.load(open(sys.argv[1])); z = sys.argv[2]
for m, n in zip(d['media'], sys.argv[3:]):
    o, tag = [], 0
    for w in m['words']:
        x = w['text']
        if x.strip().startswith('['): tag = 1
        if not tag and x.strip(): o.append([x.strip(), round(w['start'], 3), round(w['end'], 3)])
        if x.strip().endswith(']'): tag = 0
    json.dump(o, open(f'{z}/{n}.json', 'w'), ensure_ascii=False); print(n, len(o), ' '.join(f'{a}@{b}' for a, b, c in o))
