# SPDX-License-Identifier: AGPL-3.0-or-later
from ninja import NinjaAPI

from accounts.api import router as accounts_router
from system.api import router as system_router

api = NinjaAPI(title="Champ Libre", version="1", docs_url=None, openapi_url=None)
api.add_router("", system_router)
api.add_router("", accounts_router)
