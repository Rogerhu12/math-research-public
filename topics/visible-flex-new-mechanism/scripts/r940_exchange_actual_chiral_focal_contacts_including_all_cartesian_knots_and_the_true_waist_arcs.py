"""Recover the actual 93rd world, exchange true two-sided physical contacts, and price marked phases."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog
import r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths as model
import r940_continue_the_actual_chiral_world_with_a_free_rotational_metric_and_true_generalized_curvature as parent
import r940_advance_the_chiral_cap_with_the_exact_rotational_curvature_and_angular_waist_flux as radial


def rectangular(t,u,cfg,base):
    seven,cols,_,_=model.surface_grid(len(t),len(u),0.,dict(cfg,**cfg["old_basis"]),t,u)
    old=seven+np.einsum("nxdp,p->nxd",cols,base,optimize=True)
    del seven,cols
    _,cols,_,_=model.surface_grid(len(t),len(u),0.,cfg,t,u)
    return old,cols


def geo(D,C,r,d,goal):
    X,U,V,UU,UV,VV=D
    dot=lambda A,B:np.einsum("ni,ni->n",A,B)
    md=lambda A,M:np.einsum("ni,nip->np",A,M)
    normal=np.cross(U,V);area=np.linalg.norm(normal,axis=1)
    N=normal/np.maximum(area,1e-10)[:,None]
    a=dot(U,U);b=dot(U,V);c=dot(V,V)
    G=np.array([[a,b],[b,c]]).transpose(2,0,1)
    B=np.array([[dot(N,UU),dot(N,UV)],[dot(N,UV),dot(N,VV)]]).transpose(2,0,1)
    L=np.linalg.inv(np.linalg.cholesky(G+1e-13*np.eye(2)))
    k,vec=np.linalg.eigh(L@B@L.swapaxes(1,2));dirs=L.swapaxes(1,2)@vec
    length=np.linalg.norm(X,axis=1)
    sup=dot(N,X)-r
    columns=[r*abs(k[:,0])-goal,r*abs(k[:,1])-goal,.02-sup,2*length-d,.25-area]
    vals=np.array(columns)
    costs=np.maximum(vals,0)
    weights=np.array([6.,6.,10.,14.,4.])
    f=weights[:,None]*(np.sqrt(1+costs)-1)
    if C is None:return f,None,vals
    dx,du,dv,duu,duv,dvv=C
    gu=2*md(U,du);gc=md(U,dv)+md(V,du);gv=2*md(V,dv)
    det=np.maximum(1e-18,area**2)
    au=(c[:,None]*U-b[:,None]*V)/det[:,None];av=(a[:,None]*V-b[:,None]*U)/det[:,None]
    mu=md(N,du);mv=md(N,dv)
    def normal_dot(z,dz):return md(N,dz)-dot(z,au)[:,None]*mu-dot(z,av)[:,None]*mv
    bu=normal_dot(UU,duu);bc=normal_dot(UV,duv);bv=normal_dot(VV,dvv)
    J=[]
    for j in (0,1):
        h=dirs[:,0,j,None];v=dirs[:,1,j,None];kk=k[:,j,None]
        dk=h*h*(bu-kk*gu)+2*h*v*(bc-kk*gc)+v*v*(bv-kk*gv)
        J.append(r*np.sign(kk)*dk)
    J.extend([-normal_dot(X,dx),2*md(X,dx)/length[:,None],
              -(c[:,None]*gu+a[:,None]*gv-2*b[:,None]*gc)/(2*area[:,None])])
    out=np.stack(J)*(weights[:,None,None]*(vals>0)[:,:,None])/(2*np.sqrt(1+costs)[:,:,None])
    return f,out,vals


def scan(z,base,cfg,shift):
    n,m=cfg["radial_scan"],cfg["angular_scan"]
    knot=np.arccos((1-np.arange(1,8)/8)**.25)
    t=np.unique(np.r_[(np.arange(n)+.5+shift*.17)*np.pi/(2*n),
                      .0009,.005,.012,np.pi/2-.002,knot,knot-.0007,knot+.0007])
    off=np.r_[-.018,-.008,-.002,0,.002,.008,.018]
    L=model.LENGTH;d=model.TRANS
    special=np.array([.05,.35,L-d/2,L+d/2,np.pi-L-d/2,np.pi-L+d/2])
    ug=np.unique(np.r_[(np.arange(m)+shift*.39)*2*np.pi/m,
                  np.mod((special[:,None,None]+off[None,:,None]+np.array([0,np.pi])[None,None,:]).ravel(),2*np.pi)])
    all_vals=[]
    for i in range(0,len(t),2):
        old,col=rectangular(t[i:i+2],ug,cfg,base)
        full=old+np.einsum("nxdp,p->nxd",col,z,optimize=True)
        all_vals.append(geo(full,None,cfg["radius"],cfg["diameter"],cfg["physical_radius_target"])[2])
    V=np.concatenate(all_vals,axis=1)
    flat=V.reshape(5,len(t),len(ug))
    radius=cfg["radius"];goal=cfg["physical_radius_target"]
    sel=set()
    for channel,raw in enumerate(flat):
        # Cover every radial circle and each of 24 angular sectors, as well as the largest true violations.
        for j in range(len(t)):sel.add((j,int(np.argmax(raw[j]))))
        for indices in np.array_split(np.arange(len(ug)),24):
            i,k=np.unravel_index(raw[:,indices].argmax(),(len(t),len(indices)));sel.add((i,int(indices[k])))
        top=np.argpartition(raw.ravel(),-cfg["kept_feet"]//5)[-cfg["kept_feet"]//5:]
        sel.update(zip(*np.unravel_index(top,raw.shape)))
    sel=sorted(sel)
    coord=np.array([[t[i],ug[j]] for i,j in sel])
    peaks=[np.unravel_index(x.argmax(),x.shape) for x in flat]
    report={"count":len(t)*len(ug),"selected":len(sel),
            "max_rk":float(goal+max(flat[0].max(),flat[1].max())),"min_support":float(.02-flat[2].max()),
            "diameter":float(cfg["diameter"]+flat[3].max()),"min_area":float(.25-flat[4].max()),
            "peak_addresses":[[float(t[i]),float(ug[j])] for i,j in peaks]}
    return coord,report


def active(coords,cfg,base):
    result=[];cols=[]
    for t in np.unique(coords[:,0]):
        u=coords[coords[:,0]==t,1]
        f,C=rectangular(np.array([t]),u,cfg,base)
        result.append(f);cols.append(C)
    return np.concatenate(result,axis=1),np.concatenate(cols,axis=1)


def objective(grid,hot,z,cfg,deriv,restore):
    f,J,pr=radial.ev(grid,z,deriv,restore)
    old,C=hot
    now=old+np.einsum("nxdp,p->nxd",C,z,optimize=True)
    g,B,_=geo(now,C if deriv else None,cfg["radius"],cfg["diameter"],cfg["physical_radius_target"])
    # Give exchanged physical constraints substantial weight on every trial, including after a genuine small step.
    g=3*g.ravel()
    rhs=np.r_[f,g]
    pr["merit"]=float(np.mean(rhs**2))
    return rhs,np.vstack((J,3*B.reshape(-1,len(z)))) if deriv else None,pr


def marker(grid,z):
    F,C,t,u=grid
    X=(F[0]+np.einsum("nkp,p->nk",C[0],z)).reshape(len(t),len(u),3)
    # Add the exact cylinder levels and their four material marks to the sampled hemisphere.
    wa=model.primitive_phase(u)
    ring=np.c_[wa,np.ones(len(u))*.025]
    X=np.concatenate((X,ring[None]),axis=0)
    Xh=X[:,:,0]+1j*X[:,:,1];Z=X[:,:,2]
    K=80;dirs=np.exp(2j*np.pi*np.arange(K)/K)
    result=[]
    for shift in np.unique(np.rint(len(u)*np.array([.185,.21,.235,.25,.265,.29,.315])).astype(int)):
        Yh=np.roll(Xh,-shift,axis=1);Yz=np.roll(Z,-shift,axis=1)
        energy=(abs(Xh)**2+abs(Yh)**2+Z**2+Yz**2).ravel()
        cross=[(Xh.conj()*Yh).ravel(),(Xh*Yh).ravel()]
        zprod=(Z*Yz).ravel()
        # Exchange a few exact orbit rows per round; the polygon bounds both planar pose components above.
        keep=set(np.argsort(abs(abs(Xh)-abs(Yh)).ravel())[-24:].tolist())
        keep.update(np.argsort(abs(Z-Yz).ravel())[-24:].tolist())
        last=None
        for it in range(7):
            ind=np.array(sorted(keep),int);n=len(ind)
            rows=[]
            for v in cross:
                part=np.zeros((K,n+2));part[:,:n]=np.real(dirs[:,None]*v[ind][None,:])/np.cos(np.pi/K)
                part[:,n]=-1;rows.extend(part)
            for sign in (-1,1):
                row=np.zeros(n+2);row[:n]=sign*zprod[ind];row[n+1]=-1;rows.append(row)
            eq=np.r_[np.ones(n),0.,0.][None,:]
            sol=linprog(np.r_[-energy[ind],2.,2.],A_ub=rows,b_ub=np.zeros(len(rows)),
                        A_eq=eq,b_eq=[1.],bounds=[(0,None)]*n+[(None,None),(None,None)],method="highs")
            if not sol.success:raise RuntimeError(sol.message)
            w=sol.x[:n];physical=max(abs(np.sum(w*v[ind])) for v in cross)
            lower=float(np.sqrt(max(0,np.dot(w,energy[ind])-2*physical-2*abs(np.dot(w,zprod[ind])))))
            last={"phase":float(2*np.pi*shift/len(u)),"lower":lower,
                  "weights":[[int(k//len(u)),int(k%len(u)),float(x)] for k,x in zip(ind,w) if x>1e-8]}
            mult=-sol.ineqlin.marginals
            score=energy.copy()
            for k,v in enumerate(cross):
                score-=np.real(np.sum(mult[k*K:(k+1)*K]*dirs)*v)/np.cos(np.pi/K)
            score-=(-mult[-2]+mult[-1])*zprod
            new=set(np.argsort(score)[-12:].tolist())-keep
            if not new:break
            keep.update(new)
        result.append(last)
    return result


def main(cfg,indir,out):
    datafile=next(Path(indir).rglob("actual-chiral-world-with-rotational-curvature.npz"))
    arr=np.load(datafile);base=arr["base_coefficients"];z=arr["correction"].copy()
    grid=parent.prepare(*cfg["working_grid"],.33,cfg,base)
    old=None;record=[];h=[]
    for j in range(cfg["rounds"]):
        coords,rept=scan(z,base,cfg,.13+.63*j);record.append(rept)
        old=coords if old is None else np.unique(np.vstack((old,coords)),axis=0)
        hot=active(old,cfg,base)
        for rest,nsteps in [(True,cfg["geo_iterations"]),(False,cfg["joint_iterations"])]:
            for step in range(nsteps):
                res,J,pr=objective(grid,hot,z,cfg,True,rest)
                H=J.T@J;df=J.T@res;d=np.maximum(np.diag(H),1e-9)
                ok=False
                for damp in (.002,.03,.27):
                    dz=solve(H+np.diag(damp*d+.0001),-df,assume_a="pos")
                    for e in range(12):
                        alpha=2.**-e;trial=z+alpha*dz
                        _,_,v=objective(grid,hot,trial,cfg,False,rest)
                        if v["merit"]<pr["merit"]*(1-1e-7) and v["jac_min"]>.13:
                            z=trial;h.append([j,bool(rest),alpha,v]);ok=True;break
                    if ok:break
                if not ok:break
        del hot
    _,final_scan=scan(z,base,cfg,.92);record.append(final_scan)
    check=parent.prepare(69,144,.78,cfg,base)
    pr=radial.ev(check,z,False,False)[2];marks=marker(check,z)
    np.savez_compressed(out/"exchanged-chiral-world.npz",base_coefficients=base,correction=z,material_feet=old)
    result={"parent_world_sha256":hashlib.sha256(datafile.read_bytes()).hexdigest(),"steps":len(h),
            "dense_scans":record,"independent":pr,"rigid_registration_markers":marks,"history":h}
    (out/"actual-exchanged-chiral-world.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"steps":len(h),"initial":record[0],"final":record[-1],"independent":pr,
                      "marker":max(marks,key=lambda a:a["lower"])}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    main(cfg,sys.argv[2],out)
