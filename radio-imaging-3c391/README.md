# Radio Imaging of Supernova Remnant 3C391

Automated calibration and imaging pipeline for VLA radio observations of the
supernova remnant 3C391, built with CASA and Python.

## Science Background

3C391 is a shell-type supernova remnant at ~8 GHz, located ~7.2 kpc away in
the Galactic plane. It shows clear evidence of interaction between the
expanding blast wave and a surrounding molecular cloud — making it a
well-studied target for understanding shock-driven ISM chemistry.

This project reproduces a radio interferometric image from raw VLA visibilities,
following the standard calibration + deconvolution workflow used in professional
radio astronomy.

## Pipeline Overview

```
Raw VLA visibilities (.ms)
        │
        ▼
Stage 1 │ Inspect: listobs, plotants, raw plotms
        │
        ▼
Stage 2 │ Flag: RFI + bad antennas (flagdata)
        │ Calibrate: flux → bandpass → phase (gaincal, bandpass, applycal)
        │
        ▼
Stage 3 │ Image: tclean (dirty map → CLEAN → self-calibration)
        │
        ▼
Stage 4 │ Analyse: FITS export → Python (astropy, aplpy)
        │ Publication-quality plot with optical overlay
        │
        ▼
Stage 5 │ Results, write-up, resume framing
```

## Key Results

*(fill in after completing the pipeline)*

- Final RMS noise:        ~___ μJy/beam
- Dynamic range:          ~___
- Peak flux density:      ~___ mJy/beam
- Image frequency:        4.6 GHz (C-band)

## Repository Structure

```
radio-imaging-3c391/
├── README.md
├── data/                        # raw + intermediate data (git-ignored)
│   └── .gitkeep
├── scripts/
│   ├── stage1_inspect.py        # data inspection (CASA)
│   ├── stage2_flagcal.py        # flagging + calibration (CASA)
│   ├── stage3_imaging.py        # tclean + self-cal (CASA)
│   ├── stage4_analysis.py       # FITS analysis + plotting (Python)
│   └── utils.py                 # shared helpers
├── results/
│   ├── plots/                   # all output figures
│   └── logs/                    # listobs + CASA logs
├── notebooks/
│   └── exploration.ipynb        # interactive analysis notebook
├── requirements.txt             # Python deps for Stage 4
└── .gitignore
```

## Setup

### 1. Install CASA (macOS)

```bash
# Download CASA 6.x .dmg from:
# https://casa.nrao.edu/casa_obtaining.shtml
# Mount and drag CASA.app to /Applications

# Verify installation:
/Applications/CASA.app/Contents/MacOS/casa --version
```

### 2. Download the 3C391 Dataset

```bash
mkdir -p ~/radio_imaging/data
cd ~/radio_imaging/data

# Download from NRAO CASA Guides (free, ~2 GB):
# https://casa.nrao.edu/Data/EVLA/3C391/3c391_ctm_mosaic_10s.ms.tgz
curl -O https://casa.nrao.edu/Data/EVLA/3C391/3c391_ctm_mosaic_10s.ms.tgz
tar -xzf 3c391_ctm_mosaic_10s.ms.tgz
```

### 3. Install Python dependencies (for Stage 4)

```bash
pip install astropy aplpy matplotlib numpy scipy
```

## Running the Pipeline

Each stage runs inside CASA's Python environment:

```bash
# Run interactively:
/Applications/CASA.app/Contents/MacOS/casa --nologger

# At the CASA prompt:
execfile('scripts/stage1_inspect.py')

# Or non-interactively:
casa --nologger --nogui -c scripts/stage1_inspect.py
```

Stage 4 (analysis) runs in regular Python:

```bash
python scripts/stage4_analysis.py
```

## Technical Details

| Parameter        | Value                        |
|-----------------|------------------------------|
| Telescope        | Karl G. Jansky VLA           |
| Array config     | C-configuration              |
| Frequency        | 4.6 GHz (C-band)             |
| Bandwidth        | 128 MHz (8 × 16 MHz spw)     |
| Flux calibrator  | J1331+3030 (3C286)           |
| Phase calibrator | J1822-0938                   |
| Target           | 3C391 (SNR, 9-pointing mosaic)|
| Software         | CASA 6.x, Python 3.x         |

## References

- NRAO CASA Guides — 3C391 Continuum Tutorial:
  https://casaguides.nrao.edu/index.php/3C391_Continuum_Tutorial_CASA_6.5.4
- Brogan et al. 2005 — *The Radio Properties of 3C391*
- CASA Documentation: https://casa.nrao.edu/docs/

## Resume Framing

**For astrophysics / research roles:**
> Built an end-to-end radio interferometric imaging pipeline for VLA C-band
> observations of supernova remnant 3C391 using CASA. Performed RFI flagging,
> multi-stage calibration, and iterative CLEAN deconvolution with
> self-calibration, producing a final image with [X] μJy/beam RMS noise.

**For data science / engineering roles:**
> Developed a signal processing pipeline for multi-antenna radio telescope data
> (VLA). Applied RFI filtering, antenna-based gain calibration, and iterative
> deconvolution algorithms (CLEAN) to reconstruct a 2D image from
> 4M+ complex visibility measurements across 8 spectral windows.
