"""Certify each repaired Fourier density on the entire torus and enclose its positive curvature integral."""
from pathlib import Path
import numpy as np
from certify_linear_density import Proof,report,PI,divide,enclose,sum_interval


def mass_bound(proof,n):
    ix,iy=np.indices((n,n)).reshape(2,-1)
    total=[]
    for start in range(0,len(ix),1800):
        bounds,_=proof.fields(ix[start:start+1800],iy[start:start+1800],n)
        if np.min(bounds[0][0])<=0:
            continue
        _,mass=proof.forms(*bounds)
        subtotal=sum_interval(enclose(np.maximum(mass[0],0.)))
        total.append(divide(subtotal,enclose(float(2*n*n)))[0])
    return float(sum_interval(enclose(np.array(total)))[0])


def main():
    p=Path('previous')
    out=Path('world')
    out.mkdir(exist_ok=True)
    results=[]
    for i in (1,3,4):
        name=f'repaired-positive-linear-density-with-all-forty-harmonic-moments-{i}.npz'
        with np.load(p/name) as data:
            proof=Proof(data)
            result=proof.solve()
            masses=[]
            if result.get('positive') is True and not result.get('mass_pass'):
                for n in (128,256,512):
                    lower=mass_bound(proof,n)
                    masses.append([n,lower])
                    if lower>4*PI[1]:
                        result['positive_curvature_mass_lower']=lower
                        result['mass_pass']=True
                        break
            result['independent_uniform_integral']=masses
            results.append(dict(index=i,source=name,result=result))
            print('entire corrected forty moment area density',i,result,flush=True)
            report(out,'complete-directed-curvature-and-positive-mass-on-the-three-repaired-moment-densities.json',results)


if __name__=='__main__':main()
