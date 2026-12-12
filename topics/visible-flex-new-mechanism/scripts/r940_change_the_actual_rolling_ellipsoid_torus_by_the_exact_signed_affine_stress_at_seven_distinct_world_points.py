"""Use exact seven-site affine stresses to change the actual accepted rolling torus by compact ambient deformations."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path
import hashlib
import json
import math
import sys
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import marks
import simultaneous_site_tangents as full
import physical_ellipsoid_material_chart as old
from spatial_patch_blend import law,target
from actual_two_new_physical_tori import RUN,ZIP,REPORT,PARAMETERS
from selected_ellipsoid_movie import SELECTED_RUN,SELECTED_ZIP,MOVE_REPORT,MOVE_PARAMETERS

OUT='exact_affine_stress_at_seven_true_material_sites_and_a_rolling_physical_correction.json'
PAR='retained_affine_stress_correction_of_the_actual_ellipsoid_chart_torus.json'
ALPHA=F(262137,262144)
def af(x):return arb(x.numerator)/x.denominator

def real_clock(t):
    j=int(np.clip(np.searchsorted(old.NODES,float(t),side='right')-1,0,len(old.NODES)-2));s=(t-int(old.NODES[j]))/int(old.NODES[j+1]-old.NODES[j])
    return j,s

def exact_shape(field,t):
    j,s=real_clock(t);x=[((1-s)*int(a)+s*int(b))/old.UNIT for a,b in zip(field[j,old.NX:],field[j+1,old.NX:])]
    P=np.eye(3,dtype=int).astype(object)
    for h,v in zip(x,old.AXES):
        n=int(v@v)
        P+=h*(np.eye(3,dtype=int)+np.outer(v,v).astype(object)/F(n))
    return P,sum(x)

def jet(X,p,i=0,j=0):
    nx,ny=X.shape[:2];a=marks.cardinal(p[0],nx,i);b=marks.cardinal(p[1],ny,j)
    if X.ndim==2:return sum(c*d*int(X[k,l]) for k,c in a for l,d in b)
    return np.array([sum(c*d*int(X[k,l,z]) for k,c in a for l,d in b) for z in range(X.shape[2])],object)

def raw_site(K,d,field,t,p,v):
    j,s=real_clock(t)
    U0=field[j,:old.NX].reshape(*old.SHAPE,2);U1=field[j+1,:old.NX].reshape(*old.SHAPE,2)
    def U(a,b):return ((1-s)*jet(U0,p,a,b)+s*jet(U1,p,a,b))/F(old.UNIT)
    xi=(np.array(p,dtype=object)+U(0,0))%1
    k=min(int(t),434);u=t-k
    def X(a,b):return ((1-u)*jet(K[k],xi,a,b)+u*jet(K[k+1],xi,a,b))/F(d)
    h=v[0]*(U(1,0)+[1,0])+v[1]*(U(0,1)+[0,1])
    return X(0,0),h[0]*X(1,0)+h[1]*X(0,1)

def target_at(ref,rd,w,c,f,fd,p,v):
    def length(X):
        y=v[0]*jet(X,p,1,0)+v[1]*jet(X,p,0,1)
        return (y@y)/rd**2
    scalar=c*((1-w)*length(ref[0])+w*length(ref[1]));log=jet(f,p)/fd
    return af(scalar)*af(log).exp(),scalar,log

def row(y):
    return [y[0]**2,y[1]**2,y[2]**2,2*y[0]*y[1],2*y[0]*y[2],2*y[1]*y[2]]

def integral_row(q):
    denominator=lcm(*(v.denominator for v in q))
    row=[int(v*denominator) for v in q]
    content=gcd(*(abs(z) for z in row)) or 1
    return [v//content for v in row], F(denominator,content)

def integer_minor(rows):
    a=[r.copy() for r in rows];n=len(a);last=1;sign=1
    for k in range(n-1):
        j=next((i for i in range(k,n) if a[i][k]),None)
        if j is None:return 0
        if j!=k:a[k],a[j]=a[j],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for l in range(k+1,n):
                numerator=pivot*a[i][l]-a[i][k]*a[k][l]
                value,remainder=divmod(numerator,last)
                if remainder:raise ArithmeticError('inexact Bareiss division')
                a[i][l]=value
        last=pivot
    return sign*a[-1][-1]

def world_jets(K,d,field,q,basis,W,t):
    j,s=real_clock(float(t));z=((1-s)*field[j]+s*field[j+1])/old.UNIT
    U=basis.jets(z[:old.NX].reshape(*old.SHAPE,2))
    k=min(int(t),434);u=float(t)-k
    xi=(q+U[:,0])%1;J=law.Basis(xi,*law.SH,1).jets(((1-u)*K[k]+u*K[k+1])/d)
    T=W@(np.eye(2)+U[:,1:3])@J[:,1:3]
    P=np.eye(3)+np.einsum('n,nij->ij',z[old.NX:],old.FORMS)
    ev,V=np.linalg.eigh(P);A=(V*np.sqrt(ev))@V.T
    strength=z[old.NX:].sum();slack=1+strength**2/(2*(1+strength)**2)
    return J[:,0],T,A,float(slack)

def witness(K,d,field,ref,rd,w,c,f,fd,t,cap):
    q0=np.vstack([law.grid((41,43),.173),law.grid((37,47),.659),law.grid((53,59),.417)])
    qi=np.rint(q0*(1<<18)).astype(np.int64)%(1<<18)
    qi=np.unique(qi,axis=0);q=qi/(1<<18);W=target(q,ref,rd,float(w),float(c),f,fd)
    _,T,_,_=world_jets(K,d,field,q,law.Basis(q,*old.SHAPE,1),W,float(t))
    angle=np.arange(len(q))*(math.pi*(math.sqrt(5)-1)/2)
    direction=np.stack((np.cos(angle),np.sin(angle)),axis=1)
    y=np.einsum('ni,nij->nj',direction,T);rows=np.asarray(row(y.T)).T
    n=len(q);A=np.column_stack((np.vstack([rows,-rows]),-np.ones(2*n)));b=np.r_[np.ones(n),-np.ones(n)]
    opt=linprog(np.r_[np.zeros(6),1],A_ub=A,b_ub=b,bounds=[(None,None)]*6+[(0,None)],method='highs')
    if not opt.success:return None
    dual=-np.asarray(opt.ineqlin.marginals);order=np.argsort(-dual)
    ids=[]
    for key in order:
        j=int(key)%n
        if j not in ids:ids.append(j)
        if len(ids)==9:break
    P,strength=exact_shape(field,t);slack=1+strength**2/(2*(1+strength)**2);data={};minors={}
    for j in ids:
        p=tuple(F(int(a),1<<18) for a in qi[j]);v=direction[j]@W[j]
        vi=np.rint(v/np.max(abs(v))*(1<<18)).astype(np.int64);v=tuple(F(int(a),1<<18) for a in vi)
        x,y=raw_site(K,d,field,t,p,v);g,g0,log=target_at(ref,rd,w,c,f,fd,p,v)
        r=row(y);integers,den=integral_row(r)
        data[j]=dict(p=p,v=v,x=x,y=y,row=r,integers=integers,den=den,g=g,g0=g0,log=log)
    best=None
    for subset in combinations(ids,7):
        a=[data[i]['row'] for i in subset]
        weight=[]
        for j,i in enumerate(subset):
            key=subset[:j]+subset[j+1:]
            if key not in minors:minors[key]=integer_minor([data[l]['integers'] for l in key])
            weight.append((-1)**j*minors[key]*data[i]['den'])
        weight_norm=max(map(abs,weight))
        if not weight_norm or any(u==0 for u in weight):continue
        weight=[u/weight_norm for u in weight]
        if any(sum(u*q[l] for u,q in zip(weight,a)) for l in range(6)):raise ArithmeticError('invalid normalized affine circuit')
        g=[data[i]['g'] for i in subset];b=sum(af(u)*z for u,z in zip(weight,g));scale=sum(af(abs(u))*z for u,z in zip(weight,g))
        floor=math.nextafter(float((abs(b)/scale).lower()),-math.inf)
        if floor<=0:continue
        if best is None or floor>best[0]:best=(floor,subset,weight,b,scale)
        if best[0]>.98*opt.fun:break
    if best is None:return None
    floor,subset,weight,b,total=best;sample=[data[j] for j in subset]
    separation=min((a['x']-v['x'])@P@(a['x']-v['x']) for i,a in enumerate(sample) for v in sample[:i])
    grid=1<<34;h=F(isqrt(separation.numerator*grid**2//separation.denominator),4*grid)
    if not h>0 or 16*h**2>separation:raise ArithmeticError('failed disjoint actual physical centers')
    pos=sum(u*(site['y']@P@site['y']) for u,site in zip(weight,sample) if u>0)
    if pos<=0:raise ArithmeticError('normalization requires positive true ray power')
    def multiplier(m,S):
        return max(F(1),((1+m)/S+72*(cap/10)*m/h)/(1-m)**2)
    def absolute_charge(m):
        return af(4*ALPHA**2*pos*m*multiplier(m,slack)**2)
    lo=F(0);hi=F(1,2)
    while not absolute_charge(hi)>abs(b):hi=(1+hi)/2
    for _ in range(53):
        mid=(lo+hi)/2
        if absolute_charge(mid)>abs(b):hi=mid
        elif absolute_charge(mid)<abs(b):lo=mid
        else:break
    sign=1 if b>0 else -1 if b<0 else 0
    if sign==0 or not absolute_charge(lo)<abs(b) or not absolute_charge(hi)>abs(b):raise ArithmeticError('neutralizing physical amplitude did not separate')
    centers=np.asarray([np.asarray(s['x'],float) for s in sample]);v,U=np.linalg.eigh(np.asarray(P,float));centers=centers@(U*np.sqrt(v))@U.T
    result=dict(t=str(t),signed_weights=list(map(str,weight)),points=[list(map(str,a['p'])) for a in sample],directions=[list(map(str,a['v'])) for a in sample],
        rational_target=[str(a['g0']) for a in sample],log_values=[str(a['log']) for a in sample],positive_ray_trace=str(pos),directed_all_affine_lower=floor,
        actual_target_charge=str(b),absolute_target_charge=str(abs(b)),all_affine_sample_optimum=float(opt.fun),center_squared_gap=str(separation),
        h=str(h),base_radius=str(cap/10),spatial_margin=str(slack),neutralizing_amplitude=sorted([str(sign*lo),str(sign*hi)],key=F))
    return result,centers,np.array([1 if u>0 else -1 for u in weight],int),float(h),sign*float((lo+hi)/2)

def main():
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    ctx.prec=245;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    chart=json.loads((p/MOVE_REPORT).read_text());base=json.loads((p/REPORT).read_text())
    if not (chart['finished'] and base['finished'] and base['selected']==0 and chart['selected'] is not None) or (chart['parent'],chart['archive'])!=(RUN,ZIP):raise ValueError('complete sealed parent required')
    row=base['trials'][base['selected']];ep=row['endpoint']
    if not ep['valid'] or row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):raise ValueError('no complete underlying physical cover')
    with np.load(p/MOVE_PARAMETERS,allow_pickle=False) as pic,np.load(p/PARAMETERS,allow_pickle=False) as src:
        K=src['controls'];d=int(src['spatial_denominator']);ref=src['reference_controls'];rd=int(src['reference_spatial_denominator'])
        f=src['log_metric'];fd=int(src['log_metric_denominator']);pr=src['initial_product'];field=pic['coefficients'];clock=src['clock'];sha=hashlib.sha256(K.tobytes()).hexdigest()
        if [sha]*3!=[str(src['world_sha256'].item()),str(pic['base_control_sha'].item()),chart['physical_control_sha']] or not np.array_equal(pic['clock'],clock) or not np.array_equal(pic['nodes'],old.NODES) or not np.array_equal(pic['material_shape'],old.SHAPE) or not np.array_equal(pic['physical_axes'],old.AXES):
            raise ValueError('different integer movie or actual material chart')
        if int(src['choice'])!=0 or int(pic['choice'])!=chart['selected'] or int(pic['unit'])!=old.UNIT or int(pic['base_run'])!=RUN or str(pic['base_zip'].item())!=ZIP:raise ValueError('wrong actual selection')
    lip=old.proof(field);cap=F(*ep['D_rational'])
    if [lip,old.UNIT]!=chart['positive_chart_exact'] or lip>=old.UNIT or ALPHA*cap>F(258686377,100000000):raise ValueError('original whole geometric transfer or target curvature fails')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));fine=chart['accepted'][chart['selected']]['fine']
    ti=sorted({F(4),F(12),F(283),*[max(F(1,2),min(F(869,2),F(float(x[0])))) for x in fine['arg']]})
    trials=[]
    report=dict(finished=False,parent_run=SELECTED_RUN,parent_zip=SELECTED_ZIP,base_sha=sha,common_scale=str(ALPHA),
        unscaled_endpoint=ep,initial_diameter_upper=str(ALPHA*cap),rolling_radius=str(ALPHA*cap/10),circuits=[],gains=[],selected=None)
    dest=o/OUT
    def save():dest.write_text(json.dumps(report))
    for t in ti:
        candidate=witness(K,d,field,ref,rd,w,c,f,fd,t,cap)
        if candidate is None:continue
        rec,center,signs,h,delta=candidate
        trials.append((float(t),center,signs,h,delta));report['circuits'].append(rec);save()
        print('seven distinct physical centers; any affine lower and exact stress-neutralizing amplitude',str(t),rec['directed_all_affine_lower'],rec['neutralizing_amplitude'],flush=True)
    if not trials:report['finished']=True;save();return
    half=[]
    for j,(t,*_) in enumerate(trials):
        ds=[t,435-t]+[abs(t-r[0])/2 for k,r in enumerate(trials) if k!=j]
        half.append(min(3.,min(ds)*.875))
    tensor=[]
    for r,h in zip(report['circuits'],half):
        q,coeff=full.at_sites(K,d,field,ref,rd,w,c,f,fd,r,h,cap,ALPHA,exact_shape,raw_site,target_at,old,af)
        r['all_three_gram_entries']=q;tensor.append(coeff)
        if q['active']:
            print('whole rolling packet, central full-tensor relative error contraction fraction',r['t'],q['common_metric_fraction'],flush=True)
    save()
    gains=[F(0),F(1,128),F(1,32),F(1,8),F(1,2),F(1),F(-1,32),F(-1,8)]
    fullgains=[F(1,4),F(1,2),F(1)]
    # Use the exact median of the two rational bounds as an explicit dyadic physical amplitude.
    # The implicit neutralizing amplitudes remain separately defined by their monotone scalar equations.
    dstar=[sum(map(F,a['neutralizing_amplitude']))/2 for a in report['circuits']]
    q=np.vstack([law.grid((67,71),.347),law.grid((53,59),.719),law.grid((43,47),.113),
        [list(map(float,map(F,pair))) for r in report['circuits'] for pair in r['points']],
        [a[2] for a in fine['arg']]])
    times=np.unique(np.r_[np.arange(0,435.01,.5),.9998779296875,np.asarray([float(a) for a in ti]),
        [r[0]+x*ef[0] for r,ef in zip(trials,tensor) if ef is not None for x in np.linspace(-1,1,9)],
        [max(0.,min(435.,t+h*x)) for (t,*_),h in zip(trials,half) for x in np.linspace(-1,1,17)]])
    W=target(q,ref,rd,float(w),float(c),f,fd);basis=law.Basis(q,*old.SHAPE,1)
    values=[dict(lower=2.,upper=0.,arg=[None,None]) for a in gains+fullgains]
    for t in times:
        positions,T,A,S=world_jets(K,d,field,q,basis,W,float(t));world=positions@A;D=T@A
        j=next((i for i,r in enumerate(trials) if abs(t-r[0])<half[i]),None)
        B=np.zeros((len(q),3,3));eta=0.;h=1.
        if j is not None:
            t0,centers,signs,h,_=trials[j];eta=(1-((t-t0)/half[j])**2)**3
            for center,sg in zip(centers,signs):
                y=world-center;u=np.einsum('ni,ni->n',y,y)/h**2;inside=u<1
                if not inside.any():continue
                xx=y[inside];v=1-u[inside]
                B[inside]+=sg*(v[:,None,None]**4*np.eye(3)-8*v[:,None,None]**3*xx[:,:,None]*xx[:,None,:]/h**2)
        full_hits=None
        if j is not None and tensor[j] is not None:
            full_hits=full.tangent_maps(world,trials[j][1],h,tensor[j],abs(t-trials[j][0]))
        def record(i,V):
            ev=np.linalg.eigvalsh(V@V.swapaxes(1,2))
            low=int(ev[:,0].argmin());hi=int(ev[:,1].argmax());r=values[i]
            if ev[low,0]<r['lower']:r['lower']=float(ev[low,0]);r['arg'][0]=[float(t),q[low].tolist()]
            if ev[hi,1]>r['upper']:r['upper']=float(ev[hi,1]);r['arg'][1]=[float(t),q[hi].tolist()]
        for i,gain in enumerate(gains):
            dlt=0 if j is None else float(gain*dstar[j])*eta;m=abs(dlt)
            if m>=1:raise ArithmeticError('the explicit ambient packet ceases to be positive')
            scale=max(1.,((1+m)/S+72*float(cap/10)*m/h)/(1-m)**2)
            record(i,float(ALPHA)*scale*(D+dlt*(D@B)))
        for i,gain in enumerate(fullgains):
            record(i+len(gains),full.apply(D,float(ALPHA),full_hits,float(gain)))
    for i,(gain,r) in enumerate(zip(gains+fullgains,values)):
        r['physical_model']='signed_affine_stress' if i<len(gains) else 'whole_tangent_metric'
        r['peak']=max(1-r['lower'],r['upper']-1);r['gain']=str(gain);report['gains'].append(r)
    report['time_halfwidths']=[str(F(float(a))) for a in half]
    best=min(range(1,len(values)),key=lambda i:values[i]['peak'])
    report['best_sample_candidate']=best
    if values[best]['peak']<values[0]['peak']:
        report['selected']=best
        (o/PAR).write_text(json.dumps(dict(parent=SELECTED_RUN,archive=SELECTED_ZIP,base_sha=sha,common_scale=str(ALPHA),
            gain=values[best]['gain'],physical_model=values[best]['physical_model'],circuits=report['circuits'],halfwidths=report['time_halfwidths'])))
    report['finished']=True;save();print('full rolling local ambient perturbations on the fixed target',values,report['selected'],flush=True)
if __name__=='__main__':main()
