from django.test import TestCase, override_settings
from django.urls import reverse


class PolicyPageTests(TestCase):
    def test_policy_pages_are_reachable_and_linked_from_the_footer(self):
        pages = (
            ("core:privacy_policy", "Privacy Policy"),
            ("core:terms_of_service", "Terms of Service"),
            ("core:shipping_returns", "Shipping &amp; Returns"),
        )

        for url_name, title in pages:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, title)

        home = self.client.get(reverse("core:index"))
        self.assertContains(home, reverse("core:privacy_policy"))
        self.assertContains(home, reverse("core:terms_of_service"))
        self.assertContains(home, reverse("core:shipping_returns"))

    @override_settings(GA_MEASUREMENT_ID="G-TEST123")
    def test_analytics_requires_opt_in_and_can_be_reconfigured(self):
        response = self.client.get(reverse("core:privacy_policy"))

        self.assertContains(response, 'data-measurement-id="G-TEST123"')
        self.assertContains(response, "Accept analytics")
        self.assertContains(response, "Decline")
        self.assertContains(response, "data-cookie-preferences")
        self.assertContains(response, "window.nexra.trackEvent")
        self.assertContains(response, "send_page_view: false")
        self.assertContains(response, '"page_view"')
        self.assertNotContains(
            response,
            'src="https://www.googletagmanager.com/gtag/js',
        )
        self.assertNotContains(response, "gtm.js?id=")

    @override_settings(GA_MEASUREMENT_ID="")
    def test_analytics_is_not_loaded_without_a_measurement_id(self):
        response = self.client.get(reverse("core:privacy_policy"))

        self.assertNotContains(response, "data-analytics-consent")
        self.assertNotContains(response, "data-cookie-preferences")
