import pytest

from photon_tools import dBm_to_mW, mW_to_dBm, snr_db, wavelength_to_energy_eV, wavelength_to_frequency


def test_wavelength_to_frequency_red_laser():
    # A 633 nm HeNe laser has a frequency of approximately 4.74e14 Hz
    # TODO (Step 12): Call wavelength_to_frequency(633) and assert the result is
    #                 close to 4.74e14 using pytest.approx with rel=1e-2
    pass


def test_wavelength_to_energy_eV_visible():
    # A 633 nm photon has an energy of approximately 1.96 eV
    # TODO (Step 12): Call wavelength_to_energy_eV(633) and assert the result is
    #                 close to 1.96 using pytest.approx with rel=1e-2
    pass


def test_mW_to_dBm_reference():
    # By definition, 1 mW = 0 dBm — study this as an example for the tests below
    assert mW_to_dBm(1.0) == 0.0


def test_dBm_to_mW_reference():
    # By definition, 0 dBm = 1 mW
    # TODO (Step 12): Assert that dBm_to_mW(0.0) == 1.0
    pass


def test_power_conversion_roundtrip():
    # Converting mW -> dBm -> mW should return the original value
    # TODO (Step 12): Test at least two power values using pytest.approx
    pass


def test_mW_to_dBm_raises_on_zero():
    # Study this as an example of how to test that a ValueError is raised
    with pytest.raises(ValueError):
        mW_to_dBm(0)


def test_mW_to_dBm_raises_on_negative():
    # TODO (Step 12): Use pytest.raises to verify mW_to_dBm(-5) raises ValueError
    pass


def test_snr_db_basic():
    # A signal of 100 with noise of 1 should give 20 dB SNR
    # TODO (Step 12): Assert snr_db(100, 1) == pytest.approx(20.0, rel=1e-5)
    pass
