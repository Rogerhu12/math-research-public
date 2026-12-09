"""Release measured focal and metric extrema on the actual fourth curvature-limited cap."""
from pathlib import Path
import json,time
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog,minimize
import r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution as base
from r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution import prepare,edge,Added,parent,Warp,Bank
OUT="four-actual-cap-steps-with-their-measured-local-focal-and-spectral-world-releases"

def material_to_world(V,r,u,S):
    co,si=np.cos(u),np.sin(u);ex=-S*V[:,1];ey=V[:,2]/r[:,None]
    return np.stack((co[:,None]*ex-si[:,None]*ey,si[:,None]*ex+co[:,None]*ey),axis=1)

def choose(xy,score,n,dist):
    out=[]
    for i in np.argsort(-score):
        if np.linalg.norm(xy[i])>.93:continue
        if all(np.linalg.norm(xy[i]-xy[j])>dist for j in out):
            out.append(i)
            if len(out)==n:break
    return np.array(out)

def build_modes(F,oldwarp,basebank,r,u,c):
    jets=F.field(F.S*(1-r),u);xy=r[:,None]*np.c_[np.cos(u),np.sin(u)];G=material_to_world(jets,r,u,F.S);N=np.cross(G[:,0],G[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    k=parent.sr(jets);P=basebank.P+basebank.D@F.weight;rad=basebank.fixed+basebank.M@c;P[:,1]*=(basebank.Cref/rad)[:,None]
    ev,V=np.linalg.eigh(P@P.swapaxes(1,2));peak=np.max(abs(np.log(ev)),axis=1);fk=np.max(abs(k),axis=1);modes=[]
    # Use each actual azimuth, including both mirrored physical sides, without imposing a quadrant reduction.
    for i in choose(xy,fk,14,.13):
        width=min(.16,.99-np.linalg.norm(xy[i]))
        # |DX dy|^2 N / 2 has zero value and first derivative at this site and moves both principal curvatures.
        Q=G[i]@G[i].T;modes.append((xy[i],width,np.zeros(2),Q,N[i]))
    for i in choose(xy,peak,18,.13):
        width=min(.20,.99-np.linalg.norm(xy[i]));j=np.argmax(abs(np.log(ev[i])))
        e=P[i].T@V[i,:,j]/np.sqrt(ev[i,j])
        modes.append((xy[i],width,G[i]@e,np.zeros((2,2)),e))
    return modes,dict(initial_peak=float(peak.max()),initial_focal=float(fk.max()),sites=[[q[0].tolist(),float(q[1]),int(np.any(q[2]))] for q in modes])

class Local(parent.Physical):
    def __init__(self,old,modes):
        self.old=old;self.w=old.w;self.x=old.x;self.S=old.S;self.C=self;self.s=old.s;self.modes=modes
    def new(self,s,u):
        rr=1-s/self.S;c=np.cos(u);a=np.sin(u);X=rr*c;Y=rr*a;xy=np.stack((X,Y),axis=1);V=[self.old.new(s,u)]
        rs=np.c_[-c,-a]/self.S;ru=np.c_[-Y,X];rsu=np.c_[a,-c]/self.S
        for pt,R,v,Q,e in self.modes:
            q=xy-pt;b=np.maximum(0,1-np.sum(q*q,axis=1)/R**2);h=b**4
            dh=-8*b[:,None]**3*q/R**2;ddh=48*b[:,None,None]**2*q[:,:,None]*q[:,None,:]/R**4-8*b[:,None,None]**3*np.eye(2)/R**2
            val=q@v+.5*np.einsum("ni,ij,nj->n",q,Q,q);dv=v+q@Q
            g=h[:,None]*dv+val[:,None]*dh
            H=h[:,None,None]*Q+val[:,None,None]*ddh+dh[:,:,None]*dv[:,None,:]+dv[:,:,None]*dh[:,None,:]
            proj=lambda A,B:np.einsum("ni,nij,nj->n",A,H,B)
            jet=np.stack((h*val,(g*rs).sum(1),(g*ru).sum(1),proj(rs,rs),proj(rs,ru)+(g*rsu).sum(1),proj(ru,ru)-(g*xy).sum(1)),axis=1)
            V.append(jet[:,:,None,None]*e[None,None,:,None])
        return np.concatenate(V,axis=-1)

def full_focal(F,r,u,z,find=True):
    F.weight=z;raw=F.field(F.S*(1-r),u);k=abs(parent.sr(raw)).max(axis=1);i=int(k.argmax());best=(float(k[i]),float(r[i]),float(u[i]))
    if find:
        xy=r[:,None]*np.c_[np.cos(u),np.sin(u)]
        for i in choose(xy,k,16,.045):
            def neg(pt):return -float(abs(parent.sr(F.field(F.S*(1-np.array(pt[:1])),np.array(pt[1:])))).max())
            v=minimize(neg,[r[i],u[i]],method="Nelder-Mead",bounds=[(.00031,.99995),(u[i]-.10,u[i]+.10)],options={"maxiter":60,"xatol":5e-8,"fatol":3e-9})
            if -v.fun>best[0]:best=(-float(v.fun),*v.x.tolist())
    return best

def main():
    ts=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    file,=Path("installed-wider").rglob("*.npz")
    with np.load(file) as f:
        sh=Added(sh,f["negative_radial_difference"],float(f["negative_half_width"]),-1,sh.S);w.C=Added(w.C,f["positive_radial_difference"],float(f["positive_half_width"]),1,0);inner=float(f["material_compression"])
    file,=Path("fourth").rglob("*.npz")
    with np.load(file) as f:cc=f["clamped_modes"];y0=f["physical_weights"];c=f["radial_warp_controls"]
    old=parent.Physical(w,x,parent.Open(w.S),cc);old.weight=y0;warp=Warp(w,H,h,clk,K)
    def bank(F,r,u):return Bank(F,warp,clk,K,H,h,reg,q0,q1,q,inner,r,u)
    r,u=parent.grid(88,156);o=bank(old,r,u);modes,seed=build_modes(old,warp,o,r,u,c);del o
    F=Local(old,modes);y=np.r_[y0,np.zeros(len(modes))];F.weight=y;n=len(y)
    r1,u1=parent.grid(81,142);r2,u2=parent.grid(113,190);rh,uh=parent.grid(171,278)
    banks=[bank(F,r1,u1),bank(F,r2,u2)];ind=bank(F,rh,uh);start=[base.summary(o,y,c) for o in banks+[ind]]
    rr,uu=parent.grid(92,160);ra,ua=np.meshgrid(np.linspace(.00045,.99995,293),np.r_[0,.008,.032,np.pi/2-np.array([0,.008,.032])],indexing="ij");rr=np.r_[rr,ra.ravel()];uu=np.r_[uu,ua.ravel()]
    J0=full_focal(F,rr,uu,y);extra=[J0[1:]];hist=[];oldlocal=J0[0]
    print("SEED FOURTH FULL LOCAL DATA",start,J0,seed,flush=True)
    for it in range(9):
        nvar=n+warp.n;rows=[];rhs=[];peaks=[base.summary(o,y,c)["peak"] for o in banks];held0=base.summary(ind,y,c)["peak"]
        for o in banks+[ind]:
            L,dg,dc=o.logs(y,c,True);ids=np.argsort(-abs(L).max(axis=1))[:1250]
            for j in (0,1):
                U=hstack((csr_matrix(dg[ids,j]),o.M[ids].multiply(dc[ids,j,None])),format="csr")
                for sign in (-1,1):rows.append(hstack((sign*U,-np.ones((len(ids),1)))));rhs.append(-sign*L[ids,j])
        r3=np.r_[rr,[x[0] for x in extra]];u3=np.r_[uu,[x[1] for x in extra]];s3=F.S*(1-r3)
        DV=np.concatenate([F.new(s3[j],u3[j]) for j in np.array_split(np.arange(len(r3)),max(1,(len(r3)+179)//180))]);V=np.concatenate([parent.raw(F.w,F.x,r3[j],u3[j]) for j in np.array_split(np.arange(len(r3)),max(1,(len(r3)+179)//180))]) + DV@y;k=parent.sr(V);ii=np.flatnonzero(abs(k).max(1)>.942);sub=V[ii]
        D=DV[ii];ep=2.e-6
        dg=np.stack([(parent.sr(sub+ep*D[:,:,:,j])-parent.sr(sub-ep*D[:,:,:,j]))/(2*ep) for j in range(n)],axis=-1).reshape(-1,n)
        for sign in (-1,1):rows.append(hstack((csr_matrix(sign*dg),csr_matrix((len(dg),warp.n+1)))));rhs.append(max(.99975,oldlocal-.0002)-sign*k[ii].ravel())
        rows.append(hstack((csr_matrix((warp.ine.shape[0],n)),warp.ine,csr_matrix((warp.ine.shape[0],1)))));rhs.append(-warp.ine@c)
        eq=hstack((csr_matrix((6,n)),warp.eq,csr_matrix((6,1))))
        sol=linprog(np.r_[np.zeros(nvar),1.],A_ub=vstack(rows,format="csr"),b_ub=np.concatenate(rhs),A_eq=eq,b_eq=warp.rhs-warp.eq@c,bounds=[(-.065,.065)]*len(y0)+[(-.024,.024)]*len(modes)+[(-.11,.11)]*warp.n+[(0,None)],method="highs")
        if not sol.success:hist.append(dict(message=sol.message));break
        attempts=[];ok=False
        for power in range(10):
            alpha=2.**-power;z=y+alpha*sol.x[:n];d=c+alpha*sol.x[n:-1]
            price=[base.summary(o,z,d)["peak"] for o in banks+[ind]];row=dict(alpha=alpha,shape=price);attempts.append(row)
            if max(price)-max(peaks+[held0])>=-1e-7:continue
            sample=float(abs(parent.sr(V+DV@(z-y))).max());row["sample_focal"]=sample
            if sample>max(.999995,oldlocal-.00002*alpha):continue
            newf=full_focal(F,rr,uu,z);row["refined"]=newf;extra.append(newf[1:])
            if newf[0]>max(.999995,oldlocal-.00002*alpha):continue
            g=edge.two_geometry(F,np.zeros(1),sh,jet);row["ball"]=max(g["four_sampled_ball_ratios"]);row["D"]=g["sampled_centered_diameter"]
            if row["ball"]>=1 or row["D"]>=10.09995 or g["cap"]["max_focal"]>=1:continue
            y,c=z,d;oldlocal=newf[0];ok=True;break
        F.weight=y;hist.append(dict(accepted=ok,prediction=float(sol.fun),trials=attempts))
        print("FOCAL EXCHANGE AND TRUE LOCAL POSITION STEP",json.dumps(hist[-1],separators=(",",":")),flush=True)
        np.savez_compressed(OUT+".npz",physical_weights=y,radial_warp_controls=c,clamped_modes=cc,centers=[a[0] for a in modes],support=[a[1] for a in modes],linear=[a[2] for a in modes],quadratic=[a[3] for a in modes],directions=[a[4] for a in modes])
        if not ok and len(attempts)>0 and not any("refined" in a for a in attempts):break
    final=dict(prices=[base.summary(o,y,c) for o in banks+[ind]],focal=full_focal(F,rh,uh,y),geometry=edge.two_geometry(F,np.zeros(1),sh,jet),warp=warp.audit(c))
    out=dict(parent=48390010861,initial=start,seed=seed,initial_focal=J0,history=hist,final=final,seconds=time.perf_counter()-ts)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("FOURTH CAP ACTUAL LOCAL PHYSICAL RETURN",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
