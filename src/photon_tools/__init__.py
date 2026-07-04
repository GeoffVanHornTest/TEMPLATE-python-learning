from .author import AUTHOR_NAME, FAVORITE_INSTRUMENT, identify
from .optics import (
    dBm_to_mW,
    mW_to_dBm,
    snr_db,
    wavelength_to_energy_eV,
    wavelength_to_frequency,
)

# Step 21: keep this in sync with version = "..." in pyproject.toml.
# Step 24: replace these two lines with the importlib.metadata block below.
__version__ = "0.1.0"

# ── Step 24: Replace the __version__ line above with this block ─────────────
# from importlib.metadata import PackageNotFoundError, version
# try:
#     __version__ = version("photon-tools")
# except PackageNotFoundError:
#     __version__ = "unknown"
# ────────────────────────────────────────────────────────────────────────────

__all__ = [
    "identify",
    "AUTHOR_NAME",
    "FAVORITE_INSTRUMENT",
    "wavelength_to_frequency",
    "wavelength_to_energy_eV",
    "mW_to_dBm",
    "dBm_to_mW",
    "snr_db",
    "__version__",
]
