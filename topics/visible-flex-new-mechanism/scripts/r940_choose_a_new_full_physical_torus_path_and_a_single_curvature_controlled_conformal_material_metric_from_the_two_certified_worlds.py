"""Choose a single curved conformal metric and a genuinely changed continuous physical path through the two certified torus fields."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,os,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import diags,vstack,hstack,csr_matrix,eye
from flint import ctx
import physical_bottleneck as movie
from actual_bottleneck_candidates import RUN,HASH,REPORT
law=movie.law
OUT='new_physical_crossover_and_one_smooth_curvature_controlled_conformal_metric_on_the_closed_torus.json'
PAR='complete_candidate_world_and_fixed_periodic_log_metric_coefficients_after_two_field_selection.npz'
FS=(9,11);D=1<<24

def geom(q,ref,w,c,r):
    base=law.Basis(q,*law.SH,2);fb=law.Basis(q,*FS,2).b
    a,b=[base.jets(net/law.DEN) for net in ref]
    Z=np.concatenate((np.sqrt(c*(1-w))*a,np.sqrt(c*w)*b),axis=2)
    T=Z[:,1:3];H=Z[:,3:6];g=law.gram(T);inv=np.linalg.inv(g)
    gamma=(H@T.swapaxes(1,2))@inv;normal=H-gamma@T
    K=(law.dot(normal[:,0],normal[:,2])-law.dot(normal[:,1],normal[:,1]))/np.linalg.det(g)
    contraction=np.stack([inv[:,0,0],2*inv[:,0,1],inv[:,1,1]],axis=1);drift=np.einsum('pa,pak->pk',contraction,gamma)
    lap=sum((diags(x)@b for x,b in zip(contraction.T,fb[3:6]))) - diags(drift[:,0])@fb[1] - diags(drift[:,1])@fb[2]
    return base,np.linalg.inv(np.linalg.cholesky(g)),fb[0],r*r*K,.5*r*r*lap,K,lap,np.sqrt(np.linalg.det(g))
def bounds(A,B,v,basis,W):
    def Z(k):
        raw=(movie.UNIT-int(v[k]))*A[k].astype(np.int64)+int(v[k])*B[k].astype(np.int64)
        return W@basis.jets(raw/(movie.UNIT*law.DEN))[:,1:3]
    T=Z(0);a,b=movie.eig(T);low=a.copy();high=b.copy()
    for k in range(1,len(v)):
        S=Z(k);c,d=movie.eig(S);_,s=movie.eig(S-T);u=np.divide(s+a-c,2*s,out=np.zeros_like(s),where=s>0);u=np.clip(u,0.,1.)
        low=np.minimum(low,(1-u)*a+u*c-u*(1-u)*s);high=np.maximum(high,d);T=S;a=c
    return low,high
def fit(lo,hi,spatial,curv_inputs,eta,r):
    if lo.min()<=0:raise ArithmeticError('positive held all-time material lower frame required')
    X=spatial;Y,k,A,area=curv_inputs
    # The positive measure over the old selected domain also gives a separate finite mass row.
    mask=k>0;row=(area*mask)@A/(len(k)*r*r);mass=np.mean(area*np.maximum(k,0))/(r*r)
    C=vstack([-A-eta*Y,A-eta*Y,row.reshape(1,-1),-X,X]).tocsr()
    const=np.r_[eta-k,eta+k,mass-4*np.pi-.16];bnds=[(-.55,.55)]*(FS[0]*FS[1])
    old=0.;end=.85;best=None
    for _ in range(17):
        e=(old+end)*.5
        y=np.r_[const,-np.log(hi)+np.log1p(e),np.log(lo)-np.log1p(-e)]
        z=linprog(np.zeros(len(bnds)),A_ub=C,b_ub=y,bounds=bnds,method='highs')
        if z.success:end=e;best=z.x
        else:old=e
    if best is None:return None
    e=min(.99,end+.00045);y=np.r_[const,-np.log(hi)+np.log1p(e),np.log(lo)-np.log1p(-e)]
    m=len(bnds);AA=vstack([hstack([C,csr_matrix((C.shape[0],1))]),hstack([eye(m),-np.ones((m,1))]),hstack([-eye(m),-np.ones((m,1))])]).tocsr()
    zz=linprog(np.r_[np.zeros(m),1.],A_ub=AA,b_ub=np.r_[y,np.zeros(2*m)],bounds=bnds+[(0.,.55)],method='highs')
    if zz.success:best=zz.x[:m]
    return np.rint(D*best).astype(np.int64),end
def terminal_ids(v):
    return int(v[0] in (0,movie.UNIT) and v[-1] in (0,movie.UNIT))
def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    history=json.loads((p/REPORT).read_text());raw=json.loads((p/law.parent.OUT).read_text());hp=json.loads((p/law.OUT).read_text());prod=tuple(hp[k] for k in ('weight_eighths','scalar_numerator','scalar_denominator'));w=prod[0]/8;c=prod[1]/prod[2]
    if not history['finished'] or history['parent_runs']!=[v[0] for v in movie.PARENTS] or history['parent_hashes']!=[v[1] for v in movie.PARENTS]:raise ValueError('different two physical bodies')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock'].copy()
    (A,B),parents=movie.recover(p,ref,clock,prod)
    den=law.DEN;n=len(A);rq=F(*parents[0]['endpoint']['D_rational']);r=float(rq/10)
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);off=[]
    for pr in [r['actual'] for r in parents]+[v['actual'] for v in history['trials'] if 'actual' in v]:
        for k,t,j in pr['arg']:
            for x,y in ((0,0),(.002,0),(-.002,0),(0,.002),(0,-.002)):off.append((fine[j]+np.array([x,y]))%1)
    q=np.unique(np.vstack([law.grid((39,43),.31),law.grid((29,31),.71),off]),axis=0);qcurv=law.grid((73,79),.495)
    basis,W,X,*_=geom(q,ref,w,c,r);_,_,Y,k,Aop,_,_,area=geom(qcurv,ref,w,c,r)
    zeros=np.zeros(n,dtype=np.int64);constant=np.full(n,movie.UNIT,dtype=np.int64)
    candidates=[np.array(x['weights'],dtype=np.int64) for x in history['trials'] if x.get('endpoint',{}).get('valid')]
    # With both true endpoints chosen from the original pair, these additional smooth interior crossover paths are physical even if the old fixed-g search kept none.
    for start,end in ((0,1),(1,0),(0,0),(1,1)):
        u=np.linspace(0,1,n);v=(1-u)*start+u*end
        if start==end:v=v+(1 if start==0 else -1)*np.sin(np.pi*u)**2
        candidates.append(np.rint(movie.UNIT*v).astype(np.int64))
    lookup={};proposals=[]
    def evaluate(v):
        key=v.astype('<i2').tobytes()
        if key not in lookup:lookup[key]=bounds(A,B,v,basis,W)
        return lookup[key]
    donor_bounds=[evaluate(v) for v in (zeros,constant)]
    def consider(v):
        lo,hi=evaluate(v);ans=fit(lo,hi,X,(Y,k,Aop,area),.99995,r)
        if ans is None:return
        f,model=ans;h=np.exp(X@(f/D));peak=max(np.max(hi/h)-1,1-np.min(lo/h));scores=[max(np.max(a1/h)-1,1-np.min(a0/h)) for a0,a1 in donor_bounds]
        proposals.append((float(peak),float(min(scores)),v.copy(),f,model))
    seen=set()
    for v in candidates:
        key=v.astype('<i2').tobytes()
        if key in seen or not terminal_ids(v):continue
        seen.add(key);consider(v)
    if proposals:
        # With the fitted metric frozen, select a second temporal path through the two actual fields.
        first=min(proposals,key=lambda row:row[0]);f_at=np.exp((X@(first[3]/D))*.5)
        table,layers=movie.costs((A,B),ref,w,c,q,material_scale=f_at)
        for _,_,v in movie.paths(table,layers)[:4]:
            key=v.astype('<i2').tobytes()
            if key not in seen:seen.add(key);consider(v)
    rows=[];result=dict(finished=False,source=RUN,source_sha256=HASH,selected=None,searches=len(proposals),trials=rows)
    def save():(o/OUT).write_text(json.dumps(result))
    save();print('complete log-metric spatial fits and genuine alternative physical paths',[(a,b) for a,b,*rest in proposals],flush=True)
    b=W=None;bf,Wf,FF,_,_,_,_,_=geom(fine,ref,w,c,r)
    cq=law.grid((97,101),.5);_,_,QC,KC,LC,_,_,ar=geom(cq,ref,w,c,r)
    cover=law.parent.cover;cert=law.parent.certified;law.DEN=den*movie.UNIT;cert.DEN=law.DEN;cover.DEN=law.DEN
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60;rank=[]
    for _,__,v,f,train in sorted(proposals,key=lambda z:z[0])[:6]:
        Z=movie.UNIT*A.astype(np.int64)+v[:,None,None,None]*(B.astype(np.int64)-A);idx=len(rows)
        if np.array_equal(Z,movie.UNIT*A.astype(np.int64)) or np.array_equal(Z,movie.UNIT*B.astype(np.int64)):continue
        ep=law.endpoints(Z,raw,rq);rec=dict(ep=ep,weights=v.tolist(),f=f.tolist(),training=train);rows.append(rec);save()
        if not ep['valid']:continue
        for scale in (1.,.875,.75,.5,.25,0.):
            coeff=np.rint(f*scale).astype(np.int64)/D;lc=LC@coeff;mass=np.mean(ar*np.maximum(KC-lc,0))/(r*r)
            if mass>4*np.pi+.05:break
        height=np.exp(-(QC@coeff))*(KC-lc);shift=max(0,int(np.ceil(D*np.log(max(float(np.max(abs(height)))/.9985,1.)))))
        f=np.rint(coeff*D).astype(np.int64)+shift;rec['f']=f.tolist();rec['curvature_scale']=scale;rec['added_constant']=shift
        coeff=f/D;sf=np.exp(-.5*(FF@coeff));base=[];new=law.prices(Z,bf,Wf*sf[:,None,None])
        law.DEN=den
        try:
            for T in (A,B):base.append(law.prices(T,bf,Wf*sf[:,None,None]))
        finally:law.DEN=den*movie.UNIT
        lc=LC@coeff;truth=np.exp(-(QC@coeff))*(KC-lc);mass=np.mean(ar*np.maximum(KC-lc,0))/(r*r)
        rec.update(independent=new,donors_at_same_metric=base,curvature_range=[float(truth.min()),float(truth.max())],total_positive_quadrature=float(mass));save()
        print('same held new conformal metric on two old and one changed body',idx,[x['peak'] for x in base],new['peak'],rec['curvature_range'],mass,flush=True)
        direct=new['peak']<min(a['peak'] for a in base)-1.e-8;rec['improves_both_at_same_metric']=bool(direct)
        combined=new['peak']<min(v['actual']['peak'] for v in parents)-1.e-8
        if (direct or combined) and max(abs(truth))<1 and mass>4*np.pi:rank.append((not direct,new['peak'],idx))
    for _,__,idx in sorted(rank):
        rec=rows[idx];v=np.array(rec['weights'],dtype=np.int64);Z=movie.UNIT*A.astype(np.int64)+v[:,None,None,None]*(B.astype(np.int64)-A);inh={}
        for j in range(n-1):
            for m,T in enumerate((A,B)):
                if np.array_equal(Z[j:j+2],T[j:j+2].astype(np.int64)*movie.UNIT):inh[j]=m;break
        ep=rec['ep'];geo=dict(inherited=inh);rec['tube']=geo;save()
        existing=next((x for x in history['trials'] if x['weights']==rec['weights'] and set(x.get('tube',{}).get('certified_slabs',[]))==set(range(n-1)) and x['tube'].get('remaining_box_counts')==[0,0]),None)
        if existing is not None:
            if ep['D_rational']!=existing['endpoint']['D_rational']:raise ValueError('changed physical radius')
            geo.update(certified_slabs=list(range(n-1)),remaining_box_counts=[0,0],previous_exact_path=True)
        elif not movie.geometry(cover,Z,ep,inh,[int(a[0]) for a in rec['independent']['arg']],stop,geo,save,'conformal-path-'+str(idx)):continue
        np.savez_compressed(o/PAR,controls=Z,spatial_denominator=den*movie.UNIT,clock=clock,reference_controls=ref,reference_spatial_denominator=den,initial_product=np.array(prod),log_metric=np.array(rec['f']).reshape(FS),log_metric_denominator=D,choice=idx,world_sha256=hashlib.sha256(Z.tobytes(order='C')).hexdigest())
        result['selected']=idx;print('retained real crossover and fixed positive conformal material surface',idx,rec['independent'],ep,flush=True);break
    result['finished']=True;save()
if __name__=='__main__':main()
