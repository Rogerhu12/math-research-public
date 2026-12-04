"""Read new support branches and the complete lower self-support table after a stopped height inversion."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from r938_build_the_small_core_world_from_continuous_rim_supports_in_actual_spatial_height import RegisteredRim
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import (
    Circle,Model,vals)
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import core_nine,norm,dot,plain,info
TAU=2*np.pi

def bracketed(curve,n,idx):
    mid=TAU*idx/curve.nu;half=np.zeros(len(n))+TAU/curve.nu
    for level in range(8):
        lo=mid-half;hi=mid+half
        fa=dot(n,curve.field(lo,nu=1));fb=dot(n,curve.field(hi,nu=1))
        good=(fa>0)&(fb<0)
        if good.all():break
        half=np.where(good,half,2*half)
    if not good.all():raise ArithmeticError('Dense global sampled maximum has no stationary maximum bracket: '+str(np.flatnonzero(~good)[:8]))
    for _ in range(45):
        q=(lo+hi)/2;f=dot(n,curve.field(q,nu=1))
        lo=np.where(f>0,q,lo);hi=np.where(f<=0,q,hi)
    return (lo+hi)/2

class BracketCircle(Circle):
    def maximize(self,n,idx):return bracketed(self,n,idx)

def compact(d,width):
    t=np.clip((d+width)/(2*width),0,1)
    p=35*t**4-84*t**5+70*t**6-20*t**7
    e=np.where(abs(d)<width,2*width*(7*t**5-14*t**6+10*t**7-2.5*t**8)-d*p,0.)
    second=np.where(abs(d)<width,70/width*t**3*(1-t)**3,0.)
    return p,e,second
def independent_height(n,theta,theta_x,phi,curves,qs,r,width):
    v=[c.field(q) for c,q in zip(curves,qs)]
    U=[c.field(q,nu=1) for c,q in zip(curves,qs)]
    A=[c.field(q,nu=2) for c,q in zip(curves,qs)]
    den=np.array([dot(n,a) for a in A])
    e=np.column_stack((-np.sin(theta)*np.cos(phi),-np.sin(theta)*np.sin(phi),np.cos(theta)))
    p,extra,dd=compact(dot(n,v[1]-v[0]),width)
    radius=r+extra+(1-p)*dot(U[0],e)**2/(-den[0])+p*dot(U[1],e)**2/(-den[1])+dd*dot(v[1]-v[0],e)**2
    return np.cos(theta)*theta_x*radius,den,p

def self_table(X,N,r,batch):
    C=X-r*N;best=-np.inf;pair=None
    for first in range(0,len(X),batch):
        nn=N[first:first+batch];cc=C[first:first+batch]
        val=nn@C.T-dot(nn,cc)[:,None]
        ids=np.arange(first,first+len(nn));val[np.arange(len(nn)),ids]=-np.inf
        i,j=np.unravel_index(np.argmax(val),val.shape)
        if val[i,j]>best:best=float(val[i,j]);pair=(int(first+i),int(j))
    i,j=pair
    return dict(maximum_contracted_support_excess=best,ordered_pairs=len(X)*(len(X)-1),
        pair=pair,first_position=X[i],second_position=X[j],first_normal=N[i],second_normal=N[j])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_complete_height_layouts=0,old_shoulder_developments=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        lp=tmp/'core'/cfg['paid_left_cloud']['name'];cp=tmp/'core'/cfg['paid_core']['name']
        if info(lp)!=cfg['paid_left_cloud'] or info(cp)!=cfg['paid_core']:raise ValueError('Changed saved hard curve')
        with np.load(lp,allow_pickle=False) as a:XL,NL,uL,thetaL=(a[k].copy() for k in ('X','N','u','theta'))
        with np.load(cp,allow_pickle=False) as a:par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        r=cfg['support_radius'];doc['full_lower_self_support']=self_table(XL,NL,r,cfg['pair_batch']);save()
        uR=TAU*np.arange(cfg['right_curve_angles'])/cfg['right_curve_angles']
        W=core_nine(par,0.,uR);XR=W[0,0];NR=np.cross(W[0,1],W[1,0]);NR/=norm(NR)[:,None]
        rims=[RegisteredRim(XL,NL,uL,r),RegisteredRim(XR,NR,uR,r)]
        curves=[Circle(thetaL,XL-r*NL,cfg['coarse_circle_angles']),Circle(uR,XR-r*NR,cfg['coarse_circle_angles'])]
        fine=[]
        for c,n in zip(curves,(len(XL),len(XR))):
            f=BracketCircle.__new__(BracketCircle);f.field=c.field;f.nu=n;f.points=f.field(TAU*np.arange(n)/n);fine.append(f)
        base=SimpleNamespace(r=r,rims=rims);opt=dict(cross_width=cfg['cross_width'],same_width=0.)
        old=Model(base,curves,opt);new=Model(base,fine,opt)
        xx,aa=np.meshgrid(cfg['new_radial_sites'],TAU*(np.arange(cfg['new_angles'])+cfg['new_angle_shift'])/cfg['new_angles'],indexing='ij')
        x,a=xx.ravel(),aa.ravel();N,th=old.normal(x,a);nv=vals(N)
        roots=[[],[]];dense_roots=[[],[]];rows=[]
        for k,(c,f) in enumerate(zip(curves,fine)):
            coarse_q=[];bracket_q=[];gaps=[];dense_gaps=[]
            for first in range(0,len(x),cfg['support_batch']):
                nn=nv[first:first+cfg['support_batch']]
                j,_,gap=c.peaks(nn);jj,_,fg=f.peaks(nn)
                coarse_q.append(c.maximize(nn,j));bracket_q.append(f.maximize(nn,jj));gaps.append(gap);dense_gaps.append(fg)
            qc=np.concatenate(coarse_q);qb=np.concatenate(bracket_q)
            roots[k]=qc;dense_roots[k]=qb
            dc=dot(nv,c.field(qc,nu=2));db=dot(nv,c.field(qb,nu=2))
            gc=dot(nv,c.field(qc,nu=1));gb=dot(nv,c.field(qb,nu=1))
            gain=dot(nv,c.field(qb)-c.field(qc))
            rows.append(dict(side=k,coarse_positive_second_count=int(np.count_nonzero(dc>=0)),
                dense_positive_second_count=int(np.count_nonzero(db>=0)),
                coarse_maximum_stationary_residual=float(abs(gc).max()),dense_maximum_stationary_residual=float(abs(gb).max()),
                dense_minimum_negative_second=float((-db).min()),coarse_minimum_negative_second=float((-dc).min()),
                maximum_bracket_support_gain=float(gain.max()),minimum_bracket_support_gain=float(gain.min()),
                minimum_coarse_peak_gap=float(np.concatenate(gaps).min()),minimum_dense_peak_gap=float(np.concatenate(dense_gaps).min())))
            doc['branch_rows']=rows;save()
        old_formula,od,op=independent_height(nv,th.val(),th.val(1,0),a,curves,roots,r,cfg['cross_width'])
        new_formula,nd,npw=independent_height(nv,th.val(),th.val(1,0),a,fine,dense_roots,r,cfg['cross_width'])
        _,_,OW=old.geometry(x,a);_,_,NW=new.geometry(x,a)
        oldz,newz=OW[1,:,2],NW[1,:,2]
        worst=int(np.argmin(oldz))
        doc['height_read']=dict(new_sites=len(x),old_minimum_height_derivative=float(oldz.min()),
            bracketed_minimum_height_derivative=float(newz.min()),
            old_independent_formula_difference=float(np.max(abs(oldz-old_formula))),
            bracketed_independent_formula_difference=float(np.max(abs(newz-new_formula))),
            old_bad_indices=np.flatnonzero(oldz<=0).tolist(),new_bad_indices=np.flatnonzero(newz<=0).tolist(),
            worst=dict(x=float(x[worst]),phi=float(a[worst]),normal=nv[worst],old_height_derivative=float(oldz[worst]),
                new_height_derivative=float(newz[worst]),old_denominator=od[:,worst],new_denominator=nd[:,worst],
                old_source_weight=float(op[worst]),new_source_weight=float(npw[worst])))
        doc['old_active_branch_stats']=old.stats;doc['bracketed_active_branch_stats']=new.stats
        f=out/'new-continuous-support-branch-diagnostics.npz'
        np.savez_compressed(f,x=x,phi=a,normal=nv,old_q=np.array(roots),bracketed_q=np.array(dense_roots),
            old_height_derivative=oldz,bracketed_height_derivative=newz,old_formula=old_formula,bracketed_formula=new_formula,
            old_denominator=od,bracketed_denominator=nd,old_weight=op,bracketed_weight=npw)
        doc['diagnostic_object']=info(f)
        doc['status']='complete_new_global_self_support_and_branch_diagnosis'
        doc['scope']='First full finite native self-support table at this radius and entirely new branch sites. Negative stationary second derivatives and sampled peak separation do not establish continuous global uniqueness. No old failed complete-height layout was repeated.'
    finally:
        save();print('SMALL_SUPPORT_BRANCH_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
