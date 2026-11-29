"""Directed integral of the two material characteristics on the .617 circular comparison patch."""
import argparse
import hashlib
import json
from pathlib import Path
from mpmath import iv
iv.dps=45
def main(o):
    import math
    m=iv.mpf;unit=m(1)
    def literal(x):
        y=float(x);return m([math.nextafter(y,-math.inf),math.nextafter(y,math.inf)])
    k=literal(.617);length=literal(.16);Y=literal(1.23)*literal(.32)
    c=literal(.6);w=literal(.015);d0=120*length**2;p0=40*length**3;f0=unit+10*length**4
    def original(x):
        f=unit+10*x**4;df=40*x**3;dd=120*x*x
        return f,df,dd
    def slow(y):
        e=iv.exp(-y/w)
        return (f0+p0*y+c*y*y/2+(d0-c)*w*(y-w*(unit-e)),
                p0+c*y+(d0-c)*w*(unit-e),c+(d0-c)*e)
    def integrate(stop,field):
        acc=m(0)
        for i in range(o.cells):
            x=stop*m([i,i+1])/o.cells;f,df,dd=field(x)
            if (k*k-df**2).a<=0 or f.a<=0 or dd.a<0:raise ArithmeticError("Circular comparison loses its real characteristic")
            speed=iv.sqrt(dd/f)/iv.sqrt(k*k-df**2)
            acc+=speed*(stop/o.cells)
        return acc
    A=integrate(length,original);B=integrate(Y,slow);total=A+B
    if total.a<=m(".829").b or total.b>=m(".830").a:raise ArithmeticError("Insufficient integral separation")
    def bounds(i):return [math.nextafter(float(i.a),-math.inf),math.nextafter(float(i.b),math.inf)]
    return dict(quartic=bounds(A),newWarp=bounds(B),sum=bounds(total),plateauWidth=".790",cellsPerPiece=o.cells,
       sourceSHA=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path);p.add_argument("--cells",type=int,default=16384)
    o=p.parse_args();r=main(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
    print(json.dumps(r))
