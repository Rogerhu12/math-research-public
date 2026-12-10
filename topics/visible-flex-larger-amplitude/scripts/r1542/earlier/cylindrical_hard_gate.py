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
    A,R,b,bl,de,psi,H,dx,tilt=o
    x=r[:,None]*np.cos(q);y=r[:,None]*np.sin(q)
    z=(np.cos(A*x)-1)/A
    X=np.stack((np.sin(A*x)/A,y,z),axis=2)@RY(tilt).T+[dx,0.,H]
    N=np.stack((np.sin(A*x),0*x,np.cos(A*x)),axis=2)@RY(tilt).T
    return X,N


def radial(X):
    return np.c_[np.hypot(X[:,0],X[:,1]),X[:,2]]


def diameter(X):
    return float(np.max(pdist(X[ConvexHull(X).vertices])))


def screen(o,n,m,full=False):
    A,R,b,bl,de,psi,H,dx,tilt=o
    q=2*np.pi*np.arange(m)/m
    X,N=cap(np.linspace(0,1,n+1),q,o)
    # The cap has exact first form dr^2+r^2 dq^2; at x-antipodes the half
    # chord changes from s to one at the quarter phase under all E(3).
    s=np.sin(A)/A;mark=1-s
    C=A
    D=max(2.5,2.5*R,2*(R+b*(1+.05*np.pi/2)))
    if D>min(10*s,5*mark,10/C):
        return 'cylinderOrCuff',None
    side,sn,w,zr=collar(R,b,1,n+2,m)
    Y,Yn,Clo,cen=low(w,de,psi,n+2,m,bl)
    fix=np.vstack((side,Y,cen));fn=np.vstack((sn,Yn,[0.,0.,-1.]))
    C=max(C,Clo,1/(1.05*b),1/w)
    hi=min(10*s,5*mark,10/C)
    if D>hi:return 'receiver',None
    xx=X.reshape(-1,3);nn=N.reshape(-1,3);P=np.vstack((xx,fix));NN=np.vstack((nn,fn))
    D=max(D,diameter(P))
    for _ in range(9 if full else 3):
        if D>hi:return 'insideBalls',None
        d=.1*D
        D=max(D,diameter(P-d*NN)+2*d)
    if D>hi:return 'insideBalls',None
    t=.1*D
    gap=min(cKDTree(radial(fix+t*fn)).query(radial(xx-t*nn))[0].min(),
            cKDTree(radial(fix-t*fn)).query(radial(xx+t*nn))[0].min())-2*t
    if gap<0:return 'crossBalls',None
    # All future chord checks for a given material point use its actual
    # compensated cylinder rotation. Sampled failure is a diagnostic.
    fixed=np.vstack((R*sw(q)+[0,0,zr],w*sw(q),cen,Y[::max(1,len(Y)//m)]))
    emax=0.;count=0
    for r0 in ([.25,.5,.75,1.] if full else [.55,1.]):
        for qi in range(0,m,4 if full else max(1,m//6)):
            aa=q-2*np.pi*qi/m;xx0=cap(np.array([r0]),q,o)[0][0]
            u=np.stack((np.cos(aa)*xx0[:,0]+np.sin(aa)*xx0[:,1],
                       -np.sin(aa)*xx0[:,0]+np.cos(aa)*xx0[:,1],xx0[:,2]),axis=1)
            ds=np.linalg.norm(u[:,None]-fixed,axis=2)
            lo,up=ds.min(axis=0),ds.max(axis=0);k=lo<2*t;count+=int(k.sum())
            if k.any():
                cost=2*t*np.arcsin(np.minimum(1.,lo[k]/(2*t)))
                emax=max(emax,float(np.max((up[k]**2-cost**2)/(up[k]**2+cost**2))))
                if emax>1.e-6:return 'materialShortcut',None
    return 'pass',dict(o=list(o),Dlower=D,Dupper=hi,C=C,trueCoreMark=mark,capChord=s,
                       sigmaLower=gap,tauTrial=t,ratioDiagnostic=mark/D,shortcut=eMax(emax),shortCount=count,
                       score=(hi-D)+.12*min(.6,gap))


def eMax(x):return float(x)


def main():
    words=qmc.Sobol(9,scramble=True,seed=18191).random_base2(13)
    low0=np.array([2.02,.89,.245,.34,.008,0.,.67,-.30,-.22])
    hi0=np.array([2.49,1.20,.405,.62,.11,2*np.pi,2.30,.30,.22])
    counts={};good=[]
    for v in low0+words*(hi0-low0):
        tag,z=screen(v,4,12);counts[tag]=counts.get(tag,0)+1
        if tag=='pass':good.append(z)
    good.sort(key=lambda z:-z['score']);pool=[]
    for z in good:
        if all(abs(z['o'][0]-p['o'][0])+.6*abs(z['o'][1]-p['o'][1])+abs(z['o'][6]-p['o'][6])>.075 for p in pool):
            pool.append(z)
        if len(pool)==24:break
    fine=[]
    for z in pool:
        tag,r=screen(z['o'],20,80,True)
        if r is None:r=dict(o=z['o'])
        fine.append(dict(tag=tag,**r))
    fine.sort(key=lambda z:-z.get('score',-2))
    print('CYLINDER_HARD '+json.dumps(dict(counts=counts,fineCount=len(pool),fineCounts={n:sum(x['tag']==n for x in fine) for n in sorted({x['tag'] for x in fine})},accepted=fine[:6])),flush=True)
    json.dump(dict(allCoarse=good,wholeFine=fine),open('cylindrical_disk_hardware_trials.json','w'))


if __name__=='__main__':main()
