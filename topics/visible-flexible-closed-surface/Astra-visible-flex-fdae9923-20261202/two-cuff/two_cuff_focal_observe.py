"""Sample actual antipodal diameter witnesses, local focal and combined reach ceiling."""
import argparse
import numpy as np
from two_cuff_fixed_shape import digest
from two_cuff_moments import quadrature
from two_cuff_source_basis import SourceField

def run(path,ny,nu):
    src=np.load(path);x=src['coeff'];j,m=src['keys'][:,:2].max(0);geom=tuple(float(src[n]) for n in ('length','width','b'))
    y=(np.arange(ny)+.39)/ny;u=(np.arange(nu)+.27)*np.pi/nu
    u=np.unique(np.r_[u,np.mod(-u,np.pi),quadrature(17)[0],np.mod(-quadrature(17)[0],np.pi)])
    peak=[(-np.inf,0.,0.),(-np.inf,0.,0.)]
    for v in np.array_split(y,(len(y)+19)//20):
        f=SourceField(j+1,m,v,u,*geom);p,s,t,ss,st,tt=f.fields(x)
        dot=lambda a,b:np.sum(a*b,axis=2)
        n=np.cross(s,t);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
        E,F,G=dot(s,s),dot(s,t),dot(t,t);A,B,C=dot(n,ss),dot(n,st),dot(n,tt)
        K=(A*C-B*B)/det;H=(A*G-2*B*F+C*E)/(2*det)
        for k,val in enumerate((2*np.sqrt(dot(p,p)),abs(H)+np.sqrt(np.maximum(0,H*H-K)))):
            ir,iu=np.unravel_index(val.argmax(),val.shape)
            peak[k]=max(peak[k],(float(val[ir,iu]),float(v[ir]),float(u[iu])))
    print('field',digest(x),'rays',len(y),len(u),'D_witness',peak[0],'focal_witness',peak[1],
          'necessary_product',peak[0][0]*peak[1][0],'sample_reach_D_ceiling',1/(peak[0][0]*peak[1][0]),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',nargs='+');p.add_argument('--ny',type=int,default=503);p.add_argument('--nu',type=int,default=179)
    a=p.parse_args()
    for path in a.field:run(path,a.ny,a.nu)
