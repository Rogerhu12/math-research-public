"""Screen one moving nonumbilic spindle cap against one stationary wide backing."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import qmc
from numpy.polynomial.legendre import leggauss

NODES,WEIGHTS=leggauss(12)

def base(ell,q,spindle=.9375):
    # Exactly the R1512 off-axis spherical chart, with unit intrinsic circumference radius at its marked latitude.
    e=np.arccos(.8);d=1/np.sin(e);sc=np.arccos(.28);c0=np.sin(sc);z0=np.cos(sc);b=spindle
    X=np.cos(ell)*c0+np.sin(ell)*np.cos(q)*z0;Y=np.sin(ell)*np.sin(q)
    Z=np.cos(ell)*z0-np.sin(ell)*np.cos(q)*c0;sl=np.hypot(X,Y)
    phi=np.arctan2(Y,X)/b;cs=np.cos(phi);sn=np.sin(phi);v=np.sqrt(1-(b*Z)**2)
    s=np.arccos(np.clip(Z,-1,1));delta=s-sc
    vz=np.sqrt(1-(b*np.cos(sc+delta[:,None]*(NODES+1)/2))**2)@(WEIGHTS/2)
    C=np.stack((d*b*(sl*cs-c0),d*b*sl*sn,d*delta*vz),axis=1)
    N=np.stack((v*cs,v*sn,-b*Z),axis=1)
    v0=np.sqrt(1-(b*z0)**2)
    R=np.array([[b*z0,0,v0],[0,1,0],[v0,0,-b*z0]])
    return C@R.T,N@R.T,b*sl/(d*v),v/(d*b*sl)

def rotation(a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[c,0,-s],[0,1,0],[s,0,c]])
def rms(P,Q,W):
    P=P-W@P;Q=Q-W@Q
    B=(P*W[:,None]).T@Q
    return np.sqrt(max(0,W@np.sum(P*P+Q*Q,axis=1)-2*np.linalg.svd(B,compute_uv=False).sum()))
def test(o,pieces,fine=False):
    R,b,bl,delta,psi,H,dx,angle,ex=o
    C,N,k,l,cap,cr=pieces
    Rot=rotation(angle);P=C@Rot.T+[dx,0,H];N=N@Rot.T
    M=cap@Rot.T+[dx,0,H]
    sideW=R+b*(1+.05*np.pi/2);zr=sideW-R
    lowerZ=bl*(1+.1*np.pi/2);rho=min(b*1.05,bl*1.10-2*delta,R+b,cr)
    if sideW-lowerZ<=0:return None
    cq=np.cos(np.arange(8)*np.pi/4);sq=np.sin(np.arange(8)*np.pi/4)
    ring=np.stack((sideW*cq,sideW*sq,0*cq),axis=1)
    tip=np.array([[delta*np.cos(psi),delta*np.sin(psi),-lowerZ]])
    F0=np.r_[M,ring,tip];winner=(0,0,0,0)
    for step in ((2,4,6) if fine else (2,4)):
        Rz=rotation(0.)
        ang=-step*np.pi/4;c,s=np.cos(ang),np.sin(ang)
        Rz[:2,:2]=[[c,-s],[s,c]]
        F1=np.r_[np.roll(M,-step,axis=0)@Rz.T,ring,tip]
        for wt in ((.4,.55,.7,.82,.9) if fine else (.55,.75,.9)):
            for bt in ((.1,.45,.8) if fine else (.25,.7)):
                W=np.r_[np.full(8,wt/8),np.full(8,(1-wt)*(1-bt)/8),(1-wt)*bt]
                cost=rms(F0,F1,W)
                if cost>winner[0]:winner=(cost,step,wt,bt)
    gap=P[:,2].min()-zr
    # gap and curvature are sufficient HARD separation/allocation criteria; the proposed disk cannot inherit them across its connector.
    dmax=min(5*winner[0],10*rho,5*gap)
    if dmax<=0:return None
    tau=.1*dmax;Pball=P-tau*N
    best=(-1e100,0,0)
    for zc in (np.linspace(zr,.85,30) if fine else np.linspace(zr,.75,7)):
        ctr=[0,0,zc]
        rb=max(np.linalg.norm(P-ctr,axis=1).max(),np.linalg.norm(Pball-ctr,axis=1).max()+tau,
               np.hypot(sideW,zc),bl+np.hypot(sideW-bl,zc+bl*.10*np.pi/2)+2*delta)
        slack=dmax/2-rb
        if slack>best[0]:best=(slack,zc,rb)
    return dict(o=list(map(float,o)),mark=winner,designD=dmax,slack=best[0],zc=best[1],enc=best[2],
           gap=gap,rho=rho,capMeanPrincipalMin=float(np.minimum(k,l).min()),capOutwardNzMin=float(N[:,2].min()), extension=ex)

def makepieces(ex,n,m,b):
    e=np.arccos(.8)
    a,q=np.meshgrid(np.linspace(0,e+ex,n),2*np.pi*np.arange(m)/m,indexing='ij')
    C,N,k,l=base(a.ravel(),q.ravel(),b)
    cap=base(np.full(8,e),np.pi*np.arange(8)/4,b)[0]
    srange=np.arccos(.28)+np.array([-1.,1.])*(e+ex)
    h=max(abs(np.cos(srange)))
    cr=(1/np.sin(e))*b*np.sqrt((1-h*h)/(1-b*b*h*h))
    return C,N,k,l,cap,cr
def main():
    R=[];E=[0.,.10,.19];B=[15/16,.83]
    d=qmc.Sobol(9,scramble=True,seed=154208).random_base2(14)
    pieces={(ex,b):makepieces(ex,5,24,b) for ex in E for b in B}
    for x in d:
        rc=.91+.42*x[0];sb=.32+.16*x[1];lb=.43+.22*x[2];dl=.003+.025*x[3]
        H=1.30+.90*x[4];dx=-.55+.90*x[5];angle=.42+.66*x[6]
        ex=E[min(2,int(3*x[7]))];bb=B[int(2*x[8])]
        o=[rc,sb,lb,dl,.72,H,dx,angle,ex]
        z=test(o,pieces[ex,bb])
        if z is not None:
            z['spindle']=bb;R.append(z)
    R.sort(key=lambda x:-x['slack'])
    reps=[]
    for ex in E:
        for bb in B:
            subgroup=[x for x in R if x['extension']==ex and x['spindle']==bb][:5]
            mesh=makepieces(ex,27,128,bb)
            for row in subgroup:
                x=test(row['o'],mesh,True);x['spindle']=bb;reps.append(x)
    reps.sort(key=lambda x:-x['slack'])
    output=dict(budget=len(d),valid=len(R),rawGood=sum(x['slack']>0 for x in R),
                audited=len(reps),fineGood=sum(x['slack']>0 for x in reps),rows=reps)
    print('SPINDLE_SUMMARY '+json.dumps(dict(output,rows=reps[:4]),default=lambda x:x.item()),flush=True)
    Path('new_spindle_all.json').write_text(json.dumps(dict(output,raw=R),default=lambda x:x.item()))
if __name__=='__main__':main()
