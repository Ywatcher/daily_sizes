import pandas as pd
from sympy.physics.units import convert_to,cm
from sympy import N
def get_ratio(df, new_width, new_height):
    """
    For a given df of a series, compute width_ratio and height_ratio
    relative to a new paper (new_width, new_height).
    Returns a new DataFrame with the ratios added.
    """
    df_copy = df.copy()
    
    # Use SymPy numeric values for ratios
    # FIXME
    df_copy['width_ratio'] = df_copy['Width'].apply(lambda x: N(convert_to(x,cm) / convert_to(new_width,cm)))
    df_copy['height_ratio'] = df_copy['Height'].apply(lambda x: N(convert_to(x,cm) / convert_to(new_height,cm)))
    
    return df_copy


