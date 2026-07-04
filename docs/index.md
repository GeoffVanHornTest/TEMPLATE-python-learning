# photon-tools

<!-- TODO (Step 17): Replace this with a short description of your package -->

`photon-tools` is a Python utility library for common photonics and optical calculations.

## Features

- Wavelength ↔ frequency ↔ photon energy conversions
- Optical power conversions between mW and dBm
- Signal-to-noise ratio calculation
- Unit-aware quantities via `pint`

## Installation

```bash
pip install git+https://github.com/YOUR_USERNAME/YOUR_REPO.git@v0.1.0
```

## Quick Start

```python
import photon_tools

# Who made this package?
print(photon_tools.identify())

# What is the frequency of a 633 nm HeNe laser?
freq = photon_tools.wavelength_to_frequency(633)
print(f"{freq:.3e} Hz")

# Convert 10 dBm to milliwatts
power = photon_tools.dBm_to_mW(10)
print(f"{power:.1f} mW")
```
