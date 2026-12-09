"""Extend the two repaired axial profiles to the full current disk and reprice the resulting world."""
from pathlib import Path
import json,time
import numpy as np
from scipy.interpolate import BPoly
import r940_fit_both_complete_symmetry_meridians_of_the_new_cap_as_equal_length_curves_with_curvature_and_diameter_constraints as axes
import r940_continue_the_actual_eleven_step_cap_with_local_curvature_jets_and_the_two_complete_symmetric_meridian_lengths as local
cap=local.cap;roof=cap.roof;previous=cap.previous
OUT="whole-closed-cap-with-new-physical-axial-length-balancing-and-directed-curvature-profiles"
class Parent:
    def __init__(self):
        [f]=list(Path("actual-cap").rglob(roof.OUT+".npz"));[p]=list(Path("actual-local").rglob(local.OUT+"-checkpoint.npz"))
        [rp]=list(Path("actual-local").rglob(local.OUT+".json"));r=json.loads(rp.read_text())
        if not r["complete"]:raise ValueError("the local finite physical continuation is incomplete")
        with np.load(p) as a:
            centers=a["centers"];self.x=a["accepted_coefficients"];self.done=int(a["additional_accepted"])
            self.features=a["exact_local_features"]
        if self.done!=r["accepted"]:raise ValueError("the returned local checkpoint and manifest disagree")
        self.d=local.Enriched(f,centers);self.front=previous.load_front()
        if np.max(abs(np.array(self.d.feature)-self.features))>0:raise ValueError("the saved local field definitions differ")
        self.total=self.d.S;self.ri=self.d.ri;self.D=self.d.stop;self.flat=self.d.flat
        self.lp=self.total-self.ri-1.65;self.A=1.65
    def physical(self,s,nu):
        ids=np.arange(nu)*(2048//nu);d=self.d;theta=2*np.pi*ids/2048
        W,h=d.original(s,ids);x=self.x;w=x[:d.was-1].reshape(3,d.nr,7)
        rr=[np.nan_to_num(d.bs(s,nu=k),nan=0.) for k in range(3)];lift=roof.smooth(s/(.7*d.stop))
        for j,(dr,du) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            for c in range(3):
                freq=2*np.arange(7)+(c!=1)
                basis=freq[:,None]**du*np.cos(theta[None]*freq[:,None]+du*np.pi/2-(c==2)*np.pi/2)
                W[:,:,j,c]+=(rr[dr]@w[c])@basis
            if du==0:W[:,:,j,1]+=(x[d.nw-1]*lift[dr]/(.7*d.stop)**dr)[:,None]
        for a,par in zip(x[d.was-1:d.nw-1],d.feature,strict=True):
            if not a:continue
            for j,v in enumerate(local.packet(s,theta,*par)):
                W[:,:,j,par[-1]]+=a*v
        q=x[d.nw:];h[:,0]+=rr[0]@q[:d.nr]+lift[0]*q[-1];h[:,1]+=rr[0]@q[d.nr:2*d.nr]+lift[0]*q[-1]
        return W,h
def centered_delta(subject,curve,x,s,nu,W):
    ids=(0,nu//4);delta=[]
    for j,i in enumerate(ids):
        true=curve.concrete(x,j,s,subject.total,subject.D,subject.flat)
        old=np.take(W[:,i][:,[0,1,3]],(0 if j==0 else 2,1),axis=2)
        diff=true-old
        # Freeze all three boundary traces exactly. The interval is localized to the first two percent of the cap.
        clip,d,dd=roof.phase(s,0,.075)
        delta.append(np.stack((clip[:,None]*diff[:,0],clip[:,None]*diff[:,1]+d[:,None]*diff[:,0],
                clip[:,None]*diff[:,2]+2*d[:,None]*diff[:,1]+dd[:,None]*diff[:,0]),axis=1))
    return delta
def span(delta,theta,gamma):
    # Circles at the regular pole have identical physical slopes in x and z.
    a,b=delta
    C=np.cos(theta);S=np.sin(theta)
    horiz=(C*(C*C+gamma*S*S),S*(S*S+gamma*C*C))
    res=np.empty((len(a),3,len(theta),3))
    for j in range(3):
        res[:,j,:,0]=a[:,j,0,None]*horiz[0]
        res[:,j,:,2]=b[:,j,0,None]*horiz[1]
        res[:,j,:,1]=a[:,j,1,None]*C*C+b[:,j,1,None]*S*S
    return previous.six(res)
class Sample:
    def __init__(self,sub,s,nu):
        self.sub=sub;self.s=s;self.nu=nu;self.angle=2*np.pi*np.arange(nu)/nu
        self.W,self.h=sub.physical(s,nu);self.rad=sub.total-s
    def candidate(self,curve,x,gamma):
        return span(centered_delta(self.sub,curve,x,self.s,self.nu,self.W),self.angle,gamma)
    def fast(self,W):
        data=previous.geom(W,self.rad)
        if data is None:return None
        G,N,K,ar=data
        D=2*float(np.linalg.norm(W[:,:,0],axis=-1).max())
        r=1.01*float(np.max(abs(K)))
        u=G[:,:,0,0]-G[:,:,0,1]**2/G[:,:,1,1]
        shear=float(.5*np.max(np.log(u.max(1)/u.min(1))))
        sc=np.exp(-self.h);lg=float(np.max(abs(np.log(np.linalg.eigvalsh(sc[:,None,:,None]*G*sc[:,None,None,:])))))
        return dict(focal=r,diameter=D,rank=float(ar.min()),original_comparison=lg,ring_normal_half_log=shear)
    def exact(self,W,tip,pair_angle=64):
        sub=self.sub
        G,N,K,ar=previous.geom(W,self.rad);metric,ideal=roof.fixed_metric(self.s,sub.total,G,sub.flat)
        h=metric(self.s);sc=np.exp(-h);logs=np.log(np.linalg.eigvalsh(sc[:,None,:,None]*G*sc[:,None,None,:]))
        class D:pass
        d=D();d.F=np.zeros((self.nu,3));d.total=sub.total;d.tip=tip
        # All unchanged hard rings, both mirrored copies, and the complete cap sample are included.
        pr=np.unique(np.r_[np.arange(0,len(self.s),max(1,len(self.s)//36)),len(self.s)-1])
        P,n=previous.folded_samples(d,self.s[pr],W[pr],sub.front[1],pair_angle)
        rates,feet=previous.all_normal_pairs(P,n)
        step=np.r_[self.s,sub.total]
        axis=[]
        for k in (0,self.nu//4):
            length=np.linalg.norm(W[:,k,1],axis=1)
            axis.append(float(np.trapezoid(np.r_[length,sub.flat],step)))
        return dict(focal=1.01*float(abs(K).max()),ordinary=rates[0],opposite=rates[1],diameter=2*float(np.linalg.norm(P,axis=1).max()),
                    log_peak=float(abs(logs).max()),rms=float(np.sqrt(np.mean(logs*logs))),minimum_area=float(ar.min()),
                    axis_lengths=axis,axis_log=float(abs(np.log(axis[0]/axis[1]))),feet=feet,number_ball_points=len(P)),metric
def score(q):
    return 6*max(0.,max(q[k] for k in ("focal","ordinary","opposite"))-.994)+4*max(0.,q["diameter"]-10.075)+q["log_peak"]+.55*q["rms"]+.7*q["axis_log"]
def main():
    started=time.perf_counter();p=Parent();S=p.total
    s=np.unique(np.r_[p.d.nodes[:-1],np.linspace(0,S-p.ri,28),S-p.ri/2])
    coarse=Sample(p,s,128);probe=p.d.original(np.array([0.]),np.array([0,512]))[0][0]
    b=[np.take(probe[i,[0,1,3]],(j,1),axis=1) for i,j in ((0,0),(1,2))]
    tip=p.physical(np.array([S]),16)[0][0,0,0,1]
    original,old_h=coarse.exact(coarse.W,tip);axislen=original["axis_lengths"]
    curve=axes.Curves(b,p.ri*p.flat,max(axislen),tip)
    candidates,feasible=curve.solve()
    if not feasible:
        keep=sorted(candidates,key=lambda v:3*v["equality"]+max(0.,-v["least_inequality"])+.01*v["objective"])
        feasible=[np.asarray(i["coefficients"]) for i in keep[:2]]
    rec=dict(complete=False,accepted=0,physical_ancestors=[48285914252,48289270579,48290597864,48291436721],additional_parent_steps=p.done,
             original=original,axis_attempts=candidates,accepted_axis_roots=sum(k["equality"]<5e-8 and k["least_inequality"]>-3e-7 for k in candidates),tests=[])
    def save():Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
    save();print("ACTUAL TWO CLAMPED AXIAL PROFILES",original,[(e["equality"],e["least_inequality"],e["length"],e["pole"]) for e in candidates],flush=True)
    trial=[]
    for i,coef in enumerate(feasible):
        for g in (-.1,.4,1.,1.5):
            d=coarse.candidate(curve,coef,g)
            for a in (1.,.75,.5,.25,.125,.0625,.03125):
                W=coarse.W+a*d;v=coarse.fast(W)
                if v is None:continue
                sort=5*max(0.,v["focal"]-.994)+4*max(0.,v["diameter"]-10.075)+.65*v["original_comparison"]+.3*v["ring_normal_half_log"]
                trial.append((sort,i,g,a,v))
    # Retain different amplitudes, including the fully moved position, even if its geometry is poor.
    order=sorted(trial);chosen=order[:7]
    for amp in (1.,.5,.25,.125,.0625):
        arr=[q for q in order if q[3]==amp]
        if arr and arr[0] not in chosen:chosen.append(arr[0])
    selected=None
    for _,i,g,a,v in chosen:
        coef=feasible[i];dw=coarse.candidate(curve,coef,g);w=coarse.W+a*dw
        ht=float(tip+a*(coef[1]-tip));actual,_=coarse.exact(w,ht);item=dict(coeff_number=i,gamma=g,alpha=a,actual=actual);rec["tests"].append(item);save()
        if actual["diameter"]>10.1 or score(actual)>=score(original)-2e-5:continue
        if selected is None or score(actual)<selected[0]:selected=(score(actual),i,g,a,coef,actual)
    if selected is None:
        rec.update(complete=True,wall_seconds=time.perf_counter()-started)
        save();print("COMPLETE AXIAL CALIBRATION AND ACTUAL FULL CAP RESULT",rec["accepted"],rec["tests"],flush=True);return
    _,i,g,a,coef,actual=selected
    nodes=np.unique(np.r_[p.d.nodes,p.d.extra_knots,np.linspace(0,p.D,98),.075,p.total])
    pieces=[]
    for start in range(0,len(nodes),4):
        sd=nodes[start:start+4];w,_=p.physical(sd,2048)
        dW=span(centered_delta(p,curve,coef,sd,2048,w),2*np.pi*np.arange(2048)/2048,g)
        pieces.append((w+a*dW)[:,:,[0,1,3]].transpose(0,2,1,3))
    Wrad=np.concatenate(pieces)
    # The defining physical curve and its controls remain separate from this dense transferable representation.
    rec.update(complete=True,accepted=1,selected=actual,alpha=a,gamma=g,axis_control=coef.tolist(),parent_global_radial_system_repriced=True,
       wall_seconds=time.perf_counter()-started)
    best=coarse.W+a*coarse.candidate(curve,coef,g);_,metric=coarse.exact(best,float(tip+a*(coef[1]-tip)))
    np.savez_compressed(OUT+".npz",radial_nodes=nodes,position_radial_twojets=Wrad,common_metric_nodes=metric.x,
        common_log_metric_bernstein=metric.c,full_material_width=p.total,flat_speed=p.flat,flat_radius=p.ri,
        pole_height=tip+a*(coef[1]-tip),axis_parameters=coef,axis_mix=a,angular_interpolation=g,exact_local_source=p.features,
        original_local_coefficients=p.x,material_angle=2*np.pi*np.arange(2048)/2048)
    save();print("COMPLETE AXIAL CALIBRATION AND ACTUAL FULL CAP RESULT",rec["accepted"],actual,flush=True)
if __name__=="__main__":main()
