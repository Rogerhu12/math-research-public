"""Enclose all exact zero-field smooth-pole Jacobi slopes of the threefold quintic cap."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
R=Q.from_float(.3)
N=1200
P=4096
ONE=1<<P
def scaled_pair(k,ab):
    x,y=k*ab[0],k*ab[1];return min(x,y),max(x,y)
def quotient(p,q):
    if q[0]*q[1]<=0:raise ValueError('Dirichlet graph is vertical in the enclosure')
    v=[x/y for x in p for y in q];return min(v),max(v)
def down(q):return math.nextafter(float(q),-math.inf)
def up(q):return math.nextafter(float(q),math.inf)
def solve(m):
    C=m*(m-1)//2;old=(0,0);last=(ONE,ONE);total=[ONE,ONE];ds=[0,0]
    for k in range(1,N+1):
        d=15*k*(k+m)
        p=scaled_pair(24*((k-1)*(k+m)-C),last)
        q=scaled_pair(-10*((k-2)*(k+m)-2*C),old)
        now=(int((p[0]+q[0])//d),int(-(-(p[1]+q[1])//d)))
        for i in range(2):
            total[i]+=now[i];ds[i]+=k*now[i]
        old,last=last,now
    rho=Q(817,1000)
    gamma=rho+17*(Q(1,N+1)+Q(C,(N+1)*(N+1+m)))
    assert gamma<Q(9,10)
    Z=Q(max(map(abs,last)),ONE)+rho*Q(max(map(abs,old)),ONE)
    tail=5*Z*gamma/(1-gamma)
    derivative_tail=5*Z*(N*gamma/(1-gamma)+gamma/(1-gamma)**2)
    qs=[Q(total[0],ONE)-tail,Q(total[1],ONE)+tail]
    dt=[Q(ds[0],ONE)-derivative_tail,Q(ds[1],ONE)+derivative_tail]
    yn=quotient(dt,qs);bounds=[(m+2*t)/R for t in yn]
    return dict(m=m,lower=down(bounds[0]),upper=up(bounds[1]),exact_width_upper=up(bounds[1]-bounds[0]),
                Q_at_rim=[down(qs[0]),up(qs[1])],power_tail=up(tail),derivative_tail=up(derivative_tail))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    rows=[solve(m) for m in range(3,73,3)]
    result=dict(radius_exact=str(R),slope_exact=str(Q.from_float(.04)),terms=N,fixed_point_bits=P,
                law='(w H_m\u2032)\u2032=m^2 w\u2032 H_m/r, w=W*x*(15-24*x^2+10*x^4), H_m/r^m regular',
                diagonal=rows)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(bounds=[[r['m'],r['lower'],r['upper']] for r in rows],
        largest_exact_width=max(r['exact_width_upper'] for r in rows))))
if __name__=='__main__':main()
