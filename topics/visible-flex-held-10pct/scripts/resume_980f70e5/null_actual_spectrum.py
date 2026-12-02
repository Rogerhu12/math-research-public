"""Measure identically sampled original spectra of the authenticated accepted strong center and a new physical root."""
from pathlib import Path
import json
import numpy as np
from spectral_trace_step import samples,fl,Q,Annulus,install_background
from annulus_angular_spectrum import sample
from e459_feedback import digest,read


def measure(field,geometry):
    geo=read(geometry);fl.RO=Q(1,100000)
    mesh=fl.numerical([(Q(l),Q(h),list(map(Q,b))) for l,h,b in geo['log_bernstein']])
    with np.load(field) as z:x=z['x'];y=z['y'].T;v=z['dy'].T;H=z['Hphysical'];c=z['coefficients']
    m=len(H);model=Annulus(mesh,H.copy(),np.zeros(m),264);install_background(model,c)
    count=0;result={n:dict(offband_rms=0.,top8_radial=0.,raw_projected_equation_peak=0.,weighted_physical_peak=0.,low_weighted_rms=0.) for n in (264,1024)}
    for at,Y,V in samples(x,y,v):
        for j in range(0,len(at),16):
            sl=slice(j,j+16);xx=at[sl];r,w,A=model.background(xx)
            weight=(w/r/(1+w*w))**2;assert weight.min()>0
            for n,record in result.items():
                z=sample(model,xx,Y[sl],V[sl],m,n)
                peak=np.max(abs(z['raw']),axis=1)
                new=dict(offband_rms=float(np.max(z['root_mean_square_high'])),top8_radial=float(np.max(z['high8_radial_hessian'])),
                         raw_projected_equation_peak=float(np.max(peak/weight)),weighted_physical_peak=float(np.max(peak)),
                         low_weighted_rms=float(np.max(z['root_mean_square_projected'])))
                for key,val in new.items():record[key]=max(record[key],val)
            count+=len(xx)
    # The signed determinant is measured before projection in the angular variable.
    for v in result.values():v['raw_unprojected_determinant_peak']=v.pop('raw_projected_equation_peak')
    assert count==3905
    return dict(field=digest(field),geometry=digest(geometry),radial_circles=count,angles=result)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','out'):p.add_argument('--'+key,required=True,type=Path)
    a=p.parse_args();rec=measure(a.field,a.geometry);a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec,flush=True)
