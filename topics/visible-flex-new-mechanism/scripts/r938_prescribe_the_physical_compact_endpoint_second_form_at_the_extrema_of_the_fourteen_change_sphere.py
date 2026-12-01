"""Prescribe the second form of the actual registered compact endpoint with zero position and tangent change at selected centres."""
import numpy as np
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import curvature_product


def make_sites(motion, fourteen, tau, radii, count):
    # Keep the signed and absolute fixed/current curvature labels distinct, and
    # augment with actual normal contacts and the largest physical initial curvatures.
    labels = []
    for report in fourteen['measured_curvature_products_at_both_ends']:
        if report['physical_time'] == 0.:
            labels += [tuple(v['label']) for v in report['values'][:2]]
    for row in sorted((r for r in fourteen['observations'] if r['solver_geometric_time']==1.),
                      key=lambda x:-x['curvature'][0]):
        labels += [tuple(row['curvature'][1]), *map(tuple,row['balls'][1:3]),tuple(row['gram_peak'][0])]
    ids=list(dict.fromkeys(labels))
    M=chart(ids)
    native,_=motion.rechart(M,1.)
    Y=motion.field(motion.static(M),1.)
    radii=np.array(radii,dtype=float)
    points=[];sites=[];directions=[];data=[]
    for k,label in enumerate(ids):
        center=native[k,0]
        # Make all centre jets independent even at the largest trial radius.
        if any(np.linalg.norm((center-q)/radii)<=1.1 for q in points):
            continue
        T=Y[k,1:3]
        C=np.linalg.cholesky(T@T.T);L=np.linalg.inv(C)
        normal=np.cross(T[0],T[1]);normal/=np.linalg.norm(normal)
        b=Y[k,3:]@normal
        II=b[[0,1,1,2]].reshape(2,2)
        principal,frame=np.linalg.eigh(L@II@L.T)
        limit=.88/tau
        wanted=np.clip(principal,-limit,limit)
        if np.max(np.abs(wanted-principal))<1.e-6:
            continue
        delta=C@((frame*(wanted-principal))@frame.T)@C.T
        # The scalar basis uses normalized material coordinates (P-center)/r.
        # Its ambient quadratic Hessian pulls back by these actual registered
        # first derivatives; the zero value and gradient kill the connection term.
        tangent=native[k,1:3]/radii[None,:]
        right=np.linalg.pinv(tangent)
        H=right@delta@right.T
        coeff=np.zeros((10,3))
        for j,(i,l) in enumerate(((0,0),(0,1),(0,2),(1,1),(1,2),(2,2)),4):
            coeff[j]=(.5 if i==l else 1.)*H[i,l]*normal
        sites.append(dict(label=list(label),center=center.tolist(),radii=radii.tolist(),
                          source_geometric_time=1.,source='physical compact endpoint second-form change'))
        directions.append(coeff)
        points.append(center.copy())
        data.append(dict(label=list(label),old_principal=principal.tolist(),requested_principal=wanted.tolist(),
                         tangent_residual=float(np.max(np.abs(tangent@H@tangent.T-delta))),
                         old_K=float(np.prod(principal))))
        if len(sites)>=count:break
    if not sites:raise ArithmeticError('no regular measured compact source exceeded the proposed curvature cap')
    return sites,directions,data


def alternatives(motion,fourteen,tau,radii,scales,count):
    sites,co,observed=make_sites(motion,fourteen,tau,radii,count)
    all_sites=[];options=[]
    # A narrower physical material support has the same Hessian target at its
    # centre when its six quadratic coefficients are multiplied by scale squared.
    for scale in scales:
        start=len(all_sites)
        for z in sites:
            all_sites.append(dict(z,radii=(scale*np.asarray(z['radii'])).tolist()))
        options.append((start,scale*scale*np.asarray(co)))
    return all_sites,options,observed


def choose_metric(nets,motion,base,options,old_count,last,endpoint_bounds,tau):
    # Pick one actual position first. Its metric is frozen only after the search.
    # Retain the directed motion receipts while assessing local and other curvature.
    base_rows=[]
    for net in nets:
        _,pack,_=net.observe(1.)
        base_rows.append((np.max(abs(pack['k']))*tau,
                          np.max(abs(curvature_product(pack['Y'])))*tau**2))
    best=None;rows=[]
    for start,coeff in options:
        for factor in (1.,.625,.3125,.125):
            q=base.copy();a=10*(old_count+start);d=10*len(coeff)
            q[last,a:a+d]+=factor*coeff.reshape(-1,3)
            proof=endpoint_bounds(q)
            rec=dict(first_basis_index=a,factor=factor,endpoint_bounds=proof)
            if not proof['qualified']:
                rec['reason']='whole endpoint comparisons';rows.append(rec);continue
            motion.q=q;observed=[]
            try:
                for net in nets:
                    r,p,_=net.observe(1.)
                    observed.append((float(np.max(abs(p['k']))*tau),
                                     float(np.max(abs(curvature_product(p['Y'])))*tau**2),
                                     float(r['balls'][0])))
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                rec['reason']=str(exc);rows.append(rec);continue
            rec['physical_curvature_gauss_and_ordered_contacts']=observed
            # A single unchanged maximum elsewhere must not hide that a certified
            # branch now permits a finite, local change on a second material site.
            score=max(x[0] for x in observed)+.45*max(x[1] for x in observed)+.35*max(x[2] for x in observed)
            rec['score']=score;rows.append(rec)
            if best is None or score<best[0]-1.e-11:
                best=(score,q,proof)
    if best is None:
        motion.q=base
        return None,None,dict(received=base_rows,trials=rows,selected=False)
    motion.q=best[1]
    return best[1],best[2],dict(received=base_rows,trials=rows,selected=True,score=best[0])
