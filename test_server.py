"""Offline ASGI tests using synthetic image data, never real device screens."""
import base64
import hashlib
import os
import unittest
from unittest.mock import patch

os.environ["PHONE_TOKEN"] = "local-test-only-" + "x" * 40
from fastapi.testclient import TestClient
import server

PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aFZkAAAAASUVORK5CYII=")
DIGEST = hashlib.sha256(PNG).hexdigest()

class ServerTests(unittest.TestCase):
    def setUp(self):
        server.frame = None
        server.updated = 0.0
        self.client = TestClient(server.app)
        self.auth = ("viewer", server.token)
        self.headers = {"Authorization": "Bearer " + server.token, "X-SHA256": DIGEST}

    def tearDown(self):
        self.client.close()

    def test_initially_offline(self):
        self.assertFalse(self.client.get("/api/health").json()["online"])
        self.assertEqual(self.client.get("/api/frame", auth=self.auth).status_code, 404)

    def test_requires_auth(self):
        self.assertEqual(self.client.get("/").status_code, 401)
        self.assertEqual(self.client.post("/api/frame", content=PNG).status_code, 401)
        self.assertEqual(self.client.get("/api/frame").status_code, 401)

    def test_phone_view_does_not_redirect_to_desktop(self):
        with patch.dict(os.environ, {"REMOTE_VIEW_URL": "https://desktop.example.test/view"}):
            self.assertEqual(self.client.get("/").status_code, 401)
            response = self.client.get("/", auth=self.auth)
            self.assertEqual(response.status_code, 200)
            self.assertIn("iOS Simulator", response.text)
            self.assertIn("Live test-screen integration pending", response.text)
            self.assertNotIn("desktop.example.test", response.text)
            self.assertNotIn("Open authorized live desktop", response.text)

    def test_managed_app_embed(self):
        with patch.dict(os.environ, {"APPETIZE_BUILD_ID": "standalone_test_fixture"}):
            self.assertEqual(self.client.get("/").status_code, 401)
            response = self.client.get("/", auth=self.auth)
            self.assertEqual(response.status_code, 200)
            self.assertIn('src="https://appetize.io/embed/standalone_test_fixture"', response.text)
            self.assertIn("not the GitHub Runner", response.text)
            self.assertIn("Connection not verified", response.text)
            self.assertNotIn(server.token, response.text)
            self.assertEqual(response.headers["cache-control"], "no-store")
            self.assertIn("frame-src https://appetize.io", response.headers["content-security-policy"])

    def test_managed_app_embed_rejects_invalid_id(self):
        for value in ("", "https://example.test", 'bad"id', "a?token=b", "a/b"):
            with self.subTest(value=value), patch.dict(os.environ, {"APPETIZE_BUILD_ID": value}):
                response = self.client.get("/", auth=self.auth)
                self.assertNotIn("<iframe", response.text)
                self.assertIn("Live test-screen integration pending", response.text)

    def test_invalid_digest(self):
        headers = dict(self.headers, **{"X-SHA256": "0" * 64})
        self.assertEqual(self.client.post("/api/frame", content=PNG, headers=headers).status_code, 400)
        self.assertFalse(self.client.get("/api/health").json()["online"])

    def test_roundtrip_and_expiry(self):
        with patch.object(server.time, "monotonic", return_value=100.0):
            response = self.client.post("/api/frame", content=PNG, headers=self.headers)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["sha256"], DIGEST)
            self.assertTrue(self.client.get("/api/health").json()["online"])
            image = self.client.get("/api/frame", auth=self.auth)
            self.assertEqual(image.content, PNG)
            self.assertEqual(image.headers["content-type"], "image/png")
        with patch.object(server.time, "monotonic", return_value=116.0):
            self.assertFalse(self.client.get("/api/health").json()["online"])
            self.assertEqual(self.client.get("/api/frame", auth=self.auth).status_code, 404)

if __name__ == "__main__":
    unittest.main()
