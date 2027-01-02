import unittest,importlib.util
available=all(importlib.util.find_spec(n) for n in ("fastapi","httpx","pydantic"))
@unittest.skipUnless(available,"Install requirements.txt to run the local API tests")
class API(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from fastapi.testclient import TestClient
        from apps.api.main import app
        cls.c=TestClient(app)
        cls.d=dict(values=[2,5,8,12,16,23,38],target=23)
    def test_health(self):self.assertTrue(self.c.get("/health").json()["ok"])
    def test_no_answer_leak(self):
        self.assertEqual(self.c.post("/v1/step",json=self.d).json(),dict(index=0,lo=0,hi=6,mid=3))

    def test_practice_steps_for_target_23(self):
        expected_steps = (
            dict(index=0, lo=0, hi=6, mid=3),
            dict(index=1, lo=4, hi=6, mid=5),
        )
        for expected in expected_steps:
            with self.subTest(index=expected["index"]):
                response = self.c.post("/v1/step", json=dict(self.d, index=expected["index"]))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json(), expected)

        response = self.c.post("/v1/predict", json=dict(self.d, index=1, choice="found"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), dict(
            correct=True, expected="found", contrast=None, finished=True, absent=False,
        ))

    def test_wrong(self):
        r=self.c.post("/v1/predict",json=dict(self.d,choice="left")).json()
        self.assertFalse(r["correct"]);self.assertEqual(r["contrast"]["target"],8)
    def test_replay(self):
        r=self.c.post("/v1/predict",json=dict(self.d,choice="left",mode="replay")).json()
        self.assertIsNone(r["contrast"])
    def test_absent(self):
        r=self.c.post("/v1/predict",json=dict(values=[1],target=2,choice="right")).json()
        self.assertTrue(r["absent"])
    def test_invalid(self):
        for extra in (dict(index=9),dict(target=True),dict(values=[3,1]),dict(score=99)):
            self.assertEqual(self.c.post("/v1/step",json={**self.d,**extra}).status_code,422)

    def test_invalid_arrays_return_422(self):
        invalid_arrays = (
            ("empty", []),
            ("unsorted", [3, 1]),
            ("too long", [1] * 32),
            ("out of range", [1000]),
            ("boolean element", [True]),
            ("string element", ["3"]),
            ("wrong shape", "3"),
        )
        routes = (("/v1/step", {}), ("/v1/checkpoint", {}), ("/v1/predict", {"choice": "found"}))
        for route, extra in routes:
            for name, values in invalid_arrays:
                with self.subTest(route=route, case=name):
                    response = self.c.post(route, json={"values": values, "target": 3, **extra})
                    self.assertEqual(response.status_code, 422)
