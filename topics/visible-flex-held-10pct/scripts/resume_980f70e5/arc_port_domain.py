"""Certify the arclength-normalized real rim and the sign of its transverse binormal branch on the full circle."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha,read,up,low,sqrt_up
from cartesian_rim_registration import table,number
import tensor_interval_geometry as I


def components(jet,odd,even,derivative,trig,divisor=F(1)):
    n=len(odd);coef={}
    for j,m in enumerate(odd):
        X,Y=F(jet[j])/divisor,F(jet[n+j])/divisor
        coef[int(m)]=(X+Y)/2;coef[-int(m)]=(X-Y)/2
    def component(imag):
        out=I.exact(0.)
        for k,z in coef.items():
            power=derivative%4;z*=k**derivative
            # Real and imaginary parts of i^order * exp(i(k-1) theta).
            signs=((1,1),(-1,1),(-1,-1),(1,-1))[power]
            kind=int(bool((derivative%2)^imag))
            out=I.add(out,I.mul(number(z*signs[imag]),trig(k-1,kind)))
        return out
    z=I.exact(0.)
    for j,k in enumerate([0,*even]):
        factor=F(jet[2*n+j])/divisor*int(k)**derivative*(-1)**((derivative+1)//2)
        z=I.add(z,I.mul(number(factor),trig(int(k),derivative%2)))
    return I.stack([component(0),component(1),z],axis=-1)


def dot(x,y):return I.dot(x,y)
def length(x):return I.sqrt(I.norm2(x))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('shoulder','cap','field','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=1024);a=p.parse_args()
    cap=read(a.cap.with_suffix('.json'));assert sha(a.cap)==cap['arrays'] and sha(a.shoulder)==cap['shoulder'] and sha(a.field)==cap['field']
    with np.load(a.field) as z:R=F(z['R'].item());W=F(z['W'].item())
    with np.load(a.shoulder) as z:J=z['jets'][:,:,-1];odd=z['odd'];even=z['even'];rs=F(z['radius_jets'][1,0,-1])
    with np.load(a.cap) as z:assert np.array_equal(J,z['terminal_shoulder']) and rs==F(z['rs'].item())
    cb=table(a.quarter);v=components(J[0],odd,even,1,cb);acc=components(J[0],odd,even,2,cb);dr=components(J[1],odd,even,0,cb,rs)
    speed=length(v);cross=I.cross(v,acc);re=length(cross);B=I.div(cross,tuple(x[:,None] for x in re))
    curvature=I.div(re,I.mul(I.square(speed),speed))
    mu=(sum(map(F,speed[0]))/a.quarter,sum(map(F,speed[1]))/a.quarter)
    E=1+W*W;dm=I.sub(I.mul(number(E),I.square(I.mul((low(mu[0]),up(mu[1])),curvature))),I.exact(1.))
    db=dot(dr,B);assert dm[0].min()>0 and db[1].max()<0
    # |V.B|=sqrt(E-1/(mu*kappa)^2), where mu = L/(2*pi).
    vnorm=I.sqrt(I.sub(number(E),I.div(I.exact(1.),I.square(I.mul((low(mu[0]),up(mu[1])),curvature)))))
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),shoulder=sha(a.shoulder),field=sha(a.field),metric=cap['fixed_metric'],quarter=a.quarter,
             source_speed_range=[float(speed[0].min()),float(speed[1].max())],mean_speed_range=[low(mu[0]),up(mu[1])],
             exact_uniform_scale=[low(R/mu[1]),up(R/mu[0])],scaled_curvature_condition=[float(dm[0].min()),float(dm[1].max())],
             actual_old_transverse_binormal_range=[float(db[0].min()),float(db[1].max())],new_transverse_binormal_absolute=[float(vnorm[0].min()),float(vnorm[1].max())],
             branch='negative on the full circle',scope='The arclength reparametrization and the signed first/second transverse metric-compatible jet are well-defined. The changed two-dimensional fields require a separate full metric and geometry audit.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['scaled_curvature_condition'],out['actual_old_transverse_binormal_range'])


if __name__=='__main__':main()
