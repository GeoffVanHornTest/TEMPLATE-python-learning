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
    """TODO (Step 10): Write a one-line summary, then fill in Args, Returns, and Example.

    Args:
        wavelength_nm: TODO — describe the parameter and its units.

    Returns:
        TODO — describe the return value and its units.

    Example:
        >>> wavelength_to_energy_eV(633)
        ???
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
    """TODO (Step 10): Write a one-line summary, then fill in Args, Returns, and Example.

    Args:
        power_dBm: TODO — describe the parameter and its units.

    Returns:
        TODO — describe the return value and its units.

    Example:
        >>> dBm_to_mW(0.0)
        ???
    """
    return 10.0 ** (power_dBm / 10.0)


def snr_db(signal_power: float, noise_power: float) -> float:
    """TODO (Step 10): Write a one-line summary, then fill in all sections below.

    Args:
        signal_power: TODO
        noise_power: TODO — note any constraints on this value.

    Returns:
        TODO — include units in your description.

    Raises:
        ValueError: TODO — when is this raised?

    Example:
        >>> snr_db(100, 1)
        ???
    """
    if noise_power <= 0:
        raise ValueError(f"Noise power must be positive, got {noise_power}")
    return 10.0 * np.log10(signal_power / noise_power)


def optical_power_with_units(power_mW: float):
    """TODO (Step 10): Write a one-line summary, then fill in all sections below.

    Args:
        power_mW: TODO

    Returns:
        TODO — hint: this returns a pint Quantity object, not a plain float.

    Example:
        >>> optical_power_with_units(5.0)
        5.0 milliwatt
    """
    return power_mW * ureg.milliwatt
