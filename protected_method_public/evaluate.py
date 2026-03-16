"""Protected evaluation entry: unavailable without authorized private artifacts."""

from guard import require_release_token


def evaluate():
    require_release_token()
    raise RuntimeError(
        "Protected evaluation requires private artifacts and is disabled in public package."
    )
