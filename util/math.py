from sympy import pi, Rational

def ball_volumn_to_diameter(V, half_ball=False):
    if half_ball:
        V *= 2
    r = ((3*V)/(2*pi))**(Rational(1,3))
    d = 2*r
    return d
    