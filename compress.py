# -*- coding: utf-8 -*-
"""
Compress pdf document using ghostscript
"""

__author__ = 'Brendan Harmon'
__copyright__ = '2025'
__email__ =  'brendan.harmon@gmail.com'
__license__ = 'MIT'
__version__ = '1.0.0'

# Import libraries
import os
import subprocess

# Set directory
directory = os.getcwd()

# Set pdf
pdfname = 'burial-grounds.pdf'
output = 'burial-grounds-s.pdf'

# Compress pdfs
filepath = os.path.join(directory, pdfname)
parameters = '-sOutputFile=' + f'{output}'
print ('Compressing:', pdfname)
p = subprocess.Popen(
    [
        'gs',
        '-sDEVICE=pdfwrite',
        '-sColorConversionStrategy=RGB',
        '-dCompatibilityLevel=1.4',
        '-dPDFSETTINGS=/printer',
        '-dNOPAUSE',
        '-dBATCH',
        '-dQUIET',
        str(parameters),
        filepath
    ],
    stdout=subprocess.PIPE).wait()