"""Direct two-meridian shape preparation and full physical extension of a saddle pole."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.optimize import least_squares
from scipy.integrate import cumulative_simpson
import sys,hashlib,json
import r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions as cap
import r940_reverse_the_space_waist_torsion_before_the_axes_and_lift_the_actual_signed_caps_on_the_same_screw as turn
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import solve,Grid,check,log,hits,norm,proj
from r940_reverse_the_space_waist_torsion_before_the_axes_and_lift_the_actual_signed_caps_on_the_same_screw import Switch,Rim
class Mirrors:
    def __init__(self,cfg):
        self.cfg=cfg;self.m=m=cfg["angle_count"]
        self.arc=arc=Switch(cfg["w"],cfg["eps"])
        X,T,N,V,c,p=arc.strip(np.array([-1.,1.]),cfg["edge"])
        self.start=X[:,2]
        self.rad=X[[0,1],[0,1]]
        self.angles=np.arctan2(V[:,2],-V[[0,1],[0,1]])
        y=np.arange(1,m)/m
        init=(1-y)*self.angles[:,None]+np.array([[.67],[.04]])*np.sin(2*np.pi*y)+np.array([[.24],[.02]])*np.sin(np.pi*y)
        self.seed=np.r_[1.78,.54,init.ravel()]
    def pair(self,q,n):
        L,H=q[:2]
        s=np.linspace(0,1,n+1)
        u=q[2:].reshape(2,-1)
        # Cardinal cubics with zero start derivative and a straight reflection at the pole.
        P=np.column_stack([u[:,0],(3*self.angles-u[:,0])/2,u,np.zeros(2),-u[:,-1]])
        B=BSpline(np.arange(-3,self.m+4)/self.m,P.T,3)
        angle=B(s);c=-B(s,1)/L
        sn,cs=np.sin(angle),np.cos(angle)
        r=self.rad[None,:]-L*cumulative_simpson(cs,x=s,axis=0,initial=0)
        z=self.start[None,:]+L*cumulative_simpson(sn,x=s,axis=0,initial=0)
        W=self.cfg["star_weights"][2]
        R=self.cfg["R"]
        star=sn*(r-R*sn)+W*cs*(z-R*cs)
        return s,r,z,c,angle,star
    def residual(self,q,n):
        cfg=self.cfg;L,H=q[:2]
        s,r,z,c,angle,star=self.pair(q,n)
        amp=n**-.5;pos=lambda t:np.maximum(0.,t).ravel()
        return np.r_[8*r[-1],8*(z[-1]-H),amp*np.r_[1.6*pos(.013-star),10*pos(np.hypot(r,z)-cfg["radius"]),
             2*pos(.28*(1-s[:,None])-r),1.6*pos(abs(c)*cfg["R"]-.982),.0009*np.diff(c,axis=0).ravel()]]
    def get(self):
        cfg=self.cfg
        x=self.seed.copy()
        for n in [64,144]:
            u=least_squares(self.residual,x,args=(n,),bounds=(np.r_[1.33,cfg["min_height"],np.full(len(x)-2,-3.08)],
                  np.r_[2.73,1.312,np.full(len(x)-2,3.10)]),max_nfev=103,ftol=1.e-11,xtol=1.e-12)
            x=u.x
        s,r,z,c,a,star=self.pair(x,3072)
        log("MERIDIAN_FIT",cost=float(u.fun@u.fun),L=x[0],H=x[1],angle=self.angles.tolist(),
            endpoints=np.r_[r[-1],z[-1]-x[1]].tolist(),peak=float(abs(c).max()*cfg["R"]),
            radius=float(np.max(np.hypot(r,z))),star=float(star.min()),pole=c[-1].tolist(),
            inter=float(np.min(c[:,0]*c[:,1])))
        return x,s,r,z,c

def jacobi(cfg,s,r,z,c,fitted):
    # Find a simultaneous angular radius. This is a finite search and does not assume a sign for K.
    knots=np.asarray(cfg["knots"]);n=len(knots)-2
    basis=BSpline(np.r_[[0.]*5,knots,[1.]*5],np.eye(len(knots)+4)[:,3:-3],5)
    L=fitted[0];o=np.pi/4
    def work(y):
        a1=CubicSpline(s,c)(y)
        rr=CubicSpline(s,r)(y);zz=CubicSpline(s,z)(y)
        base=cap.piece(y,0)+L*o*cap.piece(1-y,1)
        second=(cap.piece(y,0,2)+L*o*cap.piece(1-y,1,2))/L**2
        B=basis(y);D=basis(y,2)/L**2
        gap=.5*np.sqrt(np.sum(rr**2,axis=1)+(zz[:,0]-zz[:,1])**2)
        Dmax=np.min(abs(a1),axis=1)/cfg["R"]
        # Last variable is a common physical slack on J''.
        A=np.vstack([D-Dmax[:,None]*B,-D-Dmax[:,None]*B,-B])
        b=np.r_[Dmax*base-second,Dmax*base+second,base-gap]
        return A,b,base,B,second,D,gap
    y=hits(knots,[.014,.232,.518,.75,.93])
    # Put near zeros into the training grid. Exactly coincident roots are harmless.
    for j in (0,1):
        v=CubicSpline(s,c[:,j]).roots(extrapolate=False)
        y=np.unique(np.r_[y,v[(v>0)&(v<1)]])
    A,b,*_=work(y)
    T=np.c_[A,-np.r_[np.ones(2*len(y)),np.zeros(len(y))]]
    h=cap.piece(np.array([1.]),0,3)[0]-L*o*cap.piece(np.array([0.]),1,3)[0]
    target=o*L**3*c[-1,0]*c[-1,1]-h
    eq=np.r_[basis(1.,3),0.][None,:]
    from scipy.optimize import linprog
    raw=linprog(np.r_[np.zeros(n),1.],A_ub=T,b_ub=b,A_eq=eq,b_eq=[target],
        bounds=[(None,None)]*n+[(0,None)],method='highs')
    if not raw.success:
        log("MIRROR_JACOBI",reason=raw.message)
        return np.zeros(n)
    keep=raw.x[-1]
    # Choose the least oscillating fit among samples at that slack by paying an absolute curvature cost.
    _,_,_,_,q,D,_=work(y)
    A2=np.column_stack([A,np.zeros((len(A),len(y)))])
    Z=np.eye(len(y))
    F=np.vstack([A2,np.c_[D,-Z],np.c_[-D,-Z]])
    b2=np.r_[b-T[:,-1]*(keep+2.e-6),-q,q]
    alt=linprog(np.r_[np.zeros(n),np.ones(len(y))],A_ub=F,b_ub=b2,
                A_eq=np.r_[basis(1.,3),np.zeros(len(y))][None,:],b_eq=[target],
                bounds=[(None,None)]*n+[(0,None)]*len(y),method='highs')
    out=alt.x[:n] if alt.success else raw.x[:n]
    g=np.linspace(.0007,.9993,4037)
    A,b,base,B,q,D,gap=work(g)
    j=base+B@out
    err=(A@out-b).reshape(3,-1)
    log("MIRROR_JACOBI",slack=float(keep),angle_short=float(err[2].max()),
        max_second=float(err[:2].max()),pole_K=float(c[-1,0]*c[-1,1]),
        least=float(j.min()),max=float(j.max()),critical=float(g[err[:2].max(axis=0).argmax()]))
    return out if j.min()>0 else np.zeros(n)

def prepare(cfg,dest):
    model=Mirrors(cfg)
    fitted,s,r,z,c=model.get()
    cfg["scale"]=fitted[0]
    rim=Rim(cfg,cfg["w"],cfg["eps"])
    cfg["pole"]=np.r_[fitted[1],c[-1]].tolist()
    yy=hits(np.array(cfg["knots"]),[.03,.22,.45,.631,.911])
    obj=Grid(rim,cfg,yy,np.array([0,rim.n//4]),True)
    x=np.r_[cfg["pole"],np.zeros(obj.total-3)]
    x[3:3+obj.k]=jacobi(cfg,s,r,z,c,fitted)
    X=obj.jets(x)[0][0].reshape(len(yy),2,3)
    target=X.copy()
    for i in range(2):
        target[:,i,i]=CubicSpline(s,r[:,i])(yy)
        target[:,i,2]=CubicSpline(s,z[:,i])(yy)
    target-=X
    R=np.linalg.lstsq(obj.B,target.reshape(len(yy),-1),rcond=None)[0].reshape(obj.k,2,3)
    # Extending just by the two cardinal mirror traces preserves all seam and pole jets.
    phi=np.arange(cfg["na"]+1)*np.pi/(2*cfg["na"])
    ix=np.rint(np.linspace(0,rim.n//4,cfg["na"]+1)).astype(int)
    phi=ix*2*np.pi/rim.n
    ptr=obj.nu
    for d in range(3):
        M=cap.angular(ix*8./rim.n,cfg["na"],d)[0].toarray()
        if d==0:G=np.outer(R[:,0,0],np.cos(phi))
        if d==1:G=np.outer(R[:,1,1],np.sin(phi))
        if d==2:G=np.outer(R[:,0,2],np.cos(phi)**2)+np.outer(R[:,1,2],np.sin(phi)**2)
        S=G@np.linalg.pinv(M).T
        l=obj.sizes[d]
        x[ptr:ptr+l]=S.ravel()
        ptr+=l
    Y=obj.jets(x)[0][0].reshape(len(yy),2,3)
    log("MERIDIAN_INSERT",axis=float(np.max(norm(Y-X-target))),**obj.evaluate(x,info=True))
    path=dest/"tangent-controls-of-both-axes.npz"
    np.savez_compressed(path,fitted=fitted,x=x,scale=cfg["scale"])
    log("MERIDIAN_SHA",sha=hashlib.sha256(path.read_bytes()).hexdigest())
    return x,rim
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    cfg.update(cfg["schedule"][0])
    x,rim=prepare(cfg,dest)
    n=rim.n
    report=[]
    for k,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        obj=Grid(rim,cfg,y,ix,True)
        if x is None:x=np.r_[cfg['pole'],np.zeros(obj.total-3)]
        log("SCREW_INIT",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        del obj
        f=dest/f'from-two-meridians-{k}.npz'
        np.savez_compressed(f,x=x,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        log("SCREW_SAVE",stage=k,sha=sha)
        test=check(rim,cfg,x)
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'entire-tilted-strip-test.json').write_text(json.dumps(report,indent=2))
        log("SCREW_HOLDOUT",**row)
if __name__=='__main__':main()
