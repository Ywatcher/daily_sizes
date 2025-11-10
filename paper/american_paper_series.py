import pandas as pd
from sympy.physics.units import inch, cm
from sympy import N
us_papers = [
    {'Series': 'US', 'Name': 'Letter', 'Width': 8.5*inch, 'Height': 11*inch},
    {'Series': 'US', 'Name': 'Legal', 'Width': 8.5*inch, 'Height': 14*inch},
    {'Series': 'US', 'Name': 'Tabloid', 'Width': 11*inch, 'Height': 17*inch},
    {'Series': 'US', 'Name': 'Executive', 'Width': 7.25*inch, 'Height': 10.5*inch},
]
df_US = pd.DataFrame(us_papers)