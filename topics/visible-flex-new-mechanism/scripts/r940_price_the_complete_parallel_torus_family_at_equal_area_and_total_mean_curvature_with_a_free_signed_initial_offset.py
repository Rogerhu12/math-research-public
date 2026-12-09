"""Evaluate the true parallel-image pencils, retaining the initial signed offset as a free physical parameter."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize_scalar
import r940_correct_both_the_area_and_total_mean_curvature_of_the_actual_torus_with_regular_ambient_fields_and_reprice_the_shared_tensor as area

base=area.base
rolling=area.rolling
OUT="parallel-equal-global-integrals-and-signed-initial-offset-on-the-returned-torus"

def one(folder,suffix):
    hits=[p for p in Path(folder).glob("*"+suffix) if "-proposal-" not in p.name]
    if len(hits)!=1:raise ValueError((folder,suffix,hits))
    return hits[0]

def budget(D,m,e,scale,displacement,a):
    """Works for either orientation of the genuine marked chord difference."""
    s=Q.from_float(float(scale));a=Q.from_float(float(a));c=Q.from_float(float(displacement))+a
    new_D=D+2*abs(a)
    initial_long=m-max(Q(0),s-1)*max(Q(0),D-2*m)/2
    end_long=min(m,s*m+min(Q(0),s-1)*D/2)
    macro=min(initial_long,end_long)-abs(a)-abs(c)
    image=(s*(D+2*e)-2*abs(c)-new_D)/2
    return dict(diameter=float(new_D),material=float(macro),margin=float(macro-3*new_D/10),image=float(image),
       directed=[str(new_D),str(macro),str(image)],passed=bool(macro>3*new_D/10 and image>0))

def restrict(coeff,rhs,lo,hi):
    pos=coeff>0;neg=coeff<0
    if np.any((coeff==0)&(rhs<0)):return np.inf,-np.inf
    if np.any(pos):hi=min(hi,float(np.min(rhs[pos]/coeff[pos])))
    if np.any(neg):lo=max(lo,float(np.max(rhs[neg]/coeff[neg])))
    return lo,hi

def run(W,H,z,t,ep,parent):
    D,m,e=map(Q,(ep["diameter_upper"],ep["material_lower"],ep["image_lower"]))
    quad=area.weights(z)
    white=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    A=[];M=[];ks=[];tr=[];det=[];geom=[]
    coarse=area.nearest_grid(z,28,19,(.31,.61));qcoarse=area.weights(z[coarse]);check=[]
    for w in W:
        T,G,N,B,K,_=base.shape(w)
        moments=area.moments(w,quad);A.append(moments[0]);M.append(moments[1])
        check.append(area.moments(w[coarse],qcoarse)[:2])
        S=np.linalg.solve(G,B)
        tr.append(np.stack([np.trace(white@F@base.transpose(white),axis1=1,axis2=2) for F in (G,B,B@S)],axis=1))
        det.append(np.linalg.det(G)/np.linalg.det(H[:,0]))
        ks.append(K);geom.append((T,N,S))
    A=np.asarray(A);M=np.asarray(M);K=np.asarray(ks);tr=np.asarray(tr);det=np.asarray(det)
    if np.min(M)<=0:raise ArithmeticError("the selected orientation crosses zero mean integral")
    s=M[0]/M;c=(s*s*A-A[0])/(2*M[0]);s[0]=1.;c[0]=0.
    S=s[:,None,None];C=c[:,None,None]
    Kabs=abs(K);work=float(D/10)
    # Test all offsets, without gridding a. D+2|a| is a sufficient working diameter.
    # Each sampled focal rate at both signs of the diameter slope gives a linear inequality.
    lo=-np.inf;hi=np.inf;by_sign=[]
    for sign in (-1.,1.):
        lo,hi=restrict(K+sign*Kabs/5,S-C*K-work*Kabs,lo,hi)
        by_sign.append([lo,hi])
    def stats(a):
        d=c+a;den=S-d[:,None,None]*K
        if den.min()<=0:return dict(offset=float(a),regular=False,peak=float("inf"),focal=float("inf"))
        trace=s[:,None]**2*tr[:,:,0]-2*(s*d)[:,None]*tr[:,:,1]+d[:,None]**2*tr[:,:,2]
        determinant=det*np.prod(den,axis=2)**2
        root=np.sqrt(np.maximum(0.,trace**2-4*determinant));upper=(trace+root)/2;lower=determinant/upper
        logs=np.maximum(np.log(upper),-np.log(lower))
        rate=(work+.2*abs(a))*Kabs/den
        ix=np.unravel_index(np.argmax(logs),logs.shape);fx=np.unravel_index(np.argmax(rate),rate.shape)
        return dict(offset=float(a),regular=True,peak=float(logs[ix]),rms=float(np.sqrt(np.mean((np.log(upper)**2+np.log(lower)**2)/2))),
            peak_time_material=[int(v) for v in ix], focal=float(rate[fx]),focal_time_material_side=[int(v) for v in fx],
            signed_macro=budget(D,m,e,s[-1],c[-1],float(a)))
    # The minimax spectrum check is numerical. The interval intersection above treats every real a for this finite focal bank.
    grid=list(np.linspace(-.23,.23,25))+[0.]
    if lo<=hi and np.isfinite(lo+hi):grid.extend((lo,(lo+hi)/2,hi))
    def best(key,items):
        return min((r for r in items if r["regular"]),key=lambda r:r[key])
    trials=[stats(a) for a in np.unique(grid)]
    for key in ("focal","peak"):
        a=best(key,trials)["offset"]
        opt=minimize_scalar(lambda x:stats(float(x))[key],bounds=(a-.024,a+.024),method="bounded",
             options={"xatol":3e-6,"maxiter":22})
        trials.append(stats(float(opt.x)))
    candidates=[r for r in trials if r["regular"] and r["focal"]<=1+1e-12 and r["signed_macro"]["passed"]]
    if candidates:
        a=min(candidates,key=lambda r:r["peak"])["offset"]
    else:a=best("focal",trials)["offset"]
    test=stats(a);ordinary=0.;opposite=0.;iw=jw=None
    for it,(w,(T,N,shape)) in enumerate(zip(W,geom,strict=True)):
        d=c[it]+a
        y=s[it]*w[:,0]+d*N;Ty=s[it]*T-d*base.transpose(shape)@T
        mesh=np.zeros_like(w);mesh[:,0]=y;mesh[:,1:3]=Ty
        rr=(float(D)+2*abs(a))/10
        o,x=rolling.critical_pairs(mesh,Ty,N,rr)
        if o and o[0][0]>ordinary:ordinary=float(o[0][0]);iw=[it,int(o[0][1]),int(o[0][2])]
        if x and x[0][0]>opposite:opposite=float(x[0][0]);jw=[it,int(x[0][1]),int(x[0][2])]
    out=dict(complete=True,parent=parent,counts=[len(t),len(z)],quadrature_at_input=[float(A[0]),float(M[0])],
        independently_coarsened_mass_difference=np.max(abs(np.c_[A,M]-np.asarray(check)),axis=0).tolist(),
        scale_range=[float(min(s)),float(max(s))],offset_before_common_shift=[float(min(c)),float(max(c))],
        finite_all_offset_focal_interval=[float(lo),float(hi)],by_sign=by_sign,zero=stats(0.),
        minimum_focal=best("focal",trials),minimum_peak=best("peak",trials),selected=test,
        selected_ordinary=[ordinary,iw],selected_opposite=[opposite,jw],all_prices=trials,
        nominal_new_area=float(A[0]-2*a*M[0]),nominal_new_mean=float(M[0]))
    np.savez_compressed(OUT+".npz",material=z,phases=t,scale=s,offset_before_common_shift=c,common_signed_offset=a,
       quadrature_area=A,quadrature_mean=M)
    def safe(x):
        if isinstance(x,dict):return {k:safe(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [safe(v) for v in x]
        if isinstance(x,(float,np.floating)) and not np.isfinite(x):return str(x)
        return x
    Path(OUT+".json").write_text(json.dumps(safe(out),separators=(",",":"),allow_nan=False))
    for k in ("finite_all_offset_focal_interval","minimum_focal","minimum_peak","selected","selected_ordinary","selected_opposite"):print(k,out[k],flush=True)

def main():
    r=json.loads(one("vector-parent",".json").read_text())
    if not r["complete"]:raise ValueError("prior physical update is incomplete")
    if r["accepted"]:
        fpath=one("vector-parent",".npz");cert=r["endpoint_certificate"]
        ep=dict(diameter_upper=cert["D0_upper"],material_lower=cert["material_lower"],image_lower=cert["image_lower"])
    else:
        fpath=one("fallback-world",".npz")
        ep=json.loads(next(Path("true-endpoint").glob("directed-endpoint-positions*")).read_text())
    with np.load(fpath) as f:W,H,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
    run(W,H,z,t,ep,int(r["accepted"]))
if __name__=="__main__":main()
