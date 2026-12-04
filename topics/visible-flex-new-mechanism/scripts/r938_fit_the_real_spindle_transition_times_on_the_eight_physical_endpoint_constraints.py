"""Vary the physical turn times jointly with the mirror curves and their common meridian radius."""
import numpy as np
from scipy.optimize import linprog
import r938_move_the_actual_curvature_transition_knots_of_both_spindle_mirrors_and_their_common_radius as mesh

joint=mesh.joint

def report(grid,z):
    groups=grid.model.hard_rows(z);err=grid.ends(z,False)
    maxima={k:[float(v.max()),int(v.argmax())] for k,v in groups.items()}
    tag=max(maxima,key=lambda k:maxima[k][0])
    return dict(family=tag,signed_hard_maximum=maxima[tag][0],families=maxima,
        ends=err.tolist(),end_norm=float(np.max(abs(err))),
        shared_node_norm=float(np.max(abs(grid.model.coordinates(z)[0][grid.model.shared]))))

def rows(grid,y):
    c=grid.model;X,J=grid.world(y,True);p=grid.profiles(y);dp=grid.profiles(y,True)
    Z=np.concatenate((J,dp),axis=1);H=c.H0+y[c.Hcol];R=max(c.R_solve,H);eps=2e-6
    active=grid.sample_sign(y);sg=grid.mask_sign
    loc=mesh.location(X,p,R,sg,active)
    derivatives={k:np.empty((len(X),10)) for k in loc}
    for i in range(10):
        xp=X.copy();xm=X.copy();pp=p.copy();pm=p.copy();hp=hm=R;step=np.full(len(X),2*eps)
        if i<6:xp[:,i]+=eps;xm[:,i]-=eps
        elif i<9:
            col=i-6;pp[:,col]+=eps;pm[:,col]-=eps
            if i==8:
                # One-sided only when an unconstrained difference would leave the
                # chosen branch. Its actual value and exact sign are still tested.
                pp[:,col]=np.where(active,np.minimum(pp[:,col],p[:,col]/2),pp[:,col])
                pm[:,col]=np.where(~active,np.maximum(pm[:,col],p[:,col]/2),pm[:,col])
                step=pp[:,col]-pm[:,col]
        else:hp=max(c.R_solve,H+eps);hm=max(c.R_solve,H-eps)
        plus=mesh.location(xp,pp,hp,sg,active);minus=mesh.location(xm,pm,hm,sg,active)
        for k in loc:derivatives[k][:,i]=(plus[k]-minus[k])/step
    A=[];b=[];n=c.n;detail={}
    def push(key,g,f,elastic=True):
        A.append((g,np.full(len(f),-1. if elastic else 0.)));b.append(-np.atleast_1d(f));detail[key]=len(f)
    for k,val in loc.items():
        take=np.arange(len(val)) if not k.startswith('positive_') else np.flatnonzero(active)
        if not len(take):continue
        sel=take[np.argsort(val[take])[-26:]]
        sel=np.unique(np.r_[sel,take[val[take]>-.012][::3]])
        gr=derivatives[k][sel];mat=np.einsum('ni,nij->nj',gr[:,:9],Z[sel]);mat[:,c.Hcol]+=gr[:,9]
        push(k,mat,val[sel])
    ball,bd,_=joint.mirror_cloud(X,J,H,c.R_solve,grid.stride,c.Hcol);push('signed_ball',bd,ball)
    hard=c.hard_rows(y);vals,mat,_=mesh.restore.hard_matrix(c,y,hard)
    # Reserve some available slack. The new finite point is tested against all rows.
    push('active_bernstein',mat,vals+np.minimum(c.opt['direction_reserve'],.20*np.maximum(-vals,0.)),False)
    rr=grid.hard_rims(y,p);names=list(rr);mat=np.zeros((len(names),n))
    for j in range(c.g.n,n):
        dy=np.zeros(n);ds=2e-7 if j>=c.clock.start else 2e-5;dy[j]=ds
        pl=grid.hard_rims(y+dy,grid.profiles(y+dy));mi=grid.hard_rims(y-dy,grid.profiles(y-dy))
        mat[:,j]=[(pl[k]-mi[k])/(2*ds) for k in names]
    push('all_material_rim_registers',mat,np.array([rr[k] for k in names]))
    return A,np.concatenate(b),detail

def propose(grid,y,lo,hi,trust):
    m=grid.model;A,b,detail=rows(grid,y);err,E=grid.ends(y,True);n=m.n
    G=np.vstack([g for g,h in A]);h=np.concatenate([h for g,h in A])
    g=np.column_stack((G*trust,np.zeros((len(G),n)),h))
    eye=np.eye(n);g=np.vstack((g,np.column_stack((eye,-eye,np.zeros(n))),np.column_stack((-eye,-eye,np.zeros(n)))))
    bound=list(zip(np.maximum(-1.,(lo-y)/trust),np.minimum(1.,(hi-y)/trust)))+[(0.,1.)]*n+[(0.,None)]
    res=linprog(np.r_[np.zeros(n),np.full(n,m.opt['displacement_cost']/n),1.],
        A_ub=g,b_ub=np.r_[b,np.zeros(2*n)],A_eq=np.column_stack((E*trust,np.zeros((8,n+1)))),
        b_eq=-err,bounds=bound,method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    return (res.x[:n]*trust if res.success else None),dict(status=res.message,objective=float(res.fun) if res.success else None,
        unknowns=2*n+1,rows=len(g),rows_by_family=detail)

def restore(grid,q,initial,lo,hi,trust,opt):
    c=grid.model;z=q.copy()
    baseline=c.hard_rows(initial)
    first=report(grid,z)
    history=[dict(point=z.tolist(),read=first)]
    for it in range(opt['restoration_iterations']+1):
        read=history[-1]['read']
        if read['shared_node_norm']!=0.:raise ArithmeticError('A fixed structural zero moved')
        if read['end_norm']<opt['end_tolerance'] and read['signed_hard_maximum']<=opt['hard_tolerance']:
            return z,history
        if it==opt['restoration_iterations']:break
        # HiGHS has a finite equality tolerance. A small last residual is resolved
        # with the physical Newton endpoint map; a full coefficient read follows,
        # so this operation cannot silently release any active hard inequality.
        if it==0 or (read['end_norm']<1.e-5 and read['signed_hard_maximum']<1.e-6):
            closed=grid.close(z)
            if closed is not None and np.all(closed>=lo-2e-12) and np.all(closed<=hi+2e-12):
                closed_read=report(grid,closed)
                history.append(dict(point=closed.tolist(),endpoint_projection=True,read=closed_read))
                if closed_read['shared_node_norm']!=0.:raise ArithmeticError('Endpoint closure moved a structural zero')
                if closed_read['end_norm']<opt['end_tolerance'] and closed_read['signed_hard_maximum']<=opt['hard_tolerance']:
                    return closed,history
                if it==0 or max(closed_read['end_norm'],closed_read['signed_hard_maximum'])<max(read['end_norm'],read['signed_hard_maximum']):
                    z=closed;read=closed_read
                else:
                    history.append(dict(point=z.tolist(),retained_local_point=True,read=read))
        err,E=grid.ends(z,True);groups=c.hard_rows(z)
        vals,G,take=mesh.restore.hard_matrix(c,z,groups)
        # Constant rows, including the permanent mixed-sign zero, must satisfy the
        # original inequality. They need no fixed negative reserve.
        good=np.max(np.abs(G)*trust[None,:],axis=1)>1.e-11
        if np.any(vals[~good]>opt['hard_tolerance']):break
        g0=np.concatenate([baseline[k][ids] for k,ids in take.items()])
        reserve=np.minimum(opt['hard_reserve'],.18*np.maximum(-g0,0.))[good]
        n=c.n;eye=np.eye(n)
        AU=np.vstack((np.column_stack((G[good]*trust,np.zeros(good.sum()))),
            np.column_stack((eye,-np.ones(n))),np.column_stack((-eye,-np.ones(n)))))
        base=np.r_[-vals[good]-reserve,np.zeros(2*n)]
        lim=opt['restoration_trust']
        bounds=list(zip(np.maximum((lo-z)/trust,-lim),np.minimum((hi-z)/trust,lim)))+[(0.,lim)]
        result=linprog(np.r_[np.zeros(n),1.],A_ub=AU,b_ub=base,
            A_eq=np.column_stack((E*trust,np.zeros(8))),b_eq=-err,bounds=bounds,method='highs',
            options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        history[-1].update(restoration_lp=result.message,active=len(vals),nonconstant=int(good.sum()))
        if not result.success:break
        d=result.x[:-1]*trust
        merit=lambda x:max(x['end_norm'],max(0.,x['signed_hard_maximum']))
        old=merit(read);best=None
        for frac in (1.,.5,.25,.125,.0625):
            t=z+frac*d
            if np.any(t<lo-2e-12) or np.any(t>hi+2e-12):continue
            r=report(grid,t);score=merit(r)
            if best is None or score<best[0]:best=(score,t,r,frac)
            if r['end_norm']<opt['end_tolerance'] and r['signed_hard_maximum']<=opt['hard_tolerance']:break
        if best is None or best[0]>=old*(1-1.e-6):break
        _,z,r,frac=best;history.append(dict(point=z.tolist(),factor=frac,read=r))
    return None,history



def find(c,opt,checkpoint):
    work=mesh.Grid(c,*opt['work']);other=mesh.Grid(c,*opt['selection'])
    y=np.zeros(c.n);origin=y.copy()
    ng=c.g.n;nc=c.time_basis.shape[1]
    lo=np.r_[np.full(ng,-.74),np.full(c.na,-opt['radius_control_cap']),np.full(nc,-opt['time_control_cap']),opt['length_interval'][0]-c.L0,opt['height_interval'][0]-c.H0]
    hi=np.r_[np.full(ng,1.8),np.full(c.na,opt['radius_control_cap']),np.full(nc,opt['time_control_cap']),opt['length_interval'][1]-c.L0,opt['height_interval'][1]-c.H0]
    read=lambda z:[joint.summary(g,z) for g in (work,other)]
    baseline=read(y);hist=[];current=baseline
    if not joint.allowed(baseline):raise ArithmeticError('The saved physical point failed at its material ports or radius bounds')
    # A derivative witness for the added physical timing column at zero; no parent program is recomputed.
    d=np.zeros(c.n);k=c.clock.start+nc//2;d[k]=1e-7
    xp,_=work.world(y+d,False);xm,_=work.world(y-d,False);pp=work.profiles(y+d);pm=work.profiles(y-d)
    J=work.world(y,True)[1];M=work.profiles(y,True)
    check=dict(column=k,world_max=float(np.max(abs((xp-xm)/(2e-7)-J[:,:,k]))),
        profile_max=float(np.max(abs((pp-pm)/(2e-7)-M[:,:,k]))))
    if max(check['world_max'],check['profile_max'])>2e-5:raise ArithmeticError('Physical timing derivative check failed: '+str(check))
    for gb,ra,time_trust,dl,dh in opt['mesh_trusts']:
        trust=np.r_[np.full(ng,gb),np.full(c.na,ra),np.full(nc,time_trust),dl,dh]
        d,row=propose(work,y,lo,hi,trust)
        row.update(center=y.tolist(),direction=None if d is None else d.tolist(),trials=[],
            timing_jacobian_check=check,shared_junctions=c.shared,accepted=0.,physical_before=joint.score(current))
        hist.append(row);checkpoint(y,hist,current)
        if d is None:continue
        best=(joint.score(current),y,current,0.)
        for frac in opt['mesh_fractions']:
            q=y+frac*d;z,trace=restore(work,q,origin,lo,hi,trust,opt)
            trial=dict(factor=frac,proposed=q.tolist(),restoration=trace,feasible=z is not None)
            row['trials'].append(trial)
            if z is not None:
                reads=read(z);score=joint.score(reads)
                delta=c.physical_spans(z)-c.grid0
                shift=float(np.max(abs(delta)));ok=joint.allowed(reads)
                trial.update(merit=score,admitted=ok,new_H=float(c.H0+z[c.Hcol]),new_L=float(c.L0+z[c.Lcol]),
                    max_normalized_knot_shift=shift,physical=[r['physical_peak'] for r in reads],
                    actual=z.tolist(),ends=[r['end_differences'] for r in reads],
                    limiting_families=[max((k for k in r['families'] if not k.startswith('Bernstein_')),key=lambda k:r['families'][k]['maximum']) for r in reads])
                if shift>opt['minimum_new_knot_motion'] and ok and score<best[0]-1e-9:best=(score,z,reads,frac)
            checkpoint(y,hist,current)
        _,y,current,row['accepted']=best
        row['selected']=y.tolist();checkpoint(y,hist,current)
        if np.any(y) and max(z['physical_peak'] for z in current)<opt['stop_at']:break
    return y,hist,current
