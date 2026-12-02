"""Select physical order-two mean controls to pay both forced resonant order-three endpoint values."""
import argparse
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.interpolate import make_interp_spline,BSpline
from third_transport import build,shoot,zero_profile

def complete(a):
    def forced(zeros,side):
        D,_=build(a.source,3,a.rows,tuple(zeros));return shoot(D,0,side,1,a.radius,a.tol)[1].y[1,-1]
    zero=np.zeros(4);base=np.array([forced(zero,side) for side in (-1,1)]);der=np.zeros((2,4))
    for side in (0,1):
        for j in (2*side,2*side+1):
            v=np.zeros(4);v[j]=.0001;der[side,j]=(forced(v,2*side-1)-base[side])/.0001
    # Minimal Euclidean physical coefficients in disjoint C3 profiles, honoring each real side.
    zero=-der.T@np.linalg.solve(der@der.T,base);print('base',base.tolist(),'sensitivity',der.tolist(),'meancontrols',zero.tolist(),flush=True)
    v=np.arange(a.spans+1)/a.spans;arrays=[]
    for n in (3,9):
        D,_=build(a.source,n,a.rows,tuple(zero));ab=[(shoot(D,0,sg,1,a.radius,a.tol),shoot(D,1,sg,0,a.radius,a.tol)) for sg in (-1,1)]
        h=0 if n==3 else -ab[1][0][1].y[1,-1]/ab[1][1][1].y[1,-1]
        out=np.zeros((len(v),3));
        for side,((a0,X),(b0,B)) in enumerate(ab):
            use=v<.5 if not side else v>.5;p=v[use];F=X.sol(p)+h*B.sol(p);out[use,0]=F[0];out[use,2]=F[1]
        mid=a.spans//2;out[mid,0],out[mid,2]=a0+h*b0;out[:,1]=(D(v)[:,-1]-out[:,0])/n
        print('harmonic',n,'end correction',out[[0,-1]].tolist(),'branch h middle',h,flush=True);out[[0,-1],2]=0.;arrays.append(out)
    data=np.column_stack(arrays);z=np.zeros(6);sp=make_interp_spline(v,data,k=5,bc_type=([(1,z),(2,z)],[(1,z),(2,z)]));sp.c[:3]=data[0];sp.c[-3:]=data[-1]
    digest=sha256(sp.c.astype('<f8').tobytes()).hexdigest();print('physical cubic spline SHA',digest,'max absolute controls',abs(sp.c).max(axis=0).tolist(),flush=True)
    np.savez(a.output,knots=sp.t,coeff=sp.c,zero=zero,rows=a.rows,spans=a.spans)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--rows',type=int,default=4096);p.add_argument('--radius',type=float,default=1e-5);p.add_argument('--tol',type=float,default=2e-10);p.add_argument('--spans',type=int,default=256);p.add_argument('--output',type=Path,required=True);complete(p.parse_args())
