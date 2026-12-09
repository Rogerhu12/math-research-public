"""Repair the transported cap with physical compact fields vanishing through order two on its actual full flat component."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from r940_transport_the_actual_outer_world_to_the_enlarged_euclidean_component_before_applying_the_true_developable_pose import Transport
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import physical_price,world_rows
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J,jvars,step
from r940_local_elliptic_reflection_orbits_for_the_remaining_metric_defect import orbit_columns

def seeds(s,u,y,v,edge,active,previous=()):
    angle=np.arctan2(abs(np.sin(u)),abs(np.cos(u)))
    centers=[];occupied=list(previous)
    color=(np.floor(s/.078).astype(int),np.floor(angle/.19).astype(int))
    for j in (2,3,0,1,4):
        accepted=0;seen=set()
        for i in np.argsort(v[:,j])[::-1]:
            if not active[i] or y[i]>=edge-.012:continue
            key=(color[0][i],color[1][i])
            if key in seen:continue
            seen.add(key);r,th=float(s[i]),float(angle[i])
            if min(r,1-r)<.015:continue
            if any(((r-x)/.060)**2+((th-a)/.16)**2<1 for x,a,_,__ in occupied):continue
            radial=min(.11,.83*r)
            center=(r,th,radial,.40)
            centers.extend((center,(r,th,radial*.57,.25)));occupied.append(center);accepted+=1
            if accepted>=4:break
    return centers

def field_columns(s,u,y,edge,centers):
    out=[]
    for r,theta,width,angular in centers:
        delta=np.arctan2(abs(np.sin(u)),abs(np.cos(u)))-theta
        ii=np.flatnonzero((abs(s-r)<width)&(abs(delta)<2*np.arcsin(angular/2)+1e-12)&(y.v<edge))
        if not len(ii):continue
        R,U=jvars(s[ii],u[ii]);Y=J.raw(tuple(q[ii] for q in y.q))
        cut=1-step(Y,edge-.10,edge)
        cols=[np.zeros((len(ii),6)) for _ in range(3)]
        for a,sgx,sgz in ((theta,1,1),(-theta,1,-1),(np.pi-theta,-1,1),(np.pi+theta,-1,-1)):
            q=1-((R-r)/width)**2-(2/angular*(.5*(U-a)).sin())**2
            pos=J.raw(tuple(np.where(q.v>0,z,0.) for z in q.q))
            v=np.stack((cut*(pos**3)).q,axis=1)*(width/.11)**2
            for ax,sgn in enumerate((sgx,1,sgz)):cols[ax]+=sgn*v
        out.extend((ii,ax,v) for ax,v in enumerate(cols))
    return out

def delta_field(shape,columns,z):
    w=np.zeros(shape)
    for (ids,ax,col),value in zip(columns,z):
        if value:w[ids,:,ax]+=value*col
    return w

def choose_rows(v,s,u,keep):
    nr=np.minimum(14,(s*15).astype(int));nt=np.minimum(11,(np.arctan2(abs(np.sin(u)),abs(np.cos(u)))*24/np.pi).astype(int));group=12*nr+nt
    rows=[]
    for j in range(6):
        order=np.argsort(v[:,j],kind='stable')[::-1]
        first=order[np.unique(group[order],return_index=True)[1]]
        rows.append(np.unique(np.r_[order[:90],first,list(keep[j])]).astype(int))
    return rows

def audit(G,bank,A,ck,saved,k,L0,L1,out,parent,cfg):
    wp=np.load(Path(out).parent/cfg['transport_member']);A.c=ck['radius_controls'];p=ck['comparison'];C=A.c
    grids=[];base=[]
    for obj in (G,bank(245,253,.535)):
        if obj is not G:obj.columns.extend(orbit_columns(obj.s,obj.u,saved))
        T=Transport(obj,A,ck,saved,k,L0,L1,parent)
        src=T.actual(T.outside(float(wp['width'])),float(wp['scale']),float(wp['depth']))
        grids.append((T.s,T.u,T.y));base.append(src)
    s=np.concatenate([g[0] for g in grids]);u=np.concatenate([g[1] for g in grids])
    Y=J.raw(tuple(np.concatenate([g[2].q[ii] for g in grids]) for ii in range(6)));edge=.95*L1
    w=np.concatenate(base);v=physical_price(w,s,u,A,k,p,C)
    if max(abs(v.max(0)-np.array(cfg['accepted_base_peaks'])))>2e-9:raise ArithmeticError('full transported parent failed reconstruction')
    baseline=v.max(0);keep=[set() for j in range(6)];centers=[];columns=[];z=np.empty(0);trust=1.;accepted=0
    def save():
        np.savez_compressed(out/'corrected-exterior-of-the-larger-fixed-euclidean-component.npz',centers=np.array(centers),physical_coefficients=z,width=wp['width'],scale=wp['scale'],depth=wp['depth'])
    def extend():
        nonlocal z
        extra=seeds(s,u,Y.v,v,edge,np.ones(len(s),dtype=bool),centers)
        centers.extend(extra);new=field_columns(s,u,Y,edge,extra);columns.extend(new);z=np.r_[z,np.zeros(len(new))]
        if len(columns)!=3*len(centers):raise ArithmeticError('a whole supported field lacks sampled witnesses')
    for it in range(cfg['iterations']):
        if it in (0,8,20):extend()
        rows=choose_rows(v,s,u,keep);sel=np.unique(np.concatenate(rows))
        ker=world_rows(w[sel],s[sel],u[sel],A,k,p,C)[0]
        a=[]
        for j,ids in enumerate(rows):
            loc=np.searchsorted(sel,ids);mat=np.zeros((len(ids),len(columns)))
            for col,(feet,ax,vals) in enumerate(columns):
                match,ii,ij=np.intersect1d(ids,feet,assume_unique=True,return_indices=True)
                if len(ii):mat[ii,col]=np.sum(ker[loc[ii],j,ax]*vals[ij],1)
            extra=np.zeros((len(ids),2))
            if j<2:extra[:,0]=-1
            if j in (2,3):extra[:,1]=-1
            a.append(np.c_[mat,extra])
        active_peak=v.max(0);focal=max(active_peak[2:4]);gram=max(active_peak[:2]);repair=focal>.995
        b=np.concatenate([-v[ids,j]+(0. if j<2 else (.987 if j<4 else (.9995 if j==4 else -.025))) for j,ids in enumerate(rows)])
        res=linprog(np.r_[np.zeros(len(columns)),.05 if repair else 1.,1. if repair else 0.],A_ub=csr_matrix(np.vstack(a)),b_ub=b,bounds=[(-.014*trust,.014*trust)]*len(columns)+[(0,None),(0,None if repair else .009)],method='highs-ipm',options={'time_limit':55})
        if not res.success:
            print('EXTERIOR_FINITE_PROPOSAL',it,res.message,flush=True);break
        direction=res.x[:-2];dw=delta_field(w.shape,columns,direction);ok=False
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            test=w+factor*dw;prices=physical_price(test,s,u,A,k,p,C);q=prices.max(0)
            for j in range(6):keep[j].update(map(int,np.argpartition(prices[:,j],-8)[-8:]))
            if q[4]>.9995 or q[5]>-.025:continue
            if repair:
                if max(q[2:4])>=focal-1e-6 or max(q[:2])>max(baseline[:2])+.035:continue
            elif max(q[2:4])>.998 or max(q[:2])>=gram-1e-7:continue
            w,v=test,prices;z=z+factor*direction;accepted+=1;save();trust=min(1.,1.16*trust);ok=True
            print('TRUE_SOFT_EXTERIOR_UPDATE',accepted,it,factor,q.tolist(),flush=True);break
        if not ok:
            trust*=.5
            if trust<.003:break
    save()
    check=bank(263,271,.459);check.columns.extend(orbit_columns(check.s,check.u,saved))
    t=Transport(check,A,ck,saved,k,L0,L1,parent)
    w=t.actual(t.outside(float(wp['width'])),float(wp['scale']),float(wp['depth']));cc=field_columns(t.s,t.u,t.y,edge,centers)
    if len(cc)!=len(z):raise ArithmeticError('independent support count')
    w+=delta_field(w.shape,cc,z);q=physical_price(w,t.s,t.u,A,k,p,C)
    print('INDEPENDENT_CORRECTED_WHOLE_FLAT_COMPONENT',accepted,q.max(0).tolist(),'full_flat',float(np.max(abs(q[t.flat,:2]))),flush=True)
