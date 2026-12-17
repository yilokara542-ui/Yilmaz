"""Tests Monster Memory: python3 -m unittest test_db test_story test_memory"""
import os
import tempfile
import unittest

import database as D
import memory as M
import story as ST


def state(d="B", ep=1, m="faceless", i="tracker"):
    st = ST.EpisodeState(ep)
    st.choose_monster(m)
    st.choose_item(i)
    st.decide("e1_lure", d)
    return st


class Data(unittest.TestCase):
    def test_validate(self):
        self.assertEqual(M.validate(), [])

    def test_every_monster_has_unique_trait_and_visual(self):
        tags = [t["trait_tag"] for t in M.TRAITS.values()]
        self.assertEqual(len(tags), len(set(tags)))
        self.assertEqual(set(M.TRAITS), set(D.MONSTERS))
        for k, t in M.TRAITS.items():
            self.assertIn(t["trait_show"]["type"], ("anim", "sound", "scene"), k)

    def test_every_item_reveals_something(self):
        self.assertEqual({r[0] for r in M.REVEALS}, set(D.ITEMS))

    def test_research_file_has_12_fields(self):
        for k in D.MONSTERS:
            f = M.research_file(k)
            self.assertEqual(list(f), M.KEYS)
            self.assertTrue(all(f.values()), k)


class Unlock(unittest.TestCase):
    def test_card_before_first_encounter(self):
        c = dict(M.card("faceless", M.Memory(), 1))
        self.assertEqual((c["STATUS"], c["THREAT LEVEL"], c["SPECIAL TRAIT"], c["WEAKNESS"]), ("UNKNOWN", "UNKNOWN", "BORROWED FACE", "UNKNOWN"))

    def test_success_unlocks_weakness_and_survival_but_not_secret(self):
        mem = M.Memory().record_episode(state("B"))
        k = mem.known("faceless")
        self.assertTrue({"trait", "weakness", "survival", "link_0317"} <= k)
        self.assertNotIn("secret", k)

    def test_failed_keeps_survival_lost(self):
        mem = M.Memory().record_episode(state("A"))
        k = mem.known("faceless")
        self.assertIn("trait", k)
        self.assertNotIn("weakness", k)
        surv = [v for f, _, v, _ in M.dossier("faceless", mem) if f == "survival"][0]
        self.assertEqual(surv, M.NOT_RECOVERED)

    def test_menu_monsters_get_name_only(self):
        mem = M.Memory().record_episode(state("B"))
        self.assertEqual(mem.known("smiler"), set(M.MENU_FIELDS))

    def test_item_reveal_is_stored_as_note(self):
        mem = M.Memory().record_episode(state("B"))
        notes = mem.data["monsters"]["faceless"]["notes"]
        self.assertTrue(any(n["via"] == "item:tracker" for n in notes))

    def test_no_extra_selection(self):
        st = state("B")
        M.Memory().record_episode(st)
        with self.assertRaises(ST.SelectionLocked):
            st.choose_monster("smiler")


class Persistence(unittest.TestCase):
    def test_save_load_never_forgets(self):
        p = os.path.join(tempfile.mkdtemp(), "memory.json")
        M.Memory().record_episode(state("B")).save(p)
        mem = M.Memory.load(p)
        before = mem.known("faceless")
        mem.unlock("faceless", "secret", 5, "test")
        mem.unlock("faceless", "trait", 9, "later")          # spätere Folge überschreibt nichts
        self.assertTrue(before <= mem.known("faceless"))
        self.assertEqual(mem.data["monsters"]["faceless"]["fields"]["trait"]["ep"], 1)

    def test_same_episode_idempotent_other_choice_refused(self):
        mem = M.Memory().record_episode(state("B"))
        snap = repr(mem.data)
        mem.record_episode(state("B"))
        self.assertEqual(repr(mem.data), snap)
        with self.assertRaises(M.EpisodeConflict):
            mem.record_episode(state("A"))

    def test_returning_monster(self):
        mem = M.Memory().record_episode(state("B"))
        self.assertEqual(dict(M.card("faceless", mem, 2))["STATUS"], "RETURNED")
        self.assertEqual(dict(M.card("faceless", mem, 2))["SPECIAL TRAIT"], M.TRAITS["faceless"]["trait_tag"])

    def test_apply_does_not_touch_original(self):
        mem = M.Memory()
        M.apply_episode(mem, state("B"))
        self.assertEqual(mem.data["monsters"], {})

    def test_canonical_save_matches_episode_1(self):
        if not M.SAVE.exists():
            self.skipTest("kein Serien-Speicher")
        mem = M.Memory.load()
        self.assertEqual(mem.data["episodes"]["1"]["monster"], "faceless")


if __name__ == "__main__":
    unittest.main()
