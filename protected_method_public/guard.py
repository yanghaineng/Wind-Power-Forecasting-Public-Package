"""Runtime guard for protected module."""

import os


class AccessDeniedError(PermissionError):
    pass


def require_release_token() -> None:
    """
    Public package guard.

    Token is intentionally not distributed in the repository.
    This prevents direct execution of protected workflows.
    """
    token = os.getenv("PROTECTED_RELEASE_TOKEN", "")
    if token != "AUTHORIZED_BY_OWNER_ONLY":
        raise AccessDeniedError(
            "Protected workflow execution is disabled in public package. "
            "Contact the owner for authorized evaluation access."
        )
