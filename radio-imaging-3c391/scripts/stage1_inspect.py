# ============================================================
#  RADIO IMAGING 3C391 — Stage 1
#  Data Download + Measurement Set Inspection
# ============================================================
#  RUN THIS INSIDE CASA, not regular Python.
#  In your terminal:
#    /Applications/CASA.app/Contents/MacOS/casa --nologger
#  Then at the CASA prompt:
#    execfile('stage1_inspect.py')
#  OR run non-interactively:
#    casa --nologger --nogui -c stage1_inspect.py
# ============================================================

import os

# ── 1. POINT TO YOUR DATA DIRECTORY ──────────────────────────
# After downloading the 3C391 dataset (see README), set this
# to wherever you extracted it.
DATA_DIR = os.path.expanduser("~/radio_imaging/data")
MS_NAME  = os.path.join(DATA_DIR, "3c391_ctm_mosaic_10s.ms")

print("=" * 60)
print("  STAGE 1 — 3C391 Measurement Set Inspection")
print("=" * 60)

# ── 2. VERIFY THE FILE EXISTS ─────────────────────────────────
if not os.path.exists(MS_NAME):
    print(f"\n  ERROR: Could not find measurement set at:")
    print(f"    {MS_NAME}")
    print("\n  Please check:")
    print("  1. You have downloaded the data (see README.md)")
    print("  2. DATA_DIR is set correctly at the top of this script")
    raise SystemExit(1)

print(f"\n  Found: {MS_NAME}\n")

# ── 3. LISTOBS — THE MOST IMPORTANT FIRST STEP ───────────────
# listobs gives you a complete summary of the observation:
#   • Telescope, observer, date
#   • Sources observed (calibrators + target)
#   • Spectral windows (frequency bands + channels)
#   • Antenna names and positions
#   • Total integration time
#
# SAVE it to a file — you will refer back to this constantly.

listobs_file = os.path.join(DATA_DIR, "listobs_output.txt")
listobs(vis=MS_NAME, listfile=listobs_file, verbose=True)
print(f"\n  listobs output saved to: {listobs_file}")
print("  READ THIS FILE. It tells you everything about the observation.\n")

# ── 4. WHAT TO LOOK FOR IN LISTOBS ───────────────────────────
# Key things to note down (you will need these in Stage 2):
#
#  Sources:
#   • J1331+3030 (= 3C286)  → primary flux calibrator
#   • J1822-0938            → phase calibrator (close to target)
#   • 3C391                 → your science target (supernova remnant)
#
#  Spectral windows:
#   • Note the frequency (should be ~4.6 GHz, C-band)
#   • Note the number of channels per spw
#   • The CASA tutorial uses spw='0~7' (8 windows)
#
#  Antennas:
#   • VLA has ~27 antennas; some may have issues (flagged later)

# ── 5. PLOTANTS — SEE THE ARRAY LAYOUT ───────────────────────
# This shows the physical layout of the VLA antennas.
# Useful for understanding baseline coverage (uv-coverage).
plotants(vis=MS_NAME,
         figfile=os.path.join(DATA_DIR, "plotants.png"))
print("  Antenna layout saved to: plotants.png")

# ── 6. PLOTMS — LOOK AT RAW UNCALIBRATED DATA ────────────────
# This is your first look at the raw visibilities.
# We plot amplitude vs UV-distance for the flux calibrator.
#
# What you expect to see:
#   • 3C286 is a point source → amplitude should be roughly
#     constant vs uv-distance (flat or gently declining)
#   • You will also see obvious outliers — those are RFI
#     (Radio Frequency Interference) we will flag in Stage 2.
#
# NOTE: plotms opens a GUI window. Close it before continuing.

print("\n  Opening plotms — raw amplitude vs UV distance for 3C286...")
print("  (Close the plotms window when done to continue)")

plotms(vis=MS_NAME,
       field='0',              # field 0 = J1331+3030 (3C286)
       correlation='RR,LL',   # parallel hands only
       timerange='',
       antenna='',
       xaxis='uvdist',
       yaxis='amp',
       xdatacolumn='data',
       ydatacolumn='data',
       coloraxis='spw',        # colour each spectral window differently
       plotrange=[],
       title='3C286 — Raw amplitude vs UV distance (pre-calibration)',
       showgui=True,
       plotfile=os.path.join(DATA_DIR, "raw_amp_uvdist.png"),
       highres=True,
       overwrite=True)

# ── 7. PLOTMS — AMPLITUDE VS TIME ────────────────────────────
# Now plot amplitude vs time for the whole observation.
# This shows you the full observing sequence:
#   • Regular dips = Earth rotation / slewing between fields
#   • Sudden spikes = RFI or bad antenna
#   • Smooth variation = expected gain changes over time

print("\n  Plotting amplitude vs time (all fields)...")
plotms(vis=MS_NAME,
       field='',
       correlation='RR,LL',
       xaxis='time',
       yaxis='amp',
       xdatacolumn='data',
       ydatacolumn='data',
       coloraxis='field',     # colour each source differently
       title='All fields — Amplitude vs Time (pre-calibration)',
       showgui=True,
       plotfile=os.path.join(DATA_DIR, "raw_amp_time.png"),
       highres=True,
       overwrite=True)

# ── 8. SUMMARY FOR YOUR LAB NOTEBOOK ─────────────────────────
print("\n" + "=" * 60)
print("  STAGE 1 COMPLETE — Record these in your notes:")
print("=" * 60)
print("""
  From listobs_output.txt, fill in:

  Observation date:    _______________
  Telescope:           VLA
  Array config:        _______________  (should be C-config)
  Centre frequency:    _______________  GHz
  Bandwidth:           _______________  MHz
  Num. spectral windows: _____________
  Channels per spw:    _______________
  Num. antennas:       _______________
  Total on-target time:_______________  min

  Fields observed:
    Field 0 (flux cal):   J1331+3030 (3C286)
    Field 1 (phase cal):  J1822-0938
    Fields 2-9 (target):  3C391 (mosaic pointings)

  From the plotms window, note:
    Any obviously bad antennas: _______________
    Approximate RFI frequency ranges: _______________

  NEXT: Stage 2 — Flagging + Calibration
""")
