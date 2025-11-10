from sympy import sqrt, Rational
from sympy.physics.units import m, cm
import pandas as pd
import numpy as np

# Base A0 dimensions in meters
# A0_area = 1 * m**2          # 1 m²
# A0_height = sqrt(2) * m**0.5  # symbolic height
# A0_width = 1 / A0_height      # width such that width*height = 1 m²

def A_series_size(n):
    # Start with A0 in meters
    width = 1 / sqrt(2)
    height = 1
    # Half the height n times to get A(n)
    for i in range(n):
        width, height = height/2, width  # flip and halve longer side
    return width * m, height * m



def B_series_size(n):
    # B0 symbolic dimensions
    width = 1      # width in meters
    height = sqrt(2)  # height in meters
    # Reduce n times to get Bn
    for i in range(n):
        width, height = height/2, width
    return width*m, height*m


def C_series_size(n):
    # Envelope sizes — designed to fit A-series paper.
    A_width, A_height = A_series_size(n)
    B_width, B_height = B_series_size(n)
    # Geometric mean
    width = sqrt(A_width * B_width)
    height = sqrt(A_height * B_height)
    return width, height

_series_numbers = list(range(0, 11))

def generate_series_df(series_func, series_name):
    data = []
    for n in _series_numbers:
        w, h = series_func(n)
        data.append({'Series': series_name, 'Number': n, 'Width': w, 'Height': h})
    return pd.DataFrame(data)

df_A = generate_series_df(A_series_size, 'A')
df_B = generate_series_df(B_series_size, 'B')
df_C = generate_series_df(C_series_size, 'C')