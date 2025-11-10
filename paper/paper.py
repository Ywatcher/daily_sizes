from sympy import symbols
from sympy.physics.units import inch, cm, m
from util.parser import parse_length


class Paper:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    @classmethod
    def from_imperial(cls,s:str, rank=False):
        """
        Create Paper from imperial string, e.g. "8-1/2\"x11\"" or "3'4\"x8-1/2\"".
        'rank' = sort width/height in ascending order if True.
        """
        w,h = s.lower().split('x') 
        size_w = parse_length(w)
        size_h = parse_length(h)
        if rank:
            size_w, size_h = sorted([size_w,size_h])
        return cls(size_w, size_h)

    def __repr__(self):
        return f"Paper({self.width},{self.height})"

    def get_ratio(self, ref):
        if isinstance(ref, str):
            from .paper_series import standard_series
            ref = standard_series[ref]
        from .tools import get_ratio
        return get_ratio(ref,self.width, self.height)


if __name__ == "__main__":
    new_paper = Paper.from_imperial('8-1/2" x 11"')
    print(new_paper)