"""The excursion of a timed cap profile as exact six material derivatives on the actual 25-step position."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import BPoly
import r940_extend_the_two_physical_equal_length_axis_profiles_over_the_entire_current_shoulder_cap_and_reprice_its_free_radial_metric as old
import r940_test_common_length_curvature_limited_shoulder_meridians_by_exact_unit_tangent_arcs_and_positive_duration_programs as arcs
import r940_evaluate_the_actual_twenty_five_step_cap_between_nodes_and_exchange_the_genuine_extreme_focal_sites as between
cap=old.cap
ORDER=between.ORDER


def radial_product(w,v):
    # Six jets ordered X, Xs, Xu, Xss, Xsu and Xuu. The scalar v depends only on s.
    f,g,h=(z[:,None] for z in v)
    ans=w.copy()
    ans[:,0]=f*w[:,0]
    ans[:,1]=f*w[:,1]+g*w[:,0]
    ans[:,2]=f*w[:,2]
    ans[:,3]=f*w[:,3]+2*g*w[:,1]+h*w[:,0]
    ans[:,4]=f*w[:,4]+g*w[:,2]
    ans[:,5]=f*w[:,5]
    return ans


def ellipse_jets(axes,u):
    ans=np.empty((len(u),6,3))
    for j,(dr,du) in enumerate(ORDER):
        shift=du*np.pi/2
        ca=np.cos(u+shift);sa=np.sin(u+shift)
        cc=((du==0)+(2**du)*np.cos(2*u+shift))/2
        ss=(du==0)-cc
        ans[:,j,0]=axes[:,0,dr,0]*ca
        ans[:,j,1]=axes[:,0,dr,1]*cc+axes[:,1,dr,1]*ss
        ans[:,j,2]=axes[:,1,dr,0]*sa
    return ans


class Profile:
    def __init__(self,p,record):
        self.p=p
        self.d=p.d
        self.rad=BPoly(p.d.world.c[:,:,[0,512],:],p.d.world.x)
        z=self.axes25(np.array([0.]))[0]
        axes=[arcs.Axis(z[i],record[k],rpole=p.ri*p.flat) for i,k in enumerate(("strong_program","weak_program"))]
        self.curve=arcs.EqualCurves(axes,record,p.ri*p.flat)
        self.record=record

    def axes25(self,s):
        p=self.p;d=p.d;co=p.x
        c=co[:d.was-1].reshape(3,d.nr,7)
        v=np.empty((len(s),2,3,2))
        for dr in range(3):
            rr=np.nan_to_num(d.bs(s,nu=dr),nan=0);lift=cap.roof.smooth(s/(.7*d.stop))[dr]/(.7*d.stop)**dr
            tab=self.rad(s,nu=dr)
            for ax,cc in ((0,0),(1,2)):
                angle=ax*np.pi/2
                for j,comp in enumerate((cc,1)):
                    f=2*np.arange(7)+(comp!=1)
                    w=tab[:,ax,comp]+(rr@c[comp])@np.cos(angle*f-(comp==2)*np.pi/2)
                    if comp==1:w+=co[d.nw-1]*lift
                    v[:,ax,dr,j]=w
        for coeff,feat in zip(co[d.was-1:d.nw-1],d.feature,strict=True):
            comp=feat[-1]
            for ax,cc in ((0,0),(1,2)):
                if comp not in (1,cc):continue
                vals=old.local.packet(s,np.array([ax*np.pi/2]),*feat)
                v[:,ax,:,int(comp==1)]+=coeff*np.stack([vals[0][:,0],vals[1][:,0],vals[3][:,0]],axis=1)
        return v

    def correction(self,s,u,w25,drop,width):
        us,inverse=np.unique(s,return_inverse=True);axis=self.axes25(us)
        v=np.stack([self.curve.concrete(None,i,us,self.p.total,self.p.D,self.p.flat) for i in (0,1)],axis=1)
        da=ellipse_jets((v-axis)[inverse],u)
        base=ellipse_jets(axis[inverse],u)-w25
        return radial_product(da,cap.roof.phase(s,0,.075))+drop*radial_product(base,cap.roof.phase(s,.08,width))


class Merger:
    def __init__(self):
        self.p=old.Parent()
        self.parent25=self.p.x.copy()
        [f]=list(Path("repaired-37").rglob("whole-cap-after-exchanging-the-original-off-grid-curvature-maxima-checkpoint.npz"))
        with np.load(f) as bank:
            self.parent37=bank["accepted_coefficients"]
            if int(bank["new_steps"])!=12 or np.any(self.parent25!=bank["original_coefficients"]):
                raise ValueError("the two worlds must share the same actual 25-step parent")
            self.retained=bank["retained_extreme_pairs"]
        [f]=list(Path("timed-arcs").rglob("common-length-timed-unit-arcs-and-the-genuine-complete-shoulder-cap.json"))
        r=json.loads(f.read_text())
        if r["accepted"]!=1:raise ValueError("missing the accepted complete arc pose")
        self.tested=r["selected"]
        self.profiles=[Profile(self.p,entry) for entry in r["axial_roots"]]
        self.reference_angles=np.arange(128)*2*np.pi/128

    def regular25(self,s,ids):
        # A uniform full ring is used internally. Taking a subset retains the same world.
        ids=np.asarray(ids,dtype=int)
        stride=int(np.gcd.reduce(np.r_[ids,2048]));nu=2048//stride
        w,h=self.p.physical(s,nu)
        return w[:,ids//stride].copy()

    def combined_parent(self,s,nu,profile,alpha,beta,drop,width):
        W25,_=self.p.physical(s,nu)
        self.p.x=self.parent37
        try:W37,_=self.p.physical(s,nu)
        finally:self.p.x=self.parent25
        u=2*np.pi*np.arange(nu)/nu
        ss=np.repeat(s,nu);uu=np.tile(u,len(s))
        delta=profile.correction(ss,uu,W25.reshape(-1,6,3),drop,width).reshape(W25.shape)
        return W25+beta*(W37-W25)+alpha*delta

    def combine_grid(self,s,nu):
        W25,_=self.p.physical(s,nu)
        self.p.x=self.parent37
        try:W37,_=self.p.physical(s,nu)
        finally:self.p.x=self.parent25
        return W25,W37


def smooth_target(s,g,d):
    # Use spaced physical samples and bounded local slopes at the two ends. No near-duplicate material nodes.
    v=np.array([old.previous.optimize_ring(gi)[:2] for gi in g]);v[-1]=np.log(d.flat)
    C=3.563707776334819
    Cp=3.502386102505648/20*np.sin(.6*1.1);Cpp=3.502386102505648/20*np.cos(.6*1.1)*.6
    v[0]=[0.,np.log(C/d.S)]
    delta=np.diff(v,axis=0)/np.diff(s)[:,None];m=np.zeros_like(v)
    a,b=delta[:-1],delta[1:];same=(a*b)>0
    m[1:-1]=np.where(same,(np.sign(a)+np.sign(b))*np.minimum(abs(a),abs(b))/2,0.)
    m[0]=[0.,Cp/C+1/d.S]
    second=np.zeros_like(v);second[0]=[0.,Cpp/C-(Cp/C)**2+1/d.S**2]
    return BPoly.from_derivatives(s,np.stack((v,m,second),axis=1))


class MixedParent:
    def __init__(self,bank,settings,metric,x):
        self.bank=bank;self.q=bank.p;self.x=x
        self.parent_run=[48295763007,48296948425];self.parent_steps=[37,26]
        self.d=old.local.Enriched(next(Path("actual-cap").rglob(cap.roof.OUT+".npz")),
            # Read identical feature centers from the actual parent checkpoint.
            np.load(next(Path("actual-local").rglob(old.local.OUT+"-checkpoint.npz")))["centers"])
        self.features=bank.p.features;self.make=settings
        self.total=self.d.S;self.ri=self.d.ri;self.D=self.d.stop;self.flat=self.d.flat;self.front=self.q.front
        self.d.metric=metric;self.d.mnodes=metric.x
        bare=self.d.original
        self.original25=self.q.d.original
        def unpack(s,ids):
            w,h=bare(s,ids)
            if not settings["alpha"]:return w,h
            v25=bank.regular25(s,ids);n=len(ids)
            q=bank.profiles[settings["program"]].correction(np.repeat(s,n),2*np.pi*np.tile(ids,len(s))/2048,
                                v25.reshape(-1,6,3),settings["drop"],settings["width"])
            return w+settings["alpha"]*q.reshape(w.shape),h
        self.d.original=unpack
        self.d.fixed_displacement=self.correction_on_points
        # The tip also changes by the same fixed axial offset. cap.Grid obtains it from world(S).
        self.tip_bias=settings["alpha"]*(bank.profiles[settings["program"]].record["height"]-self.q.physical(np.array([self.total]),4)[0][0,0,0,1]) if settings["alpha"] else 0.

    def correction_on_points(self,s,u,w,B):
        k=self.make
        if not k["alpha"]:return 0.
        d=self.d;w25=w.copy();x=self.bank.parent25
        for j,b in enumerate(B):
            for c in range(3):
                ind=np.flatnonzero(d.coord==c)
                w25[:,j,c]+=b[:,ind]@x[ind]
        return k["alpha"]*self.bank.profiles[k["program"]].correction(s,u,w25,k["drop"],k["width"])

    def physical(self,s,nu):
        # Preserve the exact full field, also for independent 512-angle evaluation.
        q=self.q;w25,_=q.physical(s,nu)
        q.x=self.x
        try:w,h=q.physical(s,nu)
        finally:q.x=self.bank.parent25
        k=self.make
        if k["alpha"]:
            delta=self.bank.profiles[k["program"]].correction(np.repeat(s,nu),2*np.pi*np.tile(np.arange(nu),len(s))/nu,
                            w25.reshape(-1,6,3),k["drop"],k["width"])
            w+=k["alpha"]*delta.reshape(w.shape)
        h=self.d.metric(np.minimum(s,self.d.stop));h[s>=self.d.stop]=np.log(self.flat)
        rr=np.nan_to_num(self.d.bs(s),nan=0);lift=cap.roof.smooth(s/(.7*self.d.stop))[0]
        v=self.x[self.d.nw:]
        h[:,0]+=rr@v[:self.d.nr]+lift*v[-1];h[:,1]+=rr@v[self.d.nr:2*self.d.nr]+lift*v[-1]
        return w,h
