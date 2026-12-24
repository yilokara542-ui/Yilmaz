"""Hauptfigur bleibt in jeder Folge gleich:  bvenv/bin/python -m unittest tests.test_hero_plain"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bpy  # noqa: E402

from hc import anim as A, character as CH, core as C, craft as K, hero_plain as H  # noqa: E402

FEST = "67e21e416a02"      # nur nach ausdrücklicher Freigabe des Nutzers ändern


def netz(h):
    dg = bpy.context.evaluated_depsgraph_get()
    return {o.name: [tuple(round(c, 5) for c in v.co) for v in o.evaluated_get(dg).data.vertices][::37] for o in h.parts}


class HauptfigurTest(unittest.TestCase):
    def setUp(self):
        C.clear_scene(); K.reset()

    def test_design_unveraendert(self):
        self.assertEqual(H.fingerabdruck(), FEST)

    def test_zweimal_gebaut_ist_identisch(self):
        a = netz(H.Hero()); C.clear_scene(); K.reset(); self.assertEqual(a, netz(H.Hero()))

    def test_ausdruecke_veraendern_nur_das_gesicht(self):
        h = H.Hero(); bpy.context.scene.frame_set(1); v = netz(h)
        for i, e in enumerate(H.AUSDRUCK):
            h.expr(10 + 10 * i, e)
        for i, e in enumerate(H.AUSDRUCK):
            bpy.context.scene.frame_set(10 + 10 * i); n = netz(h); anders = {k for k in n if n[k] != v[k]}
            self.assertEqual(bool(anders), e != "neutral", e); self.assertTrue(all(any(t in k for t in ("auge", "braue", "mund")) for k in anders), anders)

    def test_alle_bisherigen_ausdruecke_bekannt(self):
        h = H.Hero()
        for e in list(CH.EXPR) + list(CH.EXPR_DE_EN):
            h.expr(5, e)

    def test_story_befehle_laufen(self):
        h = H.Hero(); A.locomote(h, 1, 30, (0, 0), (0, -2)); A.stand(h, 32); A.idle(h, 34, 80); A.hear(h, 85); A.startle(h, 130); h.blink(140); A.finish(h); h.fertig()
        bpy.context.scene.frame_set(30); self.assertAlmostEqual(h.rig.location.y, -2, 3)

    def test_fuesse_im_gang_auf_dem_boden(self):
        h = H.Hero(); h.gehen(1, 49, (0, 0), (0, -2)); h.fertig(); dg = bpy.context.evaluated_depsgraph_get()
        for f in range(1, 50, 3):
            bpy.context.scene.frame_set(f); z = min((o.evaluated_get(dg).matrix_world @ v.co).z for o in h.parts if "sohle" in o.name for v in o.evaluated_get(dg).data.vertices)
            self.assertLess(abs(z), .055, f"Bild {f}: {z:.3f}")

    def test_pipeline_nutzt_nur_diese_figur(self):
        r = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
        for p in ("stories/stiltest.py", "stories/heldtest.py", "stories/roulette.py", "hc/director.py"):
            self.assertNotIn("CraftHero", open(os.path.join(r, p), encoding="utf-8").read(), p)


if __name__ == "__main__":
    unittest.main()
