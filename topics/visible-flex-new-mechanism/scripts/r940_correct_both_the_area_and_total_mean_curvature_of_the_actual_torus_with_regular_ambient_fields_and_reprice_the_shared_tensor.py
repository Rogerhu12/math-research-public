"""Seek an actual smooth ambient field that corrects both total area and total mean curvature."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy.spatial import Delaunay,cKDTree,distance
from scipy.optimize import brentq,minimize_scalar
from flint import ctx
import r940_continue_the_authentic_two_marked_positions_and_both_endpoint_diameters_after_each_nonuniform_torus_step as truth
import r940_solve_for_supported_physical_torus_deformations_using_the_true_normalized_critical_radius_of_every_opposite_normal_pair as rolling

base=rolling.base
OUT="simultaneous-global-area-and-total-mean-curvature-physical-torus"
Q=Fraction
def table(folder):
    return json.loads(base.file(folder,".json").read_text())
def weights(z):
    shifts=np.array([(i,j) for i in (-1,0,1) for j in (-1,0,1)])
    tiled=(shifts[:,None,:]+z).reshape(-1,2)
    tri=Delaunay(tiled).simplices
    p=tiled[tri];center=p.mean(axis=1)
    keep=np.all((center>=0)&(center<1),axis=1)
    tri=tri[keep];p=p[keep];a,b=p[:,1]-p[:,0],p[:,2]-p[:,0]
    mass=np.abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])/6
    w=np.zeros(len(z));np.add.at(w,(tri%len(z)).ravel(),np.repeat(mass,3))
    if abs(w.sum()-1)>1e-9 or w.min()<0:raise ArithmeticError("periodic quadrature cover")
    return w
def nearest_grid(z,n,m,shift):
    a,b=np.meshgrid((np.arange(n)+shift[0])/n,(np.arange(m)+shift[1])/m,indexing="ij")
    return np.unique(cKDTree(z,boxsize=1.).query(np.stack((a,b),axis=-1).reshape(-1,2)%1)[1])
def moments(w,quad):
    t,u=w[:,1],w[:,2];normals=np.cross(t,u)
    area=np.linalg.norm(normals,axis=1)
    if np.min(area)<=0:raise ArithmeticError("singular actual tangent")
    n=normals/area[:,None]
    L,M,B=np.einsum("pdc,pc->dp",w[:,3:6],n)
    e,f,g=np.sum(t*t,axis=1),np.sum(t*u,axis=1),np.sum(u*u,axis=1)
    H=(g*L-2*f*M+e*B)/(2*area*area)
    K=(L*B-M*M)/(area*area)
    return np.array([quad@area,quad@(H*area),quad@(K*area)])
def unit_field(X,centers,n,h):
    positions=X[:,0]
    logits=(positions@centers.T-.5*np.sum(centers*centers,axis=1))/h**2
    weights=np.exp(logits-logits.max(axis=1,keepdims=True))
    weights/=weights.sum(axis=1,keepdims=True)
    avg=weights@centers;V=weights@n
    y=centers[None]-avg[:,None];v=n[None]-V[:,None]
    coeff=np.einsum("pja,pda->pjd",y,X[:,1:],optimize=True)/h**2
    out=np.empty_like(X);out[:,0]=V
    out[:,1:]=np.einsum("pj,pjc,pjd->pdc",weights,v,coeff,optimize=True)
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
        out[:,k]+=np.einsum("pj,pjc,pj,pj->pc",weights,v,coeff[:,:,i],coeff[:,:,j],optimize=True)
    return out
def field(w,indices,h):
    W=w[indices];C=W[:,0];N=base.unit(np.cross(W[:,1],W[:,2]))
    # Store binary directions as the actual field coefficients. Their rounded norms
    # need not equal one. A dyadic bound below is used for the true global budget.
    out=np.concatenate([unit_field(w[i:i+200],C,N,h) for i in range(0,len(w),200)])
    return C,N,out
def smooth_offset(w,V,q,M0,A0,limit):
    def result(d):
        a,m,k=moments(w+d*V,q)
        if m*M0<=0:return None
        s=M0/m
        return np.log(s*s*a/A0),s,a,m,k
    dgrid=np.linspace(-limit,limit,15);F=[result(d) for d in dgrid]
    roots=[]
    for i in range(len(dgrid)-1):
        if F[i] is None or F[i+1] is None:continue
        if F[i][0]==0:roots.append(dgrid[i]);continue
        if F[i][0]*F[i+1][0]<0:
            roots.append(brentq(lambda d:result(d)[0],dgrid[i],dgrid[i+1],xtol=2e-13))
    if F[-1] is not None and F[-1][0]==0:roots.append(dgrid[-1])
    if roots:
        d=min(roots,key=abs)
        return d,result(d)[1],True,result(d)[0]
    ids=[i for i,v in enumerate(F) if v is not None]
    if not ids:return 0.,1.,False,None
    j=min(ids,key=lambda i:abs(F[i][0]));lo=dgrid[max(0,j-1)];hi=dgrid[min(j+1,len(F)-1)]
    minim=minimize_scalar(lambda d:abs(result(d)[0]) if result(d) is not None else 1000.,bounds=(lo,hi),method="bounded")
    d=min((float(minim.x),dgrid[j]),key=lambda x:abs(result(x)[0]) if result(x) else 1000.)
    return d,result(d)[1],False,result(d)[0]
def dy(x):return Q.from_float(float(x))
def certified_geometry(ep,D,m0,E0,C,N,h,s,c):
    # Triangular center diameter and direction norm bounds are exact for the stored coefficients.
    # Gruss bounds all unit projections of the derivative by radius_product / h^2.
    maxnorm=Q(0);lip=Q(0)
    for centers,directions,sc,amp in zip(C,N,s,c,strict=True):
        nb=base.sqrt_bound(max(sum(dy(v)**2 for v in n) for n in directions))
        # Diameter from a single enclosing AABB diagonal, independent of the evaluation point.
        dc=base.sqrt_bound(sum((dy(a)-dy(b))**2 for a,b in zip(centers.max(axis=0),centers.min(axis=0))))
        L=dc*nb/(2*dy(h)**2)
        lip=max(lip,abs(dy(amp))*L/dy(sc));maxnorm=max(maxnorm,nb)
    if s[0]!=1. or c[0]!=0.:raise ValueError("initial diameter gauge is not fixed")
    # X_1 has diameter at least D+2E; the new endpoint moves each position by at most |c|nb after scaling.
    s1=dy(s[-1]);magnitude=abs(dy(c[-1]))*maxnorm
    end=s1*(D+2*E0)-2*magnitude
    if ep["true_marked_chord_orientation"]=="initial longer":
        m=m0-max(Q(0),s1-1)*max(Q(0),D-2*m0)/2-magnitude
    elif s1>=1:m=m0-magnitude
    else:
        box=ep["endpoint_intervals"][1]
        bounds=[(Q(b[0])-Q(a[1]),Q(b[1])-Q(a[0])) for a,b in zip(*box,strict=True)]
        ch=truth.prior.bank.exact.norm_box(bounds)[1]
        m=m0-(1-s1)*ch/2-magnitude
    return dict(D=str(D),material_lower=str(m),mat_margin=str(m-3*D/10),image_lower=str((end-D)/2),
       ambient_relative_Lipschitz_upper=str(lip),positive=bool(lip<1 and m>=3*D/10 and end>D),
       display=[float(v) for v in (D,m,(end-D)/2,lip)])
def main():
    ctx.prec=180;parent=table("parent");base.geometric_pairs=rolling.critical_pairs
    if not parent["complete"]:raise ValueError("incomplete nonuniform physical parent")
    old,graph=truth.read()
    if parent["accepted"]:
        with np.load(base.file("parent",".npz")) as f:
            ep=truth.enclose(old,graph,f,parent)
            W,H,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
    else:
        with np.load(base.file("previous-world",".npz")) as f:
            W,H,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
        ep=truth.enclose(old,graph,None,parent)
    print("NEW PHYSICAL PARENT DIRECTED FOUR ENDPOINTS",ep["display"],ep["both_proved"],flush=True)
    D=Q(ep["diameter_upper"]);m0=Q(ep["material_lower"]);E0=Q(ep["image_lower"])
    radius=float(D/10);base.RADIUS=rolling.R=radius
    q=weights(z);coarse=nearest_grid(z,28,19,(.31,.61));qc=weights(z[coarse])
    anc=nearest_grid(z,13,9,(.4,.7));width=1.
    V=np.empty_like(W);centers=[];normals=[];pars=[];are=[];cross=[]
    for it,w in enumerate(W):
        C,N,v=field(w,anc,width);centers.append(C);normals.append(N);V[it]=v
        a,m,k=moments(w,q);are.append([a,m,k]);cross.append(moments(w[coarse],qc))
        if it==0:
            A0,M0=a,m;pars.append((0.,1.,True,0.));continue
        # This trial range is tightened by a rigorous dyadic Lipschitz check on accepted fields.
        lim=min(.23,1.35*width**2/np.linalg.norm(np.ptp(C,axis=0)))
        pars.append(smooth_offset(w,v,q,M0,A0,lim))
    C=np.asarray(centers);N=np.asarray(normals);s=np.array([a[1] for a in pars]);d=np.array([a[0] for a in pars])
    a=np.asarray(are);ac=np.asarray(cross)
    audit=dict(parent_accepted=parent["accepted"],parent_directed=ep["display"],phases=len(t),sites=len(z),normal_sources=len(anc),
        roots=sum(int(v[2]) for v in pars),offset_range=[float(d.min()),float(d.max())],scale_range=[float(s.min()),float(s.max())],
        initial=a[0].tolist(),original_ranges=np.stack((a.min(0),a.max(0))).tolist(),
        coarse_independent_difference=np.max(abs(a-ac),axis=0).tolist(),trials=[])
    print("ACTUAL AREA AND TOTAL MEAN CURVATURE NORMAL RESPONSE",json.dumps(audit),flush=True)
    prior_lr,prior_curv,prior_ordinary,prior_opp=base.extrema(W,H)
    parent_stats=base.stats(prior_lr,prior_curv,prior_ordinary,prior_opp)
    def rank(st):return (max(0,st["focal"]-1,st["rolling"]-1,st["opposite"]-1),st["peak"])
    best=rank(parent_stats);choice=None
    Hwhite=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    for lam in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
        scal=1+lam*(s-1);amp=lam*s*d
        cert=certified_geometry(ep,D,m0,E0,C,N,width,scal,amp)
        peak=0.;focal=0.;mm=[];ind=[];worst=[]
        for it,w in enumerate(W):
            y=scal[it]*w+amp[it]*V[it];T,G,n,B,K,_=base.shape(y)
            estimates=np.linalg.eigvalsh(Hwhite@G@base.transpose(Hwhite))
            peak=max(peak,float(abs(np.log(estimates)).max()))
            focal=max(focal,radius*float(abs(K).max()));mm.append(moments(y,q));ind.append(moments(y[coarse],qc))
        mm=np.asarray(mm);ind=np.asarray(ind)
        record=dict(mix=lam,peak=peak,focal=focal,directed_physical_endpoint=cert["display"],full_macro_and_ambient_cert=cert["positive"],
            area_and_mean_spans=np.ptp(mm[:,:2],axis=0).tolist(),independent_spans=np.ptp(ind[:,:2],axis=0).tolist())
        # Reprice both actual rolling signs on the full proposed level whenever the local
        # focal and shared Gram could improve the geometry-first ordering.
        if cert["positive"] and (max(0.,focal-1),peak)<best:
            per=[]
            for it,w in enumerate(W):
                y=scal[it]*w+amp[it]*V[it];T,G,n,B,K,_=base.shape(y)
                o,c=rolling.critical_pairs(y,T,n,radius);per.append([o[0][0],c[0][0]])
            mx=np.max(per,axis=0);record.update(rolling=float(mx[0]),opposite=float(mx[1]))
            score=rank(record)
            if score<best:choice=(lam,scal.copy(),amp.copy(),cert);best=score
        audit["trials"].append(record);print("ACTUAL REGULAR WORLD TRIAL FOR BOTH INTEGRALS",json.dumps(record),flush=True)
    audit.update(complete=True,baseline=parent_stats,selected_mixture=None if choice is None else choice[0])
    if choice is not None:
        lam,scal,amp,cert=choice;out=scal[:,None,None,None]*W+amp[:,None,None,None]*V
        audit["selected_directed"]=cert
        np.savez_compressed(OUT+".npz",final_six=out,material=z,phases=t,final_common_two=H,
          field_centers=C,field_directions=N,gaussian_width=width,identity_multiplier=scal,field_multiplier=amp)
    Path(OUT+".json").write_text(json.dumps(audit,separators=(",",":")))
    print("FINAL FULL AREA AND MEAN CURVATURE WORLD",audit["selected_mixture"],"OLD",parent_stats,"NEW",best,flush=True)
if __name__=="__main__":main()
