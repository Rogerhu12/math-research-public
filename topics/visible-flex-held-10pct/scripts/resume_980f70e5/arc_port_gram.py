"""Bound the complete finite Fourier seam metric and its radial derivative by exact dyadic Laurent products."""
import argparse, json, math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from arc_port_jet import sha


def div_up(a):
    v=float(a)
    return v if F(v)>=a else math.nextafter(v,math.inf)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('shoulder','cap','field','out'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args()
    with np.load(a.cap) as c,np.load(a.shoulder) as s,np.load(a.field) as fd:
        J=s['jets'][:,:,-1];assert np.array_equal(c['terminal_shoulder'],J)
        rs=F(c['rs'].item());assert rs==F(s['radius_jets'][1,0,-1]) and s['radius_jets'][2,0,-1]==0
        odd,even=s['odd'],s['even'];assert np.array_equal(c['odd'],odd) and np.array_equal(c['even'],even)
        R=F(fd['R'].item());W=F(fd['W'].item());E=1+W**2
    N=int(max(odd[-1],even[-1]));n=len(odd);center=2*N
    # Encode all Cartesian components in one binary denominator. The y component has a
    # common Fourier factor -i times sign(k). An angular derivative contributes i*k.
    val=[[F(v) for v in row] for row in J]
    L=2*max(f.denominator for row in val for f in row)
    coeff=[]
    for row in val:
        xyz=[np.zeros(2*N+1,dtype=object) for _ in range(3)]
        for dim,(modes,vs) in enumerate(zip((odd,odd,even),(row[:n],row[n:2*n],row[2*n+1:]))):
            for k,v in zip(modes,vs):
                assert (L*v/2).denominator==1
                c=int(L*v/2);xyz[dim][N+k]=c;xyz[dim][N-k]=(-c if dim==1 else c)
        xyz[2][N]=int(L*row[2*n])
        coeff.append(xyz)
    fis=np.asarray(list(range(-N,N+1)),dtype=object)
    def grams(b,d,j,e):
        v=sum(np.convolve(x*fis**d,y*fis**e)*(1 if dim!=1 else -1) for dim,(x,y) in enumerate(zip(coeff[b],coeff[j])))
        # The real integer sequence above has a fixed Fourier factor i^(d+e).
        phase=d+e
        return v*(-1 if phase%4>=2 else 1),F(1,L**2)/rs**(b+j),phase%2
    def bound(terms,constant):
        a0,f0,im=terms[0]
        raw=np.zeros(len(a0),dtype=object);unit=F(1,math.lcm(*(f.denominator for _,f,_ in terms),constant.denominator))
        for v,f,phase in terms:
            assert im==phase
            raw+=v*int(f/unit)
        assert not constant or not im
        raw[center]-=int(constant/unit)
        return int(sum(abs(x) for x in raw))*unit
    def twice(z):return z[0],2*z[1],z[2]
    rr=bound([grams(1,0,1,0)],E)/E
    rt=bound([grams(1,0,0,1)],F(0))/R
    tt=bound([grams(0,1,0,1)],R**2)/R**2
    dr=bound([twice(grams(2,0,1,0))],F(0))/E
    dc=bound([grams(2,0,0,1),grams(1,0,1,1)],F(0))/R
    dt=bound([twice(grams(1,1,0,1))],2*R)/R**2
    report=dict(source=sha(Path(__file__)),shoulder=sha(a.shoulder),cap=sha(a.cap),field=sha(a.field),
                upper=[div_up(v) for v in (rr,rt,tt)],relative_gram=div_up(max(rr,tt)+rt),
                radial_derivative_at_fixed_rim_orthonormal_scale=[div_up(v) for v in (dr,dc,dt)],
                radial_operator=div_up(max(dr,dt)+dc),
                scope='Exact Fourier common seam including its exact rational shoulder/cap chart conversion. Norm bounds use signed Laurent residual coefficients before absolute summation.')
    a.out.write_text(json.dumps(report,indent=2)+'\n');print(report)

if __name__=='__main__':main()
