"""Continue the actual chiral cap with a free rotational comparison tensor and a geometric restoration."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths import surface_grid,reference

R=.28
WEIGHTS={"gram":1.,"jac":3.2,"support":4.,"diam":3.,"focal":1.5}


def prepare(nr,nu,off,cfg,pold):
    old=dict(cfg,**cfg["old_basis"])
    seed,col,t,u=surface_grid(nr,nu,off,old)
    state=seed+np.einsum("nxdp,p->nxd",col,pold,optimize=True)
    del col,seed
    _,new,_,_=surface_grid(nr,nu,off,cfg)
    return state,new,t,u


def ev(grid,z,jac,geometry=False):
    old,C,t,u=grid
    nr,nu,nv=len(t),len(u),len(z)
    D=old+np.einsum("nxdp,p->nxd",C,z,optimize=True)
    X,U,V,U2,UV,V2=D
    inner=lambda x,y:np.einsum("ik,ik->i",x,y)
    mul=lambda x,M:np.einsum("ik,ikp->ip",x,M)
    gu,gv,gc=inner(U,U),inner(V,V),inner(U,V)
    cross=np.cross(U,V)
    ja=np.linalg.norm(cross,axis=1)
    N=cross/np.maximum(ja,1e-10)[:,None]
    radius=np.linalg.norm(X,axis=1)
    support=inner(X,N)-R
    G=np.array([[gu,gc],[gc,gv]]).transpose(2,0,1)
    Hring=G.reshape(nr,nu,2,2).mean(axis=1)
    invH=np.linalg.inv(np.linalg.cholesky(Hring))
    H=np.repeat(invH,nu,axis=0)
    Rm=H@G@H.swapaxes(1,2)-np.eye(2)
    val=np.linalg.eigvalsh(Rm)
    bu,bv,bc=inner(U2,N),inner(V2,N),inner(UV,N)
    shape=np.array([[bu,bc],[bc,bv]]).transpose(2,0,1)
    L=np.linalg.inv(np.linalg.cholesky(G+1e-13*np.eye(2)))
    kval,kvec=np.linalg.eigh(L@shape@L.swapaxes(1,2))
    directions=L.swapaxes(1,2)@kvec
    prices={"points":nr*nu,"max_relative_gram":float(np.max(abs(val))),
            "rms_relative_gram":float(np.sqrt(np.mean(val**2))),"jac_min":float(ja.min()),
            "max_rk":float(R*np.max(abs(kval))),"support_min":float(support.min()),
            "diameter_bound_sample":float(2*radius.max()),
            "comparison_eigen_range":[float(np.linalg.eigvalsh(Hring).min()),float(np.linalg.eigvalsh(Hring).max())]}
    gw=.08 if geometry else 1.
    rs=[gw*Rm[:,0,0],gw*np.sqrt(2)*Rm[:,0,1],gw*Rm[:,1,1]]
    Js=[]
    if jac:
        cx,cu,cv,cuu,cuv,cvv=C
        dgu=2*mul(U,cu);dgv=2*mul(V,cv);dgc=mul(U,cv)+mul(V,cu)
        detr=np.maximum(1e-14,ja*ja)
        ud=(gv[:,None]*U-gc[:,None]*V)/detr[:,None]
        vd=(gu[:,None]*V-gc[:,None]*U)/detr[:,None]
        nuu,nvv=mul(N,cu),mul(N,cv)
        def diffB(Y,dd):
            return mul(N,dd)-inner(Y,ud)[:,None]*nuu-inner(Y,vd)[:,None]*nvv
        dbu,dbc,dbv=diffB(U2,cuu),diffB(UV,cuv),diffB(V2,cvv)
        dg=[dgu,dgc,dgv]
        da,db,dc=[g-np.repeat(g.reshape(nr,nu,nv).mean(1),nu,axis=0) for g in dg]
        a=H[:,0,0,None];b=H[:,1,0,None];c=H[:,1,1,None]
        Js=[gw*a*a*da,gw*np.sqrt(2)*a*(b*da+c*db),gw*(b*b*da+2*b*c*db+c*c*dc)]
        dj=(gv[:,None]*dgu+gu[:,None]*dgv-2*gc[:,None]*dgc)/(2*np.maximum(1e-10,ja)[:,None])
    def inequality(slack,J,w):
        rs.append(w*np.minimum(slack,0))
        if jac:Js.append(w*(slack<0)[:,None]*J)
    inequality(ja-.29,dj if jac else None,3.2)
    inequality(support-.032,diffB(X,cx) if jac else None,4.)
    inequality(1.398-radius,-mul(X,cx)/radius[:,None] if jac else None,3.)
    for idx in (0,1):
        k=kval[:,idx]
        bad=np.maximum(0,R*np.abs(k)-.962)
        # Square-root tail gives a true curvature price without reducing all steps to the very smallest projected patch.
        rs.append(3*(np.sqrt(1+bad)-1))
        if jac:
            a=directions[:,0,idx,None];b=directions[:,1,idx,None]
            dk=a*a*(dbu-k[:,None]*dgu)+2*a*b*(dbc-k[:,None]*dgc)+b*b*(dbv-k[:,None]*dgv)
            Js.append((1.5*R*np.sign(k)*(bad>0)/np.sqrt(1+bad))[:,None]*dk)
    resid=np.concatenate(rs)
    prices["merit"]=float(np.mean(resid**2))
    if not jac:
        coord=reference(t)
        r,r1,_,_,_,_,_,h1,_=coord
        speed=np.hypot(r1,h1)
        shift=Hring[:,1,0]*speed/(Hring[:,1,1]*r)
        dt=(np.pi/2)/nr
        theta=np.pi/2+dt*(np.cumsum(shift[::-1])[::-1]-.5*shift)
        tangent=U.reshape(nr,nu,3)*speed[:,None,None]-V.reshape(nr,nu,3)*r[:,None,None]*shift[:,None,None]
        coeff=np.fft.fft(tangent,axis=1)/nu
        freq=np.fft.fftfreq(nu)*nu
        sampled=np.einsum("rf,rfc->rc",np.exp(1j*(theta-u[0])[:,None]*freq[None,:]),coeff).real
        prices["canonical_short_meridian_horizontal_length"]=float(dt*np.linalg.norm(sampled[:,:2],axis=1).sum())
        prices["canonical_short_meridian_length"]=float(dt*np.linalg.norm(sampled,axis=1).sum())
    return resid,np.vstack(Js) if jac else None,prices


def main(cfg,out,archive):
    path=next(Path(archive).rglob("actual-chiral-complete-polar-world.npz"))
    raw=path.read_bytes()
    pold=np.load(path)["coefficients"]
    grid=prepare(*cfg["working_grid"],0.,cfg,pold)
    z=np.zeros(grid[1].shape[-1])
    initial=ev(grid,z,False)[2]
    history=[]
    for geo,nsteps in [(True,cfg["restoration"]),(False,cfg["joint"])]:
        for j in range(nsteps):
            f,J,pr=ev(grid,z,True,geo)
            grad=J.T@f
            Hess=J.T@J
            sc=np.sqrt(np.maximum(1e-6/len(f),np.diag(Hess)))
            accepted=False
            for damp in (.004,.05,.4):
                direction=solve(Hess+np.diag(damp*sc**2+.00005),-grad,assume_a="pos")
                for l in range(12):
                    a=2.**-l
                    tf,_,n=ev(grid,z+a*direction,False,geo)
                    if n["merit"] < pr["merit"]*(1-1e-8) and n["jac_min"]>min(.04,.7*pr["jac_min"]):
                        history.append({"phase":"restore" if geo else "joint","alpha":a,"damping":damp,"price":n})
                        z+=a*direction;accepted=True;break
                if accepted:break
            if not accepted:break
    end=ev(grid,z,False)[2]
    del grid
    independent=ev(prepare(*cfg["independent_grid"],.81,cfg,pold),z,False)[2]
    np.savez_compressed(out/"actual-chiral-world-and-free-tensor-continuation.npz",base_coefficients=pold,correction=z)
    report={"source_world_sha256":hashlib.sha256(raw).hexdigest(),"steps":len(history),"initial":initial,"final":end,"independent":independent,"history":history}
    (out/"actual-new-chiral-prices.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="history"}),flush=True)


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    main(cfg,out,sys.argv[2])
