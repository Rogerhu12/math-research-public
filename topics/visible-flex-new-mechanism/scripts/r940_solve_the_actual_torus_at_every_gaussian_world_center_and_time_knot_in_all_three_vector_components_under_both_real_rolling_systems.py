"""Solve for all three world components at every Gaussian site and time knot under actual torus constraints."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import r940_correct_both_the_area_and_total_mean_curvature_of_the_actual_torus_with_regular_ambient_fields_and_reprice_the_shared_tensor as global_field
import r940_change_the_actual_two_time_physical_gram_rays_while_fixing_both_landmark_positions_and_releasing_their_tangent_jets as marked

base=marked.base;critical=marked.critical;joint=marked.joint
OUT="independent-three-component-gaussian-world-steps-on-the-actual-fourteen-layer-torus"

def take_sites(values,count):
    if len(values)<=count:return np.arange(len(values))
    ids=np.argpartition(values,-count)[-count:]
    return ids[np.argsort(values[ids])[::-1]]

def jets(positions,centers,h):
    logits=(positions@centers.T-.5*np.sum(centers**2,axis=1))/h**2
    w=np.exp(logits-logits.max(axis=1,keepdims=True));w/=w.sum(axis=1,keepdims=True)
    y=(centers[None]-w[:,None,:]@centers)/h**2
    return w,y

def knot_pair(t,knots):
    k=max(0,min(len(knots)-2,int(np.searchsorted(knots,t,side="right"))-1))
    f=(t-knots[k])/(knots[k+1]-knots[k])
    return [(i,v) for i,v in ((k,1-f),(k+1,f)) if v>1e-14]

class Rows:
    def __init__(self,n):
        self.n=n;self.cols=[];self.values=[];self.bounds=[]
    def add(self,ids,values,rhs):
        ids=np.concatenate([np.asarray(x,dtype=int).ravel() for x in ids])
        values=np.concatenate([np.asarray(x,dtype=float).ravel() for x in values])
        if len(ids)!=len(values) or not np.all(np.isfinite(values)):raise ArithmeticError("invalid world-vector row")
        use=values!=0
        self.cols.append(ids[use]);self.values.append(values[use]);self.bounds.append(rhs)
    def matrix(self):
        rows=np.repeat(np.arange(len(self.bounds)),[len(a) for a in self.cols])
        return sparse.coo_matrix((np.concatenate(self.values),(rows,np.concatenate(self.cols))),
            shape=(len(self.bounds),self.n)).tocsr(),np.asarray(self.bounds)

def pair_load(X,N,w,y,i,j,r,opposite):
    d=X[j]-X[i];dd=d@d;ni,nj=N[i],N[j]
    gi=w[i,:,None]*y[i];gj=w[j,:,None]*y[j]
    gi-=np.outer(gi@ni,ni);gj-=np.outer(gj@nj,nj)
    if opposite:
        nm=ni-nj;npair=ni+nj;raw=d@npair
        a=abs(raw);root=np.sqrt(a*a+dd*(nm@nm));k=(a+root)/dd
        if root<=1e-14:raise ArithmeticError("degenerate active opposite-normal pair")
        vd=(k*np.sign(raw)*npair-k*k*d)/root
        vi=(k*np.sign(raw)*d+nm)/root;vj=(k*np.sign(raw)*d-nm)/root
        coeff=r*(np.outer(w[j]-w[i],vd)-np.outer(gi@vi,ni)-np.outer(gj@vj,nj))
        return r*k,coeff
    raw=ni@d;sgn=np.sign(raw);rate=2*r*abs(raw)/dd
    vd=2*r*sgn*ni/dd-2*rate*d/dd
    return rate,np.outer(w[j]-w[i],vd)-(2*r*sgn/dd)*np.outer(gi@d,ni)

def focal_load(n,T,k,u,w,y,r):
    v=u@T
    a=y@v
    grad=w*a
    hess=w*(a*a-w@(a*a))
    gn=w*(y@n)
    return r*np.sign(k)*(np.outer(hess+k*gn,n)-2*k*np.outer(grad,v))

class FullWorld:
    def __init__(self,W,H,z,t,knots,r):
        self.w=W;self.h=H;self.z=z;self.t=t;self.knots=knots;self.r=r
        self.centers_idx=global_field.nearest_grid(z,11,8,(.32,.61))
        ti=[int(np.argmin(abs(t-k))) for k in knots]
        if not np.allclose(t[ti],knots,atol=1e-14,rtol=0):raise ValueError("actual physical knot missing")
        self.centers=W[ti][:,self.centers_idx,0];self.width=.86
        self.nk,self.nj=self.centers.shape[:2];self.nw=self.nk*self.nj*3
        self.metric_idx=global_field.nearest_grid(z,6,4,(.4,.5))
        self.F=base.density(z,self.metric_idx)
        self.basis=joint.make_full(H,self.F);self.nh=self.basis.shape[-1]
        self.n=self.nw+self.nh+2;self.kcols=np.arange(self.nw).reshape(self.nk,-1)
        self.hcols=np.arange(self.nw,self.nw+self.nh)
        self.white=np.linalg.inv(np.linalg.cholesky(H[:,0]))
    def solve(self,ordinary,opposite,extra,attempt):
        rows=Rows(self.n);counts=dict(metric=0,focal=0,ordinary=0,opposite=0,cross_time=0)
        npoint=len(self.z);reserve=.00016
        for it,(tt,world) in enumerate(zip(self.t,self.w,strict=True)):
            T,G,N,B,K,U=base.shape(world)
            vals,E=base.spectral(G,self.white);log=np.log(vals)
            active=[];pairs=[]
            for side,sign in ((0,-1),(1,1)):
                active.extend(("metric",int(j),side,sign) for j in take_sites(sign*log[:,side],5))
            for side in (0,1):
                active.extend(("focal",int(j),side,0) for j in take_sites(abs(K[:,side]),3))
            active.extend(extra.get((it,"site"),set()))
            for op,records in [(False,ordinary[it]),(True,opposite[it])]:
                pairs.extend((op,int(q[1]),int(q[2])) for q in records[:2])
            pairs+=list(extra.get((it,"pair"),set()))
            pids=sorted({j for _,j,_,_ in active}|{j for _,i,k in pairs for j in (i,k)})
            lookup={j:q for q,j in enumerate(pids)}
            interp=knot_pair(tt,self.knots);data=[]
            for k,a in interp:
                w,y=jets(world[pids,0],self.centers[k],self.width)
                data.append((k,a,w,y))
            for dtype,j,side,sign in set(active):
                l=lookup[j];ids=[];values=[]
                if dtype=="metric":
                    u=E[j,:,side];v=u@T[j]
                    for k,a,w,y in data:
                        ids.append(self.kcols[k]);values.append(a*sign*2*np.outer(w[l]*(y[l]@v),v)/vals[j,side])
                    deltaH=np.einsum("i,ijc,j->c",u,self.basis[j,0],u)
                    ids.extend((self.hcols,[-1+self.n]));values.extend((-sign*deltaH,[-1.]))
                    rhs=-sign*log[j,side]
                else:
                    kval=K[j,side];u=U[j,:,side]
                    for k,a,w,y in data:
                        ids.append(self.kcols[k]);values.append(a*focal_load(N[j],T[j],kval,u,w[l],y[l],self.r))
                    ids.append([self.n-2]);values.append([.3465*abs(kval)])
                    rhs=1-reserve-self.r*abs(kval)
                rows.add(ids,values,rhs);counts[dtype]+=1
            for op,i,j in set(pairs):
                ids=[];values=[]
                for k,a,w,y in data:
                    rate,load=pair_load(world[pids,0],N[pids],w,y,lookup[i],lookup[j],self.r,op)
                    ids.append(self.kcols[k]);values.append(a*load)
                ids.append([self.n-2]);values.append([.3465*rate/self.r])
                rows.add(ids,values,1-reserve-rate);counts["opposite" if op else "ordinary"]+=1
        # Common-H-independent rays between two observed times prevent fitting the comparison tensor alone.
        gaps,low,high,rays,_=marked.pair_rays(self.w,self.h,self.z)
        for j in take_sites(gaps,120):
            ids=[];values=[]
            for it,sign in ((high[j],1),(low[j],-1)):
                u=rays[j];T=self.w[it,j,1:3];v=u@T
                for k,a in knot_pair(self.t[it],self.knots):
                    w,y=jets(self.w[it,j:j+1,0],self.centers[k],self.width)
                    ids.append(self.kcols[k]);values.append(a*sign*np.outer(w[0]*(y[0]@v),v)/(v@v))
            ids.append([self.n-1]);values.append([-1.])
            rows.add(ids,values,-gaps[j]);counts["cross_time"]+=1
        for i in self.kcols[0]:
            for sg in (-1.,1.):rows.add([[i,self.n-2]],[[sg,-1.]],0.)
        A,b=rows.matrix()
        c=np.zeros(self.n);c[-1]=1.;c[-2]=.025
        bounds=[(-.034,.034)]*self.nw
        for i in np.r_[self.kcols[0],self.kcols[-1]]:bounds[i]=(-.007,.007)
        bounds.extend([(-.0025,.0025)]*self.nh+[(0.,.007),(0.,.5)])
        sol=linprog(c,A_ub=A,b_ub=b,bounds=bounds,method="highs",options={"time_limit":360})
        if sol.x is None:return None,dict(status=int(sol.status),message=sol.message,rows=counts)
        maxgap=float(np.max(A@sol.x-b))
        info=dict(status=int(sol.status),message=sol.message,rows=counts,columns=self.n,nnz=int(A.nnz),
           linear_epigraph=float(sol.x[-1]),largest_linear_violation=maxgap,exchange=attempt)
        if maxgap>2e-6:return None,info
        return (sol.x[:self.nw].reshape(self.nk,self.nj,3),sol.x[self.hcols]),info
    def direction(self,coeff):
        result=np.empty_like(self.w)
        for it,(t,w) in enumerate(zip(self.t,self.w,strict=True)):
            result[it]=0
            for k,a in knot_pair(t,self.knots):
                c=self.centers[k];v=coeff[k]
                for j in range(0,len(w),240):
                    result[it,j:j+240]+=a*global_field.unit_field(w[j:j+240],c,v,self.width)
        return result
def audit(model):
    # Independently difference actual world coordinates and curvature pencils before solving.
    rng=np.random.default_rng(20261209)
    k=len(model.knots)//2
    it=int(np.argmin(abs(model.t-model.knots[k])));allw=model.w[it]
    T0,G0,N0,B0,K0,U0=base.shape(allw)
    _,opp=critical.critical_pairs(allw,T0,N0,model.r)
    ids=np.array([opp[0][1],opp[0][2]],int);w=allw[ids]
    C=model.centers[k];direction=rng.normal(size=C.shape)*.01
    d=global_field.unit_field(w,C,direction,model.width)
    T,G,N,B,K,U=base.shape(w)
    weights,y=jets(w[:,0],C,model.width)
    f0=[]
    for i in range(2):
        for side in (0,1):
            f0.append(np.sum(focal_load(N[i],T[i],K[i,side],U[i,:,side],weights[i],y[i],model.r)*direction))
    a0=[];test=[]
    for op in (False,True):
        rate,v=pair_load(w[:,0],N,weights,y,0,1,model.r,op)
        a0.append(float(np.sum(v*direction)))
    ray=np.array([.52,.31]);v=ray@T[1]
    metric=2*np.sum(np.outer(weights[1]*(y[1]@v),v)*direction)/(v@v)
    delta=2e-5
    for sign in (-1.,1.):
        Y=w+sign*delta*d;t,g,n,b,kk,uu=base.shape(Y)
        chord=Y[1,0]-Y[0,0];size=chord@chord
        near=2*model.r*abs(chord@n[0])/size
        across=model.r*critical.opposite(Y[:,0],n,np.array([0]),np.array([1]))[0]
        test.append([*(model.r*abs(kk)).ravel(),near,across,np.log(ray@g[1]@ray)])
    fd=(np.array(test[1])-test[0])/(2*delta)
    difference=np.abs(fd-np.r_[f0,a0,metric])
    if difference.max()>3e-6:raise ArithmeticError(("ambient full-vector differential failed",difference.tolist()))
    return dict(focal= float(max(difference[:4])),ordinary=float(difference[4]),opposite=float(difference[5]),metric=float(difference[6]))
def exact_diameter(v):
    cf=[[Q.from_float(float(a)) for a in row] for row in v]
    d=max([Q(0)]+[sum((a-b)**2 for a,b in zip(x,y)) for i,x in enumerate(cf) for y in cf[:i]])
    return base.sqrt_bound(d)
def diagonal(v):
    return base.sqrt_bound(sum((Q.from_float(float(a))-Q.from_float(float(b)))**2 for a,b in zip(v.max(0),v.min(0))))
def directed_budget(ep,centers,coeff,width):
    d0=exact_diameter(coeff[0]);d1=exact_diameter(coeff[-1])
    L=max(diagonal(c)*diagonal(v) for c,v in zip(centers,coeff,strict=True))/(4*Q.from_float(width)**2)
    def at(alpha):
        a=Q.from_float(float(alpha))
        D=Q(ep["diameter_upper"])+a*d0
        m=Q(ep["material_lower"])-a*(d0+d1)/2
        e=Q(ep["image_lower"])-a*(d0+d1)/2
        return dict(D0_upper=str(D),material_lower=str(m),image_lower=str(e),terminal_diameter_lower=str(D+2*e),
                    ambient_Lip_upper=str(a*L),certified=bool(a*L<1 and m>=3*D/10 and e>0),
                    display=[float(z) for z in (D,m,e,a*L)])
    return at
def exchange_rows(extra,actual,lr,fc,near,opp,target,r):
    nf=0
    for it in range(len(lr)):
        for side,sign in ((0,-1),(1,1)):
            score=sign*lr[it,:,side]
            for j in take_sites(score,4):
                if score[j]>target-5e-4:
                    extra.setdefault((it,"site"),set()).add(("metric",int(j),side,sign));nf+=1
        for side in (0,1):
            for j in take_sites(fc[it,:,side],3):
                if fc[it,j,side]>.997:
                    extra.setdefault((it,"site"),set()).add(("focal",int(j),side,0));nf+=1
        for op,line in ((False,near[it]),(True,opp[it])):
            for value,i,j,_ in line:
                if value>.996:
                    extra.setdefault((it,"pair"),set()).add((op,int(i),int(j)));nf+=1
    return nf
def main():
    ctx.prec=160
    old=global_field.table("parent")
    ep=json.loads(next(Path("true-endpoint").glob("directed-endpoint-positions*")).read_text())
    if not old["complete"] or old["accepted"]!=2 or not ep["both_proved"] or ep["reported"]!=2:
        raise ValueError("the actual two physical steps and their directed positions are required")
    with np.load(base.file("parent",".npz")) as f:W,H,z,t=[f[k] for k in ("final_six","final_common_two","material","phases")]
    if W.shape[:2]!=(303,3108):raise ValueError("unrecognized full material bank")
    knots=np.asarray(old["new_real_knots"]);r=float(Q(ep["diameter_upper"])/10)
    base.geometric_pairs=critical.critical_pairs
    model=FullWorld(W,H,z,t,knots,r)
    checks=audit(model);base.RADIUS=critical.R=r
    lr,fc,ordinary,opp=base.extrema(W,H)
    baseline=base.stats(lr,fc,ordinary,opp)
    result=dict(complete=False,true_parent=48274102493,directed_parent=48277098467,baseline=baseline,
      physical_time_knots=len(knots),independent_world_vectors=model.nj*model.nk,world_unknowns=model.nw,
      common_tensor_unknowns=model.nh,differential_check=checks,history=[],accepted=0)
    print("ACTUAL INDEPENDENT THREE-COMPONENT WORLD AND FINITE DERIVATIVES",json.dumps(result),flush=True)
    extra={};best=None
    def save():Path(OUT+".json").write_text(json.dumps(result,separators=(",",":")))
    for attempt in range(2):
        sol,info=model.solve(ordinary,opp,extra,attempt);record=dict(solve=info,trials=[]);result["history"].append(record);save()
        print("DIRECT PHYSICAL AND SHARED TENSOR CONSTRAINED LP",info,flush=True)
        if sol is None:break
        v,q=sol;direction=model.direction(v);dh=joint.delta_metric(model.basis,q)
        enclose=directed_budget(ep,model.centers,v,model.width)
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            certificate=enclose(alpha);positive=joint.positive(alpha*q)
            if not certificate["certified"] or positive<=0:
                record["trials"].append(dict(alpha=alpha,global_bounds=certificate["display"],positive_tensor=str(positive)));continue
            y=W+alpha*direction;h=H+alpha*dh
            rr=float(Q(certificate["D0_upper"])/10);base.RADIUS=critical.R=rr
            l,f,o,x=base.extrema(y,h);price=base.stats(l,f,o,x)
            added=exchange_rows(extra,model,l,f,o,x,baseline["peak"],rr)
            rec=dict(alpha=alpha,data=price,global_bounds=certificate["display"],additional_contact_rows=added)
            record["trials"].append(rec);save()
            print("FULL NONLINEAR INDIVIDUAL WORLD VECTOR TRIAL",alpha,price,certificate["display"],flush=True)
            if max(price[k] for k in ("focal","rolling","opposite"))<=1 and price["peak"]<baseline["peak"]-2e-7:
                if best is None or price["peak"]<best[0]:
                    best=(price["peak"],alpha,v.copy(),q.copy(),certificate,price)
        if best is not None:break
    if best is not None:
        _,a,v,q,end,price=best;dw=model.direction(v)
        y=W+a*dw;h=H+joint.delta_metric(model.basis,a*q)
        gaps,lo,hi,ray,_=marked.pair_rays(y,h,z);i=int(gaps.argmax())
        result.update(accepted=1,selected=price,endpoint_certificate=end,selected_alpha=a,
            endpoint_pair=dict(material=i,times=[float(t[lo[i]]),float(t[hi[i]])],relative_floor=float(np.tanh(gaps[i]))))
        np.savez_compressed(OUT+".npz",final_six=y,final_common_two=h,material=z,phases=t,world_centers=model.centers,
            complete_vectors=a*v,gaussian_width=model.width,real_knot_times=knots,shared_basis_material=model.metric_idx,shared_coefficients=a*q)
    result["complete"]=True;save()
    print("ACTUAL FULL-VECTOR GAUSSIAN PHYSICAL RESULT",result["accepted"],result.get("selected"),result.get("endpoint_pair"),flush=True)
if __name__=="__main__":main()
