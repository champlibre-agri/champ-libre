# SPDX-License-Identifier: AGPL-3.0-or-later
from django.contrib.auth import authenticate, login, logout
from django.http import HttpRequest
from django.middleware.csrf import get_token
from ninja import Router, Schema
from ninja.errors import HttpError
from ninja.security import django_auth
from ninja.utils import check_csrf

router = Router()


class SessionOut(Schema):
    # Null when nobody is logged in.
    name: str | None
    csrf_token: str


class LoginIn(Schema):
    username: str
    password: str


def describe_session(request: HttpRequest) -> dict:
    user = request.user
    name = (user.first_name or user.username) if user.is_authenticated else None
    return {"name": name, "csrf_token": get_token(request)}


@router.get("/session", response=SessionOut)
def read_session(request):
    return describe_session(request)


@router.post("/session", response=SessionOut)
def open_session(request, data: LoginIn):
    # Ninja only checks CSRF on authenticated routes; login needs it too.
    if check_csrf(request):
        raise HttpError(403, "csrf")
    user = authenticate(request, username=data.username.strip(), password=data.password)
    if user is None:
        # Axes turns this answer into a 429 once the account is locked.
        raise HttpError(401, "invalid_credentials")
    login(request, user)
    return describe_session(request)


@router.delete("/session", response=SessionOut, auth=django_auth)
def close_session(request):
    logout(request)
    return describe_session(request)
