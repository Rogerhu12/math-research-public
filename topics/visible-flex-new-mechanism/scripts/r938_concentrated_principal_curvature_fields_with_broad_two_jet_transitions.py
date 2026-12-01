"""Principal curvature corrections without changing the position or tangent at the selected centers."""
import numpy as np
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import chart,prod,compose
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
from r938_real_local_spatial_jets_at_the_three_extrema_of_the_translating_sphere import insert
from r938_two_jet_neighborhood_and_full_space_corrections_on_the_retained_translating_time_field import spatial_at,weights

def choose(mesh,old,times,donor,count):
    phase_rows=donor['selected']+donor['independent']
    by=sorted(phase_rows,key=lambda r:r['curvature'][0],reverse=True)
    candidates=[(r['time'],tuple(r['curvature'][1])) for r in by]
    for t in times:
        mesh.select(t);c=spatial_at(times,old,t)
        row,_=mesh.sample(np.stack((c,np.zeros_like(c))),1.,donor['radius'])
        candidates.append((float(t),tuple(row['curvature'][1])))
    ids={tuple(k):i for i,k in enumerate(mesh.labels)}
    found=[];sites=[]
    for phase,lab in candidates:
        if phase==0. or lab not in ids:continue
        i=ids[lab];p=mesh.material[i,0]
        if any(np.linalg.norm(p-b)<.014 and abs(phase-t)<.125 for t,b in sites):continue
        mesh.select(phase);c=spatial_at(times,old,phase)
        row,packet=mesh.sample(np.stack((c,np.zeros_like(c))),1.,donor['radius'])
        Y,n,G,_,E,axes,k=packet[:7];C=mesh.material[i,1:3]
        for j in range(2):
            b=G[i]@axes[i,:,j]
            a=C.T@np.linalg.solve(C@C.T,b)
            found.append(dict(label=lab,phase=float(phase),principal_index=j,covector=a.tolist(),
                old_normal=n[i].tolist(),old_curvature=float(k[i,j]),old_metric_eigenvalues=E[i].tolist(),
                covector_lift_error=float(np.linalg.norm(C@a-b)),center=p.tolist()))
        sites.append((float(phase),p.copy()))
        if len(sites)>=count:break
    return found

def columns(material,records):
    result=[]
    for r in records:
        d=material.copy();d[:,0]-=r['center']
        a=np.asarray(r['covector'])
        for eps,radius in ((.0007,.058),(.0022,.102)):
            coord=d@a
            phase=coord[:,0]/eps
            h=np.hypot(1.,phase)
            # Stable formula avoids subtracting nearly equal values at the center.
            val=coord[:,0]**2/(h+1.)
            core=compose(coord,val,coord[:,0]/h,1./h**3)
            sq=sum(prod(t,t) for t in np.moveaxis(d,2,0))/radius**2
            gap=np.maximum(0.,1.-sq[:,0])
            cutoff=compose(sq,gap**3,-3*gap**2,6*gap)
            result.append(2000.*prod(core,cutoff))
    return np.stack(result,axis=2)

def extend(mesh,records):
    start=mesh.nvar
    extra=columns(mesh.material,records)
    mesh.extra=np.concatenate((mesh.extra,extra),axis=2)
    mesh.nvar=mesh.old_n+mesh.extra.shape[2]
    mesh.new_cartesian_indices=np.r_[mesh.new_cartesian_indices,np.arange(start,mesh.nvar)]
    mesh.phase=None;mesh.cache=None;mesh.packets={};mesh.reg_key=None
    return start

def complete_contacts(meshes,donor,records):
    # Rebuild the companion once after installing identical physical functions.
    union=set()
    for m in meshes:
        m.attach_contacts()
        for t in m.short.tables:union.update(t.labels)
    if not union:return 0
    comp=FourMobile(2,union,donor['original_centers'],donor['new_centers'],donor['peak_centers'],[],independent=False)
    insert(comp,donor['local_cartesian_centers'],donor['local_cartesian_radius'])
    extend(comp,records)
    comp.choose(donor['material_clock_strength']);comp.choose_section(donor['spatial_section_amplitude'])
    if any(comp.nvar!=m.nvar for m in meshes):raise ValueError('direction set differs on the integrated segments')
    for m in meshes:m.short.attach(comp)
    return len(union)

def remove_center_bend(mesh,ts,q,time,records,offset,radius,trust,scale):
    w=weights(ts,time).copy();w[0]=0.
    mass=w@w
    if mass<1.e-10:raise ValueError('no moving time coefficients')
    mesh.select(time);now=spatial_at(ts,q,time)
    _,packet=mesh.sample(np.stack((now,np.zeros_like(now))),1.,radius)
    Y,N,G,_,E,axes,K=packet[:7]
    index={tuple(v):i for i,v in enumerate(mesh.labels)}
    choices=[(abs(r['phase']-time),j,r) for j,r in enumerate(records) if tuple(r['label']) in index]
    distance=min(r[0] for r in choices);rows=[]
    for dt,j,r in choices:
        if dt>distance+.09:continue
        i=index[tuple(r['label'])]
        rows.append((r['label'],i))
    sites=sorted({i for _,i in rows},key=lambda i:-max(abs(K[i])))
    # At all selected true points fit the two genuine curvature derivatives.
    # A fixed spatial normal vector enters separately at each retained material site.
    current=np.array([offset+2*j+scale for _,j,_ in choices])
    if not len(current):raise ValueError('no available new principal directions')
    data=[];target=[]
    for i in sites:
        T=Y[i,1:3];dual=np.linalg.solve(G[i],T)
        gamma=Y[i,3:]@dual.T
        cov=mesh.b[i,3:][:,current]-gamma@mesh.b[i,1:3][:,current]
        B=mesh.b[i,1:3][:,current]
        for j in range(2):
            v=axes[i,:,j];k=K[i,j]
            vv=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);a=vv@cov
            D=a[:,None]*N[i]-2*k*(v@B)[:,None]*(v@T)
            data.append(D.ravel());target.append(np.clip(k,-.88/radius,.88/radius)-k)
    A=np.asarray(data);b=np.asarray(target)
    # The control normalization 2000 is included in the physical Cartesian columns above.
    reg=max(.01,.002*np.linalg.norm(A,ord=2))
    x=np.linalg.solve(A.T@A+reg**2*np.eye(A.shape[1]),A.T@b).reshape(-1,3)
    x/=max(1.,np.linalg.norm(x,axis=1).max()/trust)
    dz=np.zeros_like(q)
    for k,w0 in enumerate(w):dz[k,current]=w0*x/mass
    return dz,dict(selected_time=float(time),material_sites=[mesh.label(i) for i in sites],scale=int(scale),
        principal_curvatures=K[sites].tolist(),metric_eigenvalues=E[sites].tolist(),width=int(len(current)),
        unscaled_linear_target=np.asarray(target).tolist(),regularization=float(reg))

def transition_labels(rows,offset):
    """Probe genuine narrow curvature cores and their wider compact return on the material face."""
    centers=[]
    for row in sorted(rows,key=lambda v:v['curvature'][0],reverse=True):
        lab=tuple(row['curvature'][1])
        if lab not in centers:centers.append(lab)
        if len(centers)==3:break
    result=set()
    for axis,sign,x,y in centers:
        C=chart([(axis,sign,x,y)])[0,1:3]
        for j in range(6):
            ang=(j+offset)*np.pi/3
            d=np.array((np.cos(ang),np.sin(ang)))
            den=np.linalg.norm(d@C)
            if not den>0:continue
            for width in (.0007,.0022,.006,.028,.057,.076,.101):
                a,b=np.array((x,y))+width*d/den
                if max(abs(a),abs(b))<1:result.add((axis,sign,float(a),float(b)))
    return result
