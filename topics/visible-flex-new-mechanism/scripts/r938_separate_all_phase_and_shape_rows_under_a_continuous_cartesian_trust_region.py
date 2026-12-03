"""Resume the accepted zero position and its archived 9280 by 60 tangent matrix.
Separate the full ordered phase and both signs of both matrix inequalities on
every middle-layout site. Bound the new position's six increment derivatives
on the entire material rectangle. The new body is tested on three held grids.
"""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step as old

JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
LIMITS=np.array([.035,.075,.075,1.35,.90,.95])
UP_PI=F("3.14159265358979323846264338327950289")
LOW_PI=F("3.14159265358979323846264338327950288")
GRAM_TRUST=.12

@lru_cache(None)
def bernstein(j,der,slab):
    """Exact coefficient enclosure of d^der [z^j(1-z^4)^3/j!] on one positive 1/16 slab."""
    coeff={}
    for k in range(4):
        n=j+4*k
        if n>=der:
            coeff[n-der]=F((-1)**k*math.comb(3,k)*math.factorial(n),
                             math.factorial(j)*math.factorial(n-der))
    d=max(coeff)
    power=[sum(c*math.comb(i,k)*F(slab,16)**(i-k)*F(1,16)**k for i,c in coeff.items() if i>=k)
           for k in range(d+1)]
    return max(abs(sum(power[k]*F(math.comb(i,k),math.comb(d,k)) for k in range(i+1))) for i in range(d+1))

def bumpbound(lo,hi,left,right,j,der):
    best=F(0)
    for a,b,w in ((lo,hi,right),(-hi,-lo,left)):
        a=max(F(0),a);b=min(w,b)
        if a>b:continue
        A=max(0,min(15,16*a//w));B=max(0,min(15,16*b//w))
        val=max(bernstein(j,der,i) for i in range(A,B+1))*w**(j-der)
        best=max(best,val)
    return best

def trust_matrix(modes,nt=72,nu=32):
    """Triangle estimate per cell. All pre-rounding operations except HiGHS are rational.
    Angular labels range over a quadrant; its three possible overlapping reflected
    centers are c,-c,pi-c. Fourth copies are farther than the support width.
    """
    te=[F(old.C)+(F(old.TOTAL)-F(old.C))*i/nt for i in range(nt+1)]
    ue=[(LOW_PI*F(i,2*nu),UP_PI*F(i,2*nu)) for i in range(nu+1)]
    out=np.empty((nt,nu,6,len(modes)))
    def upward(x):return np.nextafter(float(x),np.inf) if x else 0.
    for m,mode in enumerate(modes):
        v,c,tc=mode['v'],F(mode['u']),F(mode['t'])
        left,right,width=map(F,(mode['left'],mode['right'],mode['width']))
        if not (0<width<LOW_PI/2 and 0<=c<=UP_PI/2+F(1,10**14)):raise ValueError('Unsupported angular support')
        scale=F(abs(mode['scale']))*sum(abs(F(x)) for x in v)
        if min(abs(float(c)),abs(float(c)-np.pi/2))<1e-11:scale/=2
        R=[[bumpbound(a-tc,b-tc,left,right,mode['radial_degree'],d) for d in range(3)] for a,b in zip(te,te[1:])]
        U=[]
        for a,b in zip(ue,ue[1:]):
            centers=((c,c),(-c,-c),(LOW_PI-c,UP_PI-c))
            U.append([sum(bumpbound(a[0]-t,b[1]-s,width,width,mode['angular_degree'],d) for s,t in centers)
                      for d in range(3)])
        for i,row in enumerate(R):
            for j,col in enumerate(U):
                out[i,j,:,m]=[upward(scale*row[a]*col[b]) for a,b in JETS]
    return out

def maximum(A):
    return (A[...,0]+A[...,2]+np.hypot(A[...,0]-A[...,2],2*A[...,1]))/2

def covector(A):
    th=np.arctan2(2*A[1],A[0]-A[2])/2
    c,s=np.cos(th),np.sin(th)
    return np.array([c*c,2*c*s,s*s])

def top(a,count):
    """Return distinct high-scoring flat indices, including the actual global maximizer."""
    a=np.asarray(a).ravel()
    k=min(len(a),count)
    if not k:return []
    ids=np.argpartition(a,-k)[-k:]
    return ids[np.argsort(a[ids])[::-1]]

def derivatives(data,P,modes):
    dm=[];dh=[];dg=[]
    for m in modes:
        jet=old.mode(data['t'],data['u'],m)
        _,_,M,h,g=old.physical_deriv(data,P,jet)
        dm.append(M);dh.append(h);dg.append(g)
    return [np.stack(z,axis=-1) for z in (dm,dh,dg)]

def separate(data,P,der,c,rho,base):
    """Every sign, every middle grid label and every ordered phase including reflection.
    Each cut evaluates the same Rayleigh vector at zero and at the affine candidate.
    """
    dm,dh,dg=der;M,H,G=P['M'],P['h'],P['g'];Id=np.array(old.G0)
    mt,ht,gt=[x@c for x in der]
    Icap,S,K,phase=base
    obs={};cuts=[];records=[]
    def cut(name,key,A0,cols,rc,A):
        w=covector(A);cuts.append((w@cols,float(w@rc),float(-(w@A0))))
        records.append([name,*map(int,key),*map(float,w)])
    def single(name,a0,col,rt,current):
        vals=maximum(current);obs[name]=float(vals.max())
        for q in top(vals,18):
            i,j=np.unravel_index(q,vals.shape)
            if vals[i,j]<=1e-8:break
            r=rt if np.ndim(rt)==1 else rt[i,j]
            cut(name,(i,j),a0[i,j],col[i,j],r,current[i,j])
    for sign,tag in ((1.,'+'),(-1.,'-')):
        a=sign*M-Icap*Id;rc=Icap*Id
        single('metric'+tag,a,sign*dm,rc,a+sign*mt+rho*rc)
        a=sign*H-old.KB*G-S*Id;rc=S*Id
        single('curvature_absolute'+tag,a,sign*dh-old.KB*dg,rc,a+sign*ht-old.KB*gt+rho*rc)
        # Positive definite g+dg and its upper relative bound are included below.
        # A stronger actual curvature cap can then use a common shrink fraction.
        a=sign*H-K*G;rc=max(0.,K-old.KB)*(1+GRAM_TRUST)*G
        single('curvature_relative'+tag,a,sign*dh-K*dg,rc,a+sign*ht-K*gt+rho*rc)
        a=-GRAM_TRUST*G
        single('Gram_trust'+tag,a,sign*dg,0.*Id,a+sign*gt)
    candidates=[];peak=-np.inf
    for i in range(len(G)):
        A0=G[i,None,:,:]-(1+phase)*G[i,:,None,:]
        r=phase*(1+GRAM_TRUST)*G[i,:,None,:]
        A=A0+gt[i,None,:,:]-(1+phase)*gt[i,:,None,:]+rho*r
        w=maximum(A);peak=max(peak,float(w.max()))
        for q in top(w,12):
            j,k=np.unravel_index(q,w.shape)
            if w[j,k]>1e-8:candidates.append((float(w[j,k]),i,j,k))
    obs['every_ordered_phase']=peak
    for _,i,j,k in sorted(candidates,reverse=True)[:36]:
        a0=G[i,k]-(1+phase)*G[i,j];rc=phase*(1+GRAM_TRUST)*G[i,j]
        cols=dg[i,k]-(1+phase)*dg[i,j]
        cut('every_ordered_phase',(i,j,k),a0,cols,rc,a0+cols@c+rho*rc)
    return obs,cuts,records

def solve_saved(J,start,budget,tc,limits,cuts):
    nm=J.shape[1];I=sparse.eye(nm,format='csr');O=sparse.csr_matrix
    blocks=[];rhs=[]
    def add(A,B,r,b):
        blocks.append(sparse.hstack([A,B,np.asarray(r)[:,None]],format='csr'));rhs.append(np.asarray(b))
    add(J,O(J.shape),budget,budget-start)
    U=tc.reshape(-1,nm);bounds=np.broadcast_to(limits,tc.shape[:-1]).ravel()
    live=U.max(axis=1)>0
    add(O((live.sum(),nm)),sparse.csr_matrix(U[live]),np.zeros(live.sum()),bounds[live])
    for sign in (1.,-1.):add(sign*I,-I,np.zeros(nm),np.zeros(nm))
    if cuts:
        a,r,b=zip(*cuts);add(sparse.csr_matrix(np.stack(a)),O((len(a),nm)),r,b)
    obj=np.r_[np.zeros(2*nm),-1.]
    res=linprog(obj,A_ub=sparse.vstack(blocks),b_ub=np.concatenate(rhs),
          bounds=[(-1.,1.)]*nm+[(0.,1.)]*nm+[(0.,1.)],method='highs',
          options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:nm],float(res.x[-1])
def cloud_derivatives(pre,data,P,modes):
    x,n,transport=old.cloud(pre,data,P,32,26)
    xx=[];nn=[]
    for m in modes:
        W=old.mode(data['t'],data['u'],m)
        dx,dn,*_=old.physical_deriv(data,P,W)
        a,b=transport(dx,dn)
        xx.append(a);nn.append(b)
    return x,n,np.stack(xx,axis=-1),np.stack(nn,axis=-1)

def chord_cuts(cloud,c,rho,C):
    pts,N,dpts,dn=cloud
    V=dpts@c;W=dn@c
    observations=[];win=-np.inf
    # All ordered points of the original finite spatial cloud. The true nonlinear
    # read below also uses its independent denser cloud on all three layouts.
    for start in range(0,len(pts),56):
        stop=min(start+56,len(pts));idx=np.arange(start,stop)
        d=pts[None]-pts[idx,None];dv=V[None]-V[idx,None]
        sq=old.DOT(d,d);self_pair=(np.arange(len(idx)),idx)
        if np.any((sq<1e-24)&(idx[:,None]!=np.arange(len(pts))[None,:])):raise ValueError('Coincident cloud sites')
        sq[self_pair]=1.
        q=old.DOT(d,N[idx,None]);dq=old.DOT(dv,N[idx,None])+old.DOT(d,W[idx,None])
        dden=2*old.DOT(d,dv)
        aq=q/sq+dq/sq-q*dden/sq**2
        excess=2*old.R*abs(aq)-1-C*(1-rho);excess[self_pair]=-np.inf
        win=max(win,float(excess.max()))
        for f in top(excess,10):
            i,j=np.unravel_index(f,excess.shape)
            if excess[i,j]>1e-8:observations.append((float(excess[i,j]),int(idx[i]),int(j),float(np.sign(aq[i,j]))))
    rows=[];keys=[]
    for _,i,j,sg in sorted(observations,reverse=True)[:24]:
        d=pts[j]-pts[i];D=d@d;q=d@N[i];dV=dpts[j]-dpts[i]
        gr=2*old.R*sg*((N[i]@dV+d@dn[i])/D-2*q*(d@dV)/D**2)
        rows.append((gr,C,1+C-2*old.R*sg*q/D));keys.append(['ordered_chord',i,j,sg])
    return win,rows,keys

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','plan','out'):ap.add_argument('--'+k,required=True,type=Path)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.monotonic_ns()
    doc=dict(status='entered',old_PDE=0,old_full_fits=0,old_LP_constructions=0,old_LP_solves=0,
        separation_history=[],held=[],applied_fractions=[],scope='one fixed finite correction space; geometry and phase gates evaluated from the same actual position')
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        par,pr=cfg['parent'],cfg['plan']
        h=json.loads(old.checked(a.parent,par['summary']).read_bytes())
        z=json.loads(old.checked(a.plan,pr['summary']).read_bytes())
        if h['frozen']!=par['frozen'] or z['chosen_fraction']!=0 or z['LP_data']!=pr['matrix'] or z['frozen_increment']!=pr['zero']:
            raise ValueError('Wrong physical state or tangent matrix')
        old.checked(a.parent,par['frozen'])
        with np.load(old.checked(a.plan,pr['zero']),allow_pickle=False) as f:
            modes=json.loads(str(f['mode_json']))
            if str(f['parent_sha256'])!=par['frozen']['sha256'] or np.any(f['coefficients']):raise ValueError('Wrong zero state')
        if modes!=z['modes']:raise ValueError('Changed material basis')
        with np.load(old.checked(a.plan,pr['matrix']),allow_pickle=False) as f:
            J,start,budget,proposal=[f[key].copy() for key in ('J','original_rows','common_budget','coef')]
        if J.shape!=(9280,60) or len(modes)!=60:raise ValueError('Changed planned matrix')
        pre=old.original(old.checked(a.parent,h['prefix_native_fields']))
        pre['sampled_k']=float(z['protected_reading']['actual_k'])
        layouts=[old.original(old.checked(a.parent,r)) for r in par['maps']]
        poles=[max(abs(float(x)) for x in hh['whole']['pole_shape']) for hh in h['held']]
        def read(i,c,deep=True):
            d=layouts[i];q=old.physical(d,old.add(d,modes,c))
            r=old.reading(d,pre,q,deep);r['pole_k']=poles[i]
            r['actual_k']=max(r['actual_k'],poles[i]);r['curvature_product']=r['actual_k']*r['D_sample']/10
            return r
        doc['source_identity']=dict(parent=par['frozen'],plan=pr['matrix'],zero=pr['zero'])
        doc['baselines']=z['baselines']
        for i,v in enumerate(doc['baselines']):
            v['pole_k']=poles[i];v['actual_k']=max(v['actual_k'],poles[i])
            v['curvature_product']=v['actual_k']*v['D_sample']/10
        # The fraction-0 state already contains the protected shoulder samples.
        # Report the earlier-cut option from those same physical jets, without
        # using it as boundary data for the current immutable 60-column subproblem.
        for ii in (68,len(pre['t'])-1):
            row={k:float(np.linalg.norm(pre['j'][n,ii],axis=-1).max()) for n,k in enumerate(('X','Xt','Xu','Xtt','Xtu','Xuu'))}
            doc.setdefault('same_shoulder_candidate_cuts',[]).append(dict(index=ii,t=float(pre['t'][ii]),jet_norms=row,
                 p=float(pre['p'][ii]),due_to_clamp_displacement_factor_at_old_curvature_peak=(float(doc['baselines'][1]['curvature_witness']['t'])-float(pre['t'][ii]))**2/2))
        save()
        d=layouts[1];P=old.physical(d,d['j']);der=derivatives(d,P,modes)
        cbase=z['LP']['category_baseline'];phase=float(doc['baselines'][1]['all_ordered_phase'])
        bas=(float(cbase['metric']),float(cbase['curvature']),float(P['k'].max()),phase)
        trust=trust_matrix(modes);cloud=cloud_derivatives(pre,d,P,modes)
        def split(c,r):
            obs,cuts,keys=separate(d,P,der,c,r,bas)
            ob,ch,ck=chord_cuts(cloud,c,r,float(cbase['chord']))
            obs['ordered_chord']=ob
            # Enclose also every positive binary64 product and sum used when
            # applying the rational cell envelope to this frozen finite vector.
            acc=np.zeros(trust.shape[:-1])
            for j,weight in enumerate(abs(c)):
                if weight:
                    prod=np.nextafter(trust[...,j]*weight,np.inf)
                    acc=np.nextafter(acc+prod,np.inf)
            b=acc.max(axis=(0,1))
            return obs,cuts+ch,keys+ck,b
        oldrho=float(z['LP']['optimal_fraction'])*(1-1e-7)
        obs,cuts,keys,oldb=split(proposal,oldrho)
        doc['archived_proposal']=dict(predicted_fraction=oldrho,new_violation=obs,whole_increment_jet_bounds=oldb.tolist(),
                                      trust_limits=LIMITS.tolist(),separating_rows=len(cuts))
        def cutfile(c,r):
            if not cuts:raise ValueError('No cutting planes stored')
            A,R,B=zip(*cuts)
            return old.save_npz(out/'new-separated-plan.npz',coefficients=c,requested_fraction=r,
                     additional_matrix=np.stack(A),additional_fraction_coefficients=R,additional_rhs=B,
                     additional_indices_json=np.array(json.dumps(keys)),trust_limits=LIMITS,
                     trust_cell_majorant=trust,original_plan_sha256=np.array(pr['matrix']['sha256']))
        zero=np.zeros(len(modes));doc['new_plan']=cutfile(zero,0.);save()
        passed=False;c=zero;rho=0.
        for it in range(24):
            c,rho=solve_saved(J,start,budget,trust,LIMITS*(1-1e-7),cuts)
            obs,new,indices,cb=split(c,rho)
            retained=float(np.max(start+J@c-budget*(1-rho)))
            peak=max(max(obs.values()),retained,float((cb-LIMITS).max()))
            doc['separation_history'].append(dict(iteration=it,requested_fraction=rho,peak_unseparated=peak,
                       violation=obs,retained_peak=retained,new_rows=len(new),six_increment_bounds=cb.tolist()))
            cuts.extend(new);keys.extend(indices)
            doc['new_plan']=cutfile(c,rho);save()
            if peak<=2e-8 and np.all(cb<=LIMITS):
                passed=True;break
        doc['all_training_tensor_and_ordered_pair_rows_pass']=passed
        # A cut iteration cap is reported honestly. Exact nonlinear measurements
        # of its saved candidate remain available at all fractions.
        actual=[]
        for frac in (1.,.5,.25,.125,.0625,0.):
            r=read(1,frac*c)
            ok=old.gate(doc['baselines'][1],r)
            actual.append((frac,ok,r))
            doc['applied_fractions'].append(dict(fraction=frac,relative_gates=ok,
                metric=r['metric'],phase=r['all_ordered_phase'],curvature_product=r['curvature_product'],
                normal_ratio=r['radius_ratio'],curvature_point=r['curvature_witness']['index'],metric_point=r['metric_witness']['index']))
            save()
        ordered=sorted((v for v in actual if v[1]),key=lambda v:v[2]['metric'])
        for frac,ok,r in ordered:
            reads=[read(0,frac*c),r,read(2,frac*c)]
            gates=[old.gate(b,val) for b,val in zip(doc['baselines'],reads)]
            doc.setdefault('independent_fraction_gates',[]).append(dict(fraction=frac,passing=gates))
            if all(gates) and (passed or frac==0):
                doc['held']=reads;doc['chosen_fraction']=frac
                doc['frozen_increment']=old.save_npz(out/'frozen-covered-Hermite-increment.npz',
                    coefficients=frac*c,parent_sha256=np.array(par['frozen']['sha256']),
                    previous_plan_sha256=np.array(pr['matrix']['sha256']),mode_json=np.array(json.dumps(modes,sort_keys=True)))
                break
        if 'frozen_increment' not in doc:raise ArithmeticError('Even the archived zero state failed the independent read')
        doc['status']='completed separation and full three-layout nonlinear measurements'
        doc['continuous_whole_cap_reach_or_metric']=False
        save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
