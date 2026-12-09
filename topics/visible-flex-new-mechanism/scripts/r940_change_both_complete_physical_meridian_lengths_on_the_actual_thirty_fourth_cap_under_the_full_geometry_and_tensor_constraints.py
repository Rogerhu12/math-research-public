"""Shorten the actual difference of the two complete physical meridians under simultaneous full-world geometry and Gram constraints."""
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse
import clarabel
import r940_move_the_actual_closed_cap_with_its_two_complete_axial_lengths_and_both_curvature_certified_radial_metric_profiles as joined
from r940_free_both_clamped_profiles_of_the_radial_cap_metric_and_certify_its_complete_gaussian_curvature_in_one_coordinate import FullMetric
base,fresh,prior,parent=joined.base,joined.fresh,joined.prior,joined.parent
cap=base.cap
OUT="direct-physical-meridian-length-correction-of-cap-34"

def enrich(w):
    features=[]
    for a in (.17,.29,.41,.53,.65,.77,.87):
        s=a*w.p.D
        for u,cs in ((0.,(0,1)),(np.pi/2,(1,2))):
            for c in cs:
                for width in (.85,1.55):
                    features.append((s,u,min(width,.91*s,.91*(w.p.D-s)),.81,0,c))
    old=w.nw
    w.extra.extend(features)
    w.coord=np.r_[w.coord,np.array([f[-1] for f in features],dtype=int)]
    w.frequency=np.r_[w.frequency,[max(1/f[2],1/f[3]) for f in features]]
    w.groups=[np.flatnonzero(w.coord==c) for c in range(3)];w.nw=len(w.coord)
    return old,features

def direction(banks,states,w,H,trust,axes,x):
    n=w.nw;rows=[];rhs=[]
    def upper(d,b):rows.append(d);rhs.append(float(b))
    for bank,st in zip(banks,states):
        sh=st["sh"]
        for j in (0,1):
            K=1.01*abs(sh["k"][:,j])
            for i in base.separated(bank.ss,bank.uu,K,90,.072,.068):
                upper(cap.focal_row(w,sh,bank.B,i,j),.996-K[i])
            side=2*j-1;g=side*st["log"][:,j]
            for i in base.separated(bank.ss,bank.uu,g,64,.108,.11):
                # Retain both extreme tensors and controls for each repeated eigenspace.
                vals,vec=np.linalg.eigh(st["E"][i]@st["E"][i].T);q=vec[:,j]
                tests=[q] if vals[1]-vals[0]>1.e-8 else [vec[:,0],vec[:,1],(vec[:,0]+vec[:,1])/np.sqrt(2),(vec[:,0]-vec[:,1])/np.sqrt(2)]
                for q in tests:
                    t=q@st["E"][i];dc=np.einsum("i,ick->ck",q,bank.physical_col(i))
                    ell=np.log(t@t);upper(2*side*(t@dc)/(t@t),.172-side*ell)
        if st["pairs"]:
            for group in st["pairs"]:
                for f in group[:42]:upper(bank.sphere_row(st,f),.9965-f[0])
        d=2*np.linalg.norm(sh["w"][:,0],axis=1)
        for i in base.separated(bank.ss,bank.uu,d,18,.10,.09):
            z=sh["w"][i,0];upper(2*z[w.coord]*bank.B[0][i]/np.linalg.norm(z),10.086-d[i])
    L,J=axes.evaluate(x);delta=L[0]-L[1];d=J[0]-J[1]
    # The two axes are actual world curves. Their length gradients include all 567 world columns.
    limit=trust/(1+(w.frequency/8)**2)
    A=sparse.vstack([sparse.csr_matrix(np.array(rows)),sparse.eye(n),-sparse.eye(n)],format="csc")
    b=np.r_[rhs,limit,limit]
    P=.07*np.diag(1+(w.frequency/7)**4)+np.outer(d,d)
    opts=clarabel.DefaultSettings();opts.max_iter=100;opts.time_limit=120;opts.verbose=False
    sol=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(P),format="csc"),delta*d,A,b,[clarabel.NonnegativeConeT(len(b))],opts).solve()
    if sol.x is None:return None,dict(status=str(sol.status))
    inc=np.asarray(sol.x);bad=float(np.max(A@inc-b))
    info=dict(status=str(sol.status),predicted_difference=float(delta+d@inc),violation=bad)
    return (inc if bad<3e-6 and np.isfinite(inc).all() else None),info

def main():
    start=time.perf_counter();p,_=base.registered.restore();H=FullMetric(p)
    [checkpoint]=list(Path("profiles34").rglob(joined.OUT+"-checkpoint.npz"))
    [txt]=list(Path("profiles34").rglob(joined.OUT+".json"));original=json.loads(txt.read_text())
    if not original["complete"] or original["accepted"]!=1:raise ValueError("wrong actual physical parent")
    with np.load(checkpoint) as f:
        x=f["world"];H.coeff=f["circumference"];H.v=f["speed_multiplier"];centers=f["old_centers"];contacts=f["contacts"];ret=f["retained"]
    w=fresh.ContactWorld(p,centers,contacts);old_n,features=enrich(w)
    if len(x)!=old_n:raise ValueError("physical coefficient order changed")
    x=np.r_[x,np.zeros(len(features))];axes=joined.AxisLengths(w);ptr=fresh.between.Points(p.d)
    lengths,J=axes.evaluate(x);eps=1.e-6
    test=np.random.default_rng(214).normal(size=w.nw);test/=np.linalg.norm(test)
    fd=np.max(abs((axes.evaluate(x+eps*test)[0]-axes.evaluate(x-eps*test)[0])/(2*eps)-J@test))
    if fd>2.e-7:raise ArithmeticError("the actual axis derivative failed")
    g=original["held"];peaks=np.array(g["material_peaks"]);peaks[:,1]=fresh.quarter(peaks[:,1])
    ret=np.unique(np.round(np.vstack((ret,peaks)),10),axis=0)
    s0=np.unique(np.r_[np.linspace(0,p.D,64),np.linspace(1.51,1.82,18),p.total-.44*p.ri])
    banks=[base.Bank(p,w,H,s0,64,True)]
    n=p.d.nodes;s=np.unique(np.r_[np.linspace(0,p.D,103),n[:-1],(n[:-1]+n[1:])/2,peaks[:,0],p.total-.37*p.ri])
    dense=fresh.Dense(p,w,H,s[s<p.total],256);trust=.035
    rec=dict(actual_parent=48311191039,complete=False,accepted=0,old_columns=old_n,added_columns=len(features),derivative_error=float(fd),parent_lengths=lengths.tolist(),history=[])
    def save():
        Path(OUT+".json").write_text(json.dumps(rec,separators=(",",":"),allow_nan=False))
        np.savez_compressed(OUT+"-checkpoint.npz",world=x,old_centers=centers,contacts=contacts,broad_features=np.array(features),
                            retained=ret,circumference=H.coeff,speed_multiplier=H.v,accepted=rec["accepted"])
    for it in range(15):
        W=dense.value(x);val,m=dense.metrics(W);a,u,k=fresh.focus(dense,val,10)
        a,u=fresh.refine(p,w,H,ptr,a,u,k,x,2)
        a,u=parent.unique(np.r_[a,ret[:,0]],np.r_[u,ret[:,1]])
        bb=fresh.Sites(p,w,H,ptr,a,u)
        active=banks+[bb];data=[b.calc(x) for b in active];L=axes.evaluate(x)[0];gap=abs(L[0]-L[1])
        dx,info=direction(active,data,w,H,trust,axes,x);row=dict(direction=info,previous_length=L.tolist(),trials=[]);rec["history"].append(row);save()
        if dx is None:
            trust*=.52
            if trust<.0008:break
            continue
        dW=dense.value(x+dx)-W;best=None
        for alpha in (1.,.65,.40,.25,.125,.0625,.03125):
            y=x+alpha*dx;Y=W+alpha*dW
            val,st=dense.metrics(Y);newL=axes.evaluate(y)[0];err=abs(newL[0]-newL[1])
            row["trials"].append([alpha,err,st["focal"],st["log"],st["diameter"]])
            if err>=gap-1.e-5 or max(st["focal"]/.9985,st["log"]/.1735,st["diameter"]/10.092)>1:continue
            full=prior.combine([st,*[b.calc(y)["statistics"] for b in active]])
            if max(parent.summary(full)/.9985,full["log"]/.1735,full["diameter"]/10.092)>1:continue
            if best is None or err<best[0]:best=(err,alpha,newL,full,val,y)
        if best is None:
            trust*=.52
            if trust<.0008:break
            continue
        err,al,L,st,val,y=best
        a,u,k=fresh.focus(dense,val,10);a,u=fresh.refine(p,w,H,ptr,a,u,k,y,3)
        ck=fresh.Sites(p,w,H,ptr,a,u).calc(y,False)["statistics"];st=prior.combine([st,ck])
        ret=np.unique(np.round(np.vstack((ret,np.c_[a,u])),10),axis=0)
        if max(parent.summary(st)/.9985,st["log"]/.1735,st["diameter"]/10.092)>1:
            trust*=.68;save();continue
        x=y;rec["accepted"]+=1;row.update(alpha=al,lengths=L.tolist(),actual=st);save()
        print("GENUINE BROAD MERIDIAN CORRECTION",it,al,L,st,flush=True);trust=min(.047,trust*(1.20 if al>=.4 else .85))
    rec["lengths"]=axes.evaluate(x)[0].tolist();del banks,dense,active,data,bb
    rec["held"]=prior.independent(p,w,H,x,True);rec["curvature_certificate"]=H.certificate(H.coeff,H.v)
    k=np.unique(np.r_[np.linspace(0,p.D,119),np.linspace(1.515,1.825,23),p.total-.237*p.ri])
    rec["rolling"]=base.Bank(p,w,H,k,256,True).calc(x)["statistics"]
    rec.update(complete=True,seconds=time.perf_counter()-start);save()
    print("COMPLETE GEOMETRY AND SPECTRUM AFTER MERIDIAN CORRECTION",json.dumps({k:v for k,v in rec.items() if k!="history"}),flush=True)
if __name__=="__main__":main()
