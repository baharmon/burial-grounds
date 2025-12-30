#!/usr/bin/env python

"""
Spectrogram
"""

__author__ = "Brendan Harmon"
__copyright__ = "Copyright 2025, Brendan Harmon"
__email__ = "brendan.harmon@gmail.com"
__license__ = "MIT"
__version__ = "1.0.0"

# Import libraries
import os
import pathlib
import numpy as np
import librosa
import matplotlib.pyplot as plt

# Set plot style
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = "IBM Plex Sans"
plt.rcParams.update({'font.size': 8})
plt.rcParams['axes.titleweight'] = 'medium'
plt.rcParams['axes.labelweight'] = 'medium'

# Set path to audio
file = 'lady-of-knight-2024-07-20-01.wav'
datapath = pathlib.Path(__file__).parent.resolve()
data = os.path.join(datapath, file)

# Import audio
y, sr = librosa.load(data, duration=60.0)

# Compute short-time Fourier transform
D = librosa.stft(y)

# Map magnitude to decibel scale
S_db = librosa.amplitude_to_db(np.abs(D), ref=np.max)

# Calculate Mel-scaled spectrogram
fig, (ax, cax) = plt.subplots(
    nrows=2,
    figsize=(10, 3),
    gridspec_kw={"height_ratios":[1, 0.1]}
    )
fig.tight_layout()
M = librosa.feature.melspectrogram(y=y, sr=sr)
M_db = librosa.power_to_db(M, ref=np.max)

# Plot spectrogram
img = librosa.display.specshow(
    M_db,
    y_axis='mel',
    x_axis='time',
    ax=ax,
    cmap= 'viridis'
    )
ax.set_title('Mel spectrogram')
ax.tick_params(axis='x', length=0)
ax.tick_params(axis='y', length=0)
colorbar = fig.colorbar(
    img,
    cax=cax,
    orientation='horizontal',
    # location='bottom',
    format='%+2.f dB'
    )
colorbar.ax.tick_params(size=0)

# Save image
plt.savefig(
    'lady-of-knight-spectrogram.png',
    dpi=300,
    bbox_inches='tight',
    pad_inches=0,
    transparent=True
    )

# Save document
plt.savefig(
    'lady-of-knight-spectrogram.pdf',
    dpi=300,
    bbox_inches='tight',
    pad_inches=0,
    transparent=True
    )