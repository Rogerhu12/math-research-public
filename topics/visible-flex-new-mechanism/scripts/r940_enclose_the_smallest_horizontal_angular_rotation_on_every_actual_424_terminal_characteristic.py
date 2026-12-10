"""Directed-in-error characteristic midpoint integration. Strict error transport is independent of spatial interpolation of a curvature field."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_initialize_the_actual_424_seat_in_unit_asymptotic_coordinates import initialize,Q,U,pw
import math
def prepare_tail(cfg):
    # Direct bounds of the dedicated 4.24 belt theorem. These are in physical units.
    assert cfg['scale_num']==7 and cfg['scale_den']==5 and cfg['tail_den']==8192
    assert cfg['depth']==.31
    cfg.update(old_hmax=5.708,h_drift=.022,shear_drift=.016,speed=4.,
               Jbound=1.024,curvature=3.34,angle_derivative=492.,point_budget=1.51)
    return dict(d=.7,depth=.31,curvature=3.34,G=295,cauchy_scale=1.4)
def L2(v):return np.sqrt(np.sum(v*v,axis=-1))
def maxima(A,B,Y,P,Qq):return np.cross(A,B),np.einsum('ij,ij->i',A,B),(.5*(P-Qq))
def shifted(v,shift):return np.roll(v,shift,axis=0)
def solve(N,cfg,out):
    A,B,X,init=initialize(N,cfg);D=.5;scale=cfg.get('scale_num',1)/cfg.get('scale_den',1);Tcap=cfg.get('Tcap',.505);length=init['width'];h0=2*length/N;z=scale*cfg.get('depth',.42);radius=.295*scale
    # Precision margins below exceed binary64 error of elementary operations by four orders at each update.
    h=h0*(1+2e-13)+2*init['length_error']/N+1e-16;dh=h-h0
    W10,W20=init['W1'],init['W2'];eA=init['A0'];eO=eA;eX=init['X0']
    Y=np.zeros(N);P=A[:,2].copy();Qq=-P.copy();ygoal=np.sinh(D*z);J=np.cosh(D*z);cell=h/4+h/2
    def error(t,eA,eO,eX):
        # Every true derivative bound is uniform on [0,t+h]. P=Y_U/d,Q=Y_V/d.
        T=t+h;true_t=Q(str(T+1e-12));E=U(true_t.exp());ym=U(true_t.sinh());bm=U(true_t.cosh())
        W1=W10*E;W2=E*(W20+2*W10*W10*(E-1));L1=2*W1+1;L2A=4*W2+4*W1+2*L1
        F1A=2*L1;F2A=2*L1*L1+2*L2A
        O1=E*(W10+2*W10*(bm-1));O2=E*(W20+T*((2*W2+2*W1**2)*ym+4*W1*O1))
        L1O=2*O1+bm;F1O=L1O+2*L1*ym;L2O=4*O2+2*(O1+2*W1*ym)+F1O
        F2O=L2O+(2*L2A+2*L1**2)*ym+4*L1*L1O
        def Fa(e):return (2+e)*e
        def Fo(e,f):return (1+e)**2*f+(2+e)*e*ym
        ea=eA+h*Fa(eA)/2+h*h*F1A/8+1e-13+2*dh
        eo=eO+h*Fo(eA,eO)/2+h*h*F1O/8+1e-13+2*dh
        E1=eA+h*Fa(ea)+h**3*F2A/24+1e-13+2*dh
        O=eO+h*Fo(ea,eo)+h**3*F2O/24+1e-13+2*dh
        XX=eX+2*h*ea+h**3*2*L2A/24+1e-13+3*dh
        return E1*(1+1e-13),O*(1+1e-13),XX*(1+1e-13),W1,O1,bm,W2,O2,L2A,L2O
    nsteps=int(np.ceil(Tcap/h0));W1=W10;O1=W10;bm=1.

    # x-cells 0,...,N/4-1 on the first material quadrant. 
    n=N//4;ld=np.full((n,5),np.inf);ud=-ld.copy()
    lower=np.full(n,np.inf);upper=-lower.copy();count=np.zeros(n,dtype=int)
    prev=None
    for step in range(nsteps+1):
        if step%600==0:print("FULL_ANGULAR_CELL",step,nsteps,eA,eO,float(Y.min()),flush=True)
        if prev is not None:
            I=np.flatnonzero(abs(Y[:n]-ygoal)<=eO+bm*1.5*h+1e-10)
            if I.size:
                # Every possible depth-level point lives in one of these whole spacetime rectangles.
                eab=eA+h*h*(W2/4+L2A)/8+1e-10
                eoq=eO+h*h*(O2/4+L2O)/8+1e-10
                def corners(old,new):
                    return np.stack([old[I],old[I+1],new[I],new[I+1]],axis=1)
                aa,bb,pp,qq=[corners(s0,s1) for s0,s1 in zip(prev,(A,B,P,Qq))]

                def box(x,e):return np.stack([x.min(1)-e,x.max(1)+e],axis=1)
                def times(x,y):
                    z=x[:,:,None]*y[:,None,:]
                    return np.stack((z.min((1,2)),z.max((1,2))),axis=1)
                def neg(x):return -x[:,::-1]
                def col(x,j):return box(x[:,:,j],eab)
                ay=col(aa,1);by=col(bb,1)
                ax=col(aa,0);az=col(aa,2);bx=col(bb,0);bz=col(bb,2)
                pp=box(pp,eoq);qq=box(qq,eoq)
                num=.7*neg(times(pp,by)+times(qq,ay))+.7*np.sinh(.217)*(times(az,bx)+neg(times(ax,bz)))
                # True |A cross B| is Lipschitz in both unit variables. Clamp
                # only with the analytic principal curvature estimates (.7*rho).
                d0=(aa*bb).sum(axis=2)
                cov=.5*L2(np.ptp(aa,axis=1))*L2(np.ptp(bb,axis=1))+1e-12
                bot=d0.min(axis=1)-2*eab-eab**2-cov
                top=d0.max(axis=1)+2*eab+eab**2+cov
                den=np.sqrt(np.maximum(.01,1-np.maximum(abs(bot),abs(top))**2))
                den1=np.sqrt(1-np.maximum(0,np.maximum(bot,-top))**2)
                assert np.min(den)>.20
                ratio=times(num,np.stack((1/den1,1/den),axis=1))
                # No conversion to the 4096 numerical frame.
                assert pp.min()>0 and qq.max()<0
                assert pp.max()<J and (-qq).max()<J
                def radius(z):return np.sqrt((J/z)**2-1)/.7
                rl=radius(-qq[:,0]);ru=radius(-qq[:,1])
                sl=radius(pp[:,1]);su=radius(pp[:,0])
                hmin=.5*(rl+sl);hmax=.5*(ru+su)
                l=np.column_stack([rl,sl,hmin,ratio[:,0],den])
                u=np.column_stack([ru,su,hmax,ratio[:,1],den1])
                ld[I]=np.minimum(ld[I],l-1e-8);ud[I]=np.maximum(ud[I],u+1e-8)
                count[I]+=1

        if np.min(Y)-eO-bm*h/4-1e-10>ygoal:break
        prev=(A,B,P,Qq)
        C,dot,yv=maxima(A,B,Y,P,Qq);ah=shifted(A-h0/2*C,-1);bh=shifted(B+h0/2*C,1)
        yh=Y+h0/2*yv;ph=shifted(P-h0/2*dot*Y,-1);qh=shifted(Qq+h0/2*dot*Y,1)
        ch=np.cross(ah,bh);dhb=np.einsum('ij,ij->i',ah,bh);Y=Y+h0*.5*(ph-qh)
        P=shifted(P,-2)-h0*shifted(dhb*yh,-1);Qq=shifted(Qq,2)+h0*shifted(dhb*yh,1)
        A=shifted(A,-2,)-h0*shifted(ch,-1);B=shifted(B,2)+h0*shifted(ch,1)
        eA,eO,eX,W1,O1,bm,W2,O2,L2A,L2O=error(step*h,eA,eO,eX);assert max(eA,eO,eX)<.05

    assert np.min(Y)-eO-bm*h/4-1e-10>ygoal and count.min()>0
    assert np.isfinite(ld).all() and np.all(ud>=ld)
    path=out/'joint-constant-level-angles-and-characteristic-radii.npz'
    np.savez_compressed(path,ld=ld,ud=ud,count=count,dx=(length-init['length_error'])/N-1e-13)
    print(json.dumps(dict(initial=init,eab=eab,eoq=eoq,N=N,step=step,min_omega_over_C=float(ld[:,3].min()),
                          member=hashlib.sha256(path.read_bytes()).hexdigest())),flush=True)
    return np.load(path)

def terminal(data):
    from scipy.ndimage import maximum_filter1d
    ld=data['ld'];ud=data['ud'];dx=float(data['dx'])
    n=len(ld);ii=np.arange(n)
    # If the speed on a backward cone is bounded by m, localizing
    # the base to 2 m times the duration includes the common foot.
    m=np.full(n,4.0);base=np.maximum(ud[:,0],ud[:,1])
    for rep in range(6):
        size=np.ceil(2*m/8192/(.30*dx)+2).astype(int)
        x=np.empty(n)
        for k in np.unique(size):
            y=maximum_filter1d(base,size=2*k+1,mode='reflect')
            x[size==k]=y[size==k]
        m=np.minimum(m,.7*x+.0014)
    # Each p or q is strictly growing on its own constant-section ray.
    value=x-.0074
    vals=np.linspace(0,.5,5001)
    S=vals**4*(35-84*vals+70*vals**2-20*vals**3)
    z=np.minimum(5000,np.searchsorted(S,(value-.340)/3.89+1e-9))
    f=vals[z]
    rho1=np.where(value<.340,.162,.162+3.918*140*(f*(1-f))**3/.128)
    rho1=np.minimum(rho1,67)

    M=.7*x
    G0=np.minimum(295,(1.4*rho1+(1+M*M)*3.96)*np.exp(.024*(1+12*M)))
    G=np.minimum(295,G0*1.0013)
    # W=V_y-C T_y-beta h N_y. On a common characteristic its only
    # inhomogeneous terms are (D T_y+beta N_y)U/4J and (-D T_y+beta N_y)V/4J.
    h0=np.maximum(.322,ld[:,2]);h1=ud[:,2]
    q=ld[:,3]
    w=np.where(q>=0,q*h0/1.024,q*h1)-1e-9
    drift=.35*G/8192*1.00032
    lower=np.where(w>=0,w*.99968,w*1.00032)-drift
    exit_h=np.maximum(.3106,h0-.022)
    bound=np.minimum(0.,lower)*1.024*.983/exit_h-1.e-8
    kk=np.argsort(bound)
    records=np.stack([ld[:,0],ud[:,0],ld[:,1],ud[:,1],q,w,x,G0,drift,bound],axis=1)
    decile=[int(k) for k in np.unique(np.r_[kk[0],ii[::int(n/12)],n-1])]
    summary=dict(negative_floor=float(np.min(bound)),below=int(np.sum(bound<=-.0025)),worst=int(kk[0]),
                 sample={str(k):records[k].tolist() for k in decile})
    return records,summary

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    prepare_tail(cfg)
    data=solve(cfg['resolutions'][0],cfg,out)
    rec,summary=terminal(data);print(json.dumps(summary),flush=True)
    np.savez_compressed(out/'all-terminal-drift-estimates.npz',records=rec)
    (out/'full-result.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':main()
