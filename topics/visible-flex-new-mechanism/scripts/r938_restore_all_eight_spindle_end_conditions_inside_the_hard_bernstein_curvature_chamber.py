"""Solve for actual spindle changes on the intersection of the endpoint and curvature constraints."""
import numpy as np
from scipy.optimize import linprog

import r938_move_the_spindle_mirrors_and_two_registered_rims_on_a_variable_length_and_one_common_polynomial_radius as joint


class FixedJunctions(joint.Coordinates):
    def __init__(self, raw, ref, opt, rims):
        super().__init__(raw, ref, opt, rims)
        self.shared = sorted(self.chamber[1] & self.chamber[-1])
        if not self.shared or np.any(self.a[self.shared] != 0):
            raise ValueError('The actual positive-curvature chamber has different structural junctions')
        # The actual profile is defined by its 103 nodal values. Zero these rows in every
        # independent profile change before integrating the basis or repairing a moment.
        self.aphi[self.shared] = 0
        cells = joint.radius_poly.affine_radius(self.g.knots, self.g.c, self.g.w, 0)
        coef = np.column_stack((self.a, self.aphi))
        self.ff = [np.stack([cell[k][:, :len(self.a)] @ coef for cell in cells]) for k in range(3)]
        end_columns = np.stack([self.ff[k][-1, -1, 1:] for k in (0, 1)])
        if np.linalg.matrix_rank(end_columns) != 2:
            raise ValueError('The endpoint moment columns lost rank after fixing the sign junctions')


def ends(grid, y, jac):
    m=grid.model
    X,J=grid.world(y,jac)
    pp=grid.profiles(y)
    err=np.r_[X[-1]-grid.target-y[m.Hcol]*grid.target_z,
        pp[-1,:2]-np.array([m.p1,m.v1])]
    if not jac:return err
    rho=1+y[m.Lcol]/m.L0
    q=np.r_[1.,y[m.rad]]
    E=np.zeros((8,m.n));E[:6]=J[-1];E[:6,m.Hcol]-=grid.target_z
    for k in (0,1):
        f=grid.profile_matrices[k][-1]
        E[6+k,m.rad]=rho**(2-k)*f[1:]
        E[6+k,m.Lcol]=((m.v0*m.L0 if k==0 else 0.)+(2-k)*rho**(1-k)*(f@q))/m.L0
    return err,E


def report(grid,y):
    g=grid.model.hard_rows(y)
    err=ends(grid,y,False)
    groups={k:[float(np.max(x)),int(np.argmax(x))] for k,x in g.items()}
    key=max(groups,key=lambda k:groups[k][0])
    return dict(family=key, signed_hard_maximum=groups[key][0],
        families=groups, ends=err.tolist(), end_norm=float(np.max(abs(err))),
        shared_node_norm=float(np.max(abs(grid.model.coordinates(y)[0][grid.model.shared]))))


def hard_matrix(c,y,groups):
    # Only near-active rows enter a local tangent solve. Every actual trial is checked
    # against every coefficient again, including either inequality on every physical cell.
    take={k:np.flatnonzero(v>-.035) for k,v in groups.items()}
    vals=np.concatenate([groups[k][ids] for k,ids in take.items()])
    G=np.empty((len(vals),c.n))
    for k in range(c.n):
        q=np.zeros(c.n);q[k]=3.e-6 if k not in (c.Lcol,c.Hcol) else 2.e-7
        ap=c.hard_rows(y+q);am=c.hard_rows(y-q)
        G[:,k]=np.concatenate([(ap[name][ids]-am[name][ids])/(2*q[k]) for name,ids in take.items()])
    return vals,G,take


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
        err,E=ends(grid,z,True);groups=c.hard_rows(z)
        vals,G,take=hard_matrix(c,z,groups)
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


def propose(grid,y,bounds,trust,opt):
    c=grid.model;rows,vals,E,e=joint.linears(grid,y);n=c.n
    g0=c.hard_rows(y);A=[];b=[]
    # Reserve part of the available slack at every nonstructural hard row. Add a small
    # L1 displacement cost to eliminate the arbitrary inactive-coordinate motion of a minimax LP.
    for name,G in rows.items():
        fixed=name.startswith('hard_') and name!='hard_ball'
        gap=np.minimum(opt['direction_reserve'],.22*np.maximum(-g0[name[5:]],0.)) if fixed else 0.
        block=np.zeros((len(G),2*n+1));block[:,:n]=G*trust
        if not fixed:block[:,-1]=-1.
        A.append(block);b.append(-vals[name]-gap)
    eye=np.eye(n);A.extend((np.column_stack((eye,-eye,np.zeros(n))),np.column_stack((-eye,-eye,np.zeros(n)))))
    b.extend((np.zeros(n),np.zeros(n)))
    eq=np.column_stack((E*trust,np.zeros((8,n+1))))
    lo,hi=bounds
    limits=list(zip(np.maximum(-1.,(lo-y)/trust),np.minimum(1.,(hi-y)/trust)))+[(0.,1.)]*n+[(0.,None)]
    lp=linprog(np.r_[np.zeros(n),np.full(n,opt['displacement_cost']/n),1.],
        A_ub=np.vstack(A),b_ub=np.concatenate(b),A_eq=eq,b_eq=-e,bounds=limits,method='highs',
        options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    rec=dict(status=lp.message,rows=sum(len(row) for row in b),unknowns=2*n+1,
        objective=float(lp.fun) if lp.success else None)
    return (lp.x[:n]*trust if lp.success else None),rec


def find(m,opt,checkpoint):
    work=joint.Grid(m,*opt['work']);hold=joint.Grid(m,*opt['selection'])
    y=np.zeros(m.n);y0=y.copy();n=m.g.n
    lo=np.r_[np.full(n,-.74),np.full(m.na,-opt['radius_control_cap']),opt['length_interval'][0]-m.L0,opt['height_interval'][0]-m.H0]
    hi=np.r_[np.full(n,1.8),np.full(m.na,opt['radius_control_cap']),opt['length_interval'][1]-m.L0,opt['height_interval'][1]-m.H0]
    read=lambda z:[joint.summary(g,z) for g in (work,hold)]
    current=read(y);steps=[]
    if not joint.allowed(current):raise ValueError('Original accepted hard bounds or endpoints failed to reproduce')
    for yb,ra,dl,dh in opt['retracted_trusts']:
        trust=np.r_[np.full(n,yb),np.full(m.na,ra),dl,dh]
        d,row=propose(work,y,(lo,hi),trust,opt)
        row.update(center=y.tolist(),direction=None if d is None else d.tolist(),trials=[],
            shared_junctions=m.shared,accepted=0.,physical_before=joint.score(current))
        steps.append(row);checkpoint(y,steps,current)
        if d is None:continue
        best=(joint.score(current),y.copy(),current,0.)
        for frac in opt['retracted_fractions']:
            q=y+frac*d
            # Moment closure changes only unconstrained nodal radius values. The full
            # restoration below can move all coordinates while enforcing all eight ends.
            p=m.restore_radius(q)
            z,trace=restore(work,p,y0,lo,hi,trust,opt)
            item=dict(factor=frac,proposed=q.tolist(),after_moments=p.tolist(),restoration=trace,
                      feasible=z is not None)
            row['trials'].append(item)
            if z is not None:
                r=read(z);sc=joint.score(r);allow=joint.allowed(r)
                item.update(actual=z.tolist(),merit=sc,hard=[x['hard_error'] for x in r],admitted=allow,
                    endpoints=[x['end_differences'] for x in r],physical=[x['physical_peak'] for x in r],
                    new_H=m.H0+z[m.Hcol],new_L=m.L0+z[m.Lcol])
                if allow and sc<best[0]-1.e-8:best=(sc,z,r,frac)
            checkpoint(y,steps,current)
        _,y,current,row['accepted']=best
        row['selected']=y.tolist();checkpoint(y,steps,current)
        if np.any(y) and max(v['physical_peak'] for v in current)<opt['stop_at']:break
    return y,steps,current
