# SPDX-License-Identifier: AGPL-3.0-or-later
from django.db import DatabaseError, connection
from ninja import Router, Schema, Status

router = Router()


class HealthOut(Schema):
    server: bool
    database: bool
    maps: bool


@router.get("/health", response={200: HealthOut, 503: HealthOut})
def health(request):
    """Tell whether the server, the database and its map extension respond."""
    try:
        with connection.cursor() as cursor:
            # 1 degree of latitude is about 111 km: proves PostGIS can measure.
            cursor.execute(
                "SELECT ST_Length(ST_GeogFromText('SRID=4326;LINESTRING(3 44, 3 45)')) > 100000"
            )
            maps = bool(cursor.fetchone()[0])
    except DatabaseError:
        return Status(503, {"server": True, "database": False, "maps": False})
    return Status(200, {"server": True, "database": True, "maps": maps})
