"""Real two-coordinate torus re-registration, with exact global orientation guards.

The target chart is held fixed for each candidate. Both time-dependent trial
coordinates come from the image metric. A minimum-energy correction constrains
the reported witness values and optionally their first metric jets. The saved
integer controls define one actual C4 periodic chart at each time; the inverse
and both material second derivatives are evaluated by the chain rule.
"""
from fractions import Fraction
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse,linalg
from scipy.sparse.linalg import splu
import r940_couple_every_adjacent_cartesian_torus_time_with_polar_lower_stretches_exact_upper_operator_norm_and_retained_double_contacts as joint
last=joint.last;fix=last.fix;Q=2**24;NX=42;NY=24

def basis(p):
    ij=[];w=[]
    for ax,n in enumerate((NX,NY)):
        x=(p[:,ax]%1)*n;i=np.floor(x).astype(int)[:,None]+np.arange(-2,4);y=x[:,None]-i+3
        ij.append(i%n);w.append([np.nan_to_num(last.SP(y,nu=j),nan=0.)*n**j for j in range(3)])
    col=(ij[0][:,:,None]*NY+ij[1][:,None,:]).reshape(-1).astype(np.int32)
    row=36*np.arange(len(p)+1,dtype=np.int32)
    return [sparse.csr_matrix(((w[0][a][:,:,None]*w[1][b][:,None,:]).ravel(),col,row),shape=(len(p),NX*NY))
            for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
def fields(b,c):
    d=np.stack([a@c for a in b],axis=1)
    d[:,1:3]+=np.eye(2)
    return d
def solve_chart(G,b):
    J=np.sqrt(np.linalg.det(G));C=J[:,None,None]*np.linalg.inv(G)
    X,Y=b[1:3];A=X.T@(X.multiply(C[:,0,0,None])+Y.multiply(C[:,0,1,None]))+Y.T@(X.multiply(C[:,0,1,None])+Y.multiply(C[:,1,1,None]))
    q=X.T@C[:,0,:]+Y.T@C[:,1,:];t=np.zeros((NX*NY,2));t[1:]=splu(A[1:,1:].tocsc()).solve(-q[1:]);return t-t.mean(0)
def geom(W):return W[:,1:3]@W[:,1:3].swapaxes(1,2)
class Movie(joint.Movie):
    def __init__(self):
        super().__init__()
        z=np.load(next(Path('coupled').rglob('jointly-coupled-polar-stretch-world-field-on-all-native-time-knots.npz')))
        if not np.array_equal(z['kn'],self.kn):raise ArithmeticError('saved clocks')
        self.extra[:]=z['extra']
def clamped(m,base,chart,marks,t,bt,mp):
    F0=fields(bt,base);Ft=fields(bt,chart);G=geom(m.raw(t,marks));lg=np.linalg.cholesky(G)
    gau=m.target.lower(marks);M=F0[:,1:3]@np.linalg.inv(Ft[:,1:3])
    A=np.linalg.solve(gau,M@lg);u,s,v=np.linalg.svd(A);R=u@v
    JJ=gau@R@np.linalg.inv(lg);Jgoal=np.linalg.solve(JJ,F0[:,1:3])
    return chart+mp@np.concatenate((F0[:,0]-Ft[:,0],Jgoal[:,0]-Ft[:,1],Jgoal[:,1]-Ft[:,2]))
def minjac(c):
    # A differentiated cardinal B-spline is a convex combination of adjacent
    # coefficient differences, including both adjacent linear time coefficients.
    # The complete seven-by-seven stencil contains every active coefficient.
    c=c.reshape(-1,NX,NY,2);n=len(c);dx=NX*(c-np.roll(c,1,axis=1));dy=NY*(c-np.roll(c,1,axis=2))
    A=np.stack([dx[:,:,:,0]+Q,dx[:,:,:,1],dy[:,:,:,0],dy[:,:,:,1]+Q],axis=-1)
    if abs(A).max()>=2**30:raise ArithmeticError('integer bound')
    lo=A.copy();hi=A.copy()
    for i in range(-3,4):
        for j in range(-3,4):
            Z=np.roll(A,(i,j),axis=(1,2));lo=np.minimum(lo,Z);hi=np.maximum(hi,Z)
    if n>1:lo,hi=np.minimum(lo[:-1],lo[1:]),np.maximum(hi[:-1],hi[1:])
    def prod(i,j):
        return np.array([X[:,:,:,i]*Y[:,:,:,j] for X in (lo,hi) for Y in (lo,hi)])
    det=prod(0,3).min(0)-prod(1,2).max(0)
    return int(det.min())

def compose(m,t,p,b0,ct,maxsteps=12):
    # Lifts, rows indexed by the source coordinate. The actual torus map uses
    # the same unique inverse lift. A numerical residual accompanies all jets.
    r=fields(basis(p),b0);target=p+r[:,0];x=p.copy()
    for j in range(maxsteps):
        q=fields(basis(x),ct);err=x+q[:,0]-target;size=np.max(abs(err))
        if size<4e-12:break
        step=np.linalg.solve(q[:,1:3].swapaxes(1,2),err[:,:,None])[:,:,0]
        x-=step*np.minimum(1.,.12/(1e-16+np.max(abs(step),axis=1)))[:,None]
    if size>3e-10:raise ArithmeticError(('inverse material lift',size))
    J=r[:,1:3]@np.linalg.inv(q[:,1:3])
    U=q[:,[3,4,4,5]].reshape(-1,2,2,2)
    cu=np.einsum('pai,pbj,pijd->pabd',J,J,U,optimize=True)[:,[0,0,1],[0,1,1]]
    sj=(r[:,3:]-cu)@np.linalg.inv(q[:,1:3])
    w=m.raw(t,x%1);h=w[:,[3,4,4,5]].reshape(-1,2,2,3)
    Y=w.copy();Y[:,1:3]=J@w[:,1:3];Y[:,3:]=np.einsum('pai,pbj,pijd->pabd',J,J,h,optimize=True)[:,[0,0,1],[0,1,1]]+sj@w[:,1:3]
    return Y,float(size)
def evaluate(m,b0,ct,times,p):
    L=m.lower(p);out=[];err=0
    for t in times:
        c=last.old.saved.blend(m.kn,ct,t)
        W,e=compose(m,t,p,b0,c);T=L@W[:,1:3];val=np.linalg.eigvalsh(T@T.swapaxes(1,2));err=max(err,e)
        out.append([float(abs(val-1).max()),float(abs(np.log(val)).max()),float(np.mean(np.log(val)**2))])
    marks=[compose(m,t,m.parent.m.base.ms,b0,c)[0][:,0] for t,c in zip(m.kn[[0,-1]],ct[[0,-1]])]
    v=np.asarray(out)
    return dict(relative=float(v[:,0].max()),log=float(v[:,1].max()),rms=float(np.sqrt(v[:,2].mean())),macro=float(last.base.macro(marks,m.parent.m.base.weights)),inverse_residual=err)
def main():
    tic=time.monotonic();m=Movie();p=fix.pts(155,87,.333,.571);b=basis(p)
    marks=m.parent.m.base.ms;bt=basis(marks);U=sparse.vstack(bt[:3],format='csr')
    # Smooth interpolation of all finite jets in the common material coordinates.
    sx=sparse.kron(sparse.diags([-np.ones(NX),np.ones(NX-1),[1]],[0,1,1-NX]),sparse.eye(NY),format='csr')
    sy=sparse.kron(sparse.eye(NX),sparse.diags([-np.ones(NY),np.ones(NY-1),[1]],[0,1,1-NY]),format='csr')
    H=(.025*sparse.eye(NX*NY)+sx.T@sx+sy.T@sy).tocsc()
    X=splu((H.T@H).tocsc()).solve(U.T.toarray());P=X@np.linalg.pinv(U@X,rcond=1e-12)
    L=m.target.lower(p);tc=solve_chart(L@L.swapaxes(1,2),b);raw=[];jets=[]
    for h in m.kn:
        q=solve_chart(geom(m.raw(h,p)),b);raw.append(q);jets.append(clamped(m,tc,q,marks,h,bt,P))
    raw=np.asarray(raw);jets=np.asarray(jets)
    # Finite rational coefficients and a verified lower bound on the determinant
    # are the sole global chart acceptance criteria before physical re-evaluation.
    cases=[];p0=fix.pts(63,37,.771,.411);ts=np.unique(np.r_[m.kn,(m.kn[1:]+m.kn[:-1])/2,np.linspace(m.kn[0],m.kn[-1],23)])
    choice=None;score=1e30;kept=[]
    for mix,c in [('native',raw),('fixed_mark_jets',jets)]:
        for a in (1.,.75,.5,.25,.125,0.):
            if a==0 and mix!='native':continue
            co=np.rint(Q*a*c).astype(np.int64);ref=np.rint(Q*a*tc).astype(np.int64)
            low=min(minjac(co),minjac(ref[None]))
            if low<=0:
                cases.append(dict(type=mix,a=a,det=low));continue
            val=evaluate(m,ref/Q,co/Q,ts,p0);cases.append(dict(type=mix,a=a,det=low,price=val))
            print('TWO ENTIRE ORIENTED MATERIAL CHARTS',cases[-1],flush=True)
            if val['macro']>=.3*last.DMAX+.005 and val['relative']<score:
                choice=len(cases)-1;score=val['relative'];kept=[ref,co]
    if choice is None:raise ArithmeticError('even the identity failed the original marker budget')
    hp=fix.pts(107,61,.631,.267);ht=np.unique(np.r_[m.kn,np.linspace(m.kn[0],m.kn[-1],99)])
    zh=np.zeros_like(kept[0]);before=evaluate(m,zh,np.zeros_like(kept[1]),ht,hp)
    held=evaluate(m,kept[0]/Q,kept[1]/Q,ht,hp);selected=cases[choice]
    if held['relative']>=before['relative'] or held['macro']<.3*last.DMAX+.005:
        kept=[zh,np.zeros_like(kept[1])];held=before;selected=dict(type='identity_after_independent_gate',a=0.,det=Q**2)
    summary=dict(selected=selected,independent_initial=before,independent_actual=held,trial_times=len(ts),independent_times=len(ht),denominator=Q,
                 required_macro=.3*last.DMAX+.005,seconds=time.monotonic()-tic)
    np.savez_compressed('two-global-positive-material-chart-lifts-on-the-continued-cartesian-worlds.npz',source=kept[0],image=kept[1],time=m.kn,Q=Q,raw_all=raw,clamped_all=jets,reference=tc,parent=48125694870)
    Path('complete-mark-clamped-period-lifts-and-both-independent-registered-world-metrics.json').write_text(json.dumps(dict(summary=summary,cases=cases)))
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)
if __name__=='__main__':main()
