"""Screened Dirichlet boundary energies, effective radial distortion and its actual XYZ shape derivative."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh, solve
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
import r940_exchange_actual_chiral_focal_contacts_including_all_cartesian_knots_and_the_true_waist_arcs as exchange


def actual_mesh(n,m,base,cfg):
    t=np.arange(1,n+1)*np.pi/(2*n)
    u=np.arange(m)*2*np.pi/m
    seed=[np.array([[0.,0.,exchange.model.reference(np.array([0.]))[6][0]-.51+base[0]]])]
    fields=[]
    for i in range(0,len(t),2):
        source,C=exchange.rectangular(t[i:i+2],u,cfg,base)
        seed.append(source[0].copy())
        fields.append(C[0].copy())
    pole=np.zeros((1,3,fields[0].shape[-1]));pole[0,2,0]=1.
    pos=np.vstack(seed);columns=np.vstack([pole]+fields)
    rows=[[0,1+j,1+(j+1)%m] for j in range(m)]
    for k in range(n-1):
        for j in range(m):
            a=1+k*m+j;b=1+k*m+(j+1)%m
            if (j+k)%2:
                rows.extend(((a,a+m,b),(b,a+m,b+m)))
            else:
                rows.extend(((a,b+m,b),(a,a+m,b+m)))
    return pos,columns,np.asarray(rows),u


def phase_matrix(k,angle,mean):
    n=2*k+int(mean)
    O=np.eye(n)
    for j in range(1,k+1):
        c=np.cos(j*angle);s=np.sin(j*angle);i=int(mean)+2*(j-1)
        O[i:i+2,i:i+2]=[[c,-s],[s,c]]
    return O


def priced(mesh,z,cfg,deriv,all_phases):
    zero,C,tri,u=mesh;X=zero+np.einsum("nip,p->ni",C,z,optimize=True)
    edges=(X[tri[:,1:]]-X[tri[:,:1]]).transpose(0,2,1)
    G=edges.swapaxes(1,2)@edges;inv=np.linalg.inv(G)
    area=np.sqrt(np.linalg.det(G))/2
    D=np.array([[-1.,1.,0.],[-1.,0.,1.]])
    local=area[:,None,None]*(D.T@inv@D)
    rows=np.broadcast_to(tri[:,:,None],local.shape).ravel()
    cols=np.broadcast_to(tri[:,None,:],local.shape).ravel()
    sparse=lambda a:coo_matrix((a.ravel(),(rows,cols)),shape=(len(X),len(X))).tocsr()
    K=sparse(local);M=sparse(area[:,None,None]*(np.ones((3,3))+np.eye(3))[None]/12)
    k=cfg["band"];m=len(u);inner=len(X)-m
    basis=np.stack([np.ones(m)]+[a for j in range(1,k+1) for a in (np.cos(j*u),np.sin(j*u))],axis=1)
    angles=np.arange(1,cfg["phases"])*np.pi/cfg["phases"] if all_phases else np.array([np.pi/4,np.pi/2])
    energy=[];jac=[];records=[]
    def energy_gradient(v,mu):
        ut=v[tri];d=ut[:,1:]-ut[:,:1];q=np.einsum("nij,nj->ni",inv,d)
        potential=((ut.sum(axis=1))**2+np.sum(ut**2,axis=1))/12
        density=np.sum(d*q,axis=1)+mu*potential
        tang=np.einsum("nhi,ni->nh",edges,q)
        de=area[:,None,None]*((edges@inv)*density[:,None,None]-2*tang[:,:,None]*q[:,None,:])
        out=np.zeros_like(X)
        np.add.at(out,tri[:,0],-de.sum(axis=2))
        np.add.at(out,tri[:,1],de[:,:,0]);np.add.at(out,tri[:,2],de[:,:,1])
        return np.einsum("ni,nip->p",out,C,optimize=True)
    for mu in cfg["masses"]:
        trace=basis[:,0 if mu else 1:]
        A=K+mu*M;lu=splu(A[:inner,:inner].tocsc())
        Y=np.vstack((lu.solve(-(A[:inner,inner:]@trace)),trace))
        E=Y.T@(A@Y);E=(E+E.T)/2
        best=None
        for phi in angles:
            O=phase_matrix(k,phi,bool(mu));val,vec=eigh(O.T@E@O,E,subset_by_index=[len(E)-1,len(E)-1])
            lam=val[-1];a=vec[:,-1];load=(np.log(lam),phi,a.copy(),O@a)
            if best is None or load[0]>best[0]:best=load
            if not all_phases:
                energy.append(np.log(lam))
                if deriv:jac.append(energy_gradient(Y@(O@a),mu)/lam-energy_gradient(Y@a,mu))
        loss,phi,coeff,rot=best
        records.append({"mu":mu,"phase":float(phi),"lambda":float(np.exp(loss)),
                        "epsilon":float(np.tanh(loss/2)),"trace":coeff.tolist()})
    return np.asarray(energy),np.array(jac) if deriv else None,records


def main(cfg,indir,out):
    file=next(Path(indir).rglob("exchanged-chiral-world.npz"))
    parent=np.load(file);base=parent["base_coefficients"];z=parent["correction"].copy()
    oldfeet=parent["material_feet"]
    mesh=actual_mesh(*cfg["coarse"],base,cfg)
    fine=actual_mesh(*cfg["fine"],base,cfg)
    start=priced(mesh,z,cfg,False,True)[2];first=priced(fine,z,cfg,False,True)[2]
    f,J,_=priced(mesh,z,cfg,True,False)
    rng=np.random.default_rng(201);v=rng.normal(size=len(z));v/=np.linalg.norm(v)
    step=3e-6
    df=(priced(mesh,z+step*v,cfg,False,False)[0]-priced(mesh,z-step*v,cfg,False,False)[0])/(2*step)
    check=float(np.max(abs(df-J@v)))
    if check>3e-5:raise ValueError(f"screened shape derivative discrepancy {check}")
    grid=exchange.parent.prepare(*cfg["working_grid"],.33,cfg,base)
    more,initial_geo=exchange.scan(z,base,cfg,.92)
    feet=np.unique(np.vstack((oldfeet,more)),axis=0)
    hot=exchange.active(feet,cfg,base)
    weight=cfg["screen_weight"]
    h=[]
    for i in range(cfg["world_steps"]):
        G,A,pr=exchange.objective(grid,hot,z,cfg,True,False)
        d,B,_=priced(mesh,z,cfg,True,False)
        vec=np.r_[G,weight*d];matrix=np.vstack((A,weight*B))
        H=matrix.T@matrix;rhs=-matrix.T@vec;merit=vec@vec
        denom=np.maximum(np.diag(H),1e-8);used=False
        for damping in (.005,.06,.35):
            dz=solve(H+np.diag(damping*denom+.0002),rhs,assume_a="pos")
            for j in range(11):
                trial=z+dz*2.**(-j)
                g,_,p=exchange.objective(grid,hot,trial,cfg,False,False)
                e=priced(mesh,trial,cfg,False,False)[0]
                cost=g@g+weight**2*(e@e)
                if cost<merit*(1-1e-7) and p["jac_min"]>.16:
                    z=trial;h.append([2.**(-j),float(cost/merit),float(max(e))]);used=True;break
            if used:break
        if not used:break
    _,final_geo=exchange.scan(z,base,cfg,.47)
    independent=exchange.parent.prepare(73,152,.73,cfg,base)
    raw=exchange.radial.ev(independent,z,False,False)[2]
    final=priced(fine,z,cfg,False,True)[2]
    output={"parent_sha":hashlib.sha256(file.read_bytes()).hexdigest(),"actual_steps":len(h),
            "coarse_before":start,"fine_before":first,"fine_after":final,"derivative_error":check,
            "radial_and_geometry":raw,"dense_before":initial_geo,"dense_after":final_geo,"history":h}
    (out/"screened-disk-energies-and-world-response.json").write_text(json.dumps(output,indent=2)+"\n")
    np.savez_compressed(out/"screened-chiral-world.npz",base_coefficients=base,correction=z,material_feet=feet)
    print(json.dumps({"steps":len(h),"derivative_error":check,"before":[x["epsilon"] for x in first],
                      "after":[x["epsilon"] for x in final],"geometry":final_geo,"common":raw}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    main(cfg,sys.argv[2],out)
