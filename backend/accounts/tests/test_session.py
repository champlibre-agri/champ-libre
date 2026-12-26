# SPDX-License-Identifier: AGPL-3.0-or-later
import uuid

import pytest
from django.conf import settings
from django.test import Client

from accounts.models import User

PASSWORD = "mot-de-passe-invente"

pytestmark = pytest.mark.django_db


@pytest.fixture
def user():
    return User.objects.create_user("camille", password=PASSWORD, first_name="Camille")


@pytest.fixture
def browser():
    return Client(enforce_csrf_checks=True)


def log_in(browser, username="camille", password=PASSWORD, ip="192.0.2.1"):
    token = browser.get("/api/session").json()["csrf_token"]
    return browser.post(
        "/api/session",
        {"username": username, "password": password},
        content_type="application/json",
        headers={"X-CSRFToken": token, "X-Real-IP": ip},
    )


def test_user_id_is_a_uuid(user):
    assert isinstance(user.pk, uuid.UUID)


def test_visitor_has_no_name(browser):
    assert browser.get("/api/session").json()["name"] is None


def test_login_then_logout(browser, user):
    response = log_in(browser)
    assert response.status_code == 200
    assert response.json()["name"] == "Camille"
    assert browser.get("/api/session").json()["name"] == "Camille"

    token = response.json()["csrf_token"]
    response = browser.delete("/api/session", headers={"X-CSRFToken": token})
    assert response.status_code == 200
    assert browser.get("/api/session").json()["name"] is None


def test_wrong_password_is_refused(browser, user):
    assert log_in(browser, password="faux").status_code == 401
    assert browser.get("/api/session").json()["name"] is None


def test_login_without_csrf_token_is_refused(browser, user):
    response = browser.post(
        "/api/session",
        {"username": "camille", "password": PASSWORD},
        content_type="application/json",
    )
    assert response.status_code == 403


def test_logout_without_csrf_token_is_refused(browser, user):
    log_in(browser)
    assert browser.delete("/api/session").status_code == 403
    assert browser.get("/api/session").json()["name"] == "Camille"


def test_repeated_failures_lock_only_the_offending_address(user):
    attacker = Client(enforce_csrf_checks=True)
    for _ in range(settings.AXES_FAILURE_LIMIT):
        response = log_in(attacker, password="faux")
    assert response.status_code == 429
    # Even the right password is now refused from that address...
    assert log_in(attacker).status_code == 429
    # ...but the real user, elsewhere, still gets in.
    assert log_in(Client(enforce_csrf_checks=True), ip="192.0.2.2").status_code == 200
