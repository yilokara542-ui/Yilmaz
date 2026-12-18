import sys
import unittest
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import db20 as D  # noqa
import draw20  # noqa
import beasts as B  # noqa
import relics as R  # noqa


class DB(unittest.TestCase):
    def test_validate(self):
        self.assertEqual(D.validate(), [])

    def test_every_monster_drawn_with_parts(self):
        for k in D.M_ORDER:
            s = B.draw(k, "t_")
            self.assertIn('id="t_hd"', s, k)
            self.assertIn('id="t_bd"', s, k)
            self.assertIn(k, B.SIZE)
            self.assertIn(k, B.PIVOT)
            self.assertNotIn("--", s.replace("stroke-linecap", ""), k)   # Vorzeichenfehler in Pfaden

    def test_every_item_drawn_with_effect(self):
        for k in D.I_ORDER:
            s = R.draw(k, "t_")
            self.assertIn('id="t_fx"', s, k)
            self.assertIn(k, R.ACCENT)

    def test_identical_drawing_every_call(self):
        for k in D.M_ORDER:
            self.assertEqual(B.draw(k, "a_"), B.draw(k, "a_"))

    def test_silhouettes_differ(self):
        self.assertEqual(len(set(B.SIZE.values())), 20)

    def test_reel_path_ends_on_target(self):
        for seed in range(50):
            for t in (0, 10, 19):
                path = draw20.path(seed, t)
                self.assertEqual(path[-1], t)
                self.assertNotEqual(path[-2], t)

    def test_stored_draw_is_stable(self):
        rec, new = draw20.draw(1)
        self.assertFalse(new)
        self.assertIn(rec["monster"], D.MONSTERS)
        self.assertIn(rec["item"], D.ITEMS)


if __name__ == "__main__":
    unittest.main()
