"""Evaluate the necessary focusing inequalities and the inward frame moment from both measured meridian profiles of the sixth real cap. Returned LP and flux values are numerical."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from r940_register_the_actual_equal_length_convex_caps_by_one_monotone_oblique_support_projection_per_normal_meridian import Actual,position

def boundary(W,n):
    g=np.linspace(0,2*np.pi,2*n+1);v=np.linalg.norm(W.S.co[0](g,1),axis=1)
    ar=cumulative_simpson(v,x=g,initial=0);P=ar[-1];R=P/(2*np.pi);w=np.interp(np.arange(n)*P/n,ar,g)
    X=W.S.co[0](w);a=W.S.co[0](w,1);aa=W.S.co[0](w,2);v=W.S.co[1](w);b=W.S.co[1](w,1)
    d=lambda x,y:np.sum(x*y,axis=1);a2=d(a,a);av=d(a,v);det=a2*d(v,v)-av*av
    T=a/np.sqrt(a2)[:,None];N=np.cross(a,v)/np.sqrt(det)[:,None];V=-np.cross(N,T);k=-d(aa,N)/a2;m=(d(N,b)-av/a2*d(aa,N))/np.sqrt(det)
    Jp=-R*d(aa,V)/a2;Y=X-.29*N;origin=Y.mean(axis=0);X=X-origin
    rows=[]
    for num in [1,2,3,4,5,6,7,8]:
        shift=n*num//32
        def roll(a):return np.roll(a,-shift,axis=0)
        frame=np.stack((T,V,N),axis=2);A=roll(frame)@frame.transpose(0,2,1);I=np.eye(3)[None]-A
        diff=lambda x:x-roll(x)
        Iflux=P*np.mean(diff(k)*diff(d(X,V))-diff(m)*diff(d(X,T)))
        Q=np.einsum('tij,tj->ti',A,X)-roll(X);Z=I[:,:,2]
        h=-np.sum(Q*Z)/np.sum(Z*Z) if np.sum(Z*Z)>1e-20 else 0.
        E=2*np.pi*np.mean(d(Q+h*Z,Q+h*Z));rows.append([num/32,Iflux,h+origin[2],E,.29**2*.58*E/Iflux if Iflux>0 else None])
    return dict(P=P,J=R,Jp=Jp.mean(),Jp_range=[Jp.min(),Jp.max()],origin=origin.tolist(),phases=rows)
def arc(W,ph,n):
    u,e=W.S.rim(np.array([ph]));x=np.linspace(0,np.pi/2-e['b'][0,0],n+1);lat=np.pi/2-x
    hs=[];ds=[];rt=[]
    for i in range(0,n+1,256):
        l=lat[i:i+256];p=np.full(len(l),ph);ed={k:np.repeat(v,len(l),axis=0) for k,v in e.items()};_,H,*_=position(W,p,l,np.full(len(l),u[0]),ed)
        hs.extend(H[:,0]);ds.extend(-H[:,2]);rt.extend(H[:,3])
    ds=np.asarray(ds);s=cumulative_simpson(hs,x=x,initial=0)+ds-ds[0];assert np.diff(s).min()>0
    # Jacobi system by integration by parts; R_ll need not be quadrature-resolved.
    # y=J-sP, P=J_s obey y_x=s*J/R_tt, P_x=-J/R_tt.
    rt=np.array(rt);P=1.;y=0.;dlam=x[1]-x[0]
    for j in range(n):
        sm=(s[j]+s[j+1])/2;ir=.5*(1/rt[j]+1/rt[j+1]);J=y+sm*P
        # At frozen s the rank-one coefficient is nilpotent and its exponential is exact.
        y+=dlam*ir*sm*J;P-=dlam*ir*J
    return s,x,[y+s[-1]*P,P]
def feasible(turn,L,J,Jp,r):
    n=len(turn);d=L/n;# variables Y,V at each node; cell mass, first moment
    def im(j):return 2*(n+1)+j
    def ie(j):return 3*n+2+j
    nv=4*n+2;A=lil_matrix((2*n+4,nv));b=np.zeros(2*n+4);U=lil_matrix((2*n,nv));v=np.zeros(2*n)
    A[0,0]=1;A[1,n+1]=1;b[1]=1;A[2,n]=1;b[2]=J;A[3,2*n+1]=1;b[3]=Jp
    for j,tau in enumerate(turn):
        row=4+2*j;A[row,j+1]=1;A[row,j]=-1;A[row,n+1+j]=-d;A[row,im(j)]=d;A[row,ie(j)]=-1
        A[row+1,n+2+j]=1;A[row+1,n+1+j]=-1;A[row+1,im(j)]=1
        U[2*j,ie(j)]=1;U[2*j,im(j)]=-d
        U[2*j+1,im(j)]=r;U[2*j+1,j]=-tau;U[2*j+1,n+1+j]=-tau*d;v[2*j+1]=tau*d*max(0,-Jp)
    out=linprog(np.zeros(nv),A_ub=U.tocsr(),b_ub=v,A_eq=A.tocsr(),b_eq=b,bounds=[(0,None)]*(n+1)+[(None,None)]*(n+1)+[(0,None)]*(2*n),method='highs')
    return out.success
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};m=cfg['parent'];wc=next(f for f in fs.values() if f.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{m[:8]}-0.15.npz')
    W=Actual(np.load(fs[m]),np.load(wc));cc=np.load(next(f for f in fs.values() if f.name=='physically-changed-real-harmonic-cap-support-and-registered-mesh.npz'))['coefficients'];rows=[]
    for typ in ['original','sixth']:
        if typ=='sixth':W.coef=cc.copy()
        for N in cfg['nodes']:
            B=boundary(W,N);A=[arc(W,p,N) for p in (0.,np.pi/2)];L=np.mean([z[0][-1] for z in A]);bins=[]
            for n in cfg['bins']:
                unit=np.arange(n+1)/n;turn=np.min([np.diff(np.interp(unit*z[0][-1],z[0],z[1])) for z in A],axis=0);lo,hi=0.,1.
                for _ in range(19):
                    mid=(lo+hi)/2
                    if feasible(turn,L,B['J'],B['Jp'],mid):lo=mid
                    else:hi=mid
                bins.append([n,turn.sum(),hi,bool(feasible(turn,L,B['J'],B['Jp'],.29))])
            row=dict(physical=typ,nodes=N,axis_lengths=[z[0][-1] for z in A],axis_Jacobi=[z[2] for z in A],boundary=B,bins=bins);rows.append(row);print(json.dumps(row),flush=True)
            (out/'two-real-meridian-focusing-envelopes-and-inward-frame-flux.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
