"""Protected inference entry: inspectable, but non-runnable in public package."""

from guard import require_release_token


def infer():
    require_release_token()
    raise RuntimeError(
        "Protected inference path is unavailable in public package. "
        "Use released baseline modules for runnable experiments."
    )
