"""Register the actual whole torus in both harmonic coordinates and evaluate the complete two-tensor."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.ndimage import spline_filter
import math
import r940_evaluate_all_six_jets_of_genuine_local_world_area_corrections_on_the_thick_rational_torus as phys

UNIT=2**34
B=BSpline.basis_element(np.arange(7,dtype=float),extrapolate=False)
DB=B.derivative()
OFF=np.arange(-2,4)


def coefficients(o):
    if not hasattr(o,'real_chart_c'):
        p=o.U-phys.grid(*o.shape)
        c=np.stack([spline_filter(p[:,:,i],order=5,mode='grid-wrap') for i in range(2)],axis=-1)
        if np.max(abs(c))>2:raise ArithmeticError('unexpected chart amplitude')
        o.real_chart_c=np.rint(c*UNIT).astype(np.int64)
    return o.real_chart_c


def sample(o,p):
    n,m=o.shape;c=coefficients(o);x=(p[:,0]-1/8)*n;y=p[:,1]*m
    a=np.floor(x).astype(int);b=np.floor(y).astype(int)
    u=x[:,None]-a[:,None]+3-OFF;v=y[:,None]-b[:,None]+3-OFF
    U=B(u);V=B(v);du=n*DB(u);dv=m*DB(v)
    ids=(a[:,None]+OFF)%n;js=(b[:,None]+OFF)%m
    z=c[ids[:,:,None],js[:,None,:]].astype(float)/UNIT
    fun=p+np.einsum('pi,pijc,pj->pc',U,z,V,optimize=True)
    g=np.stack((np.einsum('pi,pijc,pj->pc',du,z,V,optimize=True),
        np.einsum('pi,pijc,pj->pc',U,z,dv,optimize=True)),axis=1)+np.eye(2)
    return fun,g


def delta(x):return (x+.5)%1-.5


def lift(o,positions):return sample(o,positions)[0]


def inverse(o,targets):
    p=targets.copy();err=1.
    for it in range(30):
        u,g=sample(o,p);f=delta(u-targets)
        err=float(abs(f).max())
        if err<3.e-11:break
        z=np.linalg.solve(g.swapaxes(-1,-2),f[:,:,None])[:,:,0]
        old=np.linalg.norm(f,axis=1)
        step=np.minimum(1,.14/np.maximum(np.linalg.norm(z,axis=1),1e-15))
        for back in range(9):
            rr=delta(sample(o,p-step[:,None]*z)[0]-targets)
            bad=(np.linalg.norm(rr,axis=1)>old*(1-1e-8))&(old>1e-12)
            if not bad.any():break
            step[bad]*=.5
        p-=z*step[:,None]
    if err>=3.e-7:raise ArithmeticError('periodic chart inverse residual '+str(err))
    return p,sample(o,p)[1],err


def extraction():
    t=[]
    for k in range(6):
        row=[]
        for o in OFF:
            h=3-int(o)
            row.append(sum((-1)**j*math.comb(6,j)*sum(math.comb(k,b)*(h-j)**(5-b)
                for b in range(k+1)) for j in range(h+1)))
        if sum(row)!=120 or min(row)<0:raise ArithmeticError('invalid rational cardinal extraction')
        t.append(row)
    return np.array(t,dtype=np.int64)


def box(c):
    n,m=c.shape[:2];T=extraction();den=14400*UNIT
    if int(abs(c).max())*14400*10*max(n,m)>=2**62:raise ArithmeticError('net overflow')
    hats=np.empty((n,m,6,6,2),np.int64)
    for i,x in enumerate(OFF):
        for j,y in enumerate(OFF):hats[:,:,i,j]=np.roll(c,(-x,-y),axis=(0,1))
    P=np.einsum('ai,xyijd,bj->xyabd',T,hats,T,optimize=True)
    a=5*n*np.diff(P,axis=2);b=5*m*np.diff(P,axis=3)
    lo=np.stack((den+a[:,:,:,:,0].min((2,3)),a[:,:,:,:,1].min((2,3)),
        b[:,:,:,:,0].min((2,3)),den+b[:,:,:,:,1].min((2,3))),axis=-1)
    hi=np.stack((den+a[:,:,:,:,0].max((2,3)),a[:,:,:,:,1].max((2,3)),
        b[:,:,:,:,0].max((2,3)),den+b[:,:,:,:,1].max((2,3))),axis=-1)
    return lo,hi


def certify(fields):
    b=[box(c) for c in fields];minimum=None;left=0
    for (a,c),(d,e) in zip(b,b[1:]):
        x=np.minimum(a,d).reshape(-1,4).astype(object);y=np.maximum(c,e).reshape(-1,4).astype(object)
        lo=np.minimum.reduce([p[:,0]*q[:,3] for p in (x,y) for q in (x,y)])
        hi=np.maximum.reduce([p[:,1]*q[:,2] for p in (x,y) for q in (x,y)])
        v=lo-hi;left+=int(np.sum(v<=0));vv=int(min(v));minimum=vv if minimum is None else min(vv,minimum)
    return dict(numerator=str(minimum),denominator=str((14400*UNIT)**2),positive_everywhere=left==0,
        lower=minimum/(14400*UNIT)**2,unresolved=left,cells=(len(fields)-1)*fields.shape[1]*fields.shape[2])

def shared_shift(periods):
    lab=phys.ANCHORS
    z0=lift(periods[0],lab)
    # A fixed initial choice, reused during differentiating the physical field.
    return np.array([delta(lift(o,lab)-z0).mean(0) for o in periods])


def spectral(A,B):
    C=np.linalg.cholesky(B);D=np.linalg.solve(C,A)
    V=np.linalg.solve(C,D.swapaxes(-2,-1)).swapaxes(-2,-1)
    return np.linalg.eigvalsh((V+V.swapaxes(-2,-1))*.5)


def complete(scenes,coeff,periods,shifts,use_world,report_marks=True):
    n,m=periods[0].shape;q=phys.grid(n,m).reshape(-1,2)
    z0=lift(periods[0],phys.ANCHORS);G=[];marked=[];diag=[];det=[];rawG=[]
    for k,(o,shift) in enumerate(zip(periods,shifts)):
        goal=np.concatenate((q,z0))+shift
        coords,dU,err=inverse(o,goal)
        W=use_world(scenes[k],coords,coeff[k])
        T=W[:,1:3];t=np.linalg.solve(dU,T)
        g=t[:-2]@t[:-2].swapaxes(-2,-1)
        H=o.H/np.sqrt(np.linalg.det(o.H))
        density=np.sqrt(np.linalg.det(g))
        trial=density[:,None,None]*np.linalg.inv(H)
        vals=spectral(g,trial)
        diag.append([float(abs(np.log(vals)).max()),float(err)])
        det.append(float(np.linalg.det(dU).min()));G.append(g)
        marked.append(W[-2:,0])
    g=np.array(G);M=g.mean(0);mv=spectral(g,M[None])
    d=np.linalg.norm(np.array(marked)[:,1]-np.array(marked)[:,0],axis=1)
    worst=0.
    for a in (range(len(g)) if len(g)<=19 else np.linspace(0,len(g)-1,19).astype(int)):
        vals=spectral(g,g[a][None]);worst=max(worst,float(abs(np.log(vals)).max()))
    return dict(relative_peak=float(abs(mv-1).max()),max_abs_log=float(abs(np.log(mv)).max()),
        log_rms=float(np.sqrt(np.mean(np.log(mv)**2))),necessary_log_half_pair=worst/2,
        necessary_relative_from_pair=float(np.tanh(worst/2)),min_interpolated_harmonic_det=min(det),
        max_conformal_reconstruction_log=max(z[0] for z in diag),max_inverse_error=max(z[1] for z in diag),
        registered_initial_chord=float(d[0]),registered_terminal_chord=float(d[-1]),
        registered_half_difference=float(abs(d[-1]-d[0])/2))
