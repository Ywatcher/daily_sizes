import re
from sympy import Rational
from sympy.physics.units import inch, foot

def parse_length(s: str):
    """
    Parse strings like:
    - 3' 4"  or 3' 4''  (feet + inches)
    - 8-1/2" or 8-1/2'' (mixed number inches)
    - 10" or 10''        (inches only)
    Returns: SymPy quantity in foot/inch
    """
    s = s.strip()
    s = s.replace("''", '"')

    total = 0

    # --- Match feet (e.g., 3') ---
    feet_match = re.search(r"(\d+)'", s)
    if feet_match:
        total += int(feet_match.group(1)) * foot

    # --- Match inches (supports " or '' for inches) ---
    inch_match = re.search(r"(\d+(?:-\d+/\d+)?|\d+/\d+)(\"|'')", s)
    if inch_match:
        inch_str = inch_match.group(1)
        if '-' in inch_str:
            # e.g., "8-1/2"
            whole, frac = inch_str.split('-')
            inch_val = int(whole) + Rational(frac)
        elif '/' in inch_str:
            # e.g., "1/2"
            inch_val = Rational(inch_str)
        else:
            inch_val = int(inch_str)
        total += inch_val * inch

    return total


if __name__ == "__main__":
    from sympy import N
    
    examples = ["8-1/2\"", "8-1/2''", "3' 4\"", "3' 4''", "2' 1/4''", "10''"]
    
    for ex in examples:
        length = parse_length(ex)
        print(ex, "=>", length, "=>", N(length/inch), "inches")
