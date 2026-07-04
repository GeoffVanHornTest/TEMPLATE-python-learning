# TODO (Step 6): Replace the values below with your own name and favourite instrument.
AUTHOR_NAME = "Geoff Van Horn"
FAVORITE_INSTRUMENT = "Spectrometer"


def identify() -> str:
    """Return a string identifying this package's author and instrument.

    Returns:
        A formatted string containing the author name and favourite instrument.

    Example:
        >>> identify()
        'photon_tools | Author: Ada Lovelace | Instrument: Oscilloscope'
    """
    return f"photon_tools | Author: {AUTHOR_NAME} | Instrument: {FAVORITE_INSTRUMENT}"
