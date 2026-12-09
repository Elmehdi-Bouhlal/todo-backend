import json

from django.test import TestCase

from apps.users.models import User


class RegistrationTests(TestCase):
    def test_registration_logs_user_in(self):
        response = self.client.post(
            "/graphql/",
            data=json.dumps({
                "query": """
                    mutation {
                        register(inputRg: {
                            username: "alice"
                            email: "alice@example.com"
                            password: "A-strong-password-123"
                        }) { id username email }
                    }
                """,
            }),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["data"]["register"]["username"], "alice")
        self.assertEqual(self.client.session["_auth_user_id"], str(User.objects.get(username="alice").pk))

        me_response = self.client.post(
            "/graphql/",
            data=json.dumps({"query": "{ me { username } }"}),
            content_type="application/json",
        )
        self.assertEqual(me_response.json()["data"]["me"]["username"], "alice")

    def test_invalid_registration_does_not_log_user_in(self):
        response = self.client.post(
            "/graphql/",
            data=json.dumps({
                "query": """
                    mutation {
                        register(inputRg: {
                            username: "alice"
                            email: "alice@example.com"
                            password: "short"
                        }) { id }
                    }
                """,
            }),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("errors", response.json())
        self.assertFalse(User.objects.filter(username="alice").exists())
        self.assertNotIn("_auth_user_id", self.client.session)
