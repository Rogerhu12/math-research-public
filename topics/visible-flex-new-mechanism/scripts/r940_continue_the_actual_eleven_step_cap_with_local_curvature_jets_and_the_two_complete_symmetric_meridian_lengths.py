"""Continue the eleven accepted shapes, adding localized curvature control and complete meridian loads."""
from pathlib import Path
import json,time
import numpy as np
import r940_solve_the_whole_new_shoulder_cap_boundary_value_problem_in_world_positions_and_one_radial_metric as solve
cap=solve.cap;prev=cap.previous
OUT="new-local-curvature-and-entire-meridian-continuation-of-the-eleven-step-cap"

def take_centers(grid,sh):
    ns=len(grid.s);nu=grid.nu
    K=np.max(abs(sh["k"]),axis=1);G=np.max(abs(sh["log"]),axis=1)
    ids=np.arange(ns*nu).reshape(ns,nu)[:,:nu//4+1].ravel();z=[]
    for values,number in ((K,7),(G,4)):
        selected=0
        for i in ids[np.argsort(-values[ids])]:
            s=grid.s[i//nu];t=2*np.pi*(i%nu)/nu
            if min(s,grid.d.stop-s)<.15:continue
            if any(((s-a)/.37)**2+((t-b)/.29)**2<1 for a,b in z):continue
            z.append((s,t));selected+=1
            if selected==number:break
    return np.asarray(z)
def packet(s,u,center,angle,rad,ang,mode,c):
    ds=(s[:,None]-center)/rad;out=[np.zeros((len(s),len(u))) for _ in range(6)]
    for t,sg in ((angle,1.),(-angle,-1. if c==2 else 1.),(np.pi-angle,-1. if c==0 else 1.),(np.pi+angle,-1. if c!=1 else 1.)):
        x=u[None]-t;dist=ds*ds+2*(1-np.cos(x))/ang**2
        w=np.maximum(0.,1-dist);f=w**4;f1=-4*w**3;f2=12*w*w
        a=2*ds/rad;b=2*np.sin(x)/ang**2
        if mode==0:g=1.;gs=gss=gu=guu=0.
        elif mode==1:g=ds;gs=1/rad;gss=gu=guu=0.
        elif mode==2:g=ds*ds;gs=2*ds/rad;gss=2/rad**2;gu=guu=0.
        else:g=2*(1-np.cos(x))/ang**2;gs=gss=0.;gu=b;guu=2*np.cos(x)/ang**2
        k=(f*g, f1*a*g+f*gs, f1*b*g+f*gu,
           (f2*a*a+f1*2/rad**2)*g+2*f1*a*gs+f*gss,
           f2*a*b*g+f1*(a*gu+b*gs),(f2*b*b+f1*2*np.cos(x)/ang**2)*g+2*f1*b*gu+f*guu)
        for j,term in enumerate(k):out[j]+=sg*term
    return out
class Enriched(cap.Definition):
    def __init__(self,f,centers):
        super().__init__(f,radial=17,angular=7);self.was=self.nw
        self.old_coord=self.coord.copy();self.old_frequency=self.frequency.copy()
        self.feature=[]
        for i,(s,u) in enumerate(centers):
            rad=min(.63 if i%2==0 else .46,.8*s,.8*(self.stop-s))
            ang=.44 if i%2==0 else .33
            for c in range(3):
                # Reflection parity makes these coordinates identically zero on the two symmetry axes.
                if (abs(u)<1e-12 and c==2) or (abs(u-np.pi/2)<1e-12 and c==0):continue
                for m in (0,1,2,3):self.feature.append((s,u,rad,ang,m,c))
        self.coord=np.r_[self.old_coord[:-1],[v[-1] for v in self.feature],self.old_coord[-1]].astype(int)
        self.frequency=np.r_[self.old_frequency[:-1],[1/v[3] for v in self.feature],0.]
        self.nw=len(self.coord);self.n=self.nw+self.nh
    def basis(self,s,theta):
        n=self.nw;self.nw=self.was
        try:base,D=super().basis(s,theta)
        finally:self.nw=n
        local=[np.empty((len(s)*len(theta),len(self.feature))) for _ in range(6)]
        for p,feat in enumerate(self.feature):
            for k,a in enumerate(packet(s,theta,*feat)):local[k][:,p]=a.ravel()
        return [np.column_stack((a[:,:-1],v,a[:,-1])) for a,v in zip(base,local)],D
def axial_response(grid,sh):
    s=grid.s;n=grid.nu;d=grid.d;ss=np.r_[s,d.S]
    weights=np.r_[(ss[1]-ss[0])/2,(ss[2:]-ss[:-2])/2,(ss[-1]-ss[-2])/2]
    curves=[];rows=[]
    for th in (0,n//4):
        ix=np.arange(len(s))*n+th;v=sh["T"][ix,0];speed=np.linalg.norm(v,axis=1);t=v/speed[:,None]
        # The final interval is physically planar with constant meridian speed. Only a uniform pole translation is active there.
        L=np.r_[speed,d.flat]@weights
        dr=np.sum(weights[:-1,None]*grid.B[1][ix]*t[:,d.coord],axis=0)/L
        curves.append(float(L));rows.append(dr)
    return curves,np.r_[rows[0]-rows[1],np.zeros(d.nh)]
def normal_speed_rows(grid,sh):
    d=grid.d;n=grid.nu;g=sh["G"];ratio=g[:,0,1]/g[:,1,1]
    vv=sh["T"][:,0]-ratio[:,None]*sh["T"][:,1];square=np.sum(vv*vv,axis=1)
    vals=np.log(square).reshape(len(grid.s),n)
    info=[]
    for ir,line in enumerate(vals):
        j=ir*n+int(np.argmax(line));k=ir*n+int(np.argmin(line))
        f=[]
        for i in (j,k):
            der=2*vv[i,d.coord]*(grid.B[1][i]-ratio[i]*grid.B[2][i]/sh["r"][i])/square[i]
            f.append(der)
        info.append((np.r_[.5*(f[0]-f[1]),np.zeros(d.nh)],float((line.max()-line.min())/2)))
    return info
def install(grid):
    def extra(sh):
        runs=normal_speed_rows(grid,sh);lens,jac=axial_response(grid,sh);v=np.log(lens[0]/lens[1])
        return [(r,0,y) for r,y in runs]+[(np.sign(v)*jac,0,abs(v))]
    def pressure(sh):
        runs=normal_speed_rows(grid,sh);lens,jac=axial_response(grid,sh);v=np.log(lens[0]/lens[1])
        ids=np.argsort([a[1] for a in runs])[-16:]
        return [(jac,v,2.2)]+[(runs[i][0],runs[i][1],.38/len(ids)) for i in ids]
    grid.additional_rows=extra;grid.global_response=pressure
def measures(grid,sh):
    lens,_=axial_response(grid,sh);runs=normal_speed_rows(grid,sh);k=int(np.argmax([q[1] for q in runs]))
    return dict(two_entire_axis_lengths=lens,axis_absolute_log_ratio=abs(np.log(lens[0]/lens[1])),
        maximum_ring_Schur_half_log=runs[k][1],worst_s=float(grid.s[k]))
def main():
    start=time.perf_counter()
    [f]=list(Path("actual-cap").rglob(cap.roof.OUT+".npz"))
    [q]=list(Path("eleven-actual").rglob(solve.OUT+"-checkpoint.npz"))
    with np.load(q) as a:
        if int(a["accepted_count"])!=11:raise ValueError("the eleven actual coefficient updates are required")
        old=a["accepted_coefficients"]
    _,state,_=prev.load_front();d0=cap.Definition(f,17,7)
    s=np.unique(np.r_[np.linspace(0.,d0.stop,55),np.linspace(0.,1.65,42),np.linspace(1.65,1.695,9),d0.S-d0.ri/2])
    ref=solve.Grid(d0,state,s,64);sh,_,_,_=ref.geometry(old,False);cent=take_centers(ref,sh);del ref,sh
    d=Enriched(f,cent);grid=solve.Grid(d,state,s,64);install(grid)
    x=np.r_[old[:d0.nw-1],np.zeros(len(d.feature)),old[d0.nw-1:]]
    sh,cloud,pairs,st=grid.geometry(x);initial=measures(grid,sh)
    rec=dict(complete=False,previous_actual_accepted=11,accepted=0,previous_run=48291436721,
       checkpoint_source="exact original physical root, eleven accepted coefficient updates, new local coefficients initialized at zero",
       parent=st,initial_global_quantities=initial,compact_field_count=len(d.feature),new_centers=cent.tolist(),history=[])
    def save():
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",accepted_coefficients=x,additional_accepted=rec["accepted"],centers=cent,
            original_parent_coefficients=old,exact_local_features=np.asarray(d.feature))
    rec["true_focal_rolling_and_spectral_derivative_errors"]=solve.check_derivatives(grid,x,sh,cloud,pairs)
    rng=np.random.default_rng(21247);v=rng.normal(size=d.n)*.0003
    analytic=axial_response(grid,sh)[1]@v;price=[]
    for sign in (-1,1):
        sp=grid.geometry(x+sign*1e-5*v,False)[0];l,_=axial_response(grid,sp);price.append(np.log(l[0]/l[1]))
    err=float(abs((price[1]-price[0])/2e-5-analytic))
    if err>3e-7:raise ArithmeticError(("whole meridian differential",err))
    rec["meridian_response_FD"]=err;save();print("NEW LOCAL CAP FIELDS ON THE ACTUAL ELEVEN-STEP PARENT",st,initial,err,flush=True)
    trust=.041
    for it in range(14):
        dx,info=solve.propose(grid,x,sh,cloud,pairs,st,trust);line=dict(solve=info,trials=[]);rec["history"].append(line)
        if dx is None:save();break
        chosen=None;oldscore=solve.score(st)+.25*abs(np.log(axial_response(grid,sh)[0][0]/axial_response(grid,sh)[0][1]))
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            try:R=grid.geometry(x+a*dx)
            except (ArithmeticError,np.linalg.LinAlgError):line["trials"].append([a,"singular"]);continue
            data=R[-1];lens,_=axial_response(grid,R[0]);cost=solve.score(data)+.25*abs(np.log(lens[0]/lens[1]))
            line["trials"].append([a,data,lens])
            if solve.risk(st)<=1 and solve.risk(data)>1:continue
            if st["diameter"]<=10.1 and data["diameter"]>10.1:continue
            if data["peak"]>st["peak"]+.09 or cost>=oldscore-2e-6:continue
            if chosen is None or cost<chosen[0]:chosen=cost,a,R
        if chosen is None:
            trust*=.55;save()
            if trust<.006:break
            continue
        _,a,(sh,cloud,pairs,st)=chosen;x=x+a*dx;rec["accepted"]+=1
        line.update(actual_alpha=a,actual=st,global_quantities=measures(grid,sh))
        trust=min(.10,trust*(1.19 if a>=.125 else .88));save()
        print("ACTUAL LOCAL CAP STEP",it,a,st,line["global_quantities"],flush=True)
    del grid,sh,cloud,pairs
    fine=np.unique(np.r_[np.linspace(0,d.stop,98),np.linspace(0,1.65,72),np.linspace(1.65,1.695,15),d.S-d.ri/2])
    check=solve.Grid(d,state,fine,128);sh,_,_,held=check.geometry(x)
    rec.update(complete=True,selected=st,independent_cover=held,final_global_quantities=measures(check,sh),
        exact_defining_coefficients_in_checkpoint=True,wall_seconds=time.perf_counter()-start);save()
    print("COMPLETE LOCAL CURVATURE AND AXIAL GEODESIC RETURN",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)
if __name__=="__main__":main()
