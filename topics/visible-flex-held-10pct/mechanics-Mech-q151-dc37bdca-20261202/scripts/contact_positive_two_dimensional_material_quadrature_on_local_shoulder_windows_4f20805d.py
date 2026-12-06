"""Replace full local shoulder rectangles by positive meridional and angular rules."""
from math import ceil, cos, floor, pi, sin, sqrt
import numpy as np


def active_sites_and_cells(sites,side,lo,hi,nt):
    """Select whole angular cells that can intersect the registered compact supports."""
    step=2*pi/nt
    touched={}
    for site in sites:
        q0=side*site['sigma0']
        if hi<=q0-site['sigma_bound'] or lo>=q0+site['sigma_bound']:
            continue
        a,b,c=[site[k] for k in ('g_sigma_sigma','g_sigma_u','g_u_u')]
        schur=c-b*b/a
        ratio=site['radius_mm']/(2*sqrt(schur))
        if not 0<ratio<1:raise ValueError('Invalid reference material metric')
        # min_s r^2(s,u) >= 2*(c-b^2/a)*(1-cos(u-u0)).
        span=2*np.arcsin(ratio)
        centre=site['u0']
        first=floor((centre-span)/step-.5)+1
        stop=ceil((centre+span)/step+.5)
        for j in range(first,stop):
            k=j%nt
            touched.setdefault(k,[]).append(site)
    return touched


def radial_cuts(touched,side,lo,hi,nt):
    edges=[lo,hi]
    step=2*pi/nt
    for j,sites in touched.items():
        for site in sites:
            a,b,c=[site[k] for k in ('g_sigma_sigma','g_sigma_u','g_u_u')]
            R=site['radius_mm']
            def insert(t):
                q=side*(site['sigma0']+t)
                if lo<q<hi:edges.append(q)
            t0=a*a/4
            t1=a*c-b*b-a*R*R/2
            t2=R**4/4-c*R**2
            tip=sqrt(-2*t2/(t1+sqrt(t1*t1-4*t0*t2)))
            insert(-tip);insert(tip)
            insert(-site['sigma_bound']);insert(site['sigma_bound'])
            for edge in (j-.5,j+.5):
                u=edge*step-site['u0']
                cross=b*sin(u)
                constant=4*c*sin(u/2)**2-R**2
                disc=cross*cross-a*constant
                if disc<=0:continue
                w=sqrt(disc)
                insert((-cross-w)/a);insert((-cross+w)/a)
    # Coalesce only shared boundaries, retaining endpoints exactly.
    out=[lo]
    eps=16*np.finfo(float).eps*max(1.,abs(lo),abs(hi))
    for value in sorted(edges[1:]):
        if value-out[-1]>eps and hi-value>eps:out.append(value)
    out.append(hi)
    return out


def split_angles(touched,side,q,nt):
    from contact_H040_six_window_angular_panel_source_integrals_4f20805d import union_panels
    sites=[]
    for entries in touched.values():
        for site in entries:
            if site not in sites:sites.append(site)
    true=dict(union_panels(sites,side,q,nt))
    if not true.keys()<=touched.keys():raise ValueError('Compact support escaped its enclosing rectangle')
    step=2*pi/nt
    return [(k,true.get(k,[((k-.5)*step,(k+.5)*step)])) for k in sorted(touched)]


def integrate(directory,ctrl,rule,x,d,base,base_gradient,sites,guard):
    import json
    from pathlib import Path
    from contact_F15_30deg_fine_4f20805d import check,raw
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from amplitude_radial_equilibrium_4f20805d import gauss
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_H040_six_window_angular_panel_source_integrals_4f20805d import (
        positive_quadratures,row_integrals,direct_midpoint_check)
    stream=rule.stream
    nt=len(stream.u);nu=2*pi/nt
    check(stream.size==len(x)==ctrl.W.shape[0] and stream.foot.patches==sites and stream.en is None and
          np.array_equal(stream.u,np.arange(nt)*2*np.pi/nt),'Different registered shell or angular lattice')
    check((base['x_sha256'],base['d_sha256'],base['operator_identity'])==(raw(x),raw(d),ctrl.operator_identity) and
          base_gradient.shape==x.shape and len(sites)>0,'Different uniform material gradient')
    geom=stream.sp.geometry.data
    knots=np.asarray(geom['knots'])
    edges=list(knots)
    for q in (float(geom['lift_width']),.75*knots[-1]):
        if np.min(abs(knots-q))>16*np.finfo(float).eps*max(1.,abs(knots[-1])):edges.append(q)
    edges=np.sort(edges)
    order=stream.rule['order']
    qs,weights=gauss(edges,order)
    check(len(knots)==856 and [raw(qs),raw(weights)]==stream.rule['radial_node_and_weight_hashes']['shoulder'] and
          raw(edges)==stream.rule['axes']['shoulder']['edges_sha256'],'Different original source partition')
    groups=[]
    witnesses={}
    for side in (1,-1):
        material=[(i,k,float(u),float(w)) for i,(ch,n,us,ws) in enumerate(stream.schedule)
                  if ch=='shoulder' and side==n for k,(u,w) in enumerate(zip(us,ws,strict=True))]
        check(np.array_equal([r[2] for r in material],qs) and np.array_equal([r[3] for r in material],weights),
              'Different material stream and quadrature axes')
        for j,(lo,hi) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
            touched=active_sites_and_cells(sites,side,lo,hi,nt)
            if touched:groups.append((side,j,touched,material[j*order:(j+1)*order],lo,hi))
    check(len(groups)>0,'No shoulder span contains the registered material supports')
    ab={n:np.polynomial.legendre.leggauss(n) for n in (4,8)}
    energy=np.zeros((3,2));gradient=np.zeros((3,len(x)));counters=np.zeros(5,dtype=np.int64)
    folder=Path(directory)/rule.name
    folder.mkdir(parents=True,exist_ok=True)
    cursor=folder/'material_rectangles.npz'
    key=json.dumps(dict(x=raw(x),d=raw(d),model=ctrl.operator_identity,rule=stream.rule,sites=sites,
        H0=raw(ctrl.shell._reference),W=raw(ctrl.W),A=raw(ctrl.A),orders=[4,8],material_gradient=raw(base_gradient),
        base_energy=[base['membrane_J'],base['bending_J']]),sort_keys=True,separators=(',',':'))
    done=0
    if cursor.exists():
        with np.load(cursor,allow_pickle=False) as v:
            m=json.loads(v['metadata'].item())
            energy,gradient,counters=[v[k].copy() for k in ('energy','gradient','counters')]
        check(m['field']==key and [raw(a) for a in (energy,gradient,counters)]==m['payload'] and
              energy.shape==(3,2) and gradient.shape==(3,len(x)) and counters.shape==(5,) and np.isfinite(gradient).all()
              and np.isfinite(energy).all(),'Different retained meridional and angular source')
        done=m['done'];witnesses=m['witnesses']
        check(type(done) is int and 0<=done<=len(groups),'Invalid material span cursor')
    for ix in range(done,len(groups)):
        guard()
        side,j,touched,original,lo,hi=groups[ix]
        cells=np.array(sorted(touched))
        nodes=stream.u[cells]
        section=[(np.arange(len(cells)),np.full(len(cells),nu))]
        for tile,ring,q,w in original:
            e,g,ratio=row_integrals(stream,x,side,q,w,nodes,section)
            check(ratio>0 and np.isfinite(g).all(),'Invalid original material rectangle')
            energy[0]+=e[0];gradient[0]+=g[0]
            side_key=str(side)
            if side_key not in witnesses:
                witnesses[side_key]=direct_midpoint_check(stream,tile,ring,[(k,None) for k in cells],x,e[0],g[0])
        cuts=radial_cuts(touched,side,lo,hi,nt)
        for ri,n in enumerate((4,8),1):
            qvec,wvec=gauss(np.array(cuts),n)
            check(abs(wvec.sum()-(hi-lo))<2e-14 and np.all(wvec>0),'Incorrect meridional interval mass')
            for q,w in zip(qvec,wvec,strict=True):
                guard()
                panels=split_angles(touched,side,q,nt)
                us,groups_u=positive_quadratures(panels,stream.u,[ab[n]])
                ids,wu=groups_u[1]
                check(np.isclose(wu.sum()+(nt-len(cells))*nu,2*pi,rtol=3e-14,atol=3e-14),
                      'Incorrect angular mass including the unmodified complement')
                e,g,ratio=row_integrals(stream,x,side,q,w,us,[groups_u[1]])
                check(ratio>0 and np.isfinite(g).all() and np.isfinite(e).all(),'Invalid material shell evaluation')
                energy[ri]+=e[0];gradient[ri]+=g[0]
                counters[ri]+=len(ids)
        counters[0]+=order*len(cells);counters[3]+=len(cuts)-1;counters[4]+=len(cells)
        m=dict(field=key,done=ix+1,total=len(groups),payload=[raw(a) for a in (energy,gradient,counters)],
               witnesses=witnesses)
        tmp=cursor.with_suffix('.tmp')
        with tmp.open('wb') as f:
            np.savez(f,metadata=np.array(json.dumps(m,allow_nan=False)),energy=energy,gradient=gradient,counters=counters)
        tmp.replace(cursor)
    rows={}
    for ix,n in enumerate((4,8),1):
        e=1000*np.array([base['membrane_J'],base['bending_J']])+energy[ix]-energy[0]
        g=base_gradient+gradient[ix]-gradient[0]
        local=ShellRule(None,rule.name+'_rect'+str(n))
        local.bind_signed(x,float(e.sum()),g,dict(membrane_J=float(e[0]/1000),bending_J=float(e[1]/1000),shell_J=float(e.sum()/1000)))
        _,proj,obs=ctrl.read(local,x,d)
        check(obs['proper_pose'] and np.isfinite(proj).all() and np.allclose(base['finger_N'],obs['finger_N'],rtol=2e-11,atol=2e-12),
              'Different hand or constraint on the identical shell field')
        where=folder/('order_'+str(n));where.mkdir(exist_ok=True)
        arrays=preserve_arrays(where,dict(shell_gradient=g,projected_total=proj))
        rows[str(n)]=dict(actual=obs,allowed=ctrl.allowed(obs),arrays=arrays)
    return dict(orders=rows,meridional_spans=len(groups),original_rectangle_nodes=int(counters[0]),
                new_rectangle_nodes=counters[1:3].tolist(),distinct_subintervals=int(counters[3]),
                angular_cells_summed_over_spans=int(counters[4]),same_midpoint_witnesses=witnesses,
                projected_difference_inf=float(np.linalg.norm(ctrl.W.T@(gradient[2]-gradient[1]),ord=np.inf)))
