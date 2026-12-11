
import re
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from allauth.socialaccount.providers.google.views import (
    GoogleOAuth2Adapter,
)
from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings

User = get_user_model()

AUTH_URL = "/_allauth/browser/v1/auth"


# ============================================================
# REGISTRATION TESTS
# ============================================================

@override_settings(ACCOUNT_RATE_LIMITS=False)
class RegistrationTests(TestCase):

    def test_registration_requires_email_verification(self):
        response = self.client.post(
            f"{AUTH_URL}/signup",
            data={
                "username": "alice",
                "email": "alice@example.com",
                "password": "A-strong-password-123",
            },
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code, 401, response.content
        )

        user = User.objects.get(
            email="alice@example.com"
        )

        email_address = EmailAddress.objects.get(
            user=user,
            email=user.email,
        )

        self.assertFalse(email_address.verified)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertTrue(len(mail.outbox) > 0)

        # Unverified users cannot access protected tasks.
        response = self.client.post(
            "/graphql/",
            data={"query": "{ myTasks { id } }"},
            content_type="application/json",
        )

        self.assertIn("errors", response.json())

        self.assertEqual(
            response.json()["errors"][0]["message"],
            "User is not authenticated.",
        )

    def test_email_verification_authenticates_user(self):
        response = self.client.post(
            f"{AUTH_URL}/signup",
            data={
                "username": "bob",
                "email": "bob@example.com",
                "password": "A-strong-password-123",
            },
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code, 401, response.content
        )

        # Extract the verification code from the email.
        match = re.search(
            r"\b[A-Z0-9]{4}-[A-Z0-9]{4}\b",
            mail.outbox[-1].body,
        )

        self.assertIsNotNone(match)

        response = self.client.post(
            f"{AUTH_URL}/email/verify",
            data={"key": match.group()},
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code, 200, response.content
        )

        email_address = EmailAddress.objects.get(
            email="bob@example.com"
        )

        self.assertTrue(email_address.verified)

        self.assertEqual(
            self.client.session.get("_auth_user_id"),
            str(email_address.user_id),
        )

        # GraphQL recognizes the authenticated Django session.
        response = self.client.post(
            "/graphql/",
            data={"query": "{ myTasks { id } }"},
            content_type="application/json",
        )

        self.assertNotIn("errors", response.json())

        self.assertEqual(
            response.json()["data"]["myTasks"],
            [],
        )


# ============================================================
# TRADITIONAL AUTHENTICATION TESTS
# ============================================================

@override_settings(ACCOUNT_RATE_LIMITS=False)
class AuthenticationTests(TestCase):

    def setUp(self):
        self.password = "A-strong-password-123"

        self.user = User.objects.create_user(
            username="charlie",
            email="charlie@example.com",
            password=self.password,
        )

        self.email_address = EmailAddress.objects.create(
            user=self.user,
            email=self.user.email,
            verified=True,
            primary=True,
        )

    def test_login_and_logout(self):
        response = self.client.post(
            f"{AUTH_URL}/login",
            data={
                "email": self.user.email,
                "password": self.password,
            },
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code, 200, response.content
        )

        self.assertEqual(
            self.client.session.get("_auth_user_id"),
            str(self.user.pk),
        )

        self.client.delete(f"{AUTH_URL}/session")

        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )

    def test_unverified_user_cannot_login(self):
        self.email_address.verified = False
        self.email_address.save(update_fields=["verified"])

        response = self.client.post(
            f"{AUTH_URL}/login",
            data={
                "email": self.user.email,
                "password": self.password,
            },
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code, 401, response.content
        )

        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )

    def test_duplicate_email_registration(self):
        response = self.client.post(
            f"{AUTH_URL}/signup",
            data={
                "username": "another_user",
                "email": self.user.email.upper(),
                "password": "Another-password-123",
            },
            content_type="application/json",
        )

        self.assertIn(
            response.status_code,
            (400, 401),
            response.content,
        )

        # Case-insensitive email uniqueness.
        self.assertEqual(
            User.objects.filter(
                email__iexact=self.user.email
            ).count(),
            1,
        )

        self.assertEqual(User.objects.count(), 1)

        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )

        # Existing credentials must remain unchanged.
        self.user.refresh_from_db()

        self.assertTrue(
            self.user.check_password(self.password)
        )

        self.email_address.refresh_from_db()
        self.assertTrue(self.email_address.verified)


# ============================================================
# GOOGLE AUTHENTICATION TESTS
# ============================================================

@override_settings(ACCOUNT_RATE_LIMITS=False)
class GoogleAuthenticationTests(TestCase):

    def google_login(self, email, uid="google-test-123"):
        response = self.client.post(
            f"{AUTH_URL}/provider/redirect",
            data={
                "provider": "google",
                "process": "login",
                "callback_url": "/auth/callback",
            },
        )

        self.assertEqual(response.status_code, 302)

        # Extract OAuth state.
        query = parse_qs(
            urlparse(response["Location"]).query
        )

        self.assertIn("state", query)
        state = query["state"][0]

        # Simulate Google's verified identity.
        google_data = {
            "sub": uid,
            "email": email,
            "email_verified": True,
            "given_name": "Google",
            "family_name": "User",
            "name": "Google User",
        }

        with (
            patch.object(
                GoogleOAuth2Adapter,
                "get_access_token_data",
                return_value={
                    "access_token": "test-access-token",
                    "id_token": "test-id-token",
                },
            ),
            patch.object(
                GoogleOAuth2Adapter,
                "_decode_id_token",
                return_value=google_data,
            ) as decode,
        ):
            response = self.client.get(
                "/accounts/google/login/callback/",
                data={
                    "code": "test-code",
                    "state": state,
                },
            )

            decode.assert_called_once()

        return response

    def test_google_registration(self):
        email = "google-user@gmail.com"

        self.google_login(email)

        user = User.objects.get(email=email)

        self.assertTrue(bool(user.username))
        self.assertFalse(user.has_usable_password())

        self.assertTrue(
            EmailAddress.objects.filter(
                user=user,
                email=email,
                verified=True,
                primary=True,
            ).exists()
        )

        self.assertTrue(
            SocialAccount.objects.filter(
                user=user,
                provider="google",
            ).exists()
        )

        self.assertEqual(
            self.client.session.get("_auth_user_id"),
            str(user.pk),
        )

    def test_existing_google_user_can_login(self):
        email = "google-user@gmail.com"

        self.google_login(email)

        user = User.objects.get(email=email)

        self.client.delete(f"{AUTH_URL}/session")

        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )

        self.google_login(email)

        # No duplicate accounts.
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(SocialAccount.objects.count(), 1)

        self.assertEqual(
            self.client.session.get("_auth_user_id"),
            str(user.pk),
        )

    def assert_google_email_conflict(self, verified):
        email = "existing-user@gmail.com"
        password = "Existing-password-123"

        user = User.objects.create_user(
            username="existing_user",
            email=email,
            password=password,
        )

        address = EmailAddress.objects.create(
            user=user,
            email=email,
            verified=verified,
            primary=True,
        )

        self.google_login(email)

        # No duplicate user.
        self.assertEqual(User.objects.count(), 1)

        # No automatic Google account linking.
        self.assertEqual(SocialAccount.objects.count(), 0)

        # No automatic authentication.
        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )

        # Existing credentials remain unchanged.
        user.refresh_from_db()

        self.assertTrue(user.check_password(password))
        self.assertEqual(user.email, email)

        address.refresh_from_db()
        self.assertEqual(address.verified, verified)

    def test_google_conflict_with_verified_email(self):
        self.assert_google_email_conflict(verified=True)

    def test_google_conflict_with_unverified_email(self):
        self.assert_google_email_conflict(verified=False)
