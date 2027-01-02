import unittest,itertools
from packages.learning_engine.binary import Step, trace, contrast
from packages.visualization_engine.scene import storyboard
A=[2,5,8,12,16,23,38]
class Binary(unittest.TestCase):
    def test_binary(self):
        self.assertEqual([s.mid for s in trace(A,23)],[3,5])
        self.assertEqual(contrast(A,23,0,"left")["target"],8)
        self.assertIsNone(contrast(A,23,0,"right"))

    def test_inclusive_bounds_keep_both_endpoints_searchable(self):
        self.assertEqual(trace(A, 2), [
            Step(0, 0, 6, 3, "left"),
            Step(1, 0, 2, 1, "left"),
            Step(2, 0, 0, 0, "found"),
        ])
        self.assertEqual(trace(A, 38), [
            Step(0, 0, 6, 3, "right"),
            Step(1, 4, 6, 5, "right"),
            Step(2, 6, 6, 6, "found"),
        ])

    def test_even_interval_uses_lower_midpoint(self):
        self.assertEqual(trace([2, 5, 8, 12], 5), [Step(0, 0, 3, 1, "found")])

    def test_equality_stops_at_the_encountered_duplicate(self):
        self.assertEqual(trace([1, 2, 2, 2, 3], 2), [Step(0, 0, 4, 2, "found")])

    def test_absent_targets_exhaust_the_interval(self):
        cases = (
            (1, [Step(0, 0, 2, 1, "left"), Step(1, 0, 0, 0, "left")]),
            (4, [Step(0, 0, 2, 1, "left"), Step(1, 0, 0, 0, "right")]),
            (9, [Step(0, 0, 2, 1, "right"), Step(1, 2, 2, 2, "right")]),
        )
        for target, expected in cases:
            with self.subTest(target=target):
                self.assertEqual(trace([2, 5, 8], target), expected)

    def test_wrong_interval(self):
        self.assertIsNone(contrast([1],1,0,"right"))
        with self.assertRaises(ValueError):contrast(A,23,-1,"left")
    def test_invalid(self):
        for arr in [[],[2,1],[True],[1]*32,[1000],["3"]]:
            with self.assertRaises(ValueError):trace(arr,1)
    def test_transitions_and_contrasts(self):
        for n in range(1,7):
            for a in itertools.combinations_with_replacement(range(4),n):
                for t in range(-1,5):
                    events=trace(a,t)
                    self.assertEqual(events[-1].expected=="found",t in a)
                    for i,s in enumerate(events):
                        if i:self.assertLess(s.hi-s.lo,events[i-1].hi-events[i-1].lo)
                        self.assertEqual(s.mid,(s.lo+s.hi)//2)
                        for c in ("left","found","right"):
                            other=contrast(a,t,i,c)
                            if not other:continue
                            z=other["target"]
                            self.assertNotEqual(z,t)
                            self.assertEqual(c,"left" if z<a[s.mid] else "right" if z>a[s.mid] else "found")
                            self.assertEqual(trace(a,z)[:i],events[:i])
                            self.assertEqual(other["step"],s.public())
    def test_scenes(self):
        self.assertEqual([s["highlight"] for s in storyboard(A,23)],[3,5])
