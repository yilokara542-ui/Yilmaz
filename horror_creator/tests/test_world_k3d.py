"""Regeln der fortlaufenden Monsterwelt (python3 -m unittest tests.test_world_k3d)."""
import copy
import unittest
from unittest import mock

from hc import world as W


class WorldK3D(unittest.TestCase):
    def test_folge1(self):
        st, err = W.build()
        self.assertEqual(err, [])
        self.assertEqual(st["frei"], ["widow"])
        self.assertEqual(st["monster"]["widow"]["status"], "frei")
        self.assertEqual(st["monster"]["hollow_sister"]["status"], "in_kammer")
        self.assertEqual(st["inventar"]["hourglass"]["status"], "verbraucht")

    def test_ausbruch_muss_gezeigt_sein(self):
        eps = copy.deepcopy(W.episodes())
        eps[0]["ausbruch"]["gezeigt"] = ""
        with mock.patch.object(W, "episodes", return_value=eps):
            _, err = W.build()
        self.assertTrue(any(e.startswith("R1") for e in err))

    def test_cliffhanger_muss_gezogen_sein(self):
        eps = copy.deepcopy(W.episodes())
        eps[0]["cliffhanger"]["monster"] = "raven"
        with mock.patch.object(W, "episodes", return_value=eps):
            _, err = W.build()
        self.assertTrue(any(e.startswith("R3") for e in err))


if __name__ == "__main__":
    unittest.main()
