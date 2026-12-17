"""Tests der Spiellogik: python3 -m unittest discover -s videos/_serie/lastnight"""
import itertools
import unittest

import story as S
import universe as U


def state(m="faceless", i="tracker", d="B"):
    st = S.EpisodeState(1)
    st.choose_monster(m)
    st.choose_item(i)
    st.decide("e1_lure", d)
    return st


class Selection(unittest.TestCase):
    def test_monster_only_once(self):
        st = S.EpisodeState(1)
        st.choose_monster("faceless")
        with self.assertRaises(S.SelectionLocked):
            st.choose_monster("smiler")

    def test_item_only_once_and_after_monster(self):
        st = S.EpisodeState(1)
        with self.assertRaises(RuntimeError):
            st.choose_item("tracker")
        st.choose_monster("faceless")
        st.choose_item("tracker")
        with self.assertRaises(S.SelectionLocked):
            st.choose_item("mirror")

    def test_decision_only_once(self):
        st = state()
        with self.assertRaises(S.SelectionLocked):
            st.decide("e1_lure", "A")

    def test_save_load_keeps_choices(self, ):
        import tempfile, os
        st = state()
        p = os.path.join(tempfile.mkdtemp(), "episode.json")
        st.save(p)
        st2 = S.EpisodeState.load(p)
        self.assertEqual((st2.monster, st2.item, st2.decisions), ("faceless", "tracker", {"e1_lure": "B"}))
        with self.assertRaises(S.SelectionLocked):
            st2.choose_monster("antler")


class Plan(unittest.TestCase):
    def all_states(self):
        for m, i, d in itertools.product(U.LAB_ORDER, U.ITEM_ORDER, "AB"):
            yield state(m, i, d)

    def test_each_selection_menu_exactly_once(self):
        for st in self.all_states():
            beats = S.plan_episode(st)
            self.assertEqual(sum(b.get("select") == "monster" for b in beats), 1)
            self.assertEqual(sum(b.get("select") == "item" for b in beats), 1)
            ids = [b["id"] for b in beats]
            self.assertLess(ids.index("monster_roulette"), ids.index("item_roulette"))
            self.assertLess(ids.index("subject_selected"), ids.index("breakout"))    # [FB] v3: Monster gewählt -> es bricht aus
            self.assertLess(ids.index("breakout"), ids.index("item_roulette"))       # -> dann erst der Gegenstand

    def test_item_is_used_actively(self):
        for st in self.all_states():
            uses = [b for b in S.plan_episode(st) if b.get("item_use")]
            self.assertGreaterEqual(len(uses), 1 if st.decisions["e1_lure"] == "A" else 4)

    def test_main_story_outside_the_lab(self):
        st = state()
        beats = S.plan_episode(st)
        after = beats[[b["id"] for b in beats].index("run_to_exit") + 1:]
        self.assertTrue(all(not U.LOCATIONS[b["loc"]]["lab"] for b in after))
        self.assertGreater(len(after), len(beats) / 2)

    def test_spatial_continuity(self):
        for st in self.all_states():
            beats = S.plan_episode(st)
            for a, b in zip(beats, beats[1:]):
                self.assertTrue(U.connected(a["loc"], b["loc"]), f"{a['loc']} -> {b['loc']}")

    def test_all_phases_in_success_path(self):
        phases = {b["phase"] for b in S.plan_episode(state())}
        self.assertTrue({"ESCAPE", "SURVIVAL", "HUNT", "SECRET", "FINAL", "END"} <= phases)

    def test_endings_follow_the_story(self):
        self.assertEqual(S.resolve_ending(state(d="B"))[0], "SUCCESS")
        self.assertEqual(S.resolve_ending(state(d="A"))[0], "FAILED")
        for st in self.all_states():
            end = [b["ending"] for b in S.plan_episode(st) if b.get("ending")]
            self.assertEqual(end, [S.resolve_ending(st)[0]])

    def test_every_combination_has_a_fair_counter(self):
        for m, i in itertools.product(U.LAB_ORDER, U.ITEM_ORDER):
            self.assertIn((m, i), U.COUNTER)
            self.assertTrue(U.MONSTERS[m]["weakness"])

    def test_clue_and_0317_in_episode(self):
        beats = S.plan_episode(state())
        clues = " ".join(b.get("clue", "") for b in beats)
        self.assertIn("03:17", clues)


if __name__ == "__main__":
    unittest.main()
