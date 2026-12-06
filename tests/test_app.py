
import sys
import os
import unittest

sys.path.insert(0, os.path.abspath(
        os.path.join os.path.dirname(__file__),"../backend")
    )
)

from app import app


class BlogTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "ok")

    def test_empty_post(self):
        response = self.client.post("/api/posts", json={})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
