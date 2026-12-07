"""Helper to import build_verifier cleanly regardless of invocation directory."""

import importlib.util
from pathlib import Path


def load_verifier():
    target = Path(__file__).resolve().parent / "build_verifier.py"
    spec = importlib.util.spec_from_file_location("build_verifier", target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
