"""Vertical variations on both true registered bridges with a fixed horizontal projection."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from fractions import Fraction
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END,DEN
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import Candidate as Polar
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M,SIX,basis,limits
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import six_columns
from r938_affine_area_second_forms_and_normal_balls_in_a_common_Cartesian_direction import sphere_operands
from r938_all_horizontal_section_curvatures_and_true_vertical_height_columns import shape,vertical_point,extremum,exact_directions

DIM=2*M
VERSION='R938-polar-shell-with-two-registered-vertical-fields-and-fixed-horizontal-sections-v1'
UP=np.array([0.,0.,1.])


class Candidate(Polar):
    def set_shape(self,c,patches,q):
        super().set_shape(c,patches,q)
        self.projected_identity=self.port_id
        self.set_height(np.zeros(DIM))

    def set_height(self,h):
        self.height=np.asarray(h,float).reshape(2,M).copy()
        if not np.isfinite(self.height).all():raise ValueError('nonfinite registered height')
        self.port_id=[VERSION,self.projected_identity,aid(self.height)]

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        old=super().meridians(t,p,a,values,parameter,certification)
        if not self.height.any():return old
        ss=self.clock.at(variable(np.asarray(t)[:,None],(1,0,0)))
        s=ss.value[:,0];speed=np.broadcast_to(ss.at(1,0),ss.value.shape)[:,0]
        accel=np.broadcast_to(ss.at(2,0),ss.value.shape)[:,0]
        Y=old['six'].copy()
        for arm,origin in enumerate((EXTENSION,RING_END)):
            x=s-float(origin);lo,hi=limits(arm);i=np.flatnonzero((x>lo)&(x<hi))
            if not i.size:continue
            v,m,mt=x[i],speed[i,None],accel[i,None]
            h=[basis(v,p,arm,*power)@self.height[arm] for power in SIX]
            for k,term in enumerate((h[0],m*h[1],h[2],m*m*h[3]+mt*h[1],m*h[4],h[5])):
                Y[k,i,:,2]+=term
        return dict(old,six=Y,registered_vertical_coefficients=aid(self.height))

    def exact_known_pairs(self,q,insertion):
        return dict(super().exact_known_pairs(q,insertion),applied_height=aid(self.height),family=VERSION)


def physical_curvature(Y,F):
    _,T,V,B,U,H=Y
    A=np.column_stack((T,V));W=np.cross(T,V);area=np.linalg.norm(W)
    if not area>0:raise ArithmeticError('singular physical frame')
    n=W/area;dw=np.outer(np.cross(UP,V),F[1])+np.outer(np.cross(T,UP),F[2])
    dn=(dw-n[:,None]*(n@dw))/area
    k,S=eigh(np.array([[n@B,n@U],[n@U,n@H]]),A.T@A)
    terms=[]
    for j,value in enumerate(k):
        x,y=S[:,j];d=x*T+y*V;h=x*x*B+2*x*y*U+y*y*H
        dv=x*F[1]+y*F[2];dh=x*x*F[3]+2*x*y*F[4]+y*y*F[5]
        terms.append((value,h@dn+n[2]*dh-2*value*d[2]*dv))
    return terms


def proposals(port,z,rows,job,tau):
    q,amp,_=unpack(z);value=port.split(q)[-1]
    book={k:[] for k in ('section','curvature','Gram','ball')}
    shape_marks=[];summaries=[];named=set()
    directions=np.column_stack((np.cos(np.pi*np.arange(12)/12),np.sin(np.pi*np.arange(12)/12)))
    def add(k,value,gradient):
        if not np.isfinite(value) or not np.isfinite(gradient).all():raise ArithmeticError('nonfinite '+k)
        if np.any(gradient):book[k].append((float(value),gradient.copy()))
    def principal(Y,F):
        for k,dk in physical_curvature(Y,F):add('curvature',tau*abs(k),tau*np.sign(k)*dk)
    count=int(job['selected_nodes'])
    for arm in (0,1):
        for grid in (0,1):
            G=dataset(port,z,grid,arm);t,p,A=G['t'],G['p'],G['A']
            Y=port.meridians(t,p,amp,value)['six'].reshape(6,-1,3).transpose(1,0,2)
            e,V=np.linalg.eigh(A.transpose(0,2,1)@A);eta=np.max(abs(e-1),axis=1)
            T,C=Y[:,1],Y[:,2];W=np.cross(T,C);ar=np.linalg.norm(W,axis=1)
            if not (ar>0).all():raise ArithmeticError('singular physical tensor')
            n=W/ar[:,None];l,m,h=np.einsum('ijk,ik->ji',Y[:,3:],n)
            E,F0,H=np.sum(T*T,axis=1),np.sum(T*C,axis=1),np.sum(C*C,axis=1)
            mean=(l*H-2*m*F0+h*E)/(2*ar**2)
            kmax=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(l*h-m*m)/ar**2))
            ids=[np.argsort(-eta)[:count],np.argsort(e[:,0])[:count],np.argsort(-kmax)[:count]]
            entry=dict(arm=arm,grid=grid,eta=float(eta.max()),peak_physical_tau_k=float(tau*kmax.max()))
            if arm==0:
                grad,Hess,_=shape(Y)
                slopes=grad@directions.T
                bends=np.einsum('di,nij,dj->nd',directions,Hess,directions)
                v=np.max(abs(bends)/(1.+slopes**2)**1.5,axis=1)
                ids.append(np.argsort(-v)[:count])
                entry.update(maximum_over_twelve_section_directions=float(v.max()),
                             minimum_projected_determinant=float(np.linalg.det(Y[:,1:3,:2]).min()))
            for idx in np.unique(np.concatenate(ids)):
                i,j=divmod(int(idx),len(p));ti,phi=float(t[i]),float(p[j])
                co=six_columns(port,ti,phi)[:,0,::3]
                label=[arm,grid,ti,phi]
                key=(ti,phi)
                if key not in named:
                    principal(Y[idx],co);named.add(key)
                reduced=np.stack((G['Zs'][idx],G['Zp'][idx]))
                for k in (0,1):
                    w=V[idx,:,k];r=np.zeros(DIM)
                    r[arm*M:(arm+1)*M]=2*(A[idx]@w)[2]*(w@reduced)
                    add('Gram',abs(e[idx,k]-1),np.sign(e[idx,k]-1)*r)
                if arm==0:
                    k,b=extremum(grad[idx],Hess[idx])
                    shape_marks.append((abs(k),label,Y[idx],co))
                    for v in [*directions,b]:
                        slope,bend,ds,db=vertical_point(Y[idx],co,v)
                        # K is fixed inside each epigraph.  The RHS affine tangent minorizes
                        # (1+slope_new^2)^(3/2) for every finite accepted vertical displacement.
                        base=(1+slope*slope)**1.5;der=3*slope*np.sqrt(1+slope*slope)
                        for sg in (-1.,1.):
                            add('section',sg*tau*bend/base-1,(sg*tau*db-der*ds)/base)
            summaries.append(entry)
    for row in rows:
        for mark in row['curvatures']:
            if mark['piece']!=1:continue
            key=(mark['material_time'],mark['material_phi'])
            if key not in named:
                principal(np.asarray(mark['raw_six']),six_columns(port,*key)[:,0,::3]);named.add(key)
    pairs=sphere_operands(port,rows,UP,tau)
    area_factor=float(job['minimum_area_factor'])
    for p in pairs:
        if not p['movable_pair']:continue
        # Measured source normal is aligned with the area vector. For a scalar
        # vertical step both the unnormalized area and its chord product are affine.
        a=area_factor if p['movable_source'] else 1.
        for sg in (-1.,1.):
            add('ball',sg*p['b']-a,sg*p['jb']-a*p['jl'])
    scales={k:max(1.,max((v for v,d in rows),default=0.)) for k,rows in book.items()}
    shape_marks.sort(key=lambda m:-m[0])
    certs=[dict(label=label,tau_section=float(tau*peak),
                exact=exact_directions(Y,1/Fraction.from_float(float(tau)),job['exact_depth']))
           for peak,label,Y,_ in shape_marks[:job['rational_points']]]
    report=[];axes=[]
    for weights in job['profiles']:
        I=np.eye(DIM);LP=[];rhs=[]
        for wt,(name,cut) in zip(weights,book.items(),strict=True):
            for val,d in cut:
                LP.append(np.r_[wt*d/scales[name],-1.,np.zeros(DIM)]);rhs.append(-wt*val/scales[name])
        for p in pairs:
            if not p['movable_pair']:continue
            for d,limit in ((-(p['w']@p['jw']),1.-area_factor),(-p['jl'],1.-area_factor)):
                LP.append(np.r_[d,0.,np.zeros(DIM)]);rhs.append(limit)
        Z=np.zeros((DIM,1));LP=np.vstack([*LP,np.c_[I,Z,-I],np.c_[-I,Z,-I]])
        b=np.r_[rhs,np.zeros(2*DIM)];trust=job['vertical_trust']
        objective=np.r_[np.zeros(DIM),1.,np.full(DIM,job['absolute_weight'])]
        x0=port.height.ravel();ceiling=job['absolute_shape_box']
        bounds=[(max(-trust,-ceiling-v),min(trust,ceiling-v)) for v in x0]+[(0.,None)]+[(0.,trust)]*DIM
        res=linprog(objective,A_ub=LP,b_ub=b,bounds=bounds,method='highs')
        detail=dict(weights=weights,status=int(res.status),message=res.message)
        if res.success:
            d=res.x[:DIM];detail['peak_slack']=float(res.x[DIM])
            if np.any(abs(d)>1.e-10):
                if not any(np.array_equal(d,np.asarray(r['d'])) for r in axes):axes.append(dict(weights=weights,d=d.tolist()))
        report.append(detail)
    return dict(axes=axes,selected=summaries,profiles=report,exact_registered_sections=certs,
                rows={k:len(v) for k,v in book.items()},scales=scales)
