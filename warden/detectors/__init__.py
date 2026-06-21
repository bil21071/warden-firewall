"""Built-in detectors. Add yours here and register it in `default_detectors()`."""
from .base import Detector, Signal, ALLOW, REVIEW, BLOCK
from .injection import InjectionDetector
from .pii import PIIDetector


def default_detectors() -> list:
    """The detectors the engine runs out of the box."""
    return [InjectionDetector(), PIIDetector()]


__all__ = [
    "Detector", "Signal", "ALLOW", "REVIEW", "BLOCK",
    "InjectionDetector", "PIIDetector", "default_detectors",
]
