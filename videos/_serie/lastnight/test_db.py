"""Tests der Monster-Datenbank und des Survival-Inventars: python3 -m unittest test_db (im Ordner lastnight)"""
import unittest

import database as D
import story as S
import universe as U


class Quality(unittest.TestCase):
    def test_validate_clean(self):
        self.assertEqual(D.validate(), [])

    def test_at_least_20_new_each(self):
        self.assertGreaterEqual(sum(not m["canon"] for m in D.MONSTERS.values()), 20)
        self.assertGreaterEqual(sum(not i["canon"] for i in D.ITEMS.values()), 20)

    def test_every_category_used(self):
        for c in D.CATEGORIES["monster"]:
            self.assertGreaterEqual(sum(m["category"] == c for m in D.MONSTERS.values()), 2, c)
        for c in D.CATEGORIES["item"]:
            self.assertGreaterEqual(sum(i["category"] == c for i in D.ITEMS.values()), 2, c)

    def test_canon_untouched(self):
        for k, rec in U.MONSTERS.items():
            for f, v in rec.items():
                self.assertEqual(D.MONSTERS[k][f], v, f"{k}.{f}")
        for k, rec in U.ITEMS.items():
            for f, v in rec.items():
                self.assertEqual(D.ITEMS[k][f], v, f"{k}.{f}")
        self.assertEqual(D.MONSTERS["faceless"]["id"], "003")

    def test_reserved_id_free(self):
        self.assertNotIn("005", {m["id"] for m in D.MONSTERS.values()})

    def test_not_every_item_defeats(self):
        for k in D.MONSTERS:
            roles = [l["role"] for l in D.links_for(monster=k)]
            self.assertTrue(any(r != "defeat" for r in roles), k)

    def test_clues_spread_over_episodes(self):
        eps = {s["clue"]["ep"] for s in D.STORIES["stories"].values()}
        self.assertGreaterEqual(len(eps), 5)
        self.assertFalse(D.reveals(99))
        self.assertTrue(D.reveals(1))

    def test_prompt_is_complete_text(self):
        p = D.prompt("strawman")
        for part in ("NO photorealism", "THE SLEEPWALKER", "silhouette"):
            self.assertIn(part, p)


class Menus(unittest.TestCase):
    def test_monster_menu_unique_and_deterministic(self):
        for ep in range(1, 17):
            pool = D.selection_pool(ep)
            self.assertEqual(len(set(pool)), 4)
            self.assertEqual(pool, D.selection_pool(ep))

    def test_used_monsters_not_offered_again(self):
        pool = D.selection_pool(2, used={"faceless", "strawman"})
        self.assertNotIn("faceless", pool)
        self.assertNotIn("strawman", pool)

    def test_item_menu_always_fair(self):
        for k in D.MONSTERS:
            pool = D.item_pool(k)
            self.assertEqual(len(set(pool)), 4, k)
            for it in pool:
                self.assertTrue(D.helps(k, it), (k, it))

    def test_episode1_menu_is_canon(self):
        self.assertEqual(D.selection_pool(1), U.LAB_ORDER)
        self.assertEqual(sorted(D.item_pool("faceless", canon_first=True)), sorted(U.ITEM_ORDER))


class StateIntegration(unittest.TestCase):
    def test_new_monster_selectable_once(self):
        st = S.EpisodeState(2)
        st.choose_monster("strawman")
        with self.assertRaises(S.SelectionLocked):
            st.choose_monster("elder")
        st.choose_item("compass")
        with self.assertRaises(S.SelectionLocked):
            st.choose_item("rope")

    def test_random_item_always_accepted_and_gets_a_role(self):
        """Zufall: jeder Gegenstand ist erlaubt, auch ohne Verknüpfung – die Handlung gibt ihm eine Rolle"""
        st = S.EpisodeState(2)
        st.choose_monster("strawman")
        st.choose_item("uv_lamp")
        self.assertIn(S.item_role("strawman", "uv_lamp")["role"], D.ROLES)

    def test_non_canon_combo_gets_generic_plan(self):
        st = S.EpisodeState(1)
        st.choose_monster("strawman")
        st.choose_item("compass")
        st.decide("e1_lure", "B")
        ids = [b["id"] for b in S.plan_episode(st)]
        self.assertIn("weakness_clue", ids)
        self.assertIn("counter", ids)


if __name__ == "__main__":
    unittest.main()
