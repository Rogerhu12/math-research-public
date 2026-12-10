"""One original exact-symbolic budget for an infinite-angular height.
Z=z(r)+A*log(1-b(r)*cos(m*q)), with constant nonzero A and |b|<1.
This audits an ansatz; it does not construct a surface. Excluded factors remain
open branches. Research computation runs only on native GitHub Actions.
"""
import hashlib
import itertools
import json
import os
from pathlib import Path
import time
import sympy as s

out = Path(os.environ.get("LARGER_RESULT_DIR", "logheight-output"))
out.mkdir(parents=True, exist_ok=True)
started = time.monotonic()
receipt = {"format": "logheight-exact-original-v1", "status": "running",
           "sympy": s.__version__, "stages": []}
inline_bytes = 0

def save(name, obj):
    global inline_bytes
    body = (s.sstr(obj) + "\n").encode()
    (out / (name + ".txt")).write_bytes(body)
    row = {"name": name, "bytes": len(body),
           "sha256": hashlib.sha256(body).hexdigest()}
    if len(body) < 12000 and inline_bytes + len(body) < 60000:
        row["exact_expression"] = body.decode().strip()
        inline_bytes += len(body)
    receipt["stages"].append(row)
    (out / "complete-original-return.json").write_text(
        json.dumps(receipt, indent=2) + "\n")
    print("STAGE", json.dumps(row), flush=True)

r,A,b,p,u,e,M,c,v,q,t = s.symbols("r A b p u e M c v q t")
D = 1-b*c
# p=b', u=z', q=b'', v=z'', t=e'/(2e), M=m^2.
# e*D^4 times the exact radial-g Darboux residual P-t*Darboux_D.
numerator = (
    (v*D**2-A*q*c*D-A*p**2*c**2)
    * (e*A*M*b*(c-b)+r*(u*D-A*p*c)*D)
    - e*A**2*M*(1-c**2)*(p-b*D/r)**2
    - e*t*(r*D**4+A*M*b*(c-b)*(u*D-A*p*c)*D
           - A**2*M*b**2*(1-c**2)*D**2/r))
polynomial = s.Poly(s.expand(numerator), c)
quotient,remainder = s.div(polynomial, s.Poly(D,c))
assert s.expand(remainder.as_expr()) == 0
save("exact-denominator-cancellation", quotient.as_expr())

# x=r*(z'+A*b'/b)/A, y=r*b'/b, B=1-b^2, R=r^2/A^2.
# X=r*x'-x, L=-r*y'+y+y^2, T=r*t. Chart r*A*b*e != 0.
x,y,B,R,X,L,T,d = s.symbols("x y B R X L T d")
equations = [
    M*B*L-M*y*y+y**3/e-2*M*B*y+T*M*y*B,
    M*B*X-(M+y/e)*L-x*y*y/e+M*(B+4*y+y*y)
    -T*M*(B*x+y+B),
    -(M+y/e)*X+x*L/e-2*M*(1+y)+T*M*(x+2),
    x*X/e+M-T*(R+M)]
transformed = s.cancel(numerator.subs(c,(1-d)/b).subs({
    u:A*(x-y)/r, p:b*y/r, v:A*(X-y*y+L)/r**2,
    q:b*(2*y*y-L)/r**2, t:T/r}) * r*r/(e*A*A))
transformed = s.cancel(transformed.subs(b*b,1-B))
actual = s.Poly(s.expand(transformed),d)
assert actual.nth(0) == 0
for k,equation in enumerate(equations,1):
    assert s.factor(actual.nth(k)-equation.subs(R,r*r/(A*A))) == 0
save("dimensionless-exact-four-equations",s.Matrix(equations))

rows = [s.expand(e*eq) for eq in equations]
matrix,rhs = s.linear_eq_to_matrix(rows,(X,L,T))
constraint = s.factor(matrix.row_join(rhs).det(method="domain-ge"))
save("generic-augmented-determinant",constraint)
minors = []
for indices in itertools.combinations(range(4),3):
    part = matrix[list(indices),:]
    det = s.factor(part.det())
    minors.append((indices,det))
    save("three-row-minor-"+"".join(map(str,indices)),det)
selection = next((ij for ij,det in minors if det != 0),None)
assert selection is not None
part,target = matrix[list(selection),:],rhs[list(selection),:]
denominator = s.factor(part.det())
solutions = []
for column in range(3):
    altered = part.copy()
    altered[:,column] = target
    solutions.append(s.factor(altered.det()/denominator))
save("generic-chart-derivatives-X-L-T",s.Matrix(solutions))
save("generic-chart-excluded-denominator",denominator)

# One fixed exact tangency computation per listed angular frequency.
states = (x,y,B,R,e)
derivatives = (solutions[0]+x,y+y*y-solutions[1],
               -2*(1-B)*y,2*R,2*e*solutions[2])
for m,angular_square in ((1,1),(2,4),(3,9)):
    C = s.factor(constraint.subs(M,angular_square))
    save("constraint-m"+str(m),C)
    tangency = s.factor(s.cancel(sum(
        s.diff(C,state)*velocity.subs(M,angular_square)
        for state,velocity in zip(states,derivatives))))
    save("tangency-m"+str(m),tangency)
    numerator_t = s.fraction(tangency)[0]
    save("constraint-tangency-gcd-m"+str(m),
         s.factor(s.gcd(C,numerator_t)))

receipt.update(status="completed",wall_seconds=time.monotonic()-started,
               chart="r*A*b*e and displayed three-row determinant nonzero",
               missing="excluded strata, regular pole, flat collar, actual "
                       "geometry and a continuous closed common-g movie")
path = out/"complete-original-return.json"
path.write_text(json.dumps(receipt,indent=2)+"\n")
body = path.read_bytes()
print("ORIGINAL_RECEIPT",json.dumps({"bytes":len(body),
      "sha256":hashlib.sha256(body).hexdigest(),
      "wall_seconds":receipt["wall_seconds"]}),flush=True)
