"""Exact audit of equations (1), (4), and (5) in the two-polynomial theta note."""
import hashlib
import json
from pathlib import Path
import sympy as sp

SOURCE = "2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md"
BLOB = "80b95a8279a7dbc8ea03e686251b58e93163ef26"
note = Path(__file__).resolve().parents[1] / "notes" / SOURCE
raw = note.read_bytes()
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == BLOB
x, X, t, a, b = sp.symbols("x X t a b")
Y = X + 1
tt = (X - 8) / (4 * Y)
A = X * (X - 8)**3
w3 = X * tt**3
P0 = (A + 256 * Y**3) * (A**2 + 1280 * A * Y**3 - 32768 * Y**6)
P1 = (X * Y * (X-8) * (X+4) * (X**2 + 20*X - 8)
      * (A*(7*X+4) - 512*(X-2)*Y**3))
assert sp.cancel(2**18 * Y**9 * (w3 + 4) * (w3**2 + 20*w3 - 8) - P0) == 0

# Average the polynomial in equation (4) before setting t=(X-8)/(4Y).
w = x*t
before = ((x**2 + 2*x - 2) * (w**4 - 2*w**3 + 6*w**2 + 4*w + 4)
          * (a*w**2 + b*w))
avg = sum(coeff * X**(i//3) for (i,), coeff in sp.Poly(before,x).terms() if i%3==0)
F1 = -2*(4*a+6*b)*t**3 + 4*b*t + 2*(4*a+4*b)*t**2
F2 = -2*a*t**6 + (6*a-2*b)*t**4 + 2*(b-2*a)*t**5
assert sp.expand(avg - X*F1 - X**2*F2) == 0
assert sp.expand((x**2+2*x-2)*(x**4-2*x**3+6*x**2+4*x+4) - (x**6+20*x**3-8)) == 0

poly = sp.Poly(sp.cancel(Y**7 * (X**2 + 20*X - 8) * avg.subs(t, tt)), X)
assert poly.degree() == 11
lhs = sp.expand(2**23 * poly.nth(11))
rhs = sp.expand(168*poly.nth(1) - 64*poly.nth(2))
assert sp.expand(lhs - (159744*a - 49152*b)) == 0
assert sp.expand(rhs - (-6144*a - 132096*b)) == 0
assert sp.solve(lhs-rhs,b) == [-2*a]
special = sp.Poly(poly.as_expr().subs({a:1, b:-2}), X)
scale = special.LC() / sp.Poly(P1, X).LC()
assert scale and sp.expand(special.as_expr() - scale*P1) == 0
assert sp.Poly(P0,X).degree() == 12 and sp.Poly(P0,X).LC() == 1
assert sp.Poly(P1,X).degree() == 11 and sp.Poly(P1,X).LC() == 7

# Independently impose the full degree-72 three-division operator;
# the substitution is exact, including both translates and every coefficient.
y = sp.symbols("y")
Hy = sp.Poly(P1.subs(X,y*y-1), y)
V = sum(coeff*(y+1)**(24-i)*(y-3)**i / sp.Integer(2)**24
        for (i,), coeff in Hy.terms())
assert sp.Poly(Hy.as_expr() + V + V.subs(y,-y),y).is_zero
print(json.dumps({
  "source_blob": BLOB, "source_sha256": hashlib.sha256(raw).hexdigest(),
  "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  "parameters": {"d":72, "x_rotation_order":3, "y_weight":24, "t":"(X-8)/(4*(X+1))",
                 "a":1, "b":-2}, "lhs_coefficients":[int(lhs.coeff(a)),int(lhs.coeff(b))],
  "rhs_coefficients":[int(rhs.coeff(a)),int(rhs.coeff(b))],
  "averaged_polynomial_over_P1":str(scale), "P0_degree":12,"P1_degree":11,
  "sympy":sp.__version__, "identities":"all exact polynomial identities passed"
}, sort_keys=True))
