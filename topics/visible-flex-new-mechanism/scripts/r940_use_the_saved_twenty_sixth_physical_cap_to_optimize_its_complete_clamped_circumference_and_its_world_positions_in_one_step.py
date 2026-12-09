"""Restore the actual 26th physical cap and solve for its complete metric circumference and world position together."""
from pathlib import Path
import json,time
import numpy as np
import r940_enclose_both_stretches_while_the_physical_cap_and_its_complete_curvature_limited_radial_metric_move_together as joint
parent=joint.parent
fresh=joint.fresh
base=joint.base
prior=parent.prior
OUT="repaired-physical-twenty-sixth-cap-and-mobile-clamped-intrinsic-circumference"


class CachedFrame:
    def __init__(self,b,H):
        R=H.circle
        s,u=b.ss,b.uu
        w,ang,j,_=H.chart.full(s,u);j[:,:,1]/=(H.total-s)[:,None]
        a=H.speed.speed(w)
        self.G0=np.einsum("ni,nj->nij",a[:,None]*j[:,0],a[:,None]*j[:,0])
        self.G1=np.einsum("ni,nj->nij",j[:,1],j[:,1])
        t=np.clip(H.speed.length(w)*R.cells/R.L,0,R.cells)
        self.B=R.b(t);self.D=R.b(t,nu=2)*(R.cells/R.L)**2;self.flat=w>=R.stop
        self.tail=H.speed.flat*(H.total-w[self.flat])
    def set(self,b,c):
        C=self.B@c;C[self.flat]=self.tail
        if C.min()<=0:raise ArithmeticError("new circumference lost rank")
        b.L=np.linalg.inv(np.linalg.cholesky(self.G0+self.G1*C[:,None,None]**2))
        if hasattr(b,"K"):
            b.K=-(self.D@c)/C;b.K[self.flat]=0.


def main():
    start=time.perf_counter();p,_=base.registered.restore();H=base.FixedMetric(p)
    [source]=list(Path("repaired-world").rglob(parent.OUT+"-checkpoint.npz"))
    [fj]=list(Path("repaired-world").rglob(parent.OUT+".json"));old=json.loads(fj.read_text())
    with np.load(source) as f:
        if not old["complete"] or int(f["new_steps"])!=11:raise ValueError("the completed eleventh successor is required")
        x=f["accepted_coefficients"];centers=f["original_centers"];contacts=f["new_contacts"];ret=f["retained"]
    w=fresh.ContactWorld(p,centers,contacts);ptr=fresh.between.Points(p.d)
    if len(x)!=w.nw:raise ArithmeticError("physical basis order changed")
    pe=np.asarray(old["independent"]["material_peaks"]);pe[:,1]=fresh.quarter(pe[:,1])
    retained=np.unique(np.round(np.vstack((ret,pe)),10),axis=0)
    s0=np.unique(np.r_[np.linspace(0,p.D,65),np.linspace(1.52,1.81,19),p.total-.46*p.ri])
    s1=np.unique(np.r_[np.linspace(0,p.D,77),np.linspace(1.625,1.755,15),pe[:,0],p.total-.29*p.ri])
    banks=[base.Bank(p,w,H,s0,64,True),base.Bank(p,w,H,s1,128,True)]
    n=p.d.nodes
    dd=np.unique(np.r_[np.linspace(0,p.D,93),n[:-1],(n[:-1]+n[1:])/2,(3*n[:-1]+n[1:])/4,pe[:,0],p.total-.37*p.ri])
    dense=fresh.Dense(p,w,H,dd[dd<p.total],256)
    cache=[CachedFrame(b,H) for b in [*banks,dense]]
    c=H.coeff.copy();orig=c.copy();trust=.024
    rec=dict(complete=False,actual_parent_run=48304855050,physical_directions=w.nw,clamped_radial_directions=len(c)-6,
             parent_quantity=old["independent"],accepted=0,history=[])
    def save():
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",world=x,circumference=c,original_circumference=orig,
                           old_centers=centers,contacts=contacts,retained=retained,accepted=rec["accepted"])
    def setbase(y):
        H.coeff=y
        for b,k in zip([*banks,dense],cache):k.set(b,y)
    for it in range(14):
        setbase(c)
        W=dense.value(x);vals,m=dense.metrics(W)
        s,u,k=fresh.focus(dense,vals,9)
        s,u=fresh.refine(p,w,H,ptr,s,u,k,x,2)
        s,u=parent.unique(np.r_[s,retained[:,0]],np.r_[u,retained[:,1]])
        b=fresh.Sites(p,w,H,ptr,s,u);bc=CachedFrame(b,H)
        allbanks=banks+[b];data=[bb.calc(x) for bb in allbanks];before=prior.combine([m,*[v["statistics"] for v in data]])
        if it==0:
            rec["parent"]=before;save();print("RESTORED PHYSICAL AND INTRINSIC PARENT",json.dumps(before),flush=True)
        step,info=joint.direction(allbanks,data,w,H,trust,before)
        row=dict(before=before,direction=info,trials=[]);rec["history"].append(row);save()
        if step is None:
            trust*=.56
            if trust<.001:break
            continue
        dx,dc=step;dw=dense.value(x+dx)-W;best=None
        for a in (1.,.65,.4,.25,.125,.0625,.03125):
            y=x+a*dx;cc=c.copy();cc[3:-3]+=a*dc
            try:cert=H.circle.interval_proof(cc)
            except ArithmeticError:continue
            setbase(cc);bc.set(b,cc)
            val,z=dense.metrics(W+a*dw);direct=b.calc(y,False)
            st=prior.combine([z,direct["statistics"]]);rr=dict(alpha=a,true=st);row["trials"].append(rr)
            if st["focal"]>.998 or st["diameter"]>10.095 or st["log"]>=before["log"]+.0001:continue
            st=prior.combine([st,*[bb.calc(y)["statistics"] for bb in banks]])
            if parent.summary(st)>.998 or st["diameter"]>10.095 or prior.merit(st)>=prior.merit(before)-1.e-5:continue
            if best is None or prior.merit(st)<best[0]:best=(prior.merit(st),a,st,val,y,cc,cert)
        if best is not None:
            _,a,st,val,y,cc,cert=best
            H.coeff=cc
            s,u,k=fresh.focus(dense,val,8);s,u=fresh.refine(p,w,H,ptr,s,u,k,y,3)
            check=fresh.Sites(p,w,H,ptr,s,u).calc(y,False)
            final=prior.combine([st,check["statistics"]])
            if parent.summary(final)<=.998 and prior.merit(final)<prior.merit(before)-1.e-5:
                x,c=y,cc;retained=np.unique(np.round(np.vstack((retained,np.c_[s,u])),10),axis=0)
                if len(retained)>195:
                    b0=fresh.Sites(p,w,H,ptr,retained[:,0],retained[:,1])
                    rr=b0.calc(x,False);v=np.c_[1.01*abs(rr["sh"]["k"]),-rr["log"][:,0],rr["log"][:,1]]
                    retained=retained[np.unique(np.concatenate([np.argsort(v[:,j])[-45:] for j in range(4)]))]
                rec["accepted"]+=1;row.update(alpha=a,actual=final,curvature_certificate=cert)
                save();print("NEW ACTUAL PHYSICAL WORLD AND FULL RADIAL TARGET",it,a,json.dumps(final),flush=True)
                trust=min(.045,trust*(1.19 if a>=.4 else .9));continue
        H.coeff=c;trust*=.57;save()
        if trust<.0009:break
    del dense,banks,cache,allbanks,data
    H.coeff=c
    rec["full_curvature_certificate"]=H.circle.interval_proof(c)
    rec["circumference_change"]=float(np.max(abs(c-orig)))
    rec["held"]=prior.independent(p,w,H,x,True)
    rad=np.unique(np.r_[np.linspace(0,p.D,119),np.linspace(1.515,1.825,23),p.total-.237*p.ri])
    rb=base.Bank(p,w,H,rad,256,True);rec["rolling"]=rb.calc(x)["statistics"]
    rec.update(complete=True,seconds=time.perf_counter()-start);save()
    print("COMPLETE ACTUAL JOINT CIRCUMFERENCE AND PHYSICAL FIELD",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
