import logging
import sys


def configure_logging(level: int = logging.INFO) -> None:
    """
    Configure root logging once at app startup. Keeps format consistent
    across the orchestrator, parsers, and API routes.
    """
    root = logging.getLogger()
    if root.handlers:
        # Already configured (e.g. reload in dev mode) - avoid duplicate handlers
        return

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
    )
    root.addHandler(handler)
    root.setLevel(level)
