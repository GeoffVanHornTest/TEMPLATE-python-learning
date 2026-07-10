from .author import AUTHOR_NAME, FAVORITE_INSTRUMENT, identify
from .optics import (
    dBm_to_mW,
    mW_to_dBm,
    snr_db,
    wavelength_to_energy_eV,
    wavelength_to_frequency,
)

from importlib.metadata import PackageNotFoundError, version
try:
    __version__ = version("photon-tools")
except PackageNotFoundError:
    __version__ = "unknown"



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
