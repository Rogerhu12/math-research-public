"""Continue a saved physical surface with exact developable polar sectors and smooth whole-annulus fields."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from r940_search_complete_realized_references_with_a_delayed_curvature_return_and_the_actual_periodic_elliptic_initial_frame import family, prove, exact_perimeter, certify_geometry
from scipy.optimize import linprog

from r940_continue_the_complete_flat_cap_world_with_local_periodic_physical_splines_and_the_analytic_full_tensor_derivative import (
    Actual, make_grid, material_basis, material_columns, first_jet_rows, measurements, monotone, samples
)
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J, jvars, step, pack

SEAM=.95
NODES, WEIGHTS=np.polynomial.legendre.leggauss(12)
NODES=(NODES+1)/2
WEIGHTS=WEIGHTS/2
ZERO=np.array([-1.6,0.,-1.6,0.])

def cubic_turn(q,k,beta):
    # True angle phi=k s²+beta s³/.16. Positions integrate the unit vector;
    # all first and second spatial derivatives below use the fundamental theorem.
    sign=np.sign(q.v);s=np.maximum(abs(q.v)-.41,0.)
    u=s[:,None]*NODES
    phase=k*u*u+beta*u**3/.16
    cx=sign*s*((np.cos(phase)-1)@WEIGHTS)
    cy=s*(np.sin(phase)@WEIGHTS)
    a=k*s*s+beta*s**3/.16;ap=2*k*s+3*beta*s*s/.16
    return (q.lift(cx,np.cos(a)-1,-sign*ap*np.sin(a)),
            q.lift(cy,sign*np.sin(a),ap*np.cos(a)))

class Released:
    def __init__(self,s,u,base,A):
        self.s=s;self.u=u;self.base=base
        x,t=jvars(s,u);h=SEAM-x;outer=s<SEAM
        z=h/(1+(h/.034)**2)**.5
        z=J.raw(tuple(np.where(outer,l,r) for l,r in zip(z.q,h.q)))
        self.radius=.30+A.t.L*(1-SEAM)+A.t.L*z
        self.q=(self.radius*t.cos(),self.radius*t.sin())
        self.mask=step(x,.49,.92);self.initial=self.donor(ZERO)
        self.columns=[(1,np.stack(step(x,.055,.85).q,axis=1))]
        v=x/SEAM
        for k in range(3):
            radial=64*v**3*(1-v)**3
            if k==1:radial=radial*(2*v-1)
            if k==2:radial=radial*(2*(2*v-1)**2-1)
            for axis in range(3):
                for j in range(4):
                    n=2*j+(axis!=1)
                    ang=(n*t).sin() if axis==2 else (n*t).cos()
                    col=np.stack((radial*ang).q,axis=1)/(1+.055*n*n)
                    col[~outer]=0.
                    self.columns.append((axis,col))
    def donor(self,shape):
        dd=[J(np.zeros_like(self.s)) for _ in range(3)]
        for axis,q,(k,beta) in zip((0,2),self.q,shape.reshape(2,2)):
            xx,yy=cubic_turn(q,k,beta);dd[axis]=xx*self.mask;dd[1]=dd[1]+yy*self.mask
        return pack(dd)
    def world(self,shape,z):
        w=self.base+(self.donor(shape)-self.initial)
        for amount,(axis,col) in zip(z,self.columns):
            if amount:w[:,:,axis]+=amount*col
        return w

def polar_bound(shape):
    # Whole ear is s in [0,R_f-.41]. Final radial length is <5.393.
    end=.30+.05*5.393-.41
    bound=0.
    for k,b in shape.reshape(2,2):
        xs=[0.,end]
        if b and 0<-.16*k/(3*b)<end:xs.append(-.16*k/(3*b))
        bound=max(bound,max(abs(2*k*s+3*b*s*s/.16) for s in xs))
    return .95*bound

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    sd,wd,td,cd,old,prev,target=[np.load(v) for v in sys.argv[2:9]]
    out=Path(sys.argv[9]);out.mkdir(exist_ok=True,parents=True)
    from copy import copy
    from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import fixed_target
    A=Actual(sd,wd,td,cd);physical=A;A=copy(physical)
    nt,nc=fixed_target(target,A.E)
    if nt.L!=A.t.L or not np.array_equal(nt.kt,A.t.kt) or not np.array_equal(nt.vs,A.t.vs):
        raise ValueError('the frozen construction and new comparison disagree on the common meridian coordinates')
    # All six dependent terminal controls are specified by the exact affine polar disk.
    for i in range(len(nc)-6,len(nc)):
        nc[i]=.30+nt.L*(1.-np.mean(nt.kt[i+1:i+6]))
    A.c=nc.copy()
    family_rows=family(target)
    admissible=np.vstack(family_rows['rows'])
    certificate_rhs=np.concatenate(family_rows['rhs'])
    negative=family_rows['right']<=.025+1e-10
    admissible=np.vstack((admissible,-family_rows['H'][negative]))
    certificate_rhs=np.r_[certificate_rhs,np.zeros(negative.sum())]
    variable=np.arange(3,len(nc)-6)
    controls=A.c.copy()
    kc=prev['comparison_knots'];p=prev['comparison'].copy()
    def bank(nr,nu,off):
        local=make_grid(physical,old,nr,nu,off,prev['new_knots'],int(prev['angular_count']))
        return Released(local.s,local.u,local.field(prev['new_world']),A)
    small=bank(103,112,.371);large=bank(187,160,.653)
    G=Released.__new__(Released);G.s=np.r_[small.s,large.s];G.u=np.r_[small.u,large.u]
    G.cuts=np.cumsum([0,len(small.s),len(large.s)])
    G.base=np.concatenate((small.base,large.base));G.initial=np.concatenate((small.initial,large.initial))
    G.mask=J.raw(tuple(np.r_[v,w] for v,w in zip(small.mask.q,large.mask.q)))
    G.q=tuple(J.raw(tuple(np.r_[v,w] for v,w in zip(q1.q,q2.q))) for q1,q2 in zip(small.q,large.q))
    G.columns=[(axis,np.r_[v,w]) for (axis,v),(_,w) in zip(small.columns,large.columns)]
    del small,large
    n=len(kc)-10;m=len(p)//(2*n)
    free=np.flatnonzero(np.tile(np.repeat(kc[np.arange(3,len(kc)-7)+4]<=SEAM,m),2))
    shape=ZERO.copy();z=np.zeros(len(G.columns))
    keep=[set() for _ in range(6)];trust=1.;accepted=0
    def price(aa,bb,cc,profile):
        field=G.world(aa,bb)
        return field,measurements(field,G.s,G.u,A.C,profile,kc,cc,A.A)
    w,v=price(shape,z,p,controls);start=v.max(0)
    limit=np.r_[np.maximum(.991,start[2:4]+.0004),max(.999,start[4]+.00001),-.025]
    if max(limit[:2])>=1. or limit[2]>=1. or start[5]>=limit[3]:
        raise ValueError('actual parent outside the physical working tube guards '+str(start))
    def save(alpha):
        peaks=[v[i:j].max(0).tolist() for i,j in zip(G.cuts,G.cuts[1:])]
        print('ACTUAL_MOVING_DEVELOPABLE_CAP',accepted,alpha,peaks,shape.tolist(),float(z[0]),polar_bound(shape),flush=True)
        np.savez_compressed(out/'actual-developable-cap-and-wide-annulus-increments.npz',profile=shape,wide_world=z,comparison=p,comparison_knots=kc,radius_controls=controls)
    save(0.)
    for it in range(cfg['iterations']):
        ids=samples(v,G,keep);sel=np.unique(np.concatenate(ids));rem=[np.searchsorted(sel,a) for a in ids]
        ss,uu=G.s[sel],G.u[sel];sub=Released(ss,uu,G.base[sel],A)
        A.c=controls
        ker,lam,V,aux=first_jet_rows(w[sel],ss,uu,A,kc,p)
        mj=material_columns(ss,uu,kc,p,V,lam,aux,free)
        def jac_column(field):
            return np.concatenate([np.einsum('nas,nsa->n',ker[idx,j],field[idx]) for j,idx in enumerate(rem)])
        columns=[];h=1e-5
        for e in np.eye(4):
            columns.append(jac_column((sub.donor(shape+h*e)-sub.donor(shape-h*e))/(2*h)))
        for ax,col in sub.columns:
            columns.append(np.concatenate([np.sum(ker[idx,j,ax]*col[idx],axis=1) for j,idx in enumerate(rem)]))
        dm=np.concatenate([mj[idx,j] if j<2 else np.zeros((len(idx),len(free))) for j,idx in enumerate(rem)])
        theta,theta_s,theta_u,rv,rs,ru=material_basis(ss,uu,kc,p)
        basis=BSpline.design_matrix(np.clip(ss+rv/A.t.L,0.,1.),A.t.kt,5).toarray()[:,variable]
        dc=[]
        for j,idx in enumerate(rem):
            if j>=2:
                dc.append(np.zeros((len(idx),len(variable))));continue
            ei=1-j
            angular=np.sum(aux[3][idx]*V[idx,:,ei],axis=1)
            scale=(2*j-1)*2*lam[idx,ei]*aux[0][idx]*angular**2
            dc.append(scale[:,None]*basis[idx])
        dc=np.vstack(dc)
        if it==0:
            perturb=np.zeros_like(controls);perturb[variable]=np.sin(variable+.17)
            hh=1e-6
            plus=measurements(w[sel],ss,uu,A.C,controls+hh*perturb,kc,p,A.A)
            minus=measurements(w[sel],ss,uu,A.C,controls-hh*perturb,kc,p,A.A)
            difference=(plus-minus)/(2*hh)
            numerical=np.concatenate([difference[idx,j] for j,idx in enumerate(rem)])
            derivative_error=np.max(abs(dc@perturb[variable]-numerical))
            print('RADIAL_FULL_GRAM_DIFFERENTIAL',float(derivative_error),flush=True)
            if derivative_error>4e-6:
                raise ArithmeticError('complete radius differential failed at actual selected feet')
        jj=np.column_stack(columns+[dm,dc]);ng=len(ids[0])+len(ids[1]);orig=np.concatenate([v[a,j] for j,a in enumerate(ids)])
        jac=np.c_[jj,np.r_[-np.ones(ng),np.zeros(len(orig)-ng)]]
        rhs=-orig+np.r_[np.zeros(ng),*[np.full(len(ids[j+2]),l) for j,l in enumerate(limit)]]
        geom_columns=jj.shape[1]-len(variable)
        radial_rows=sparse.hstack((sparse.csr_matrix((len(admissible),geom_columns)),
                                   sparse.csr_matrix(admissible[:,variable]),
                                   sparse.csr_matrix((len(admissible),1))))
        jac=sparse.vstack((sparse.csr_matrix(jac),radial_rows),format='csr')
        rhs=np.r_[rhs,certificate_rhs-admissible@controls+5e-12]
        bound=trust*np.r_[.45,.35,.45,.35,.075,np.full(len(z)-1,.019),np.where(free<len(p)//2,.016,.005),np.full(len(variable),.025)]
        fit=linprog(np.r_[np.zeros(len(bound)),1.],A_ub=jac,b_ub=rhs,bounds=[(-d,d) for d in bound]+[(0,None)],method='highs')
        if not fit.success:
            print('POLAR_AND_WIDE_PROPOSAL',fit.message,flush=True);break
        d=fit.x[:-1];dp=np.zeros_like(p);dp[free]=d[4+len(z):4+len(z)+len(free)];dcontrols=np.zeros_like(controls);dcontrols[variable]=d[-len(variable):];oldpeak=v[:,:2].max()
        ok=False
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            sh=shape+a*d[:4];zz=z+a*d[4:4+len(z)];pp=p+a*dp
            if polar_bound(sh)>.978 or min(monotone(kc,pp,A.C.vs))<.12:continue
            cc=controls+a*dcontrols
            if np.max(admissible@cc-certificate_rhs)>2e-8:continue
            nw,nv=price(sh,zz,pp,cc);hi=nv.max(0)
            if max(hi[:2])<oldpeak-7e-8 and np.all(hi[2:]<=limit+2e-12):
                shape,z,p,w,v,controls=sh,zz,pp,nw,nv,cc;accepted+=1;save(a);trust=min(1.,trust*1.15);ok=True;break
            for j in range(6):keep[j].update(map(int,np.argpartition(nv[:,j],-10)[-10:]))
        if not ok:
            trust*=.5
            if trust<.003:break
    A.c=controls
    output_target=dict(target);output_target['radius_controls']=controls.copy()
    newfile=out/'actual-radial-reference-after-joint-world-and-material-updates.npz'
    np.savez_compressed(newfile,**output_target)
    if np.any(controls[variable]!=nc[variable]):
        report=prove(output_target,exact_perimeter())
        print('SELECTED_COMPLETE_REFERENCE',json.dumps(report),flush=True)
        sys.argv=[sys.argv[0],str(newfile),str(out/'whole-selected-reference-geometry.json')]
        certify_geometry()
    else:
        print('UNCHANGED_REFERENCE', 'initial directed radius and closed geometry certificate applies',flush=True)
    del G,w,v
    independent=bank(239,231,.271)
    v=measurements(independent.world(shape,z),independent.s,independent.u,A.C,A.c,kc,p,A.A)
    print('INDEPENDENT_ENTIRE_POLAR_AND_ANNULUS',v.max(0).tolist(), 'exact_polar_gram',abs(v[independent.s>=SEAM,:2]).max(),flush=True)
if __name__=='__main__':
    main()
