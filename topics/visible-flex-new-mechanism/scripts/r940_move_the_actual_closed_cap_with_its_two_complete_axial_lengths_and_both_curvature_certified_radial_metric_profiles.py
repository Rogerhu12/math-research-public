"""Restore the actual 26th physical cap and solve for its complete metric circumference and world position together."""
from pathlib import Path
import json,time
import numpy as np
import r940_enclose_both_stretches_while_the_physical_cap_and_its_complete_curvature_limited_radial_metric_move_together as joint
import r940_free_both_clamped_profiles_of_the_radial_cap_metric_and_certify_its_complete_gaussian_curvature_in_one_coordinate as radial
import r940_use_the_saved_twenty_sixth_physical_cap_to_optimize_its_complete_clamped_circumference_and_its_world_positions_in_one_step as joined
parent=joint.parent
fresh=joint.fresh
base=joint.base
prior=parent.prior
OUT="physical-thirty-third-cap-with-complete-meridian-speed-and-circumference"


class Frames:
    def __init__(self,b,H):
        R=H.circle;s,u=b.ss,b.uu;w,ang,j,_=H.chart.full(s,u);j[:,:,1]/=(H.total-s)[:,None]
        a=H.speed.speed(w);self.G0=np.einsum("ni,nj->nij",a[:,None]*j[:,0],a[:,None]*j[:,0])
        self.G1=np.einsum("ni,nj->nij",j[:,1],j[:,1])
        t=np.clip(H.speed.length(w)*R.cells/R.L,0,R.cells)
        self.B=R.b(t);self.D=R.b(t,nu=1)/H.h;self.D2=R.b(t,nu=2)/H.h**2;self.flat=w>=R.stop
        self.tail=H.speed.flat*(H.total-w[self.flat])
    def set(self,b,y):
        c,v=y;C=self.B@c;V=self.B@v;C[self.flat]=self.tail;V[self.flat]=1.
        if min(C.min(),V.min())<=0:raise ArithmeticError("nonpositive radial metric")
        b.L=np.linalg.inv(np.linalg.cholesky(self.G0*V[:,None,None]**2+self.G1*C[:,None,None]**2))
        if hasattr(b,"K"):
            b.K=-((self.D2@c)*V-(self.D@c)*(self.D@v))/(C*V**3);b.K[self.flat]=0.


class AxisLengths:
    def __init__(self,w):
        p=w.p;nodes=np.unique(np.r_[0.,p.d.nodes[(p.d.nodes>0)&(p.d.nodes<p.D)],p.D,p.total])
        zz,ww=np.polynomial.legendre.leggauss(5);a,b=nodes[:-1],nodes[1:]
        self.s=((a+b)[:,None]/2+(b-a)[:,None]*zz[None]/2).ravel()
        self.weight=((b-a)[:,None]*ww[None]/2).ravel();self.groups=w.groups;self.coord=w.coord
        F=np.concatenate([p.physical(self.s[k:k+12],4)[0] for k in range(0,len(self.s),12)])
        self.T=F[:,:2,1,:];self.cols=w.basis(self.s,np.array([0.,np.pi/2]))[1].reshape(len(self.s),2,w.nw)
    def evaluate(self,x):
        T=self.T.copy()
        for i,rows in enumerate(self.groups):T[:,:,i]+=self.cols[:,:,rows]@x[rows]
        norm=np.linalg.norm(T,axis=2);L=self.weight@norm
        df=np.einsum("n,npk,npk->pk",self.weight,self.cols,(T/norm[:,:,None])[:,:,self.coord])
        return L,df


def main():
    start=time.perf_counter();p,_=base.registered.restore();H=radial.FullMetric(p)
    [source]=list(Path("joint-world").rglob(joined.OUT+"-checkpoint.npz"))
    [fj]=list(Path("joint-world").rglob(joined.OUT+".json"));old=json.loads(fj.read_text())
    with np.load(source) as f:
        if not old["complete"] or int(f["accepted"])!=7:raise ValueError("the complete thirty-third cap is required")
        x=f["world"];centers=f["old_centers"];contacts=f["contacts"];ret=f["retained"]
        H.coeff=f["circumference"]
    w=fresh.ContactWorld(p,centers,contacts);ptr=fresh.between.Points(p.d)
    if len(x)!=w.nw:raise ArithmeticError("physical basis order changed")
    axes=AxisLengths(w);dl=H.length_row()
    pe=np.asarray(old["held"]["material_peaks"]);pe[:,1]=fresh.quarter(pe[:,1])
    retained=np.unique(np.round(np.vstack((ret,pe)),10),axis=0)
    s0=np.unique(np.r_[np.linspace(0,p.D,65),np.linspace(1.52,1.81,19),p.total-.46*p.ri])
    s1=np.unique(np.r_[np.linspace(0,p.D,77),np.linspace(1.625,1.755,15),pe[:,0],p.total-.29*p.ri])
    banks=[base.Bank(p,w,H,s0,64,True),base.Bank(p,w,H,s1,128,True)]
    n=p.d.nodes
    dd=np.unique(np.r_[np.linspace(0,p.D,93),n[:-1],(n[:-1]+n[1:])/2,(3*n[:-1]+n[1:])/4,pe[:,0],p.total-.37*p.ri])
    dense=fresh.Dense(p,w,H,dd[dd<p.total],256)
    cache=[Frames(b,H) for b in [*banks,dense]]
    c=H.coeff.copy();v=H.v.copy();orig=c.copy();trust=.022
    rec=dict(complete=False,actual_parent_run=48307147322,physical_directions=w.nw,clamped_radial_directions=len(c)-6,
             parent_quantity=old["held"],clamped_speed_directions=len(v)-6,accepted=0,history=[])
    def save():
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",world=x,circumference=c,original_circumference=orig,speed_multiplier=v,
                           old_centers=centers,contacts=contacts,retained=retained,accepted=rec["accepted"])
    def setbase(c,v):
        H.coeff=c;H.v=v
        for b,k in zip([*banks,dense],cache):k.set(b,(c,v))
    for it in range(14):
        setbase(c,v)
        W=dense.value(x);vals,m=dense.metrics(W)
        s,u,k=fresh.focus(dense,vals,9)
        s,u=fresh.refine(p,w,H,ptr,s,u,k,x,2)
        s,u=parent.unique(np.r_[s,retained[:,0]],np.r_[u,retained[:,1]])
        b=fresh.Sites(p,w,H,ptr,s,u);bc=Frames(b,H)
        allbanks=banks+[b];data=[bb.calc(x) for bb in allbanks];before=prior.combine([m,*[v["statistics"] for v in data]])
        if it==0:
            rec["parent"]=before;save();print("RESTORED PHYSICAL AND INTRINSIC PARENT",json.dumps(before),flush=True)
        lengths,dlength=axes.evaluate(x);target_len=H.certificate(c,v)["full_meridional_length"]
        before["lengths"]=lengths.tolist();before["axis_error"]=float(np.max(abs(np.log(lengths/target_len))))
        step,info=joint.direction(allbanks,data,w,H,trust,before,(lengths,dlength,target_len,dl))
        row=dict(before=before,direction=info,trials=[]);rec["history"].append(row);save()
        if step is None:
            trust*=.56
            if trust<.001:break
            continue
        dx,dp=step;dc,dv=np.split(dp,2);dw=dense.value(x+dx)-W;best=None
        for a in (1.,.65,.4,.25,.125,.0625,.03125):
            y=x+a*dx;cc=c.copy();cc[3:-3]+=a*dc;vv=v.copy();vv[3:-3]+=a*dv
            # Reject by a cheap sampled necessary condition before rationalizing all 27 cells.
            H.coeff,H.v=cc,vv
            if np.max(np.abs(H.curvature_rows()[0]))>.955:continue
            try:cert=H.certificate(cc,vv)
            except ArithmeticError:continue
            setbase(cc,vv);bc.set(b,(cc,vv))
            val,z=dense.metrics(W+a*dw);direct=b.calc(y,False)
            st=prior.combine([z,direct["statistics"]]);rr=dict(alpha=a,true=st);row["trials"].append(rr)
            if st["focal"]>.998 or st["diameter"]>10.095 or st["log"]>=before["log"]+.0001:continue
            st=prior.combine([st,*[bb.calc(y)["statistics"] for bb in banks]])
            true_lengths=axes.evaluate(y)[0];st["axis_error"]=float(np.max(abs(np.log(true_lengths/cert["full_meridional_length"]))))
            st["lengths"]=true_lengths.tolist()
            if parent.summary(st)>.998 or st["diameter"]>10.095 or prior.merit(st)+.12*st["axis_error"]>=prior.merit(before)+.12*before["axis_error"]-1.e-5:continue
            metric=prior.merit(st)+.12*st["axis_error"]
            if best is None or metric<best[0]:best=(metric,a,st,val,y,cc,vv,cert)
        if best is not None:
            _,a,st,val,y,cc,vv,cert=best
            H.coeff,H.v=cc,vv
            s,u,k=fresh.focus(dense,val,8);s,u=fresh.refine(p,w,H,ptr,s,u,k,y,3)
            check=fresh.Sites(p,w,H,ptr,s,u).calc(y,False)
            final=prior.combine([st,check["statistics"]])
            final["lengths"]=st["lengths"];final["axis_error"]=st["axis_error"]
            if parent.summary(final)<=.998 and prior.merit(final)+.12*final["axis_error"]<prior.merit(before)+.12*before["axis_error"]-1.e-5:
                x,c,v=y,cc,vv;retained=np.unique(np.round(np.vstack((retained,np.c_[s,u])),10),axis=0)
                if len(retained)>195:
                    b0=fresh.Sites(p,w,H,ptr,retained[:,0],retained[:,1])
                    rr=b0.calc(x,False);prices=np.c_[1.01*abs(rr["sh"]["k"]),-rr["log"][:,0],rr["log"][:,1]]
                    retained=retained[np.unique(np.concatenate([np.argsort(prices[:,j])[-45:] for j in range(4)]))]
                rec["accepted"]+=1;row.update(alpha=a,actual=final,curvature_certificate=cert)
                save();print("NEW ACTUAL PHYSICAL WORLD AND FULL RADIAL TARGET",it,a,json.dumps(final),flush=True)
                trust=min(.045,trust*(1.19 if a>=.4 else .9));continue
        H.coeff,H.v=c,v;trust*=.57;save()
        if trust<.0009:break
    del dense,banks,cache,allbanks,data
    H.coeff,H.v=c,v
    rec["full_curvature_certificate"]=H.certificate(c,v)
    rec["axis_lengths"]=axes.evaluate(x)[0].tolist();rec["speed_change"]=float(np.max(abs(v-1)))
    rec["circumference_change"]=float(np.max(abs(c-orig)))
    rec["held"]=prior.independent(p,w,H,x,True)
    rad=np.unique(np.r_[np.linspace(0,p.D,119),np.linspace(1.515,1.825,23),p.total-.237*p.ri])
    rb=base.Bank(p,w,H,rad,256,True);rec["rolling"]=rb.calc(x)["statistics"]
    rec.update(complete=True,seconds=time.perf_counter()-start);save()
    print("COMPLETE TWO RADIAL PROFILES AND TRUE WORLD",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)


if __name__=="__main__":
    main()
