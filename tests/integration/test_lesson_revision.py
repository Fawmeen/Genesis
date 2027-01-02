import unittest

from tests.integration.test_api import available


@unittest.skipUnless(available, "Install requirements.txt to run the local API tests")
class LessonRevision(unittest.TestCase):
    def test_public_checkpoint(self):
        from fastapi.testclient import TestClient
        from apps.api.main import app

        client = TestClient(app)
        inputs = {"values": [2, 5, 8, 12, 16, 23, 38], "target": 23}

        def checkpoint(**changes):
            response = client.post("/v1/checkpoint", json={**inputs, **changes})
            self.assertEqual(response.status_code, 200, response.text)
            return response.json()

        first = checkpoint()
        second = checkpoint(index=1)
        fork = checkpoint(target=8)
        for view in (first, second, fork):
            self.assertEqual(set(view), {
                "revision_id", "step_id", "objective", "inputs", "index", "lo", "hi", "mid",
            })
            self.assertTrue(view["objective"].strip())
        self.assertEqual(first["inputs"], inputs)
        self.assertEqual(second["inputs"], inputs)
        self.assertEqual(fork["inputs"], {**inputs, "target": 8})
        self.assertEqual(first["revision_id"], second["revision_id"])
        self.assertNotEqual(first["step_id"], second["step_id"])
        self.assertNotEqual(first["revision_id"], fork["revision_id"])
        self.assertEqual(checkpoint(), first)
        self.assertEqual([second[key] for key in ("index", "lo", "hi", "mid")], [1, 4, 6, 5])
        self.assertEqual(client.post("/v1/checkpoint", json={**inputs, "index": 2}).status_code, 422)

    def test_lesson_snapshot(self):
        from dataclasses import FrozenInstanceError
        from packages.learning_engine.lesson import LessonSpec

        values = [2, 5, 8]
        lesson = LessonSpec.from_practice(values, 8)
        values[0] = 1
        self.assertEqual(lesson.inputs.values, (2, 5, 8))
        self.assertIsInstance(lesson.steps, tuple)
        with self.assertRaises(FrozenInstanceError):
            lesson.revision_id = "changed"
        with self.assertRaises(FrozenInstanceError):
            lesson.inputs.target = 2
        with self.assertRaises(FrozenInstanceError):
            lesson.steps[0].expected = "left"
