from django.contrib.staticfiles.finders import find
from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_page_shows_resume_content_and_navigation(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Adhichand")
        self.assertContains(response, "Odox Soft Hub LLP")
        self.assertContains(response, "Tourism Assistance Website")
        self.assertContains(response, "Smart Waste Management")
        self.assertContains(response, 'aria-label="Main navigation"')
        self.assertContains(response, "Odoo 12–20")
        self.assertContains(response, "E-Invoicing")
        self.assertContains(response, "VAT &amp; Tax")
        self.assertContains(response, "Requirements")
        self.assertContains(response, "Download résumé")
        self.assertContains(response, "PDF · 2026")
        self.assertContains(
            response,
            "/static/downloads/Adhichand_AP_CV_2026.pdf",
        )

    def test_supplied_profile_photo_and_resume_are_available_as_static_assets(self):
        self.assertTrue(find("images/adhichand-profile.jpeg"))
        self.assertTrue(find("downloads/Adhichand_AP_CV_2026.pdf"))
