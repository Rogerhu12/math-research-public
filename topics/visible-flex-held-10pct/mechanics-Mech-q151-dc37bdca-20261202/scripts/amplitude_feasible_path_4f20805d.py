"""Check a piecewise Cartesian path from the prescribed F90 to signed H150 h=.6 sections."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np

from q151_ritz import L,R,NU,dot,forms


PARENT='fa0a95e4e175de96e00964c071820d20b799863f'
PATH_SHA='ab95159ca683954b7db0d643d254d1884c1af6d3e3cca6c89668ccf0a37418d9'
PHASE='results/runs/46709564962/phase-fine/phase_summary_n512_g4.json'


def norm(v):
    return np.sqrt(np.maximum(dot(v,v),0.))


def quadratic_roots(a,b,c):
    """Return two clipped critical points; missing/duplicate roots may coincide with endpoints."""
    disc=b*b-4*a*c
    q=-.5*(b+np.copysign(np.sqrt(np.maximum(disc,0.)),b))
    with np.errstate(divide='ignore',invalid='ignore'):
        r=np.where(a!=0,q/a,np.where(b!=0,-c/b,0.))
        s=np.where((a!=0)&(q!=0),c/q,0.)
    r=np.clip(np.where((a==0)|(disc>=0),r,0.),0.,1.)
    s=np.clip(np.where(disc>=0,s,0.),0.,1.)
    return np.minimum(r,s),np.maximum(r,s)


def geometry_minima(pos,dpos,N0,N1,N2,sign):
    """Minimize the area quartic and sampled radial projection cubic throughout t in [0,1]."""
    w1,w2,w3,w4=2*dot(N0,N1),dot(N1,N1)+2*dot(N0,N2),2*dot(N1,N2),dot(N2,N2)
    a,b=quadratic_roots(12*w4,6*w3,2*w2)
    zero=np.zeros_like(w1)
    one=np.ones_like(w1)
    def area(t):
        return norm(N0+t[...,None]*(N1+t[...,None]*N2))**2
    def derivative(t):
        return w1+t*(2*w2+t*(3*w3+4*t*w4))
    amin=np.minimum(area(zero),area(one))
    for lo,hi in ((zero,a),(a,b),(b,one)):
        amin=np.minimum(amin,np.minimum(area(lo),area(hi)))
        hit=(hi>lo)&(derivative(lo)<0)&(derivative(hi)>0)
        if np.any(hit):
            lower,upper=lo[hit],hi[hit]
            A,B,C,D=w1[hit],2*w2[hit],3*w3[hit],4*w4[hit]
            for _ in range(45):
                m=(lower+upper)/2
                negative=A+m*(B+m*(C+m*D))<0
                lower=np.where(negative,m,lower)
                upper=np.where(negative,upper,m)
            m=((lower+upper)/2)[:,None]
            amin[hit]=np.minimum(amin[hit],norm(N0[hit]+m*(N1[hit]+m*N2[hit]))**2)
    c0=sign*dot(pos,N0)
    c1=sign*(dot(pos,N1)+dot(dpos,N0))
    c2=sign*(dot(pos,N2)+dot(dpos,N1))
    c3=sign*dot(dpos,N2)
    a,b=quadratic_roots(3*c3,2*c2,c1)
    def radial(t):
        return c0+t*(c1+t*(c2+t*c3))
    return amin,np.minimum.reduce((c0,radial(one),radial(a),radial(b)))


def strain_norm(v):
    return np.sqrt(v[0]**2+2*v[1]**2+v[2]**2)


def vector_tensor_norm(v):
    return np.sqrt(dot(v[0],v[0])+2*dot(v[1],v[1])+dot(v[2],v[2]))


def inner(a,b):
    return (1-NU)*(a[0]*b[0]+2*a[1]*b[1]+a[2]*b[2])+NU*(a[0]+a[2])*(b[0]+b[2])


class Frame:
    def __init__(self,view,shell,w):
        self.v=view
        y=view.field.grid.y0
        _,b,_,j=forms(y)
        ai=(view.a[2]/j**2,-view.a[1]/j**2,view.a[0]/j**2)
        gp=ai[0][...,None]*y[1]+ai[1][...,None]*y[2]
        gu=ai[1][...,None]*y[1]+ai[2][...,None]*y[2]
        self.gamma=[(dot(gp,z),dot(gu,z)) for z in y[3:]]
        self.b=np.asarray(view.components(b))
        self.weight=j*w
        self.cm,self.cb=shell.Cm,shell.Cb

    def field(self,y):
        _,p,q,*rr=y
        z=[v-a[...,None]*p-b[...,None]*q for v,(a,b) in zip(rr,self.gamma)]
        v=self.v
        t=[x[...,None] for x in (v.t11,v.t21,v.t22)]
        # Covariant second derivatives remove in-plane Christoffel terms.
        # Their contraction with the deformed normal equals n.X_ij exactly.
        cov=np.array([t[0]**2*z[0]+2*t[0]*t[1]*z[1]+t[1]**2*z[2],
                      t[2]*(t[0]*z[1]+t[1]*z[2]),t[2]**2*z[2]])
        return y[0],t[0]*p+t[1]*q,t[2]*q,cov

    def segment(self,left,right,ts,sign):
        pos,p,q,Z=left
        dpos,dp,dq,dZ=[b-a for a,b in zip(left,right)]
        N0=np.cross(p,q)
        N1=np.cross(dp,q)+np.cross(p,dq)
        N2=np.cross(dp,dq)
        amin,radial=geometry_minima(pos,dpos,N0,N1,N2,sign)
        # N here is the cross product in the orthonormal reference frame,
        # hence sqrt(amin) is the minimum current/reference area ratio.
        lower=np.sqrt(amin)-8e-14*(norm(N0)+norm(N1)+norm(N2))
        if np.any(lower<=0):
            raise ValueError('Degenerate spatial sample on the connecting segment')
        first=np.maximum(norm(N1),norm(N1+2*N2))/lower
        second=2*norm(N2)/lower+3*first**2
        zmax=np.maximum(vector_tensor_norm(Z),vector_tensor_norm(Z+dZ))
        dz=vector_tensor_norm(dZ)
        k1=first*zmax+dz
        k2=second*zmax+2*first*dz
        d2e=np.array([dot(dp,dp),dot(dp,dq),dot(dq,dq)])
        e2=strain_norm(d2e)
        variation=np.zeros((len(ts),4))
        end=[]
        for i,t in enumerate(ts):
            P,Q,V=p+t*dp,q+t*dq,Z+t*dZ
            N=N0+t*(N1+t*N2)
            jac=norm(N)
            n=N/jac[...,None]
            dN=N1+2*t*N2
            dn=(dN-dot(n,dN)[...,None]*n)/jac[...,None]
            e=np.array([(dot(P,P)-1)/2,dot(P,Q)/2,(dot(Q,Q)-1)/2])
            de=np.array([dot(P,dp),(dot(dp,Q)+dot(P,dq))/2,dot(Q,dq)])
            k=np.array([dot(n,v) for v in V])-self.b
            dk=np.array([dot(dn,v)+dot(n,dv) for v,dv in zip(V,dZ)])
            w=self.weight/1000
            variation[i]=[(self.cm*w*inner(e,e)).sum(),(self.cb*w*inner(k,k)).sum(),
                          (2*self.cm*w*inner(e,de)).sum(),(2*self.cb*w*inner(k,dk)).sum()]
            if i in (0,len(ts)-1):
                end.append([strain_norm(e),strain_norm(de),strain_norm(k)])
        emax=np.maximum(end[0][0],end[1][0])+e2/8
        demax=np.maximum(end[0][1],end[1][1])
        kmax=np.maximum(end[0][2],end[1][2])+k2/8
        bound=2*(1+NU)*(self.cm*(demax**2+emax*e2)+self.cb*(k1**2+kmax*k2))
        return variation,float((self.weight*bound).sum()/1000),amin,radial


def reduced(values,L,n):
    full=values.shape[1]-1
    vals=values[:,::full//n]
    E=vals[:,:,:2].sum(axis=2)
    dE=vals[:,:,2:].sum(axis=2)
    dt=1/n
    # A Lipschitz derivative controls unobserved maxima of the finite
    # quadrature sum between adjacent t nodes. This is not a spatial bound.
    gmax=(dE[:,:-1]+dE[:,1:]+L[:,None]*dt)/2
    gmin=(dE[:,:-1]+dE[:,1:]-L[:,None]*dt)/2
    endpoints=np.maximum(E[:,:-1],E[:,1:])
    ub=endpoints+np.where((gmax<=0)|(gmin>=0),0.,L[:,None]*dt**2/8)
    flat=E.ravel()
    rise=flat-np.minimum.accumulate(flat)
    j=int(np.argmax(rise))
    k=int(np.argmin(flat[:j+1]))
    simpson=dt/3*(dE[:,0]+dE[:,-1]+4*dE[:,1:-1:2].sum(axis=1)+2*dE[:,2:-1:2].sum(axis=1))
    defect=abs(simpson-(E[:,-1]-E[:,0]))
    return dict(subdivisions=n,starting_F90_J=float(E[0,0]),sampled_max_J=float(E.max()),
        upper_max_on_quadrature_J=float(ub.max()),sampled_rise_above_start_J=float(E.max()-E[0,0]),
        upper_rise_above_start_J=float(max(0.,ub.max()-E[0,0])),
        intervals_certified_nonincreasing_on_quadrature=int(np.sum(gmax<=0)),
        interval_count=int(gmax.size),max_simpson_de_dt_defect_J=float(defect.max()),
        sampled_largest_trough_to_later_peak_J=float(rise[j]),sampled_trough=[k//(n+1),(k%(n+1))/n],
        sampled_later_peak=[j//(n+1),(j%(n+1))/n],
        segment_summary=[dict(segment=i,E_start_J=float(y[0]),E_end_J=float(y[-1]),
             max_upper_J=float(ub[i].max()),dE_dt_min_sample_J=float(dE[i].min()),
             dE_dt_max_sample_J=float(dE[i].max()),dE_dt_upper_J=float(gmax[i].max()),
             derivative_integral_defect_J=float(defect[i])) for i,y in enumerate(E)])


def level(shell,geom,xs,level,ts,out):
    from amplitude_grid_correct_4f20805d import sha
    from amplitude_native_quadrature import NativeQuadrature
    from contact_readback_4f20805d import Sample,quadrature

    nr,nt,order=level
    rule=NativeQuadrature(geom,order,nt) if order else None
    u=2*np.pi*np.arange(nt)/nt
    sums=np.zeros((len(xs),len(ts),4))
    L2=np.zeros(len(xs))
    minratio=np.full(len(xs),np.inf)
    minrad=np.full(len(xs),np.inf)
    jetdiff=np.zeros(6)
    jetscale=np.zeros(6)
    files=[]
    for chart,extent in [('shoulder',L),('cap',R)]:
        n=nr if chart=='shoulder' else max(2,round(nr*R/L))
        for side in (1,-1):
            if rule:
                q,w,u,wu=rule.integration(chart,side)
            else:
                q,w,_=quadrature(extent,n,4)
                wu=np.full(nt,2*np.pi/nt)
            block=max(1,1536//nt)
            for start in range(0,len(q),block):
                sl=slice(start,start+block)
                view=Sample(shell,chart,side,q[sl],u)
                F=np.array(geom.jets(chart,q[sl],u,alpha=np.pi/2,side=side))*shell.scale*150/geom.height
                fitted=view.field.jets(shell.phase_seed(90))
                jetdiff=np.maximum(jetdiff,np.max(abs(F-fitted),axis=(1,2,3)))
                jetscale=np.maximum(jetscale,np.max(abs(F),axis=(1,2,3)))
                frame=Frame(view,shell,w[sl,None]*wu[None,:])
                left=frame.field(F)
                areas=[]
                for i,x in enumerate(xs):
                    right=frame.field(view.field.jets(x))
                    v,lip,amin,rad=frame.segment(left,right,ts,-side if chart=='shoulder' else side)
                    sums[i]+=v
                    L2[i]+=lip
                    minratio[i]=min(minratio[i],np.sqrt(amin.min()))
                    minrad[i]=min(minrad[i],rad.min())
                    areas.append(amin*view.jac**2)
                    left=right
                file=out/f'min-area-{nr}-{nt}-{order}-{chart}-{side}-{start}.npz'
                np.savez_compressed(file,q=q[sl],u=u,min_cross_squared=np.asarray(areas))
                files.append(dict(path=file.name,sha256=sha(file),first_radial_index=start))
    result=dict(grid=list(level),t=ts.tolist(),segment_samples=sums.tolist(),absolute_d2E_dt2_bound_J=L2.tolist(),
                column_order=['membrane_J','bending_J','d_membrane_dt_J','d_bending_dt_J'],
                area_min_squared_npz=files,min_area_ratio_per_segment=minratio.tolist(),
                min_sampled_outward_radial_projection_mm_per_segment=minrad.tolist(),
                maximum_F90_minus_saved_phase_seed_jet_abs=jetdiff.tolist(),
                maximum_F90_minus_saved_phase_seed_jet_relative=(jetdiff/np.maximum(jetscale,1)).tolist(),
                source_span_rule=rule.metadata() if rule else None)
    result['temporal']=[reduced(sums,L2,(len(ts)-1)//2),reduced(sums,L2,len(ts)-1)]
    return result


def source_fields(a,tmp):
    from amplitude_grid_correct_4f20805d import DEFAULT_SOURCE,archive_source,sha
    from amplitude_paths_4f20805d import PathSolver,provenance
    from free_paths_readback_4f20805d import choose_root,verified_rows
    from free_shell_4f20805d import FreeShell
    from q151_geometry import Q151Geometry

    req=SimpleNamespace(base=a.base,archive=a.archive,source=DEFAULT_SOURCE,kind='amplitude')
    path,receipt_path,official=archive_source(req,tmp)
    doc=json.loads(path.read_bytes())
    if sha(path)!=PATH_SHA or official['source_sha']!=PARENT or doc['provenance']['source_revision']!=PARENT:
        raise ValueError('Wrong signed H150 h=.6 parent')
    src=provenance(a.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','amplitude_grid_correct_4f20805d.py',
                       'free_paths_readback_4f20805d.py','contact_readback_4f20805d.py','amplitude_native_quadrature.py',
                       'amplitude_free_spline.py','phase_mechanics.py'))
    parent=doc['provenance']
    signed=[parent['input_sha256'],parent['script_sha256'],parent['parameter_sha256'],parent['settings'],parent['numpy']]
    if hashlib.sha256(json.dumps(signed,sort_keys=True).encode()).hexdigest()!=doc['checkpoint_signature']:
        raise ValueError('Original trial-coordinate signature differs')
    if parent['input_sha256']!=src['input_sha256'] or any(
        src['script_sha256'][k]!=parent['script_sha256'][k] for k in
        ('free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py')):
        raise ValueError('Physical shell or geometry changed')
    entries=verified_rows(path,choose_root(path.parent/'states',path,doc),doc,official)
    selected=[e for e in entries if e['degree']==90 and e['group']=='from-full']
    if [e['idx'] for e in selected]!=list(range(25)):
        raise ValueError('Expected all 25 consecutive signed alpha=90 sections from full amplitude')
    grid=[doc[k] for k in ('nr','nt','K','M')]
    if grid!=[48,128,17,5] or doc['size']!='H150' or doc['h_mm']!=.6:
        raise ValueError('Unexpected original shell')
    s=FreeShell(a.cache,*grid,doc['h_mm'],scale=doc['scale'],angles=doc['raw_angles_deg'],grid_dir=a.grid_dir)
    if s.size!=doc['n_coeff'] or abs(s.natural_C-doc['C0_mm'])>1e-9:
        raise ValueError('Original Ritz basis or material ring differs')
    solver=PathSolver(s,SimpleNamespace(maxiter=0,stationarity=doc['stationarity_gate']))
    off,rows,_,_,_,_,D,_=solver.control(90.,True)
    baseline_path=receipt_path.parent/'output'/(path.stem+'-readback.csv')
    if sha(baseline_path)!=official['outputs'][baseline_path.name]['sha256']:
        raise ValueError('Previously completed independent endpoint readback differs')
    with baseline_path.open(newline='') as f:
        baseline={v['x_sha256']:v for v in csv.DictReader(f)}
    fields,ids=[],[]
    geom=Q151Geometry.from_cache(a.cache)
    s._geom=geom
    true=np.empty_like(s.grid.y0)
    for chart in ('shoulder','cap'):
        for side in (1,-1):
            mask=(s.grid.side==side)&((s.grid.dq<0)==(chart=='shoulder'))
            true[:,mask]=np.asarray(geom.jets(chart,s.grid.q[mask],s.grid.u,alpha=np.pi/2,side=side))*s.scale*150/geom.height
    w=s.registration_weights
    disp=true[0]-s.grid.y0[0]
    frame=np.r_[(w[...,None]*disp).sum(axis=(0,1)),(w[...,None]*np.cross(s.registration_template,disp)).sum(axis=(0,1))]
    covariance=np.einsum('ruc,rud,ru->cd',s.registration_template,true[0],w)
    proper=np.linalg.eigvalsh((covariance+covariance.T)/2)[0]
    u=s.grid.u
    radius=true[0,s.rings,:,0]*np.cos(u)+true[0,s.rings,:,1]*np.sin(u)
    cs=-2*np.array([np.mean(radius*f(2*u)) for f in (np.cos,np.sin)])
    if max(abs(frame))>1e-8 or proper<=0 or max(abs(cs-[s.natural_C,0.]))>1e-8:
        raise ValueError('True prescribed F90 misses the original gauge or full material control')
    for e,t in zip(selected,s.natural_C*np.linspace(1,0,25)):
        with np.load(e['path'],allow_pickle=False) as z:
            x=z['x']
        row=e['row']
        energy,g=s.energy_gradient(x)
        h=s.strains(x)
        C,S=off+rows@x
        err=max(abs(C-t),abs(S),abs(row['target_mm']-t))
        station=float(abs(D.T@g).max())
        if (max(abs(s.gauge@x))>1e-8 or h['registration_min_eigen_mm2']<=0 or err>1e-8 or
            station>doc['stationarity_gate'] or abs(energy/1000-row['total_J'])>1e-10):
            raise ValueError('Original frame, W, harmonic control, or archived endpoint energy failed to replay')
        fields.append(x)
        old=baseline[e['x_sha256']]
        ids.append(dict(ordinal=doc['states'].index(row),index=e['idx'],parent=e['parent'],
            signed_96x256_membrane_J=float(old['membrane_J']),signed_96x256_bending_J=float(old['bending_J']),
            x_sha256=e['x_sha256'],npz_sha256=e['npz_sha256'],C_mm=float(C),S_mm=float(S),target_mm=float(t),
            native_projected_inf=station,native_J=energy/1000,registration_min_eigen_mm2=h['registration_min_eigen_mm2']))
    ref=a.base/PHASE
    raw=ref.read_bytes()
    if (hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()!='ae895df2c88ed9887ab33d11ef279704cfa2880f' or
        sha(ref)!='12a629540698aae0c058220f24a614842cf926a8f05fb21e01b12b3be7e00071'):
        raise ValueError('Prescribed reference changed')
    model=json.loads(raw)['models']['q151']
    if model['energy_max_angle_deg']!=90:
        raise ValueError('Reference maximum is not the requested F90')
    meta=dict(source_revision=PARENT,source_archive=list(DEFAULT_SOURCE),source_document_sha256=sha(path),
              source_run_receipt_sha256=sha(receipt_path),source_signature=doc['checkpoint_signature'],states=ids,
              independent_endpoint_readback_sha256=sha(baseline_path),
              reference_file=PHASE,reference_sha256=sha(ref),source_F90_total_J=model['energy_max_J'],
              source_F90_bending_J=model['bending_max_J'],natural_C_mm=s.natural_C,phase_angles_deg=list(s.angles),
              true_F90_native_frame=frame.tolist(),true_F90_native_C_S_mm=cs.tolist(),
              true_F90_registration_min_eigen_mm2=float(proper),source_whitened_tangent_dimension=D.shape[1],
              source_ring_q=s.grid.q[s.rings].tolist(),reader_provenance=src)
    return s,geom,fields,meta


def metric(x,y,floor):
    x,y=np.asarray(x),np.asarray(y)
    d=abs(x-y)
    r=d/np.maximum(np.maximum(abs(x),abs(y)),floor)
    return dict(max_absolute=float(d.max()),max_relative=float(r.max()),floor=floor,
                failed_count=int(np.count_nonzero(r>.02)),passes=bool(np.all(r<=.02)))


def verdict(levels,reference):
    low,high=levels
    a,b=np.array(low['segment_samples']),np.array(high['segment_samples'])
    spatial={name:metric(a[:,:,i],b[:,:,i],1e-12) for i,name in enumerate(high['column_order'])}
    spatial['total_J']=metric(a[:,:,:2].sum(axis=2),b[:,:,:2].sum(axis=2),1e-12)
    spatial['d_total_dt_J']=metric(a[:,:,2:].sum(axis=2),b[:,:,2:].sum(axis=2),1e-12)
    spatial['min_area_ratio_per_segment']=metric(low['min_area_ratio_per_segment'],high['min_area_ratio_per_segment'],1e-10)
    spatial['max_upper_per_segment_J']=metric([v['max_upper_J'] for v in low['temporal'][-1]['segment_summary']],
        [v['max_upper_J'] for v in high['temporal'][-1]['segment_summary']],1e-12)
    def curve_metric(x,y):
        x,y=np.asarray(x),np.asarray(y)
        peak=max(float(abs(x).max()),float(abs(y).max()),1e-12)
        difference=float(abs(x-y).max())
        return dict(absolute_peak_scale_J=peak,max_absolute_difference_J=difference,
                    max_relative_to_curve_peak=difference/peak,passes=difference<=.02*peak)
    derivative_curve={name:curve_metric(a[:,:,j],b[:,:,j]) for j,name in enumerate(high['column_order']) if j>=2}
    derivative_curve['d_total_dt_J']=curve_metric(a[:,:,2:].sum(axis=2),b[:,:,2:].sum(axis=2))
    temporal=[]
    temporal_derivative_curve=[]
    identity=[]
    for lev in levels:
        left,right=lev['temporal']
        temporal.append({k:metric([s[k] for s in left['segment_summary']],
                                  [s[k] for s in right['segment_summary']],1e-12)
                         for k in ('max_upper_J','dE_dt_min_sample_J','dE_dt_max_sample_J')})
        temporal_derivative_curve.append(curve_metric(
            [[s[k] for s in left['segment_summary']] for k in ('dE_dt_min_sample_J','dE_dt_max_sample_J')],
            [[s[k] for s in right['segment_summary']] for k in ('dE_dt_min_sample_J','dE_dt_max_sample_J')]))
        samples=np.asarray(lev['segment_samples'])
        derivatives=samples[:,:,2:].sum(axis=2)
        ds=abs(np.diff(derivatives,axis=1))
        lip=np.asarray(lev['absolute_d2E_dt2_bound_J'])[:,None]/(len(lev['t'])-1)
        if np.any(ds>lip+1e-12):
            raise ValueError('Computed derivatives violate the interval curvature bound')
        for s,y in zip(right['segment_summary'],derivatives):
            scale=max(abs(y).max(),abs(s['E_end_J']-s['E_start_J']),1e-12)
            identity.append(float(s['derivative_integral_defect_J']/scale))
    asp=all(r['passes'] for r in spatial.values())
    at=all(r['passes'] for v in temporal for r in v.values()) and max(identity)<=.02
    raw=[v['temporal'][-1]['upper_max_on_quadrature_J'] for v in levels]
    start=[v['temporal'][-1]['starting_F90_J'] for v in levels]
    anchors=[metric(np.array(fo),np.array(reference),1e-12) for fo in start]
    roundoff=128*np.finfo(float).eps*max(reference,abs(max(raw)))
    sampled_star=all(min(lev['min_sampled_outward_radial_projection_mm_per_segment'])>0 for lev in levels)
    energy_spatial=all(spatial[k]['passes'] for k in ('membrane_J','bending_J','total_J',
                                     'min_area_ratio_per_segment','max_upper_per_segment_J'))
    energy_t=all(v['max_upper_J']['passes'] for v in temporal) and max(identity)<=.02
    derivative_peak=all(v['passes'] for v in [*derivative_curve.values(),*temporal_derivative_curve])
    raw_pass=bool(energy_spatial and energy_t and sampled_star and all(q['passes'] for q in anchors) and max(raw)<=reference+roundoff)
    own_pass=bool(all(u<=f+roundoff for u,f in zip(raw,start)))
    return dict(sampled_strictly_positive_radial_projection_on_both_levels=sampled_star,
                spatial=spatial,temporal=temporal,maximum_normalized_integrated_derivative_defect=max(identity),
                raw_upper_excess_over_accepted_F90_J=[float(v-reference) for v in raw],
                upper_rise_relative_to_same_grid_F90_J=[v['temporal'][-1]['upper_rise_above_start_J'] for v in levels],
                prescribed_start_comparison=anchors,roundoff_allowance_J=roundoff,
                adjacent_all_quantities_pointwise_spatial_2pct=asp,adjacent_all_quantities_pointwise_t_2pct=at,
                energy_and_continuous_t_envelope_spatial_2pct=energy_spatial,
                energy_and_continuous_t_envelope_temporal_2pct=energy_t,
                spatial_derivative_curve_peak_metrics=derivative_curve,
                temporal_derivative_extrema_curve_peak_metrics=temporal_derivative_curve,
                derivative_curves_peak_normalized_2pct=derivative_peak,
                primary_scope='Energy components, total, continuous-t energy ceiling, sampled regularity, integrated derivative consistency and F90 reference. Point-relative derivative convergence is reported separately.',
                raw_upper_at_or_below_reference_on_both_levels=bool(max(raw)<=reference+roundoff),
                feasible_path_reference_test_passed=raw_pass,
                reference_test_and_derivative_curve_peak_checks_pass=raw_pass and derivative_peak,
                no_rise_above_own_F90_on_both_finite_levels=own_pass,
                zero_rise_supported_on_both_finite_levels=raw_pass and own_pass,
                scope='Absolute time-derivative bound applies to each finite positive-weight quadrature sum. '
                      'Two spatial levels give numerical convergence evidence. The spatial sampling does not '
                      'certify continuum embedding, self-contact exclusion, or existence of a stationary branch.')



def self_test():
    """Exercise an interior area minimum and both variations on a manufactured chart."""
    N0=np.array([[[0.,-.3,-.4]]])
    N1=np.array([[[0.,0.,1.]]])
    zero=np.zeros_like(N0)
    area,_=geometry_minima(zero,zero,N0,N1,zero,1)
    if abs(float(area.item())-.09)>1e-13:
        raise ValueError('Interior minimum of the area polynomial failed')
    shape=(6,2,3,3)
    y=np.zeros(shape)
    y[1,...,0]=1
    y[2,...,1]=1
    y[3,...,2]=.2
    y[5,...,2]=-.1
    a,_,_,j=forms(y)
    view=SimpleNamespace(field=SimpleNamespace(grid=SimpleNamespace(y0=y)),a=a,jac=j,
                         t11=np.ones_like(j),t21=np.zeros_like(j),t22=np.ones_like(j),components=lambda v:v)
    frame=Frame(view,SimpleNamespace(Cm=10.,Cb=.2),np.ones_like(j))
    rng=np.random.default_rng(325144)
    x=y+.03*rng.normal(size=shape)
    z=x+.04*rng.normal(size=shape)
    ts=np.linspace(0,1,257)
    v,bound,area,_=frame.segment(frame.field(x),frame.field(z),ts,1)
    def direct(t):
        a1,b1,_,_=forms(x+t*(z-x))
        a0,b0,_,_=forms(y)
        e=(np.asarray(a1)-a0)/2
        k=np.asarray(b1)-b0
        return (10*inner(e,e)+.2*inner(k,k)).sum()/1000
    total=v[:,:2].sum(axis=1)
    derivative=v[:,2:].sum(axis=1)
    check=np.array([direct(t) for t in ts])
    eps=2e-5
    finite=np.array([(direct(t+eps)-direct(t-eps))/(2*eps) for t in ts])
    measured=abs(np.diff(derivative)).max()*(len(ts)-1)
    if (abs(check-total).max()>1e-12 or abs(finite-derivative).max()>1e-11 or
        measured>bound or area.min()<=0):
        raise ValueError('Energy, derivative, Hessian majorant or area test failed')
    return dict(manufactured_energy_max_error_J=float(abs(check-total).max()),
                manufactured_derivative_max_error_J=float(abs(finite-derivative).max()),
                sampled_second_derivative_max_J=float(measured),integrated_second_derivative_bound_J=bound,
                analytic_polynomial_minimum_area_squared=.09)


def main():
    from amplitude_grid_correct_4f20805d import save

    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--levels',default='48,128,0;96,256,0',help='Two nr,nt,source-span-order triples. 0 uses composite Gauss4.')
    p.add_argument('--t-intervals',type=int,default=16)
    a=p.parse_args()
    meshes=[tuple(map(int,item.split(','))) for item in a.levels.split(';')]
    if len(meshes)!=2 or any(len(v)!=3 or min(v[:2])<1 or v[2]<0 for v in meshes):
        p.error('Expected two valid spatial grids')
    if a.t_intervals<4 or a.t_intervals%4:
        p.error('Temporal nesting and Simpson rules require a positive multiple of four')
    if (meshes[0][2]>0 and meshes[1][2]>0 and meshes[1][2]<meshes[0][2]):
        p.error('Source-span orders must be refined')
    if meshes[0]==meshes[1] or meshes[1][1]<meshes[0][1] or (
        meshes[0][2]==0 and meshes[1][2]==0 and meshes[1][0]<meshes[0][0]):
        p.error('Expected distinct coarse and refined positive-weight integration axes')
    a.out.mkdir(parents=True,exist_ok=True)
    test=self_test()
    with tempfile.TemporaryDirectory(prefix='q151-4f20805d-feasible-path-') as tmp:
        shell,geom,xs,meta=source_fields(a,Path(tmp))
        answer=dict(schema='q151-H060-F90-feasible-path-4f20805d-v1',source=meta,manufactured_checks=test,
                    segment_zero='Exact original F90 to the archived full-C section',
                    segments_one_to_twenty_four='Consecutive from-full archived fixed-C states, C decreasing linearly',
                    levels=[],complete=False)
        for m in meshes:
            lev=level(shell,geom,xs,m,np.linspace(0,1,a.t_intervals+1),a.out)
            if m==(96,256,0):
                anchors=np.array([[v['signed_96x256_membrane_J'],v['signed_96x256_bending_J']] for v in meta['states']])
                actual=np.asarray(lev['segment_samples'])[:,-1,:2]
                delta=abs(anchors-actual)
                lev['replayed_previous_25_endpoint_components']=dict(max_absolute_J=float(delta.max()),
                    max_relative=float(np.max(delta/np.maximum(abs(anchors),1e-12))))
                if np.any(delta>1e-12+1e-8*abs(anchors)):
                    raise ValueError('Correct source endpoints but independent energy decomposition failed to replay')
            answer['levels'].append(lev)
            save(a.out/'feasible_path.json',answer)
        answer['comparison']=verdict(answer['levels'],meta['source_F90_total_J'])
        answer['complete']=True
        save(a.out/'feasible_path.json',answer)


if __name__=='__main__':
    main()
