"""PPE Detection domain permissions — registered into the shared catalog at import time.

Feature/scenario code declares its own permission keys so they appear in the role
editor and can gate routes. Imported by app/api so registration happens on startup.
"""

from __future__ import annotations

from edge.auth import PERMISSIONS, Permission


class ScenarioPerm:
    """PPE Detection permission keys. Extended per feature."""

    READ = "ppe.read"
    MANAGE = "ppe.manage"


PERMISSIONS.register(
    Permission(ScenarioPerm.READ, "View PPE Detection", "PPE Detection"),
    Permission(ScenarioPerm.MANAGE, "Manage PPE Detection", "PPE Detection"),
)
