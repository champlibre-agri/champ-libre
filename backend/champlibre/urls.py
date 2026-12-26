# SPDX-License-Identifier: AGPL-3.0-or-later
from django.contrib import admin
from django.urls import path

from champlibre.api import api

admin.site.site_header = "Champ Libre"
admin.site.site_title = "Champ Libre"
admin.site.index_title = "Administration"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
