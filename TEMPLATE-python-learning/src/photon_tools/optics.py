import numpy as np
from pint import UnitRegistry

ureg = UnitRegistry()

_SPEED_OF_LIGHT = 2.998e8   # m/s
_PLANCK_CONSTANT = 6.626e-34  # J·s
_ELECTRON_VOLT = 1.602e-19   # J


def wavelength_to_frequency(wavelength_nm: float) -> float:
    """Convert a wavelength in nanometres to frequency in Hz.

    Args:
        wavelength_nm: Wavelength in nanometres (nm).

    Returns:
        Frequency in hertz (Hz).

    Example:
        >>> wavelength_to_frequency(633)
        4.737e+14
    """
    wavelength_m = wavelength_nm * 1e-9
    return _SPEED_OF_LIGHT / wavelength_m


def wavelength_to_energy_eV(wavelength_nm: float) -> float:
    """Convert a wavelength in nanometres to photon energy in electron-volts.

    Args:
        wavelength_nm: Wavelength in nanometres (nm).

    Returns:
        Photon energy in electron-volts (eV).

    Example:
        >>> wavelength_to_energy_eV(633)
        1.96
    """
    wavelength_m = wavelength_nm * 1e-9
    energy_J = (_PLANCK_CONSTANT * _SPEED_OF_LIGHT) / wavelength_m
    return energy_J / _ELECTRON_VOLT


def mW_to_dBm(power_mW: float) -> float:
    """Convert optical power from milliwatts to dBm.

    Args:
        power_mW: Optical power in milliwatts (mW). Must be positive.

    Returns:
        Power in dBm (decibels relative to 1 mW).

    Raises:
        ValueError: If power_mW is zero or negative.

    Example:
        >>> mW_to_dBm(1.0)
        0.0
        >>> mW_to_dBm(10.0)
        10.0
    """
    if power_mW <= 0:
        raise ValueError(f"Power must be positive, got {power_mW}")
    return 10.0 * np.log10(power_mW)


def dBm_to_mW(power_dBm: float) -> float:
    """Convert optical power from dBm to milliwatts.

    Args:
        power_dBm: Optical power in dBm (decibels relative to 1 mW).

    Returns:
        Power in milliwatts (mW).

    Example:
        >>> dBm_to_mW(0.0)
        1.0
        >>> dBm_to_mW(10.0)
        10.0
    """
    return 10.0 ** (power_dBm / 10.0)


def snr_db(signal_power: float, noise_power: float) -> float:
    """Calculate the signal-to-noise ratio in decibels.

    Args:
        signal_power: Signal power in any consistent linear unit (e.g. mW).
        noise_power: Noise power in the same unit. Must be positive.

    Returns:
        Signal-to-noise ratio in decibels (dB).

    Raises:
        ValueError: If noise_power is zero or negative.

    Example:
        >>> snr_db(100, 1)
        20.0
    """
    if noise_power <= 0:
        raise ValueError(f"Noise power must be positive, got {noise_power}")
    return 10.0 * np.log10(signal_power / noise_power)


def optical_power_with_units(power_mW: float):
    """Wrap an optical power value in a pint Quantity with milliwatt units.

    Args:
        power_mW: Optical power in milliwatts (mW).

    Returns:
        A pint Quantity representing the power in milliwatts,
        enabling unit-aware arithmetic and conversions.

    Example:
        >>> optical_power_with_units(5.0)
        5.0 milliwatt
    """
    return power_mW * ureg.milliwatt
