"""Tests für die fortlaufende Monsterwelt: python3 -m unittest test_world"""
import copy
import unittest

import world as W


def eps():
    return {e["episode"]: e for e in W.load_episodes("m07")}


def run_until(n, patch=None):
    w = W.empty_world("m07")
    for k in range(1, n + 1):
        e = copy.deepcopy(eps()[k])
        if patch and k == n:
            patch(e)
        w = W.apply_episode(w, e)
    return w


class Canon(unittest.TestCase):
    def test_all_episodes_valid(self):
        w = W.build("m07")
        self.assertEqual(w["episode"], max(eps()))

    def test_escaped_monsters_stay_active(self):
        w = W.build("m07")
        for mid in ("weeping_girl", "crawler", "laughing_man"):
            self.assertEqual(w["monsters"][mid]["status"], "aktiv", mid)

    def test_free_count_grows(self):
        free = [sum(m["status"] != "in_kammer" for m in W.build("m07", n)["monsters"].values()) for n in (1, 2, 3)]
        self.assertEqual(free, [1, 2, 3])

    def test_inventory_after_e2(self):
        inv = W.build("m07", 2)["hero"]["inventory"]
        self.assertEqual(inv["flashlight"]["charges"], 1)
        # [FB 19.12.] letzte Ladung am Ende von Folge 2 (Vision: Kammer 1 bricht auf) -> Kugel leer
        self.assertEqual(inv["seer_orb"]["charges"], 0)
        self.assertEqual(inv["seer_orb"]["status"], "verbraucht")
        self.assertEqual(W.build("m07", 2)["hero"]["location"], "huette")

    def test_inventory_after_e3(self):
        h = W.build("m07", 3)["hero"]
        self.assertEqual(h["inventory"]["flashlight"]["status"], "verbraucht")
        self.assertEqual(h["inventory"]["seer_orb"]["status"], "verbraucht")  # seit Folge 2 leer
        self.assertIn("laughing_man", h["scanned"])
        self.assertIn("barfuß", h["condition"])

    def test_map_connected(self):
        seen, todo = set(), ["labor"]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += W.neighbours(x)
        self.assertEqual(seen, set(W.LOCATIONS))


class Rules(unittest.TestCase):
    def test_r1_no_silent_removal(self):
        def p(e):
            e["events"].append({"op": "vanish", "monster": "weeping_girl"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_r1_shown_removal_ok(self):
        def p(e):
            e["events"].append({"op": "capture", "monster": "weeping_girl", "gezeigt": "Sie wird in eine Kammer zurückgesungen."})
        self.assertEqual(run_until(3, p)["monsters"]["weeping_girl"]["status"], "gefangen")

    def test_r2_one_escape(self):
        def p(e):
            e["events"].insert(0, {"op": "escape", "monster": "mimic", "text": "x"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_r3_needs_known_monster(self):
        def p(e):
            e["events"] = [x for x in e["events"] if x.get("monster") not in ("crawler", "weeping_girl")
                           and not (x["op"] == "scene")]
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_r4_no_teleport(self):
        def p(e):
            e["events"].append({"op": "move", "to": "krankenhaus"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_r5_spent_item(self):
        def p(e):
            e["events"].append({"op": "item_use", "item": "flashlight", "cost": 1, "text": "x"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_r5_scanner_once_per_creature(self):
        def p(e):
            e["events"].append({"op": "item_use", "item": "scanner", "cost": 0, "target": "laughing_man", "text": "x"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_draw_matches_story(self):
        def p(e):
            for x in e["events"]:
                if x["op"] == "escape":
                    x["monster"] = "mimic"
            e["events"] = [x for x in e["events"] if x.get("monster") != "laughing_man" or x["op"] == "escape"]
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)

    def test_inactive_monster_cannot_appear(self):
        def p(e):
            e["events"].append({"op": "appear", "monster": "mimic", "location": "dorf", "text": "x"})
        with self.assertRaises(W.ContinuityError):
            run_until(3, p)


if __name__ == "__main__":
    unittest.main()
