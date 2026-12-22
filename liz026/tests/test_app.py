import unittest

from app import app


class HospitalManagementTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        app.config.update(
            TESTING=True,
            SECRET_KEY="test-secret-key"
        )

    def setUp(self):
        self.client = app.test_client()

    def test_home_redirects_to_login(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.headers["Location"])

    def test_login_page_loads(self):
        response = self.client.get("/login")
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_login(self):
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.headers["Location"])

    def test_css_file_loads(self):
        response = self.client.get("/static/css/style.css")
        self.assertEqual(response.status_code, 200)

    def test_javascript_file_loads(self):
        response = self.client.get("/static/js/script.js")
        self.assertEqual(response.status_code, 200)

    def test_hospital_logo_loads(self):
        response = self.client.get(
            "/static/images/hospital-logo.png"
        )
        # This test passes after the logo image is added.
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
