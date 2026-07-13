import importlib
import logging
from typing import Any

logger = logging.getLogger("plugins")

def load_plugin(module_name: str) -> Any:
    """Dynamically load a plugin module by name. This loader is a placeholder and
    SHOULD be extended with signature verification and sandboxing before use in prod."""
    try:
        module = importlib.import_module(module_name)
        return module
    except Exception as e:
        logger.error(f"Failed to load plugin {module_name}: {e}")
        return None
