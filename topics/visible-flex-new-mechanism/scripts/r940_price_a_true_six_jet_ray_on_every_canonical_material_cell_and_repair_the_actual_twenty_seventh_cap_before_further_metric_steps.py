"""Evaluate every new physical ray on all original material cells, repair the actual 27th world and keep its real peak feet."""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r940_reprice_each_nearly_coincident_material_pair_by_two_integrated_true_jets_and_continue_the_saved_regular_cap as short
loc=short.loc;native=loc.native;prev=loc.prev;old=loc.old;parent=loc.parent;repair=loc.repair
OUT="actual-cellwise-twenty-seventh-cap-repair-and-further-relative-gram-steps"
class World:
    def __init__(self,w,C):
        self.prior=w;self.base=w.base;self.C=w.C;self.S=w.S;self.n=w.n+len(C)
        self.source=repair.Augmented(w,C)
    def fields(self,s,u,orders=(0,1,2,3,4,5)):return self.source.fields(s,u,orders)
    def pole(self,x):return self.prior.pole(x[:self.prior.n])
def load_current():
    b,sh,rad=old.load_world();[f]=list(Path("latest").rglob(short.OUT+".npz"))
    with np.load(f) as z:
        sw=prev.AugmentedWorld(parent.DiskPolynomials(parent.Half(repair.Augmented(b,z["base_centers"]),z["base_parent"])),z["centers"])
        regions=[(v[:2],v[2:6].reshape(2,2),v[6]) for v in z["regions"]]
        w=loc.LocalWorld(sw,z["reference_world"],regions)
        return w,sh,native.Target(rad,z["previous_radial"],w.S),z["world"],z["material"],z["target"],regions,{k:z[k].copy() for k in z.files}
def pointscore(Y):
    _,_,k,_=old.shoulder.prices(Y[None]);return 1.01*np.max(abs(k[0]),axis=1)
def truefields(w,x,s,u):
    chunks=[]
    for i in range(0,len(s),450):
        h=slice(i,i+450);f=w.C.field(s[h],u[h]);chunks.append(f+w.fields(s[h],u[h])@x)
    return np.concatenate(chunks)
def response(w,dx,s,u):
    return np.concatenate([w.fields(s[j:j+450],u[j:j+450])@dx for j in range(0,len(s),450)])
def feet(s,u,k,n,sep=(.019,.027)):
    ix=[]
    for j in np.argsort(k)[::-1]:
        if any(((s[j]-s[h])/sep[0])**2+((u[j]-u[h])/sep[1])**2<1 for h in ix):continue
        ix.append(j)
        if len(ix)==n:break
    return np.array(ix)
def refine(w,x,s,u,ns=10):
    s=s.copy();u=u.copy();ds=.008;du=.009
    perm=np.array([(a,b) for a in (-1.,0.,1.) for b in (-1.,0.,1.)])
    for k in range(ns):
        X=np.clip(s[:,None]+ds*perm[:,0],.000001,w.S-.00001)
        U=np.clip(u[:,None]+du*perm[:,1],0,np.pi/2)
        v=pointscore(truefields(w,x,X.ravel(),U.ravel())).reshape(X.shape)
        i=np.arange(len(s));j=np.argmax(v,axis=1);s,u=X[i,j],U[i,j];ds*=.63;du*=.63
    return s,u,pointscore(truefields(w,x,s,u))
class Bank:
    def __init__(self,w,x):
        self.w=w;se=np.r_[w.C.s,np.linspace(w.C.s[-1],w.S,35)[1:]]
        ss=[];uu=[];j=np.arange(64);self.S=w.S
        for a in (.05,.54):
            rr=se[:-1]+a*np.diff(se)
            for b in (.07,.57):
                s,u=np.meshgrid(rr,(j+b)*(2*np.pi/256),indexing="ij");ss.extend(s.ravel());uu.extend(u.ravel())
        # Include the previously reported independent violating foot before any proposal.
        ss.append(.4357329478865447);uu.append(1.549246835324465)
        self.s=np.asarray(ss);self.u=np.asarray(uu);self.F=truefields(w,x,self.s,self.u)
    def add(self,w,x,s,u):
        self.s=np.r_[self.s,s];self.u=np.r_[self.u,u];self.F=np.concatenate((self.F,truefields(w,x,s,u)))
    def top(self,n):
        p=pointscore(self.F);i=feet(self.s,self.u,p,n)
        return self.s[i],self.u[i],p[i]
    def delta(self,w,dx):return response(w,dx,self.s,self.u)
def centerlist(w,x,s,u,k):
    y=truefields(w,x,s,u);g,n,kk,_=old.shoulder.prices(y[None]);out=[]
    for i in np.argsort(k)[::-1]:
        cs,cu=s[i],u[i];rs=min(.18,.76*cs,.76*(w.S-cs))
        if rs<.014 or k[i]<.963:continue
        if any(((cs-ss)/.054)**2+((cu-uu)/.043)**2<1 for ss,uu,*_ in out):continue
        G=g[0,i];N=n[0,i];vec=y[i,3:]@N;ii=np.array([[vec[0],vec[1]],[vec[1],vec[2]]]);L=np.linalg.cholesky(G);B=np.linalg.inv(L)
        k0,e=np.linalg.eigh(B@ii@B.T);alpha=L@e[:,np.argmax(abs(k0))]
        out.append([cs,cu,rs,.102,*alpha,*N])
        if len(out)>=28:break
    return np.asarray(out).reshape(-1,9)
def guards(gs,x):
    Z=repair.dense_values(gs,x,True)
    return Z,max(v["focal"] for v in Z),max(v["centered_diameter"] for v in Z),max(max(v["balls"]) for v in Z)
def main():
    start=time.perf_counter();sw,sh,H,x0,q,h,reg,data=load_current();bank=Bank(sw,x0)
    s,u,k=bank.top(140);s,u,k=refine(sw,x0,s,u)
    C=centerlist(sw,x0,s,u,k);w=World(sw,C);x=np.r_[x0,np.zeros(len(C))];bank.add(w,x,s,u)
    d=loc.LocalEvaluation(w,H,57,104,reg);v=loc.LocalEvaluation(w,H,89,152,reg)
    gs=[short.Geometry(w,sh,n) for n in (161,237)]
    for g in gs:loc.append_stations(g,s,u)
    first=v.evaluate(x,q,h);initial_peak=float(max(pointscore(bank.F)));initial_sites=len(bank.s)
    print("ENTIRE CELL BANK AND ORIGINAL BAD FOOT",initial_sites,initial_peak,len(C),flush=True)
    hist=[]
    for stage,budget in (("physical",5),("joint",6)):
        for it in range(budget):
            b0=float(max(pointscore(bank.F)));train=d.evaluate(x,q,h);held=v.evaluate(x,q,h)
            for g in gs:g.values(x)
            if stage=="physical":
                if b0<.9950:break
                blocks=[repair.repair_rows(g,x,.990) for g in gs]
                A=np.vstack([y[0] for y in blocks]);cc=np.concatenate([y[1] for y in blocks]);nx=len(x)
                # Prefer the new pure two-jet directions, while admitting the previous physical controls.
                bs=np.r_[np.full(sw.base.n,.00045),np.full(sw.n-sw.base.n,.002),np.full(nx-sw.n,.20)]
                raw=linprog(np.r_[np.zeros(nx),1.],A_ub=np.c_[A,-np.ones(len(A))],b_ub=cc,bounds=list(zip(-bs,bs))+[(0,None)],method="highs")
                if not raw.success:hist.append(dict(stage=stage,status=raw.message,accepted=False));break
                margin=raw.x[-1]
                M=np.vstack((np.c_[A,np.zeros(len(A))],np.c_[np.eye(nx),-bs],np.c_[-np.eye(nx),-bs]))
                slack=linprog(np.r_[np.zeros(nx),1.],A_ub=M,b_ub=np.r_[cc+margin+2e-5,np.zeros(2*nx)],bounds=list(zip(-bs,bs))+[(0,1.0001)],method="highs")
                dx=(slack if slack.success else raw).x[:-1];dq=np.zeros_like(q);dh=np.zeros_like(h);pred=float(margin)
            else:
                dr,msg=native.direction(d,gs[1],x,q,h,True)
                if dr is None:hist.append(dict(stage=stage,status=msg,accepted=False));break
                dx,dq,dh,pred=dr
            D=bank.delta(w,dx);ok=False;trials=[]
            for j in range(11):
                a=2.**-j;X=x+a*dx;Q=q+a*dq;HH=h+a*dh;Y=bank.F+a*D
                ks=pointscore(Y);peak=float(max(ks));diam=float(2*np.max(np.linalg.norm(Y[:,0],axis=1)))
                gate=(peak<b0-2e-5 if stage=="physical" else peak<.9995)
                if not gate or diam>=10.0992:trials.append(dict(a=a,bank=peak,diam=diam));continue
                try:met=v.evaluate(X,Q,HH);mt=d.evaluate(X,Q,HH);K=H.curvature(HH)[0]
                except (ValueError,np.linalg.LinAlgError):continue
                gate=(met["log_peak"]<first["log_peak"]+.013 if stage=="physical" else
                     met["log_peak"]<held["log_peak"]-2e-6 and mt["log_peak"]<train["log_peak"]-2e-6)
                if not gate or max(abs(z) for z in K.values())>=.963/1.01**2:trials.append(dict(a=a,bank=peak,metric=met));continue
                ind=feet(bank.s,bank.u,ks,55);ss,uu,kk=refine(w,X,bank.s[ind],bank.u[ind],9);peak=max(peak,float(max(kk)))
                for g in gs:loc.append_stations(g,ss,uu)
                G,fc,dm,bs=guards(gs,X);peak=max(peak,fc)
                ok=(bs<1 and dm<10.0992 and (peak<b0-2e-5 if stage=="physical" else peak<.9995))
                trials.append(dict(a=a,bank=peak,metric=met,ball=bs,diameter=dm,accepted=bool(ok)))
                if ok:
                    x,q,h=X,Q,HH;bank.F=Y;bank.add(w,x,ss,uu);break
                # The new true feet constrain the next physical direction; its current ray can be evaluated there directly.
            hist.append(dict(stage=stage,iteration=it,predicted=pred,trials=trials,accepted=bool(ok)))
            print("TRUE FULL-CELL RAY AND NEW CURVATURE JET STEP",json.dumps(hist[-1]),flush=True)
            if not ok:break
    f=loc.LocalEvaluation(w,H,129,212,reg);final=f.evaluate(x,q,h)
    ss,uu,kk=bank.top(90);ss,uu,kk=refine(w,x,ss,uu,12);g=short.Geometry(w,sh,291);loc.append_stations(g,ss,uu)
    geom=g.values(x);geom["balls"]=g.balls();idx=np.argsort(kk)[::-1][:10]
    result=dict(parent=48339464113,sites=initial_sites,final_sites=len(bank.s),initial=first,initial_peak=initial_peak,
      final=final,final_geometry=geom,final_search_peak=float(max(kk)),final_grid_peak=float(max(pointscore(bank.F))),
      final_feet=np.c_[ss[idx],uu[idx],kk[idx]].tolist(),repair_centers=len(C),history=hist,curvature=H.curvature(h)[0],seconds=time.perf_counter()-start)
    data.update(world=x,material=q,target=h,second_only_centers=C)
    np.savez_compressed(OUT+".npz",**data);Path(OUT+".json").write_text(json.dumps(result,allow_nan=False,separators=(",",":")))
    print("ENTIRE PHYSICAL CAP CELL BANK AFTER THE TRUE FOCAL REPAIR",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":main()
