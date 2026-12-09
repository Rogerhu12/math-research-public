"""Linear minimax cone on the actual full Cartesian shape jets with nonlinear focal exchange."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat,eye
import r940_register_the_attained_three_dimensional_chiral_cap_by_two_complete_periodic_cubic_shears as chart
import r940_exchange_actual_chiral_focal_contacts_including_all_cartesian_knots_and_the_true_waist_arcs as ex

def actual_constraints(D,C,r,d,goal):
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
    columns=[r*abs(k[:,0])-goal,r*abs(k[:,1])-goal,6*(.016-sup),3*(2*length-d),2*(.25-area)]
    vals=np.array(columns)
    costs=np.maximum(vals,0)
    weights=np.array([6.,6.,10.,14.,4.])
    f=weights[:,None]*(np.sqrt(1+costs)-1)
    if C is None:return vals,None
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
    J[2]*=6;J[3]*=3;J[4]*=2
    return vals,np.stack(J)



def summary(v):
    return {"max_rk":float(v[:2].max()+.944),"min_support":float(.016-v[2].max()/6),
            "diameter":float(2.829+v[3].max()/3),"min_area":float(.25-v[4].max()/2),
            "violation":float(v.max())}


def prefix_prices(world,shape,cfg,history):
    state=chart.grid(*cfg["prefix_check"],.63)
    best=(1e10,0);values=[]
    for i in range(len(history)+1):
        v=chart.price(world,shape,state,False);values.append(v)
        if v["peak"]<best[0]:best=(v["peak"],i)
        if i<len(history):
            q,J=shape.apply(state[0],state[1],history[i]);state=(q,J,*state[2:])
    return values,best[1]


def direction(V,J,trust,limit):
    ids=[];ns=V.shape[1]
    for ch in range(5):
        count=min(len(V[ch]),limit if ch<2 else limit//3)
        which=np.argpartition(V[ch],-count)[-count:]
        ids.extend((ch*ns+which).tolist())
    v=V.ravel()[ids];a=J.reshape(-1,J.shape[-1])[ids]
    # Coefficients are measured in predicted physical-violation units.
    scale=np.maximum(.06,np.max(abs(a),axis=0));b=csr_matrix(a/scale)
    n=len(scale);M=bmat([[b,None,csr_matrix(-np.ones((len(v),1)))],
                          [eye(n),-eye(n),None],[-eye(n),-eye(n),None],
                          [None,csr_matrix(np.ones((1,n))),None]],format="csr")
    upper=np.r_[-v,np.zeros(2*n),trust]
    cost=np.r_[np.zeros(n),np.full(n,1.4e-4),1.]
    sol=linprog(cost,A_ub=M,b_ub=upper,bounds=[(-.12,.12)]*n+[(0,.12)]*n+[(-.09,None)],method="highs")
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n]/scale,float(sol.x[-1])


def run(cfg,indir,out):
    fi=next(Path(indir).rglob("registered-chiral-cap.npz"));data=np.load(fi)
    base=data["base_coefficients"];z=data["correction"].copy();layers=data["chart"]
    world=chart.PairedWorld(base,z,cfg);shape=chart.Shear(cfg)
    pref,best=prefix_prices(world,shape,cfg,layers)
    model=ex.parent.prepare(*cfg["work_metric"],.52,cfg,base)
    coords=data["material_feet"];steps=[];scans=[]
    for roundno in range(cfg["outer_cycles"]):
        fresh,pr=ex.scan(z,base,cfg,.19+.34*roundno);scans.append(pr)
        coords=np.unique(np.vstack((coords,fresh)),axis=0)
        seed,C=ex.active(coords,cfg,base)
        def val(p,deriv):
            F=seed+np.einsum("nxdp,p->nxd",C,p,optimize=True)
            return actual_constraints(F,C if deriv else None,cfg["radius"],cfg["diameter"],cfg["physical_radius_target"])
        for j in range(cfg["inner_steps"]):
            V,J=val(z,True);cost=V.max();done=False
            if cost<-.003:break
            for trust in (.64,.25,.09):
                dz,pred=direction(V,J,trust,cfg["peak_bank"])
                for k in range(10):
                    trial=z+2.**(-k)*dz;v,_=val(trial,False)
                    if v.max()>=cost-max(1e-7,2e-5*abs(cost)):continue
                    metric=ex.radial.ev(model,trial,False,False)[2]
                    if metric["max_relative_gram"]>.27 or metric["rms_relative_gram"]>.08:continue
                    z=trial;steps.append([roundno,j,trust,2.**(-k),pred,summary(v),metric["max_relative_gram"]])
                    done=True;break
                if done:break
            if not done:break
        del seed,C
    _,report=ex.scan(z,base,cfg,.88);scans.append(report)
    indep=ex.parent.prepare(76,152,.77,cfg,base)
    final=ex.radial.ev(indep,z,False,False)[2]
    newworld=chart.PairedWorld(base,z,cfg)
    nf,_=prefix_prices(newworld,shape,cfg,layers[:best])
    marks=ex.marker(indep,z)
    result={"parent_member_sha":hashlib.sha256(fi.read_bytes()).hexdigest(),"true_steps":len(steps),
            "prefix_prices":pref,"best_parent_prefix":best,"new_prefix_prices":nf,"scans":scans,
            "end_gram":final,"marks":marks,"history":steps}
    (out/"actual-minimax-chiral-body.json").write_text(json.dumps(result,indent=2)+"\n")
    np.savez_compressed(out/"minimax-chiral-body.npz",base_coefficients=base,correction=z,
                        old_shear_layers=layers,best_prefix=best,material_feet=coords)
    print(json.dumps({"steps":len(steps),"original":scans[0],"last":report,"metric":final,
                      "best_prefix":best,"original_gram":pref[0],"best_gram":pref[best],
                      "terminal_register":nf[-1],"marker":max(marks,key=lambda x:x["lower"])}))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    run(cfg,sys.argv[2],out)
