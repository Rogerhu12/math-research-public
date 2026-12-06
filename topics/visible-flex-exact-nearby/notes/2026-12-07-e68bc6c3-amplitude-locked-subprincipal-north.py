"""The northern turn's log-W second-derivative cost in the boundary gauge."""
import argparse,json,sys
from pathlib import Path
import numpy as np
sys.path.append(str(Path(__file__).parent/'r508_physical_material_integral'))
from r508_material_scalar import Ball,Scalar,EPS,root_table,dot_matrix
from root_density_derivatives import traced,derivs
def price(data,notes,N=32768):
    Z=Scalar(data/'meta.json',data/'jets.bin')
    root=json.loads((notes/'2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').read_text())['roots'][1]
    mr=json.loads((notes/'2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json').read_text())['result']['bounds'][1]
    den=2**160;t=Ball.endpoints(np.nextafter(int(root['lowerQ160'])/den,-np.inf),np.nextafter(int(root['upperQ160'])/den,np.inf))
    w=Ball.endpoints(*mr['physicalW']);V,P=traced(Z,t,1);fields=[*derivs(V,3),*derivs(P,2)]
    C,S=root_table(N);lo=float('inf');hi=-lo
    for a in range(0,N//2+1,256):
        ids=np.arange(a,min(a+256,N//2+1));values=[]
        for f,k in zip(fields,[0,1,2,3,0,1,2]):
            j=np.arange(len(f.c));ix=(j[:,None]*ids)%N;base=S if k%2 else C
            d=dot_matrix(f,Ball(base.c[ix],base.r[ix]));rad=(Ball(f.mag())*Ball(j)).sum()*(3.141592653589794/N)
            values.append(Ball(d.c,(d.r+rad.mag())*(1+EPS)))
        v,v1,v2,v3,p,p1,p2=values;ww=w*w
        W=2*(v+Ball(0.,8.959390e-11))-(p*p+v1*v1)/ww
        W1=2*v1-2*(p*p1+v1*v2)/ww;W2=2*v2-2*(p1*p1+p*p2+v2*v2+v1*v3)/ww
        z=W2/W-(W1/W)*(W1/W)
        lo=min(lo,float(np.nextafter(np.min(z.c-z.r),-np.inf)));hi=max(hi,float(np.nextafter(np.max(z.c+z.r),np.inf)))
    return {'clock':'86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8','state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203','phaseConstantUpper':8.959390e-11,'side':'northern true turn','angle':'physical theta','closedAngularCells':N,'logWThetaTheta':[lo,hi]}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('notes',type=Path);a=p.parse_args()
    print(json.dumps(price(a.data,a.notes),indent=2))
