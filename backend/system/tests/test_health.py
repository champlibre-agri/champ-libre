# SPDX-License-Identifier: AGPL-3.0-or-later
from unittest.mock import patch

import pytest
from django.db import OperationalError


@pytest.mark.django_db
def test_health_reports_working_database_and_maps(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"server": True, "database": True, "maps": True}


def test_health_reports_database_failure(client):
    with patch("system.api.connection.cursor", side_effect=OperationalError):
        response = client.get("/api/health")
    assert response.status_code == 503
    assert response.json() == {"server": True, "database": False, "maps": False}
