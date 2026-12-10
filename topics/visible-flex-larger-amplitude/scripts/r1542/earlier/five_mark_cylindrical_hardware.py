"""Screen genuine finite-bend cylindrical disks and independent fixed receivers."""
import itertools,json,numpy as np
from scipy.stats import qmc
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from fixed_large_asymmetric_receiver import sw,collar
from ordinary_cuff_shallow_receiver import low
from arbitrarily_oriented_cap_gate import RY


def rot(h):
    c,s=np.cos(h),np.sin(h)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def cap(r,q,o):
    A,R,b,bl,de,psi,H,dx,tilt,sign=o
    x=r[:,None]*np.cos(q);y=r[:,None]*np.sin(q)
    z=sign*(np.cos(A*x)-1)/A
    X=np.stack((np.sin(A*x)/A,y,z),axis=2)@RY(tilt).T+[dx,0.,H]
    N=np.stack((sign*np.sin(A*x),0*x,np.cos(A*x)),axis=2)@RY(tilt).T
    return X,N


def radial(X):
    return np.c_[np.hypot(X[:,0],X[:,1]),X[:,2]]


def diameter(X):
    return float(np.max(pdist(X[ConvexHull(X).vertices])))


def five_mark(o,tip):
    # min over the complete orthogonal group and translations; no det correction.
    axes=np.arange(4)*np.pi/2
    P=np.vstack((cap(np.array([1.]),axes,o)[0][0],tip))
    Y=np.vstack((cap(np.array([1.]),axes+np.pi/2,o)[0][0]@rot(-np.pi/2).T,tip))
    best=0.;bestw=0.
    for w in (.6,.72,.82,.88,.92,.94,.96,.975,.985):
        W=np.array([w/4]*4+[1-w])[:,None]
        a=P-np.sum(P*W,axis=0); b=Y-np.sum(Y*W,axis=0)
        u,ss,vt=np.linalg.svd(a.T@(b*W))
        err=float(np.sqrt(np.sum(W*(a@(u@vt)-b)**2)))
        if err>best:best=err;bestw=w
    return best,bestw


def gate(o,n,m,fine=False):
    A,R,b,bl,de,psi,H,dx,tilt,sgn=o
    q=2*np.pi*np.arange(m)/m
    X,N=cap(np.linspace(0.,1.,n+1),q,o)
    side,sn,w,zr=collar(R,b,1,n+2,m)
    try:
        Y,Yn,lowerEstimate,tip=low(w,de,psi,n+2,m,bl)
    except ValueError as exc:
        if str(exc)!="invalid support radii":raise
        return "invalidReceiver",None
    fix=np.vstack((side,Y,tip));fn=np.vstack((sn,Yn,[0.,0.,-1.]))
    mark,mw=five_mark(o,tip)
    C=max(A,1/(1.05*b),1/w)
    D=max(2.5,2.5*R,2*w)
    if D>10/C:return 'knownCurvature',None
    if D>5*mark:return 'subsetWitness',None
    P=X.reshape(-1,3); nn=N.reshape(-1,3)
    pts=np.vstack((P,fix)); norms=np.vstack((nn,fn))
    D=max(D,diameter(pts))
    for _ in range(9 if fine else 3):
        if D>10/C:return 'diameterCurvature',None
        if D>5*mark:return 'diameterSubsetWitness',None
        d=D/10;D=max(D,diameter(pts-d*norms)+2*d)
    d=D/10
    if D>min(10/C,5*mark):return ('diameterCurvature' if D>10/C else 'diameterSubsetWitness'),None
    if R<1 and R<np.sqrt(2.)*d:return 'intrinsicNeckTurn',None
    half=np.sin(A)/A;sv=max(0.,-d*np.cos(A))
    if 2*abs(half+sv*np.cos(A))+sv*sv/d<2*d and 2-2*sv>np.pi*d:
        return 'outgoingGeodesics',None
    gap=min(cKDTree(radial(fix+d*fn)).query(radial(P-d*nn))[0].min(),
            cKDTree(radial(fix-d*fn)).query(radial(P+d*nn))[0].min())-2*d
    if gap<0:return 'oppositeBalls',None
    staticRows=np.vstack((R*sw(q)+[0,0,zr],w*sw(q),tip,Y[::max(1,len(Y)//m)]))
    nnear=0
    for r in ([.25,.5,.75,1.] if fine else [.60,1.]):
        xy=cap(np.array([r]),q,o)[0][0]
        for j in range(0,m,max(1,m//(32 if fine else 8))):
            h=q-q[j]
            Z=np.stack((np.cos(h)*xy[:,0]+np.sin(h)*xy[:,1],
                       -np.sin(h)*xy[:,0]+np.cos(h)*xy[:,1],xy[:,2]),axis=1)
            dist=np.linalg.norm(Z[:,None]-staticRows,axis=2)
            lo,hi=dist.min(axis=0),dist.max(axis=0)
            near=lo<2*d;nnear+=int(near.sum())
            if np.any(hi[near]>2*d*np.arcsin(np.minimum(1.,lo[near]/(2*d)))*(1+1e-6)):
                return 'materialDistance',None
    limit=min(5*mark,10/C)
    return 'pass',dict(o=list(o),Dnecessary=D,capCurvature=A,sideCurvature=1/(1.05*b),
                    fixedLowerCurvatureDiagnostic=float(lowerEstimate),rowGateUpper=limit,
                    trueFiveMark=mark,weight=mw,oldChordWitness=1-half,nearPoints=nnear,
                    signedBallGap=gap,score=limit-D+.15*min(.8,gap))

def experiment(label,exponent,seed,lo,hi):
    words=qmc.Sobol(10,scramble=True,seed=seed).random_base2(exponent)
    low0,hi0=np.array(lo),np.array(hi)
    pool=[];counts={}
    for v in low0+words*(hi0-low0):
        v[-1]=-1. if v[-1]<.5 else 1.
        tag,z=gate(v,4,12);counts[tag]=counts.get(tag,0)+1
        if z is not None:pool.append(z)
    chosen=[]
    for sign in (-1,1):
        sel=[]
        for z in sorted([u for u in pool if u['o'][-1]==sign],key=lambda u:-u['score']):
            if all(abs(z['o'][0]-a['o'][0])+.65*abs(z['o'][1]-a['o'][1])+abs(z['o'][6]-a['o'][6])>.11 for a in sel):
                sel.append(z)
            if len(sel)==12:break
        chosen+=sel
    fine=[]
    for z in chosen:
        t,u=gate(z['o'],22,96,True);fine.append(dict(tag=t,**(dict(o=z['o']) if u is None else u)))
    short=[]
    for sign in (-1,1):
        subset=[u for u in fine if u['o'][-1]==sign and u['tag']=='pass']
        short+=sorted(subset,key=lambda a:-a['score'])[:3]
    print('FIVE_CYLINDER '+json.dumps(dict(label=label,counts=counts,coarsePassed=len(pool),
          fineCount=len(fine),fineCounts={tag:sum(u['tag']==tag for u in fine) for tag in sorted({p['tag'] for p in fine})},
          wholeSurvivorsShort=short)),flush=True)
    return dict(allCoarsePassed=pool,allFine=fine)

def main():
    first=experiment('standard',14,294761,[1.24,.745,.235,.325,.009,0.,.72,-.16,-.16,0.],
                     [2.17,1.125,.390,.61,.092,2*np.pi,1.82,.16,.16,1.])
    expected=[[1.9983176656346768,1.069703189637512,0.3749477064050734,0.3413717564987019,0.08239349386561662,3.090512931948643,1.8085299168527127,0.09038475006818772,-0.058574808239936826,1],[2.129442437514663,1.0983623404055833,0.3788858382450417,0.5007499767839909,0.013143997425213456,1.1656163243928708,1.8036314789019525,0.15702352136373518,0.05293018221855164,1],[2.041417148159817,1.1182794087938963,0.3680285494262353,0.445594814424403,0.0751491060219705,0.446973254664451,1.7707347487844527,-0.056295301914215085,0.08417800337076187,1]]
    assert len(first['allCoarsePassed'])==195 and len(first['allFine'])==12
    kept=[z for z in first['allFine'] if z['tag']=='pass']
    assert len(kept)==6 and [r['o'] for r in sorted(kept,key=lambda r:-r['score'])[:3]]==expected
    json.dump(first,open('five_standard_checkpoint.json','w'))
    second=experiment('narrow',13,294763,[1.30,.425,.250,.325,.003,0.,.52,-.125,-.14,0.],
                      [2.02,.805,.385,.63,.075,2*np.pi,1.60,.125,.14,1.])
    json.dump(second,open('five_narrow_checkpoint.json','w'))
    json.dump(dict(standard=first,narrow=second),open('five_cylinders_all.json','w'))

if __name__=='__main__':main()
