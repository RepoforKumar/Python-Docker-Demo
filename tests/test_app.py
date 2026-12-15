import unittest

from app import response_for_path


class ResponseForPathTests(unittest.TestCase):
    def test_root_returns_welcome_message(self):
        status, payload = response_for_path("/")
        self.assertEqual(status, 200)
        self.assertEqual(payload["service"], "python-docker-demo")
        self.assertIn("Hello", payload["message"])

    def test_health_endpoint_returns_healthy(self):
        status, payload = response_for_path("/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload, {"status": "healthy"})

    def test_unknown_path_returns_not_found(self):
        status, payload = response_for_path("/missing")
        self.assertEqual(status, 404)
        self.assertEqual(payload["error"], "not_found")


if __name__ == "__main__":
    unittest.main()
