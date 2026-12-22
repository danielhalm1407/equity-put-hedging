"""The repository root, from which every data and output path is built."""

from pathlib import Path

# src/portutils/utils/config.py -> parents[3].
PROJECT_ROOT = Path(__file__).resolve().parents[3]
