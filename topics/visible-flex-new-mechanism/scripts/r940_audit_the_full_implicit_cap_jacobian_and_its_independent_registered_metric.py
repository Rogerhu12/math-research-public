"""Actual implicit physical derivatives and an independent reconstruction of the same material chart."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
import r940_fit_all_three_registered_gram_components_with_the_integrated_actual_angle_jacobian as reg
driver=reg.driver
w=reg.w
gn=reg.gn
chart=reg.chart

def audit(family,x):
    local,lam,J,M,err=family.physical(x,0)
    f,A=family.f.obj[0].evaluate(local,True)
    T=family.maps[0];k=family.k;p=family.p
    G=A@T
    L=np.asarray(A[:,k:k+p]@family.integrals.B)
    R=-np.linalg.solve(M,np.asarray(T[k:k+p].T@J.T).T)
    R[:,0]+=np.linalg.solve(M,np.array([1.,0.]))
    R[:,k]+=np.linalg.solve(M,np.array([0.,1.]))
    local_H,local_g=driver.clock.implicit_normal(A,f,J,M,family.integrals.B,k)
    E=driver.clock.augmented_map(T,k,k)
    H,gradient=driver.clock.transport_normal(local_H,local_g,E)
    diagonal=np.maximum(np.diag(H),family.N*1.e-6)
    scale=np.sqrt(diagonal)
    eig=np.linalg.eigvalsh(.5*(H+H.T)/scale[:,None]/scale[None,:])
    signed_gradient=np.asarray(G.T@f).ravel()+R.T@(L.T@f)
    gradient_discrepancy=float(np.linalg.norm(gradient-signed_gradient)/np.linalg.norm(gradient))
    direction=np.random.default_rng(691).normal(size=len(x))
    direction/=np.linalg.norm(direction)
    ad=G@direction+L@(R@direction)
    n=family.f.obj[0].n
    rows=[]
    for step in [3.e-8,8.e-9]:
        try:
            plus=family.physical(x+step*direction,0)[0]
            minus=family.physical(x-step*direction,0)[0]
            fp=family.f.obj[0].evaluate(plus)
            fm=family.f.obj[0].evaluate(minus)
            fd=(fp-fm)/(2*step)
            rows.append(dict(step=step,full=float(np.linalg.norm(fd-ad)/np.linalg.norm(ad)),
                gram=float(np.linalg.norm((fd-ad)[-3*n:])/np.linalg.norm(ad[-3*n:])),
                cost=float((fp@fp-fm@fm)/(2*step)),analytic=float(2*gradient@direction)))
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
            rows.append(dict(step=step,error=str(e)))
    gauges=[]
    for end in range(2):
        for mode in range(2):
            v=np.zeros(len(x));v[k+1+end*p:k+1+(end+1)*p]=family.integrals.B[:,mode]
            v/=np.linalg.norm(v)
            product=G@v+L@(R@v)
            gauges.append(dict(endpoint=end,mode=mode,
                direct_norm=float(np.linalg.norm(product)),
                normal_quadratic=float(v@H@v),
                cancellation_ratio=float(np.linalg.norm(product)/max(np.linalg.norm(G@v),1.e-300))))
    result=dict(time=float(family.times[0]),steps=rows,
        normal_eigenvalues=[float(eig[0]),float(eig[-1])],gradient_discrepancy=gradient_discrepancy,
        directional_normal=float(direction@H@direction),
        directional_direct=float(ad@ad),gauges=gauges,
        root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
        root_residual=err.tolist())
    w.a.s.log("FULL_IMPLICIT_GRAM_DERIVATIVE",**result)
    return result,local

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False)
    x=data["X"];seed=data["seed"]
    cfg.update(cfg["schedule"][-1])
    w.a.install();w.a.install_patch()
    gn.old_evaluate=reg.BasePatch.evaluate
    w.Patch=reg.Patch;w.Family=reg.LocalFamily
    integral=driver.g.Integrals(cfg);integral.B=data["B"];integral.axes=data["axes"].tolist()
    audits=[];locals_=[]
    for t in cfg["inspect_times"]:
        family=driver.Family(cfg,[t],seed,integral)
        row,local=audit(family,x)
        audits.append(row);locals_.append(local)
        (out/"implicit-derivatives.json").write_text(json.dumps(audits))
        del family
    if min(a["normal_eigenvalues"][0] for a in audits)<-1.e-8:
        raise ValueError("corrected actual normal matrix is not positive semidefinite")
    good=[min(r["full"] for r in a["steps"] if "full" in r) for a in audits]
    if max(good)>5.e-5:raise ValueError("complete implicit physical derivative discrepancy")
if __name__=="__main__":main()
