"""Tests der echten Zufallsauswahl und der Handlung für JEDE Kombination:
python3 -m unittest test_db test_story test_memory test_draw"""
import itertools
import os
import random
import tempfile
import unittest
from collections import Counter

import database as D
import draw as R
import story as S
import universe as U


def tmp():
    return os.path.join(tempfile.mkdtemp(), "draws.json")


class Draw(unittest.TestCase):
    def test_pool_is_whole_database(self):
        self.assertEqual(set(R.pool("monster")), set(D.MONSTERS))
        self.assertEqual(set(R.pool("item")), set(D.ITEMS))
        self.assertGreater(len(R.pool("monster")), 4)

    def test_drawn_once_and_stored(self):
        p = tmp()
        a = R.draw(2, p)
        for _ in range(5):                                  # Neuladen / Neubauen: nie ein anderes Ergebnis
            self.assertEqual(R.draw(2, p), a)
        self.assertEqual(R.load(p)["draws"]["2"], a)

    def test_story_uses_exactly_the_drawn_pair(self):
        p = tmp()
        e = R.draw(4, p)
        st = R.state_for(4, p)
        self.assertEqual((st.monster, st.item), (e["monster"], e["item"]))
        with self.assertRaises(S.SelectionLocked):
            st.choose_monster(R.pool("monster")[0])
        R.check_state(st, p)

    def test_mismatched_episode_json_refused(self):
        p = tmp()
        e = R.draw(2, p)
        st = S.EpisodeState(2)
        st.choose_monster(next(k for k in R.pool("monster") if k != e["monster"]))
        st.choose_item(e["item"])
        with self.assertRaises(RuntimeError):
            R.check_state(st, p)

    def test_every_entry_can_be_drawn(self):
        """über viele unabhängige Serien taucht jedes Monster und jeder Gegenstand auf"""
        seen = Counter()
        for s in range(400):
            e = R.draw(1, tmp(), rng=random.Random(s))
            seen[e["monster"]] += 1
            seen[e["item"]] += 1
        self.assertTrue(set(D.MONSTERS) <= set(seen))
        self.assertTrue(set(D.ITEMS) <= set(seen))

    def test_real_randomness_differs(self):
        res = {(R.draw(1, tmp())["monster"], R.draw(1, tmp())["item"]) for _ in range(30)}
        self.assertGreater(len(res), 1)

    def test_no_repeats_until_pool_is_empty(self):
        p = tmp()
        n = len(R.pool("monster"))
        ms = [R.draw(ep, p, rng=random.Random(ep))["monster"] for ep in range(1, n + 1)]
        self.assertEqual(len(set(ms)), n)                   # jedes Monster genau einmal
        nxt = R.draw(n + 1, p, rng=random.Random(99))["monster"]
        self.assertNotEqual(nxt, ms[-1])                    # danach: nie zweimal direkt hintereinander

    def test_new_monster_is_picked_up_automatically(self):
        D.MONSTERS["test_new"] = dict(D.MONSTERS["deer"], id="999", key="test_new")
        try:
            self.assertIn("test_new", R.pool("monster"))
            self.assertIn("test_new", R.reel("monster", dict(R.draw(1, tmp()), monster="test_new")))
        finally:
            del D.MONSTERS["test_new"]

    def test_reel_shows_everything_and_stops_on_result(self):
        e = R.draw(3, tmp())
        for kind in R.KINDS:
            r = R.reel(kind, e)
            self.assertEqual(r[-1], e[kind])
            self.assertEqual(set(r), set(R.pool(kind)))
            self.assertEqual(r, R.reel(kind, e))            # gleiches Video bei jedem Neubau

    def test_episode1_is_stored(self):
        e = R.load()["draws"]["1"]
        self.assertEqual((e["monster"], e["item"]), ("faceless", "tracker"))


class EveryCombination(unittest.TestCase):
    """Jede der 26 × 28 Kombinationen, beide Entscheidungen: lösbar, logisch, eine Auswahl je Art."""

    def states(self):
        for m, i, d in itertools.product(D.MONSTERS, D.ITEMS, "AB"):
            st = S.EpisodeState(2)
            st.choose_monster(m)
            st.choose_item(i)
            st.decide("e2_lure", d)
            yield st

    def test_all_combinations(self):
        n = 0
        for st in self.states():
            beats = S.plan_episode(st)
            ids = [b["id"] for b in beats]
            tag = (st.monster, st.item, st.decisions)
            self.assertEqual(sum(b.get("select") == "monster" for b in beats), 1, tag)
            self.assertEqual(sum(b.get("select") == "item" for b in beats), 1, tag)
            self.assertLess(ids.index("subject_selected"), ids.index("breakout"), tag)   # [FB] v3: Ausbruch direkt nach der Monster-Auswahl
            self.assertLess(ids.index("breakout"), ids.index("item_roulette"), tag)
            for a, b in zip(beats, beats[1:]):
                if b.get("cut"):          # Schnitt vom Labor-Übergang zum Outcast am Startort der Abstimmung
                    self.assertEqual(b["loc"], S.start_loc(st.episode), tag)
                    continue
                self.assertTrue(U.connected(a["loc"], b["loc"]), (tag, a["loc"], b["loc"]))
            end, _ = S.resolve_ending(st)
            self.assertEqual([b["ending"] for b in beats if b.get("ending")], [end], tag)
            uses = [b for b in beats if b.get("item_use")]
            if st.decisions["e2_lure"] == "B":
                self.assertEqual(end, "SUCCESS", tag)       # lösbar: Hinweis + Ort-Gegenmittel existieren immer
                self.assertIn("weakness_clue", ids, tag)
                self.assertIn("counter", ids, tag)
                self.assertGreaterEqual(len(uses), 3, tag)
                self.assertTrue({"SURVIVAL", "SECRET", "HUNT", "FINAL"} <= {b["phase"] for b in beats}, tag)
            else:
                self.assertEqual(end, "FAILED", tag)
                self.assertGreaterEqual(len(uses), 1, tag)
            n += 1
        self.assertEqual(n, len(D.MONSTERS) * len(D.ITEMS) * 2)

    def test_item_never_defeats_without_link(self):
        for m, i in itertools.product(D.MONSTERS, D.ITEMS):
            r = S.item_role(m, i)
            self.assertIn(r["role"], D.ROLES)
            self.assertTrue(r["how"])
            if r["role"] == "defeat":
                self.assertTrue(D.links_for(m, i), (m, i))

    def test_plot_complete(self):
        for k in D.MONSTERS:
            p = S.PLOT[k]
            self.assertIn(p["weakness_clue"]["loc"], U.LOCATIONS)
            self.assertIn(p["counter"]["loc"], U.LOCATIONS)
            self.assertFalse(U.LOCATIONS[p["counter"]["loc"]]["lab"], k)
            self.assertTrue(p["lure"]["say"] and p["lure"]["follow"])
        self.assertEqual(set(S.ITEM_DEFAULT), set(D.ITEMS))

    def test_item_has_en_card_text(self):
        for k, it in D.ITEMS.items():
            self.assertTrue(it["name_en"].isupper() and it["ability_tag"].isupper(), k)


if __name__ == "__main__":
    unittest.main()
