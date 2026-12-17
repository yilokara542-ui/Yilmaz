"""THE OUTCAST: Konsistenz der Hauptfigur (eine Definition, ein Rig, überall gleich).
python3 -m unittest test_hero"""
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import outcast as O    # noqa: E402
import universe as U   # noqa: E402

BUILD = HERE.parent.parent / "05_lastnight_e01_v2" / "build.py"
KIT = HERE.parent / "kit.py"


class Definition(unittest.TestCase):
    def test_hero_is_the_outcast(self):
        self.assertEqual(U.HERO["name"], "THE OUTCAST")
        self.assertEqual(U.HERO["draw"], "outcast.outcast")
        for k in ("look", "signature", "never", "style", "personality", "behaviour", "expressions", "moves", "past_clues"):
            self.assertIn(k, U.HERO)

    def test_the_eight_required_expressions_exist(self):
        for e in ("neutral", "suspicious", "focused", "shock", "fear", "angry", "determined", "exhausted"):
            self.assertIn(e, O.EXPRS)
            self.assertIn(e, U.HERO["expressions"])
            self.assertIn(e, O.EXPR_DE)

    def test_expressions_only_use_rig_groups(self):
        for e, groups in O.EXPRS.items():
            for g in groups:
                self.assertIn(g, O.GROUPS, f"{e}: {g}")

    def test_expressions_are_distinct(self):
        seen = {}
        for e in O.EXPR_DE:
            key = tuple(sorted(O.EXPRS[e]))
            self.assertNotIn(key, seen, f"{e} sieht aus wie {seen.get(key)}")
            seen[key] = e


class Drawing(unittest.TestCase):
    def test_rig_ids_complete_in_every_expression(self):
        for e in O.EXPRS:
            svg = O.outcast("t", e)
            for part in ("bd", "hd", "fc", "al", "ar", "ll", "lr", "hr", "hood", "ds", "bkh", "bkt", *O.GROUPS):
                self.assertIn(f'id="t{part}"', svg, f"{e}: {part}")

    def test_exactly_the_active_groups_are_visible(self):
        for e, on in O.EXPRS.items():
            svg = O.outcast("t", e)
            for g in O.GROUPS:
                m = re.search(rf'id="t{g}" opacity="([01])"', svg)
                self.assertIsNotNone(m, g)
                self.assertEqual(m.group(1), "1" if g in on else "0", f"{e}/{g}")

    def test_signature_colors_and_scar_everywhere(self):
        for svg in (O.outcast("a"), O.outcast("b", "angry", sitting=True), O.outcast_side("c"), O.outcast_side("d", "shock")):
            self.assertIn(O.HOOD, svg)          # dunkelrote Jacke
            self.assertIn(O.SCAR, svg)          # Narbe
            self.assertIn(O.HAIR, svg)
        self.assertEqual(O.HOOD, "#7c1820")

    def test_scar_is_on_his_right_eyebrow(self):
        self.assertLess(O.SCAR_X, 0)            # Bildschirm links = seine rechte Seite
        self.assertLess(O.EYES[0], 0)

    def test_back_view_is_in_the_same_rig(self):
        self.assertIn('id="tbkh" opacity="1"', O.outcast("t", back=True))
        self.assertIn('id="tbkh" opacity="0"', O.outcast("t"))

    def test_natural_proportions(self):
        # Kopf (Kapuzenspitze bis Kinn ~ -745..-604) ≈ 1/5 inkl. Kapuze, Gesicht allein ≈ 1/7 der Höhe
        face_h = 724 - 604
        self.assertAlmostEqual(face_h / O.HEIGHT, 1 / 7, delta=0.03)
        self.assertLess(O.PIVOT["ll"][1], -O.HEIGHT * 0.42)     # Beine fast die halbe Höhe

    def test_item_hangs_from_his_hand(self):
        svg = O.outcast("t", hold="<g id='ITEM'/>")
        self.assertIn(f'translate({O.HAND[0]},{O.HAND[1]})"><g id=\'ITEM\'/>', svg)


class Usage(unittest.TestCase):
    def test_kit_draws_only_the_outcast(self):
        src = KIT.read_text()
        self.assertIn("O.outcast(", src)
        self.assertNotIn("F.sleepwalker(", src)
        self.assertNotIn("F.hero(", src)
        for fn in ("look_around", "back_away", "startle", "hide", "peek", "inspect", "reach", "turn_around", "relief", "walk"):
            self.assertIn(f"def {fn}(", src)

    def test_moves_in_canon_exist_in_kit(self):
        src = KIT.read_text()
        for fn in U.HERO["moves"].values():
            self.assertIn(f"def {fn.split('.')[1]}(", src)

    def test_episode1_uses_the_new_moves_and_clue(self):
        src = BUILD.read_text()
        for fn in ("look_around", "startle", "turn_around", "inspect", "reach", "back_away", "relief"):
            self.assertIn(f"K.{fn}(", src)
        self.assertIn("WILLKOMMEN", src)        # Hinweis Folge 1
        self.assertNotIn("sleepwalker", src.lower())


class Past(unittest.TestCase):
    def test_one_small_clue_per_episode(self):
        clues = U.HERO["past_clues"]
        self.assertEqual(sorted(clues), [s["n"] for s in U.SEASON])
        for n, c in clues.items():
            self.assertLess(len(c), 160, f"Folge {n}: Hinweis zu lang – nur kleine Hinweise")

    def test_nothing_is_fully_revealed_in_season_1(self):
        self.assertIn("offen", U.HERO["past_clues"][8])
        for s in U.SEASON:
            self.assertNotIn("SLEEPWALKER", s["beat"] + s.get("clue", ""))


if __name__ == "__main__":
    unittest.main()
