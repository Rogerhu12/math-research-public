"""True normal finite-step seeds and curvature constraints on the complete fixed-material Cartesian model."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import QhullError
from r935_ordered_ball_and_reference_diameter_convex_cuts import Contacts
from r935_postregistered_shell_and_clamped_spatial_jets import AXES,column,perturb
from r935_true_point_polar_correction_and_full_step_gram_bounds import dot


def normal_seeds(grids,active,origins):
    index={l:i for i,l in enumerate(active)};variants=[]
    count=len(origins)
    for pattern in range(min(2**count,16)):
        d=np.zeros(len(active));true=[]
        for k,point in enumerate(origins):
            y,p=point['y'],point['p']
            found=next(((G,int(j[0])) for G in grids if len(j:=np.flatnonzero((G.y==y)&(G.p==p)))),None)
            if found is None:raise ValueError('unknown actual point-polar source')
            G,i=found;B=G.B[i];ev,V=np.linalg.eigh(B@B.T)
            if ev[0]<=0:raise ArithmeticError('degenerate current point tangent')
            scale=np.sqrt(ev);T=(V.T@B)/scale[:,None];N=np.cross(*T)
            sign=1. if pattern&(1<<k) else -1.
            h=float(np.sqrt(max(0.,1.-ev[0])))
            frame=T.copy();frame[0]=min(scale[0],1.)*T[0]+sign*h*N
            D=G.L[i]@V@frame-G.actual[i]
            tag=('patch',y,p,point['width_y'],point['width_p'])
            for u,kind in enumerate(('y','a')):
                for j,axis in enumerate(AXES):d[index[(*tag,kind,axis)]]=D[u,j]
            true.append(dict(minimum=float(ev[0]),normal_increment=sign*h))
        variants.append((d,true))
    return variants


def change(U,v):return np.einsum('nijk,k->nij',U,v,optimize=True)
def sup_rows(B,A,P):
    # The residual between the new Gram and the affine lower matrix is (P-A)(P-A)^T.
    anchor=B+A;R=P-A;mix=dot(anchor,R)
    return dot(B+P,B+P),dot(anchor,anchor)+mix+mix.swapaxes(1,2)


def eval_gram(B,A,P):
    high,low=sup_rows(B,A,P);u,e=np.linalg.eigh(high);l,f=np.linalg.eigh(low)
    return u[:,1]-1.,1.-l[:,0],e[:,:,1],f[:,:,0],float(np.max(abs(u-1.))),low


def geometry_tables(S,grids):
    fields=np.concatenate([S.orbit(g.y.reshape(g.shape),g.p.reshape(g.shape),0.)['six'].reshape(-1,6,3)
                           for g in grids])
    T=fields[:,1:3];H=fields[:,3:];g=dot(T,T)
    # H has symmetric pair order 00,01,11. This connection is fixed for this entire step.
    gamma=np.linalg.solve(g,T@H.swapaxes(1,2)).swapaxes(1,2)
    return T,H,gamma,np.concatenate([np.linalg.inv(v.L) for v in grids])


def normalized(H,l):
    h=np.stack((H[:,0],H[:,1],H[:,1],H[:,2]),axis=1).reshape(-1,2,2,3)
    return np.einsum('nai,nijk,nbj->nabk',l,h,l,optimize=True)


def angles_all(R,lower,K,n):
    # A safe angular envelope uses |q(s)-q(s_i)| <= 2 sin(pi/(2n)) (|B|+|C|).
    # The elementary 2x2 lower form gets its own envelope in the same doubled angle.
    a=(R[:,0,0]+R[:,1,1])/2;b=(R[:,0,0]-R[:,1,1])/2;c=R[:,0,1]
    x=(lower[:,0,0]+lower[:,1,1])/2;y=(lower[:,0,0]-lower[:,1,1])/2;z=lower[:,0,1]
    scores=np.full(len(a),-np.inf);which=np.zeros(len(a))
    for s in 2*np.pi*np.arange(n)/n:
        cos=np.cos(s);sin=np.sin(s)
        v=np.linalg.norm(a+b*cos+c*sin,axis=1)-K*(x+y*cos+z*sin)
        take=v>scores;which[take]=s;scores[take]=v[take]
    margin=2*np.sin(np.pi/(2*n))*(np.linalg.norm(b,axis=1)+np.linalg.norm(c,axis=1)+K*np.hypot(y,z))
    return scores,which,scores+margin


def orientation(R,lower,K,index,s0):
    # On a shortlist isolate all real stationary candidates of
    # |a+b cos s+c sin s|^2 - K^2(x+y cos s+z sin s)^2.
    best=np.asarray(s0,float).copy()
    values=np.full(len(index),-np.inf)
    for j,i in enumerate(index):
        if np.linalg.eigvalsh(lower[i])[0]<=0:continue
        a=(R[i,0,0]+R[i,1,1])/2;b=(R[i,0,0]-R[i,1,1])/2;c=R[i,0,1]
        x=K*(lower[i,0,0]+lower[i,1,1])/2;y=K*(lower[i,0,0]-lower[i,1,1])/2;z=K*lower[i,0,1]
        hc=2*(a@b-x*y);hs=2*(a@c-x*z)
        hcc=(b@b-c@c-y*y+z*z)/2;hss=b@c-y*z
        coeff=np.array([-hs+2*hss,-2*hc+8*hcc,-12*hss,-2*hc-8*hcc,hs+2*hss])
        roots=np.roots(np.trim_zeros(coeff,'f')) if np.any(coeff) else []
        angles=[s0[j],0.,np.pi]+[2*np.arctan(r.real) for r in roots if abs(r.imag)<=1e-7*max(1.,abs(r.real))]
        for s in angles:
            h=np.cos(s);k=np.sin(s)
            v=np.linalg.norm(a+b*h+c*k)-(x+y*h+z*k)
            if v>values[j]:best[j]=s;values[j]=v
    return best


def geometry_cuts(G,active,widths,B0,U,v,low,T,H,gamma,L,K,nangle,batch):
    y=np.concatenate([g.y for g in G]);p=np.concatenate([g.p for g in G])
    Z=perturb(active,widths*v,y,p)
    R=normalized(H+Z[:,3:]-gamma@(T+Z[:,1:3]),L)
    score,at,upper=angles_all(R,low,K,nangle)
    ids=np.flatnonzero(upper>1e-10)
    if not len(ids):return [],[],float(upper.max()),float(score.max())
    if len(ids)>batch:
        ids=ids[np.argpartition(upper[ids],-batch)[-batch:]]
    roots=orientation(R,low,K,ids,at[ids])
    e=np.column_stack((np.cos(roots/2),np.sin(roots/2)))
    Z0=np.einsum('ni,nijk,nj->nk',e,R[ids],e,optimize=True)
    norm=np.linalg.norm(Z0,axis=1);unit=Z0/np.maximum(norm[:,None],1.e-300)
    val=norm-K*np.einsum('ni,nij,nj->n',e,low[ids],e)
    use=val>1e-10
    if not np.any(use):return [],[],float(upper.max()),float(score.max())
    ids,e,unit,val=ids[use],e[use],unit[use],val[use]
    direction=np.einsum('ni,nij->nj',e,L[ids]);s,t=direction.T
    sq=np.column_stack((s*s,2*s*t,t*t))
    con=np.einsum('ni,nij->nj',sq,gamma[ids])
    A=[]
    for l,w in zip(active,widths,strict=True):
        z=column(l,y[ids],p[ids])
        h=np.einsum('ni,nij->nj',sq,z[:,3:])-np.einsum('ni,nij->nj',con,z[:,1:3])
        A.append(w*np.einsum('ni,ni->n',unit,h))
    A=np.stack(A,axis=1)
    linear=2*np.einsum('nb,ni,nibk->nk',np.einsum('ni,nib->nb',e,B0[ids]),e,U[ids],optimize=True)
    A-=K*linear
    return [np.column_stack((A,np.zeros(len(ids))))],[A@v-val],float(upper.max()),float(score.max())


def actual_added_candidates(S,grids,active,widths,B,U,origins,seed_bounds,lev,stop):
    T,H,gamma,L=geometry_tables(S,grids)
    # Compare every measured phase to both its own task radius and the current curvature.
    phases=[p for item in seed_bounds for p in item['phases']]
    K=max(1./max(p['radius'] for p in phases),max(p['curvature_radius_product']/p['radius'] for p in phases))*(1.+1e-7)
    warped=U*widths[None,None,None,:];n=len(widths)
    compressive=any(p['parent_relative_spectrum'][0]<1.-1e-12 for p in origins)
    seeds=normal_seeds(grids,active,origins) if compressive else []
    seeds.append((np.zeros(n),[dict(kind='current actual surface without a finite normal anchor')]))
    ranked=[]
    for d,wit in seeds:
        x=d/max(1.,float(np.max(abs(d)/widths)));v=x/widths;P=change(warped,v)
        actual=eval_gram(B,P,P)[4]
        ranked.append((actual,x,wit))
    ranked.sort(key=lambda a:a[0])
    unique=[];seen=set()
    for item in ranked:
        sig=item[1].tobytes()
        if sig not in seen:unique.append(item);seen.add(sig)
    ranked=unique
    options=[(x,'physical-normal-polar') for _,x,_ in ranked]
    reports=[]
    for _,seed,wit in ranked[:lev.get('normal_centers',2)]:
        v=seed/widths;A0=change(warped,v);anchor=B+A0
        try:contacts=Contacts(S,grids,active,widths,seed,seed_bounds,lev['contact_rows'])
        except (ValueError,ArithmeticError,QhullError,np.linalg.LinAlgError) as e:
            reports.append(dict(seed=wit,unresolved_contact_anchor=str(e)));continue
        rows=[];rhs=[];local=[];lower=0.
        for it in range(lev['cut_iterations']):
            P=change(warped,v);upp,low,up,down,actual,Mlow=eval_gram(B,A0,P)
            geo,gb,geo_upper,sampled=geometry_cuts(grids,active,widths,anchor,warped,v,
                                      Mlow,T,H,gamma,L,K,lev.get('curvature_angles',24),lev['cuts_per_sign'])
            rows.extend(geo);rhs.extend(gb)
            try:ball,ball_rhs,ball_status=contacts.cuts(v)
            except (ValueError,ArithmeticError,QhullError,np.linalg.LinAlgError) as e:
                local.append(dict(iteration=it,unresolved_contact_query=str(e)));break
            if ball:
                rows.append(np.stack(ball));rhs.append(np.asarray(ball_rhs))
            local.append(dict(iteration=it,relaxation=lower,gram_majorant=float(max(upp.max(),low.max())),
                              true_gram=actual,curvature_violation_sampled=sampled,
                              curvature_violation_angular_envelope=geo_upper,curvature_limit=K,
                              true_ordered_ball_separation=ball_status))
            options.append((v.copy()*widths,'normal-center-and-curvature-cuts'))
            for sc,e,D,sign in ((upp,up,B+P,1.),(low,down,anchor,-1.)):
                ids=np.argpartition(sc,-min(len(sc),lev['cuts_per_sign']))[-min(len(sc),lev['cuts_per_sign']):]
                vt=np.einsum('ni,nij->nj',e[ids],D[ids])
                grad=2*sign*np.einsum('nj,ni,nijk->nk',vt,e[ids],warped[ids],optimize=True)
                rows.append(np.column_stack((grad,-np.ones(len(ids)))));rhs.append(grad@v-sc[ids])
            if stop():break
            res=linprog(np.r_[np.zeros(n),1.],A_ub=np.concatenate(rows),b_ub=np.concatenate(rhs),
                        bounds=[(-1.,1.)]*n+[(0.,None)],method='highs')
            if not res.success:
                local.append(dict(status=res.message));break
            v=res.x[:-1];lower=float(res.x[-1])
        reports.append(dict(seed=wit,history=local))
        if stop():break
    return options,reports

