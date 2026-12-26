# SPDX-License-Identifier: AGPL-3.0-or-later
from django.http import HttpRequest


def client_ip(request: HttpRequest) -> str:
    """Return the visitor's address, as established by the internal Caddy.

    Caddy always overwrites X-Real-IP, so a visitor cannot forge it.
    """
    return request.META.get("HTTP_X_REAL_IP") or request.META["REMOTE_ADDR"]
