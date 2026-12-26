# SPDX-License-Identifier: AGPL-3.0-or-later
import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """A person. Farms and roles will be added with the phase 1 data model."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
