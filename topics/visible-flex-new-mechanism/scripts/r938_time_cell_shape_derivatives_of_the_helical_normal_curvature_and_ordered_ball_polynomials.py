"""Shape derivatives of whole-time-cell Bernstein coefficients on actual helical keyframes.

The chart labels and two tangent bases remain fixed during each physical trial.
The full ordered-contact observer separately treats coincident and short material arcs.
"""
from functools import lru_cache
from math import comb
import numpy as np
from scipy.sparse.linalg import lsmr
from r938_all_fraction_metric_minors_and_ordered_short_chords_of_the_moving_keyframes import physical_jets
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time

def polar_area_gradient(u,v,test,b):
    return b[1,:,None]*np.cross(v,test)+b[2,:,None]*np.cross(test,u)

def polynomial(y,b,row,tau,jac):
    kind,idx,other,direction=row
    z=y[idx];U,V=z[1:3];C=np.cross(U,V);area=C@C
    if jac:
        B=b[idx]
        area_j=2*polar_area_gradient(U,V,C,B)
    if kind=='ball':
        d=y[other,0]-z[0]
        rr=d@d;zeta=C@d
        value=rr*rr*area-4*tau*tau*zeta*zeta
        if jac:
            delta=b[other,0]-B[0]
            dz=polar_area_gradient(U,V,d,B)+delta[:,None]*C
            slope=2*rr*area*(2*delta[:,None]*d)+rr*rr*area_j-8*tau*tau*zeta*dz
        return value,rr*rr*area,slope if jac else None
    if kind=='curvature':
        a,c=direction
    else:
        (a,c),target=direction
    T=a*U+c*V;E=T@T
    if jac:
        ET=2*(a*B[1]+c*B[2])[:,None]*T
    if kind=='curvature':
        H=a*a*z[3]+2*a*c*z[4]+c*c*z[5]
        k=C@H;value=E*E*area-tau*tau*k*k
        if jac:
            BJ=a*a*B[3]+2*a*c*B[4]+c*c*B[5]
            dk=polar_area_gradient(U,V,H,B)+BJ[:,None]*C
            slope=2*E*area*ET+E*E*area_j-2*tau*tau*k*dk
        return value,E*E*area,slope if jac else None
    if kind=='lower_metric':
        return E-.80*target,1.,ET if jac else None
    return 1.20*target-E,1.,-ET if jac else None

def constraint_panels(mesh,q,nodes,node,tau,columns,active):
    panels=[];metadata=[]
    for cell in range(max(0,min(active)-1),min(len(nodes)-1,max(active)+1)):
        left,right=nodes[cell:cell+2]
        a=physical_jets(mesh,left,q[cell]);b=physical_jets(mesh,right,q[cell+1])
        for lo,hi in ((0.,.5),(.5,1.)):
            hc=(lo+hi)/2
            tm=interval_time(left,right,hc);mesh.select(tm)
            x=(1.-hc)*q[cell]+hc*q[cell+1]
            observation,p=mesh.sample(np.stack((x,np.zeros_like(x))),1.,tau)
            Y=p[0];where={tuple(key):i for i,key in enumerate(mesh.labels)}
            i,j=(where[tuple(key)] for key in observation['balls'][1:3])
            pairs=[('curvature',where[tuple(observation['curvature'][1])],None),
                   ('lower_metric',where[tuple(observation['minimum'][0])],None),
                   ('upper_metric',where[tuple(observation['gram_peak'][0])],None)]
            regular_chord=np.linalg.norm(Y[j,0]-Y[i,0])>1.e-6
            if regular_chord:pairs.extend([('ball',i,j),('ball',j,i)])
            picked=sorted(set(index for _,i,j in pairs for index in (i,j) if index is not None))
            local={v:i for i,v in enumerate(picked)}
            B=mesh.b[picked][:,:,columns]
            rows=[]
            for kind,i,j in pairs:
                if kind=='curvature':
                    # In each projective chart the sign polynomial has degree four in z.
                    # Both charts together contain every nonzero real tangent direction.
                    T=Y[i,1:3];W=np.linalg.inv(np.linalg.cholesky(T@T.T))
                    rows.extend([('curvature_patch',local[i],None,W),('curvature_patch',local[i],None,W[::-1])])
                elif kind=='ball':
                    rows.append((kind,local[i],local[j],None))
                else:
                    W=mesh.W[i]
                    rows.extend([(kind,local[i],None,W),(kind,local[i],None,W[::-1])])
            # The denominator is fixed throughout the trial, including its all-fraction check.
            mid=(1.-hc)*a[picked]+hc*b[picked]
            scale=np.array([np.linalg.norm(np.cross(*mid[row[1],1:3]))**2 if row[0]=='curvature_patch'
                            else polynomial(mid,B,row,tau,False)[1] if row[0]=='ball' else 1. for row in rows])
            if not np.all(np.isfinite(scale)) or np.any(scale<=0):
                raise ArithmeticError('zero or nonfinite midpoint scale in a marked space-time row')
            panels.append((cell,lo,hi,a[picked],b[picked],B,rows,scale))
            metadata.append(dict(geometric_cell=[float(left),float(right)],fraction=[lo,hi],
                curvature=observation['curvature'][1],ball=observation['balls'][1:3],
                ball_polynomial_used=bool(regular_chord),lower_metric=observation['minimum'][0],
                upper_metric=observation['gram_peak'][0]))
    return panels,metadata

@lru_cache(maxsize=1)
def interpolation():
    rules=[]
    for degree in (8,4,2):
        unit=.5*(1.-np.cos(np.pi*np.arange(degree+1)/degree))
        coll=np.array([[comb(degree,k)*h**k*(1.-h)**(degree-k) for k in range(degree+1)] for h in unit])
        rules.extend([unit,np.linalg.inv(coll)])
    return tuple(rules)

def coefficients(panels,active,columns,tau,delta=None):
    # These are the Bernstein coefficients of the degree-at-most-eight polynomials,
    # and degree four in each projective tangent parameter, computed in binary64.
    # Exact dyadic tests retained in the independent observer
    # apply to their own selected labels and signs.
    unit,inverse,zu4,zi4,zu2,zi2=interpolation();all_values=[];all_slopes=[];keys=[]
    for cell,lo,hi,A,Z,B,rows,scale in panels:
        if delta is not None:
            A=A+np.einsum('mjc,cd->mjd',B,delta[cell,columns],optimize=True)
            Z=Z+np.einsum('mjc,cd->mjd',B,delta[cell+1,columns],optimize=True)
        for row,den in zip(rows,scale,strict=True):
            kind,idx,_,frame=row
            if kind=='curvature_patch':
                tests=[('curvature',idx,None,frame[0]+(2*u-1)*frame[1]) for u in zu4]
                zinverse=zi4
            elif kind in ('lower_metric','upper_metric'):
                tests=[(kind,idx,None,(frame[0]+(2*u-1)*frame[1],1.+(2*u-1)**2)) for u in zu2]
                zinverse=zi2
            else:tests=[row]
            vals=[];slopes=[]
            for u in unit:
                h=lo+(hi-lo)*u;Y=(1.-h)*A+h*Z
                weights=np.array([(1.-h if k==cell else h if k==cell+1 else 0.) for k in active])
                one=[];grad=[]
                for test in tests:
                    value,_,slope=polynomial(Y,B,test,tau,delta is None)
                    one.append(value/den)
                    if delta is None:grad.append((weights[:,None,None]*slope[None]/den).ravel())
                vals.append(one)
                if delta is None:slopes.append(grad)
            coeff=inverse@np.array(vals)
            if len(tests)>1:coeff=coeff@zinverse.T
            all_values.extend(coeff.ravel())
            if delta is None:
                J=np.einsum('ij,jzn->izn',inverse,np.array(slopes),optimize=True)
                if len(tests)>1:J=np.einsum('ab,ibn->ian',zinverse,J,optimize=True)
                all_slopes.extend(J.reshape(-1,J.shape[-1]))
            keys.extend([kind]*coeff.size)
    return np.array(all_values),np.asarray(all_slopes),keys

def prepare(meshes,q,nodes,k,tau,trust,reg,sweep):
    base=meshes[0].old_spatial_count
    broad=np.roll(np.arange(base),-(13*k+7*sweep))[:22]
    columns=np.r_[broad,np.arange(base,meshes[0].parent_n)]
    active=np.array([j for j in (k-1,k) if j>0],dtype=int)
    panels=[];metadata=[];extra=[];aim=[]
    for mesh in meshes:
        p,meta=constraint_panels(mesh,q,nodes,k,tau,columns,active)
        panels.extend(p);metadata.extend(meta)
        if k==len(nodes)-1:
            mesh.select(1.)
            r,packet=mesh.sample(np.stack((q[k],np.zeros_like(q[k]))),1.,tau)
            record=r['shortening_record'];i,j=record['indices']
            d=packet[0][j,0]-packet[0][i,0];norm=np.linalg.norm(d)
            if norm>0:
                g=np.zeros((len(active),len(columns),3))
                g[-1]=-(mesh.b[j,0,columns]-mesh.b[i,0,columns])[:,None]*d/norm
                extra.append(9*g.ravel());aim.append(9*max(0.,.5802-record['observed']))
    v,J,keys=coefficients(panels,active,columns,tau)
    use=np.flatnonzero(v<.08)
    if not len(use) and not extra:raise ValueError('none of the actual cell rows calls for an update')
    names=np.array(keys)
    selected=np.unique(np.concatenate([ids[np.argsort(v[ids])[:quota]] for name,quota in (
        ('curvature_patch',115),('lower_metric',45),('upper_metric',45),('ball',75))
        for ids in [use[names[use]==name]]]))
    X=J[selected];target=np.minimum(1.5,np.maximum(0.,.08-v[selected]))
    if extra:X=np.vstack((X,np.stack(extra)));target=np.r_[target,aim]
    rowscale=1./np.maximum(1.,np.linalg.norm(X,axis=1)*trust*2.)
    X=X*rowscale[:,None];target=target*rowscale
    # The row-space solve avoids explicitly constructing a large spatial normal matrix.
    direction=lsmr(X,target,damp=max(.005,reg),atol=1e-7,btol=1e-7,maxiter=110)[0]
    increment=direction.reshape(len(active),len(columns),3)
    increment/=max(1.,np.linalg.norm(increment,axis=2).max()/trust)
    dz=np.zeros_like(q)
    for a,change in zip(active,increment,strict=True):dz[a,columns]=change
    summary=dict(nodes=active.tolist(),columns=columns.tolist(),finite_cell_count=len(panels),time_degree=8,real_projective_tangent_charts=2,curvature_direction_degree=4,metric_direction_degree=2,
        selected_negative_and_nearby_rows=len(selected),worst_by_type={t:float(v[np.array(keys)==t].min()) for t in sorted(set(keys))},
        endpoint_chord_rows=len(extra),observations=metadata)
    if sweep==0:
        derivative=J@increment.ravel()
        checks=[]
        for h in (2.e-4,1.e-4):
            plus=coefficients(panels,active,columns,tau,h*dz)[0]
            minus=coefficients(panels,active,columns,tau,-h*dz)[0]
            computed=(plus-minus)/(2*h)
            checks.append(dict(h=h,absolute=float(np.max(abs(computed-derivative))),
                relative_to_largest=float(np.max(abs(computed-derivative))/max(1.e-10,np.max(abs(derivative))))))
        summary['actual_two_central_directional_differences']=checks
    return dz,summary,(panels,active,columns,tau,v)

def reassess(context,q,trial):
    panels,active,columns,tau,before=context;delta=trial-q
    outside=delta.copy()
    for node in active:outside[node,columns]=0.
    if np.any(outside):
        # Trial clipping must never move an unmodeled column without reevaluation.
        raise ValueError('trial changed a column outside the cell polynomial model')
    after,_,_=coefficients(panels,active,columns,tau,delta)
    result=lambda a:float(np.max(np.minimum(6.,np.maximum(0.,.08-a)))+
                          np.mean(np.minimum(6.,np.maximum(0.,.08-a))))
    return dict(previous=result(before),trial=result(after),minimum_previous=float(before.min()),
                minimum_trial=float(after.min()),rows=len(before),floating_point=True)
