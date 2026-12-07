"""Two closed physical root boxes in the exact balanced scalar, retaining all 97 modes."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Scalar, Ball
def boxes(metadata,jets):
    z=Scalar(metadata,jets)
    roots=((4.67141821481,4.67141821489),(6.2309203306,6.2309203316))
    output=[]
    for side,(lo,hi) in enumerate(roots):
        i=int(np.searchsorted(z.times,lo)-1)
        if not z.times[i]<lo<hi<z.times[i+1]: raise ValueError('root crosses a node')
        v,p,h,coeff=z.data(i)
        dt=Ball.endpoints(lo,hi)-Ball(z.times[i]); t=dt/h
        def horner(cs):
            r=cs[-1]
            for a in cs[-2::-1]: r=r*t+a
            return r
        vf=v+dt*(p+dt*horner([c/((j+1)*(j+2)) for j,c in enumerate(coeff)]))
        pf=p+dt*horner([c/(j+1) for j,c in enumerate(coeff)])
        qf=horner(coeff)
        if side:
            L=Ball(6.)-Ball(5.05)
            vf=vf+(Ball.endpoints(lo,hi)-6.)*(L*z.ca/140)+L*L*(z.ca/280-z.cb/2520)
            pf=pf+L*z.ca/140
        def enclose(v):
            return np.stack([np.nextafter(v.c-v.r,-np.inf),np.nextafter(v.c+v.r,np.inf)],axis=1).tolist()
        output.append(dict(span=[lo,hi],panel=i,v=enclose(vf),p=enclose(pf),q=enclose(qf)))
    return output
if __name__=='__main__':
    root=Path(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(boxes(root/'meta.json',root/'jets.bin')))
