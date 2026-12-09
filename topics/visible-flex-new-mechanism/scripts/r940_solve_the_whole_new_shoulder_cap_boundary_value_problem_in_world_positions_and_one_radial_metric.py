"""Physically correct the whole regular cap with all boundary two-jets clamped."""
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse
from scipy.interpolate import BPoly
import clarabel
import r940_differentiate_one_complete_clamped_cap_and_its_free_radial_tensor_in_all_three_world_coordinates as cap
previous=cap.previous
OUT="full-boundary-value-world-and-radial-metric-correction-on-the-new-2048-shoulder-cap"

class Grid:
    def __init__(self,d,state,s,angular):
        self.d=d;self.state=state;self.s=s;self.nu=angular;self.ids=np.arange(angular)*(2048//angular)
        self.W,self.h=d.original(s,self.ids);self.B,self.D=d.basis(s,2*np.pi*self.ids/2048)
        self.inds=[np.flatnonzero(d.coord==k) for k in range(3)]
        self.tip=float(d.world(d.S)[0,1])
    def value(self,x):
        n=len(self.s)*self.nu
        w=self.W.copy().reshape(n,6,3)
        for b,table in enumerate(self.B):
            for c,ix in enumerate(self.inds):w[:,b,c]+=table[:,ix]@x[ix]
        W=w.reshape(len(self.s),self.nu,6,3);h=self.h+self.D@x[self.d.nw:]
        return W,h
    def geometry(self,x,rolling=True):
        W,h=self.value(x);sh=cap.shell(W,h,self.s,self.d.S)
        cloud=cap.cloud(sh,W,self.d.S,self.s,self.state,self.ids,max(1,len(self.s)//32),max(1,self.nu//48),self.tip+x[self.d.nw-1])
        data=cap.rolling(cloud) if rolling else None
        dist=2*np.linalg.norm(sh["w"][:,0],axis=1)
        stats=dict(peak=float(abs(sh["log"]).max()),rms=float(np.sqrt(np.mean(sh["log"]**2))),
            focal=float(previous.R*np.max(abs(sh["k"]))),diameter=float(max(dist.max(),np.linalg.norm(self.state[...,11:14],axis=-1).max()*2,abs(self.tip+x[self.d.nw-1])*2)),
            area_lower=float(sh["rank"].min()))
        if data:stats.update(ordinary=data[0][0][0],opposite=data[1][0][0])
        return sh,cloud,data,stats
def risk(r):return max(r[k] for k in ("focal","ordinary","opposite"))
def score(r):
    return 7*max(0.,risk(r)-.993)+4*max(0.,r["diameter"]-10.075)+r["peak"]+.7*r["rms"]
def high_sites(values,ns,nu,nrow):
    all_ids=np.arange(ns*nu).reshape(ns,nu)
    # Preserve a complete radial track of angular extrema and add spatially scattered true peaks.
    quarter=all_ids[:,:nu//4+1];sel=np.take_along_axis(quarter,np.argsort(values[quarter],axis=1)[:,-nrow:],axis=1).ravel()
    more=quarter.ravel();ind=np.argsort(values[more])[-110:];return np.unique(np.r_[sel,more[ind]])
def price_pair(cl,item):
    P,N,ix,re=cl;_,i,j,op=item;d=P[j]-P[i];dd=d@d
    if not op:return 2*previous.R*abs(d@N[i])/dd
    a=d@(N[i]+N[j]);return previous.R*(abs(a)+np.hypot(a,np.linalg.norm(d)*np.linalg.norm(N[i]-N[j])))/dd
def check_derivatives(grid,x,sh,cl,pairs):
    d=grid.d;nr=d.n;R=np.random.default_rng(81936).normal(size=nr)*.003
    j,k=np.unravel_index(np.argmax(abs(sh["log"])),sh["log"].shape)
    jp,kp=np.unravel_index(np.argmax(abs(sh["k"])),sh["k"].shape)
    mr=cap.metric_row(d,sh,grid.B,grid.D,j,k,grid.nu)
    fr=cap.focal_row(d,sh,grid.B,jp,kp)
    analytical=[mr@R,fr@R[:d.nw]]
    candidates=[a[0] for a in pairs]
    for it in candidates:analytical.append(cap.foot_row(d,sh,grid.B,cl,it)@R[:d.nw])
    y=[]
    for sg in (-1,1):
        d0,cc,_,stats=grid.geometry(x+sg*1e-5*R,False)
        y.append([d0["log"][j,k],previous.R*abs(d0["k"][jp,kp]),*[price_pair(cc,it) for it in candidates]])
    err=abs((np.array(y[1])-y[0])/2e-5-analytical)
    if err.max()>3e-5:raise ArithmeticError(("whole-cap world shape derivative",err.tolist()))
    return err.tolist()
def propose(grid,x,sh,cl,pairs,st,trust):
    d=grid.d;P=d.n;ns=len(grid.s);nu=grid.nu;rows=[];bounds=[];metric_rows=[]
    def add(v,kind,b):
        a=np.zeros(P+3);a[:len(v)]=v;a[P+kind]=-1.;rows.append(a);bounds.append(b)
    for side,sg in ((0,-1),(1,1)):
        vals=sg*sh["log"][:,side]
        for j in high_sites(vals,ns,nu,3):
            g=cap.metric_row(d,sh,grid.B,grid.D,j,side,nu)
            add(sg*g,0,-vals[j]);metric_rows.append((g,sh["log"][j,side]))
    for side in (0,1):
        vals=previous.R*abs(sh["k"][:,side])
        for j in high_sites(vals,ns,nu,3):
            add(cap.focal_row(d,sh,grid.B,j,side),1,-vals[j])
    for family in pairs:
        for it in family:add(cap.foot_row(d,sh,grid.B,cl,it),1,-it[0])
    if hasattr(grid,"additional_rows"):
        for v,kind,value in grid.additional_rows(sh):
            add(v,kind,-value)
    X=sh["w"][:,0];dist=2*np.linalg.norm(X,axis=1)
    for j in high_sites(dist,ns,nu,1):
        u=X[j]/max(1e-14,np.linalg.norm(X[j]))
        add(2*u[d.coord]*grid.B[0][j],2,-dist[j])
    shape_now=risk(st)
    q=np.zeros(P+3);q[-3:]=[1.,7.,4.]
    small=np.linspace(0,len(metric_rows)-1,min(230,len(metric_rows))).astype(int)
    M=np.array([metric_rows[j][0] for j in small]);res=np.array([metric_rows[j][1] for j in small])
    masses=np.r_[.48*(1+(d.frequency/6)**4),np.full(d.nh,.15),[1e-7]*3]
    quad=np.diag(masses);quad[:P,:P]+=.24*(M.T@M)/len(M);q[:P]+=.24*M.T@res/len(M)
    if hasattr(grid,"global_response"):
        for row,value,weight in grid.global_response(sh):
            q[:P]+=weight*value*row;quad[:P,:P]+=weight*np.outer(row,row)
    lim=np.r_[trust/(1+(d.frequency/9)**2),np.full(d.nh,.18)]
    lower=np.r_[-lim,0.,.993,10.075];upper=np.r_[lim,st["peak"]+.12,max(.998,shape_now+.01),max(10.09,st["diameter"]+.003)]
    Ar=sparse.vstack((sparse.csr_matrix(np.asarray(rows)),sparse.eye(P+3),-sparse.eye(P+3)),format="csc")
    b=np.r_[bounds,upper,-lower]
    zero=np.r_[np.zeros(P),st["peak"],max(.993,shape_now),max(10.075,st["diameter"])]
    if np.max(Ar@zero-b)>1e-9:raise ArithmeticError("the clamped physical parent is missing from the constraint set")
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=100;opts.time_limit=150
    sol=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(quad),format="csc"),q,Ar,b,[clarabel.NonnegativeConeT(len(b))],opts).solve()
    if sol.x is None:return None,dict(status=str(sol.status))
    u=np.array(sol.x);gap=float((Ar@u-b).max())
    info=dict(status=str(sol.status),rows=len(rows),directions=P,predicted=u[-3:].tolist(),linear_violation=gap)
    if not np.isfinite(gap) or gap>1e-5:return None,info
    return u[:P],info
def save_object(d,x,settings):
    nodes=np.unique(np.r_[d.nodes,d.extra_knots]);ids=np.arange(2048);allrad=[]
    for i in range(0,len(nodes),5):
        w,_,_,_=d.sample(nodes[i:i+5],ids,x);allrad.append(w[:,:,[0,1,3],:].transpose(0,2,1,3))
    ms=np.unique(np.r_[d.mnodes,d.extra_knots,d.S]);hs=np.empty((len(ms),3,2))
    for k in range(3):
        hs[:,k]=d.metric(np.minimum(ms,d.mnodes[-1]),nu=k)
        hs[ms>=d.mnodes[-1],k]=np.log(d.flat) if k==0 else 0.
        rr=np.nan_to_num(d.bs(ms,nu=k),nan=0.);b=roof_smooth_deriv(ms,.7*d.stop,k)
        q=x[d.nw:];hs[:,k,0]+=rr@q[:d.nr]+b*q[-1];hs[:,k,1]+=rr@q[d.nr:2*d.nr]+b*q[-1]
    target=BPoly.from_derivatives(ms,hs)
    totalrad=np.concatenate(allrad);tip=float(totalrad[-1,0,0,1])
    np.savez_compressed(OUT+".npz",radial_nodes=nodes,position_radial_twojets=totalrad,common_metric_nodes=ms,
        common_log_metric_bernstein=target.c,flat_radius=d.ri,flat_speed=d.flat,pole_height=tip,
        full_material_width=d.S,material_angle=2*np.pi*ids/2048,accepted_coefficients=x,settings=settings,
        common_pole_log=float(np.log(d.flat)+x[-1]))
def roof_smooth_deriv(s,h,k):
    return cap.roof.smooth(s/h)[k]/h**k
def main():
    start=time.perf_counter()
    [f]=list(Path("actual-cap").rglob(cap.roof.OUT+".npz"))
    _,state,_=previous.load_front();d=cap.Definition(f,radial=17,angular=7)
    s=np.unique(np.r_[np.linspace(0.,d.stop,47),np.linspace(0.,1.65,33),np.linspace(1.65,1.695,8),d.S-d.ri/2])
    work=Grid(d,state,s,64);x=np.zeros(d.n)
    result=dict(complete=False,accepted=0,negative_collar_run=48285914252,physical_cap_run=48290597864,
        actual_world_variables=d.nw,comparison_variables=d.nh,history=[])
    def save():
        Path(OUT+".json").write_text(json.dumps(result,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",accepted_coefficients=x,accepted_count=result["accepted"])
    sh,cl,pairs,st=work.geometry(x);result["parent"]=st;result["directional_FD"]=check_derivatives(work,x,sh,cl,pairs);save()
    print("NEW COMPLETE CAP FINITE VARIATIONS AND ACTUAL INITIAL GEOMETRY",st,result["directional_FD"],flush=True)
    trust=.095
    for it in range(11):
        dx,info=propose(work,x,sh,cl,pairs,st,trust);row=dict(linear=info,trials=[]);result["history"].append(row)
        if dx is None:save();break
        take=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            try:data=work.geometry(x+a*dx)
            except (ArithmeticError,np.linalg.LinAlgError):row["trials"].append([a,"rank"]);continue
            new=data[-1];row["trials"].append([a,new]);v=score(new)
            if (risk(st)<=1 and risk(new)>1) or (st["diameter"]<=10.1 and new["diameter"]>10.1):continue
            if new["peak"]>st["peak"]+.10 or v>=score(st)-2e-6:continue
            if take is None or v<take[0]:take=(v,a,data)
        if take is None:
            trust*=.45;save()
            if trust<.012:break
            continue
        _,a,(sh,cl,pairs,st)=take;x=x+a*dx;result["accepted"]+=1;row["actual_alpha"]=a;row["accepted"]=st
        trust=min(.13,trust*(1.12 if a>=.25 else .85))
        save();print("ACCEPTED TRUE COMPLETE CAP WORLD AND SHARED METRIC",it,a,st,flush=True)
    independent=np.unique(np.r_[np.linspace(0.,d.stop,91),np.linspace(0.,1.65,66),np.linspace(1.65,1.695,13),d.S-d.ri/2])
    check=Grid(d,state,independent,128)
    sh,cl,pr,actual=check.geometry(x);j,k=np.unravel_index(np.argmax(abs(sh["k"])),sh["k"].shape)
    actual["worst_focal_depth_angle"]=[float(independent[j//128]),2*np.pi*(j%128)/128]
    result.update(complete=True,selected_work=st,independent_angular_radial_cover=actual,wall_seconds=time.perf_counter()-start)
    save();save_object(d,x,[17,7])
    print("COMPLETE REAL CLAMPED CAP AND FREE RADIAL METRIC",json.dumps({k:v for k,v in result.items() if k!="history"}),flush=True)
if __name__=="__main__":main()
