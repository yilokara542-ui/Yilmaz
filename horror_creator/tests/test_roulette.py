"""MONSTER ROULETTE: Auswahl, Stopp und Kopplung an die Geschichte.  python3 tests/test_roulette.py"""
import collections
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from hc import roulette as RO  # noqa: E402

sys.path.insert(0, RO.DB20)
import db20 as D  # noqa: E402
import draw20  # noqa: E402

DBM = RO.monster_db()
P = lambda m, s=1, db=None: RO.plan("t", 0, rec=dict(monster=m, reel_seed=s), db=db)  # noqa: E731


class Auswahl(unittest.TestCase):
    def test_jedes_monster_kann_ziel_sein_und_kamera_stoppt_genau_dort(self):
        for m in DBM:
            for s in range(40):
                p = P(m, s)
                self.assertEqual(p["reihe"][p["stopp"]], m)
                self.assertEqual(p["reihe"].count(m), 1)
                self.assertAlmostEqual(RO.cam_x(p, RO.STOPP), RO.slot_x(p["stopp"]), places=6)
                self.assertLess(abs(RO.cam_x(p, RO.STOPP + 25) - RO.slot_x(p["stopp"])), .01)

    def test_ganze_datenbank_steht_in_der_reihe(self):
        for s in range(20):
            self.assertEqual(set(P("raven", s)["reihe"]), set(DBM))

    def test_neues_monster_ist_automatisch_dabei(self):
        db = {**DBM, "neues_ding": {"nr": 21, "name": "NEU", "palette": ["#334455 a"], "groesse": "2,2 m"}}
        self.assertIn("neues_ding", P("raven", 3, db)["reihe"])
        self.assertEqual(P("neues_ding", 3, db)["monster"], "neues_ding")

    def test_reihenfolge_wechselt_und_ist_wiederholbar(self):
        self.assertEqual(P("widow", 5), P("widow", 5))
        self.assertGreater(len({tuple(P("widow", s)["reihe"]) for s in range(50)}), 45)

    def test_tempo_steigt_bis_zum_stopp(self):
        p = P("widow", 5); v = [RO.tempo(p, f) for f in range(RO.START + 32, RO.STOPP + 1)]
        self.assertTrue(all(b >= a - 1e-9 for a, b in zip(v, v[1:])))
        self.assertGreater(v[-1], .8)                                     # über 24 m/s kurz vor dem Stopp
        self.assertLess(abs(RO.tempo(p, RO.STOPP + 8)), .06)

    def test_ziehung_streut_ueber_alle_monster(self):
        alt = draw20.SAVE
        with tempfile.TemporaryDirectory() as t:
            draw20.SAVE = type(alt)(t) / "d.json"
            try:
                z = collections.Counter(draw20.draw_series(f"s{i}", 1)[0]["monster"] for i in range(700))
                folge = [draw20.draw_series("lang", i)[0]["monster"] for i in range(1, 21)]
                noch = [draw20.draw_series("lang", i)[0]["monster"] for i in range(1, 21)]
            finally:
                draw20.SAVE = alt
        self.assertEqual(set(z), set(D.M_ORDER)); self.assertGreater(min(z.values()), 10)
        self.assertEqual(folge, noch)                                       # gespeichert, nie neu gezogen
        self.assertGreaterEqual(len(set(folge)), 18)

    def test_abweichende_geschichte_wird_abgelehnt(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            json.dump({"monster": "raven"}, f); f.flush()
            self.assertTrue(RO.pruefe_story(P("raven"), f.name))
            with self.assertRaises(SystemExit):
                RO.pruefe_story(P("widow"), f.name)

    def test_folge_1_passt_zur_ziehung(self):
        p = RO.plan("k3d", 1)
        self.assertEqual(p["monster"], json.load(open(os.path.join(RO.DB20, "draws20.json")))["series"]["k3d"]["episodes"]["1"]["monster"])
        self.assertTrue(RO.pruefe_story(p, os.path.join(HERE, "..", "stories", "k3d_e01.json")))


if __name__ == "__main__":
    unittest.main()
