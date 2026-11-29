"""Registered bridge, all six fields, original designated cuts and full-shell rows."""
import numpy as np
from r885_complete_named_scientific_operands import raw,aid,sha
from r888_admissible_path_lengths_and_all_world_columns import paths
from r892_three_component_latitude_metric import gram,average,score
from r894_corrected_capacity_charts_and_complete_world import Chart,charts_bound,preimage,solve_two
from r894_physical_capacity_and_current_angular_density import Space,energy_and_curl
from r894_doubly_marked_capacity_fields_and_real_paths import scalar
from r896_actual_moving_bridge_cells_and_free_capacity import fit
from r896_entire_closed_shell_contacts_and_stationary_return import return_samples,frozen_rows
from r896_complete_coaxial_world_and_two_ended_spatial_columns import WIDTH,OUTER,HALF,RIM,TOP,TAU

class FixedChartDomainError(ValueError):
    """The perturbed finite coordinate map failed its original full-domain test."""

def representation(book,world,params,lev,fixed=None):
    sp,sol=fit(book,world,params,lev);key=[world.tag(params),lev]
    widths=lev['widths'];blends=lev['blends']
    if fixed is None:
        tests=[]
        for w in widths:
            tests.append(book.unit('rectangular_Bernstein_and_angular_corrected_determinants',[key,w],
                       lambda:charts_bound(sp,sol,w,lev['guard_angles'],lev['guard_subrad'],blends)))
        options=[(t,-w,w) for w,row in zip(widths,tests,strict=True)
                 for t,b in zip(blends,row['determinant_lower'],strict=True) if b>lev['floor']]
        if not options:raise ValueError('no globally positive finite working registration')
        blend,unused,w=max(options)
    else:
        w,blend=fixed
        locked=book.unit('fixed_pair_perturbed_rectangular_determinant',[key,w,blend],
                    lambda:charts_bound(sp,sol,w,lev['guard_angles'],lev['guard_subrad'],[blend]))
        lower=float(locked['determinant_lower'][0])
        if not lower>lev['floor']:
            raise FixedChartDomainError(f'fixed registration determinant lower {lower} <= {lev["floor"]}')
    witness=book.unit('rectangular_Bernstein_and_angular_unrepaired_determinant',key,
                      lambda:charts_bound(sp,sol,widths[0],lev['guard_angles'],lev['guard_subrad'],[1.],True))
    return sp,sol,Chart(sp,sol,w,blend),float(witness['determinant_lower'][0])

def field(book,world,params,lev,chart,u,phi):
    u,phi=np.broadcast_arrays(u,phi)
    key=[world.tag(params),lev,chart.width,chart.blend,aid(chart.c),aid(u),aid(phi)]
    v,a,c,err=book.unit('full_chart_inverse_and_its_six_jets',key,lambda:preimage(chart,u,phi))
    f=world.read(book,params,v,a)['six']
    def compose():
        ez=np.zeros(v.shape);r=solve_two(c[1],c[2],np.stack((1+ez,ez),axis=-1))
        s=solve_two(c[1],c[2],np.stack((ez,1+ez),axis=-1))
        def diff(z):return f[...,1,:]*z[...,0,None]+f[...,2,:]*z[...,1,None]
        def quad(z,x,y):
            return (z[0]*(x[...,0]*y[...,0])[...,None]+
                    z[1]*(x[...,0]*y[...,1]+x[...,1]*y[...,0])[...,None]+
                    z[2]*(x[...,1]*y[...,1])[...,None])
        def second(x,y):
            move=solve_two(c[1],c[2],-quad(c[3:],x,y))
            return diff(move)+quad([f[...,k,:] for k in (3,4,5)],x,y)
        m=np.stack((f[...,0,:],diff(r),diff(s),second(r,r),second(r,s),second(s,s)),axis=-2)
        observed=energy_and_curl(f,chart.sp.parts(v,a,chart.c),chart.B)
        return dict(six=m,raw_material_u=v,raw_material_phi=a,inversion_error=err,
                    unrepaired_capacity=observed,X=chart.sp.parts(v,a,chart.c,[(0,0)])[0])
    return book.unit('full_registered_six_and_coframe_at_same_material_point',key,compose)

def freeze_record(world,params,lev,chart,opt):
    L,q=params
    z=dict(parent=world.ident,labels=list(map(list,L)),q=q.tolist(),level=lev,width=chart.width,
           blend=chart.blend,capacity_chart_coefficients=chart.c.tolist(),B=chart.B,
           rule='equally weighted theta_j=2*pi*j/N',N=opt['donors'])
    z['identity']=sha(raw(z));return z

def donor(book,world,params,lev,chart,x,opt,frozen):
    if frozen is not None:
        if (sha(raw({k:v for k,v in frozen.items() if k!='identity'}))!=frozen['identity']
                or frozen['parent']!=world.ident or frozen['N']!=opt['donors']):
            raise ValueError('frozen full capacity donor was changed')
        params=(list(map(tuple,frozen['labels'])),np.asarray(frozen['q']))
        lev=frozen['level'];sp=Space(lev['basis'],lev['band'])
        chart=Chart(sp,dict(c=np.asarray(frozen['capacity_chart_coefficients']),B=frozen['B']),
                    frozen['width'],frozen['blend'])
    p=2*np.pi*np.arange(opt['donors'])/opt['donors']
    U,T=np.meshgrid(x,p,indexing='ij');F=field(book,world,params,lev,chart,U,T)['six']
    return book.unit('complete_one_capacity_world_angular_tensor_on_every_radius',
               [world.tag(params),lev,chart.width,chart.blend,aid(chart.c),aid(x),aid(p)],
               lambda:average(gram(np.moveaxis(F,-2,1)),np.ones(len(p))))

def true_shape_cuts(book,world,params,lev,chart,opt,frozen,n):
    co=world.coordinates(book,params,lev,n,True)
    u,p=co['U'],co['phi'];a,b=np.moveaxis(chart.parts(u,p)[0],-1,0)
    rr=field(book,world,params,lev,chart,a,b);x,ix=np.unique(a,return_inverse=True)
    block=opt['donor_block']
    ds=[donor(book,world,params,lev,chart,x[i:i+block],opt,frozen) for i in range(0,len(x),block)]
    M=np.concatenate(ds)[ix.ravel()]
    tag=[world.tag(params),lev,chart.width,chart.blend,aid(chart.c),n,None if frozen is None else frozen['identity']]
    def obs():
        f=rr['six'];z=score(gram(np.moveaxis(f,-2,1)).reshape(-1,1,3),M)
        z['rows']=z['rows'].reshape(a.shape+(3,))
        diffphi=rr['raw_material_phi']-p
        z.update(indexed_moving_u=u,raw_theta=co['raw_theta'],true_physical_cuts=co['physical'],
                 all_six=f,capacity_radius=a,actual_material_phi=b,
                 inverse_debit=float(max(np.max(abs(u-rr['raw_material_u'])),np.max(abs(np.arctan2(np.sin(diffphi),np.cos(diffphi)))))))
        return z
    return book.unit('three_metric_rows_at_each_named_moving_and_fixed_cut',tag,obs)

def read(book,world,params,lev,sp,sol,C,guard,x,phi,opt,frozen,npath):
    fine=npath==opt['independent_paths']
    key=[world.tag(params),lev,C.width,C.blend,aid(C.c),aid(x),aid(phi),
         None if frozen is None else frozen['identity']]
    X,P=np.meshgrid(x,phi,indexing='ij')
    f=field(book,world,params,lev,C,X,P);six=np.moveaxis(f['six'],-2,1)
    target=donor(book,world,params,lev,C,x,opt,frozen)
    metric=book.unit('all_three_rows_on_complete_bridge',key,lambda:score(gram(six),target))
    cut=true_shape_cuts(book,world,params,lev,C,opt,frozen,opt['ind_cut_angles'] if fine else opt['work_cut_angles'])
    sc=scalar(book,world,params,lev,sp,sol,guard,x,phi)
    fixed=return_samples(book,phi,opt['return_independent'] if fine else opt['return_work'])
    th,om=[np.stack(v) for v in zip(*[paths(float(t),npath) for t in x],strict=True)]
    path=field(book,world,params,lev,C,np.broadcast_to(x[:,None],th.shape),th)['six']
    # A full family of additional paths uses the *raw* physical height
    # knots, one actual curve per material azimuth.  Include every moving
    # time-cell boundary; use Simpson per cell, not a chord through a corner.
    co=world.coordinates(book,params,lev,len(phi),True)
    edges=co['changes'];mid=(edges[:-1]+edges[1:])*.5
    v=np.sort(np.vstack((edges,mid)),axis=0)
    az=np.broadcast_to(np.arange(len(phi))*2*np.pi/len(phi),v.shape)
    from r896_complete_coaxial_world_and_two_ended_spatial_columns import material_angle_map
    rg=material_angle_map(v,az)[0]
    term=world.new_world(params)
    # Keeping the raw ray fixed requires the full registered angular rate.
    # The world here evaluates the same immersion in raw theta directly.
    ray=book.unit('all_original_physical_meridians_at_their_moving_cuts',[world.tag(params),aid(v),aid(az)],
                  lambda:term.sample(v,az,raw_angle=True))
    midwaist=.5*(world.clock.left+world.clock.right)/WIDTH
    y,p=np.meshgrid([midwaist],phi,indexing='ij')
    waist=book.unit('actual_separating_curve_after_the_spatial_variation',[world.tag(params),aid(phi)],
                  lambda:term.sample(y,p,raw_angle=True))
    def path_rows():
        speed=np.linalg.norm(path[...,1,:]+om[...,None]*path[...,2,:],axis=-1)
        L=np.trapezoid(speed,x,axis=0)
        rr=np.linalg.norm(ray['six'][...,1,:],axis=-1)
        Lr=np.sum(np.diff(edges,axis=0)*(rr[::2][:-1]+4*rr[1::2]+rr[::2][1:])/6,axis=0)
        w=waist['six'][0,:,0,:];R=np.linalg.norm(w[:,:2]-[.21,0.],axis=-1)
        gate=1.328-2*np.hypot(.21,R.max())
        # Far intrinsic length compares to the nearest centered cut from
        # each entrance point. The smallest Euclidean distance is radial.
        p0=six[0,0];dist=np.hypot(OUTER-np.linalg.norm(p0[:,:2],axis=-1),HALF+WIDTH-p0[:,2])
        far=float(dist.max());all_lengths=np.r_[L,Lr]
        # Registered isotropic radial target may include a nonzero cross term.
        # The relevant common distance to a boundary is the infimum over all
        # angular end marks, so any actual length furnishes an upper bound.
        return dict(registered=L,raw=Lr,all_speeds=speed,raw_speeds=rr,raw_material_marks=rg,
                    signed=1-all_lengths/max(1.e-12,far),far_sampled=far,waist_outer=float(R.max()),
                    horizontal_path_bound_from_sampled_radius=float(max(0.,gate)),
                    to_disk_with_sampled_separator=float(np.hypot(max(0.,gate)+OUTER-RIM,TOP-HALF)),
                    sampled_only=True)
    pathval=book.unit('coaxial_cut_and_disk_true_admissible_paths',key,path_rows)
    U,T=np.meshgrid([0.,1.],phi,indexing='ij');edgesix=world.read(book,params,U,T)['six']
    rim=book.unit('two_registered_hard_port_six_traces_and_phase_lift',key,
                lambda:dict(six_delta=f['six'][[0,-1]]-edgesix,twist=C.delta,
                   raw_period=sp.parts(U,T,sol['c'])[2][...,1].mean(axis=1)))
    return dict(six=six,m=metric,cut=cut,sc=sc,all_raw=f['unrepaired_capacity'],p=pathval,
                rims=rim,fixed=fixed,inv=f['inversion_error'])

def residual(row,g,mask,weights):
    R=row['all_raw'];M=row['m']['rows'];cut=row['cut']['rows'];p=row['p']['signed']
    use=p>0 if mask is None else mask
    geom=frozen_rows(row['six'],row['fixed'],g,row['cut'])
    wedge=R['wedge']/(1+R['V'])**2
    cof=R['coframe']/(1+np.linalg.norm(R['scaled_star_dX'],axis=-1))[...,None]
    def scaled(a):return np.ravel(a)/np.sqrt(a.size)
    return np.r_[scaled(M),weights['geometry']*scaled(geom),weights['paths']*scaled(p*use),
                 weights['cut']*scaled(cut),weights['coframe']*scaled(cof),weights['wedge']*scaled(wedge)],use

def summary(r,g):
    m=r['m'];p=r['p'];sc=r['sc']
    return dict(eta=m['eta'],actual_cut_eta=r['cut']['eta'],worst_eta=max(m['eta'],r['cut']['eta']),
          rms=m['rms'],peak=m['peak'],peak_three=m['peak_three'].tolist(),zero_modes=m['rows'].mean(axis=1).tolist(),
          raw_chart_coverage=sc['status'],raw_wedge=float(np.max(abs(sc['full']['wedge']))),
          fixed_hard_trace=float(np.max(abs(r['rims']['six_delta']))),actual_cut_seam=float(np.max(abs(g['cut_debits']))),
          geometry=g['max_violation'],minimum_registered_length=float(min(p['registered'])),
          minimum_raw_length=float(min(p['raw'])),far=p['far_sampled'],waist_radius=p['waist_outer'],
          all_paths_to_disk_estimate=p['to_disk_with_sampled_separator'],
          maximum_path_shortfall=float(max(0,max(p['signed']))),inverse=r['inv'])
