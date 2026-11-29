"""One realised source chart on both meshes, true capacity levels, fixed donor and complete closed-world observations."""
import numpy as np
from r885_complete_named_scientific_operands import raw,aid,sha
from r891_separator_fixed_material_world_and_paths import path_and_shape,separator_shape
from r891_separator_closed_shell_and_all_radius_budgets import geometry,frozen_scores
from r888_admissible_path_lengths_and_all_world_columns import paths
from r892_three_component_latitude_metric import gram,average,score
from r894_massive_boundary_response_and_true_shape_columns import MassiveResponse
from r894_physical_capacity_and_current_angular_density import Space,fit,energy_and_curl
from r894_corrected_capacity_charts_and_complete_world import Chart,Unrepaired,charts_bound,actual,preimage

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
    return book.unit('complete_hard_registered_world_and_free_modulus_raw_rows',
                     [world.tag(params),lev,chart.width,chart.blend,aid(u),aid(phi),aid(chart.c)],
                     lambda:actual(book,world,params,chart,u,phi))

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

def scalar(book,world,params,lev,sp,sol,guard,x,phi):
    U,T=np.meshgrid(x,phi,indexing='ij');rn=Unrepaired(sp,sol)
    key=[world.tag(params),lev,aid(x),aid(phi)]
    def labels():
        if guard<=lev['floor']:return dict(available=False,reason='finite raw rectangle determinant lower bound did not pass',lower=guard)
        try:
            v,a,c,err=preimage(rn,U,T)
            return dict(available=True,material_u=v,material_phi=a,parts=c,inv=err,lower=guard)
        except ValueError as error:return dict(available=False,reason=str(error),lower=guard)
    L=book.unit('same_unrepaired_capacitary_levels_and_all_current_angles',key,labels)
    if L['available']:
        F=world.read(book,params,L['material_u'],L['material_phi'])['six']
        def observe():
            d=energy_and_curl(F,L['parts'],sol['B'])
            if d['V'].min()<=0:raise ValueError('zero numerical capacity speed on its own certified finite chart')
            lg=-np.log(sol['B'])-.5*np.log(d['V'])
            return dict(status='same_capacity_circles',full=d,log_lambda=lg,
                        centered=lg-lg.mean(axis=1,keepdims=True),range=np.ptp(lg,axis=1),
                        angular_speed_at_inverse_labels=L['parts'][2][...,1],
                        conversion_and_roundoff_certified=False)
        return book.unit('capacity_circle_factor_range_centered_log_and_physical_wedge',key,observe)
    F=world.read(book,params,U,T)['six']
    def raw_observe():
        d=energy_and_curl(F,sp.parts(U,T,sol['c']),sol['B'])
        return dict(status='raw_material_wedge_only',reason=L['reason'],full=d)
    return book.unit('raw_capacity_wedge_without_claim_of_level_coverage',key,raw_observe)

def mass_response(book,world,params,opt,fine):
    spec=opt['mass_independent'] if fine else opt['mass_work'];key=[world.tag(params),spec]
    # This independent elliptic form uses the two genuine fixed R892 boundary labels.
    # Its area-sensitive part is paid on the actual changed spatial world.
    c,n,k,m,nr,na,offset=spec
    edges=np.asarray(c);t,w=np.polynomial.legendre.leggauss(nr)
    u=(edges[:-1,None]+np.diff(edges)[:,None]*((t+1)/2)).ravel()
    p=2*np.pi*np.mod(np.arange(na)+offset,na)/na
    U,T=np.meshgrid(u,p,indexing='ij');F=world.read(book,params,U,T)['six']
    def apply():
        obj=MassiveResponse(edges,n,k,m,nr,na,offset)
        # The original response module constructs this equivalent quadrature by a
        # different roundoff order. Use the literal quadrature of that module.
        if not np.array_equal(obj.u,u) or not np.array_equal(obj.phi,p):
            raise ValueError('massive response corner quadrature differs')
        data=obj.solve(F[...,1,:],F[...,2,:])
        pairs=[obj.paired(theta) for theta in opt['mass_turns']]
        norm=max(1.e-30,np.linalg.norm(data['primal']))
        res=np.concatenate([a['primal_commutator'].ravel()/norm for a in pairs])
        state={k:getattr(obj,k) for k in ('u','phi','W','mu','rho','U','V','normal','A','I','P','J','hard')}
        return dict(data=data,pairs=pairs,residual=res,variational_state=state)
    return book.unit('massive_energy_on_both_marked_rims_primal_dual_and_translations',key,apply)

def read(book,world,params,lev,sp,sol,chart,guard,x,phi,opt,freeze,npath):
    U,T=np.meshgrid(x,phi,indexing='ij')
    r=field(book,world,params,lev,chart,U,T)
    M=donor(book,world,params,lev,chart,x,opt,freeze)
    tag=[world.tag(params),lev,chart.width,chart.blend,aid(chart.c),aid(x),aid(phi),None if freeze is None else freeze['identity']]
    six=np.moveaxis(r['six'],-2,1)
    m=book.unit('all_three_normalized_material_Gram_rows_and_mean',tag,lambda:score(gram(six),M))
    sc=scalar(book,world,params,lev,sp,sol,guard,x,phi)
    shape=world.new_world(params)
    sep=book.unit('full_physical_separator_with_new_spatial_control',[world.tag(params),aid(phi)],lambda:separator_shape(shape,phi))
    o=book.unit('complete_oblique_path_on_signed_wide_physical_cells',[world.tag(params),aid(world.rawcuts)],
                lambda:path_and_shape(shape,dict(grid=world.rawcuts)))
    th,om=[np.stack(part) for part in zip(*[paths(float(s),npath) for s in x],strict=True)]
    z=field(book,world,params,lev,chart,np.broadcast_to(x[:,None],th.shape),th)['six']
    def path_values():
        v=z[...,1,:]+om[...,None]*z[...,2,:];speed=np.linalg.norm(v,axis=-1)
        length=np.trapezoid(speed,x,axis=0)
        return dict(L=length,signed=1-length/o['true_far_chord'],speed=speed,all_positions=z[...,0,:])
    P=book.unit('all_registered_admissible_material_paths',[tag,npath],path_values)
    edge_u,edge_phi=np.meshgrid([0.,1.],phi,indexing='ij')
    original_edges=world.read(book,params,edge_u,edge_phi)['six']
    def boundary():
        parts=sp.parts(edge_u,edge_phi,sol['c']);tr=energy_and_curl(original_edges,parts,sol['B'])
        return dict(angular_lift=parts[0][...,1]-edge_phi,relative_marked_twist=chart.delta,
                    actual_flux_periods_over_2pi=tr['scaled_star_dX'][...,1].mean(axis=1),
                    true_periodic_lift_quadrature=tr['dy'][...,1].mean(axis=1),
                    angular_derivative_min=tr['dy'][...,1].min(axis=1),
                    full_hard_six_debit=np.max(abs(r['six'][[0,-1]]-original_edges),axis=(0,1,3)))
    rims=book.unit('both_physical_hard_circles_coframe_flux_and_all_six_attachment_rows',tag,boundary)
    mass=mass_response(book,world,params,opt,npath==opt['independent_paths'])
    ncut=opt['ind_cut_angles'] if npath==opt['independent_paths'] else opt['work_cut_angles']
    hc=true_shape_cuts(book,world,params,lev,chart,opt,freeze,ncut)
    return dict(six=six,m=m,sc=sc,sep=sep,oblique=o,p=P,rims=rims,mass=mass,cut=hc,
                all_raw=r['unrepaired_capacity'],original_coordinates=r['X'],inverse_error=r['inversion_error'])

def true_shape_cuts(book,world,params,lev,chart,opt,frozen,nangle):
    p=2*np.pi*np.arange(nangle)/nangle
    v,a=np.meshgrid(world.rawcuts,p,indexing='ij')
    registered=world.material_cut_coordinates(book,v,a)
    u,phi=registered['u'],registered['phi'];m=chart.parts(u,phi)[0];x,y=m[...,0],m[...,1]
    r=field(book,world,params,lev,chart,x,y)
    uniq,idx=np.unique(x,return_inverse=True);part=opt['donor_block']
    ds=[donor(book,world,params,lev,chart,uniq[i:i+part],opt,frozen) for i in range(0,len(uniq),part)]
    M=np.concatenate(ds)[idx.reshape(-1)]
    tag=[world.tag(params),lev,chart.width,chart.blend,aid(chart.c),nangle,None if frozen is None else frozen['identity']]
    def combine():
        f=np.moveaxis(r['six'],-2,1)
        z=score(gram(f).reshape(-1,1,3),M)
        z.update(rows=z['rows'].reshape(x.shape+(3,)),true_shape_cells=world.rawcuts,
                 inverse_material_move=float(max(np.max(abs(r['raw_material_u']-u)),
                 np.max(abs(np.arctan2(np.sin(r['raw_material_phi']-phi),np.cos(r['raw_material_phi']-phi)))))))
        return z
    return book.unit('complete_registered_metric_on_every_true_heat_cut_and_wide_cell',tag,combine)

def residual(rows,g,mask,wt):
    m=rows['m']['rows'];sc=rows['all_raw']
    leg=rows['p']['signed'];o=rows['oblique']
    p=np.r_[leg,o['signed_shortfall']/o['true_far_chord'],rows['sep']['row']]
    use=p>0 if mask is None else mask
    gscore=frozen_scores(rows['six'],g)
    # Fixed-size raw scientific rows also survive a failed unrepaired inverse.
    # Use signed numerator, not division by an unresolved Jacobian or speed.
    V=sc['V'];wedge=sc['wedge']/(1+V)**2
    coframe=sc['coframe']/(1+np.linalg.norm(sc['scaled_star_dX'],axis=-1))[...,None]
    return np.r_[m.ravel()/np.sqrt(m.size),wt['geometry']*gscore/np.sqrt(len(gscore)),
          wt['paths']*p*use/np.sqrt(p.size),wt['wedge']*wedge.ravel()/np.sqrt(wedge.size),
          wt['coframe']*coframe.ravel()/np.sqrt(coframe.size),
          wt['mass']*rows['mass']['residual']/np.sqrt(len(rows['mass']['residual'])),
          wt['cut']*rows['cut']['rows'].ravel()/np.sqrt(rows['cut']['rows'].size)],use

def summary(r,g):
    sc=r['sc'];m=r['m'];d=sc['full'];o=r['oblique']
    return dict(eta=m['eta'],actual_wide_cut_eta=r['cut']['eta'],worst_eta=max(m['eta'],r['cut']['eta']),rms=m['rms'],peak=m['peak'],peak_three=m['peak_three'].tolist(),
      three_zero_modes=m['rows'].mean(axis=1).tolist(),wedge_peak=float(np.max(abs(d['wedge']))),
      coframe_peak=float(np.max(np.linalg.norm(d['coframe'],axis=-1))),raw_chart_coverage=sc['status'],
      same_level_log_range=float(max(sc['range'])) if 'range' in sc else None,
      mass_paired_energy_ratios=[v['ratio'] for v in r['mass']['pairs']],
      physical_flux_periods_over_2pi=r['rims']['actual_flux_periods_over_2pi'].tolist(),
      full_hard_six_debit=r['rims']['full_hard_six_debit'].tolist(),
      geometry=g['max_violation'],minimum_path=float(min(r['p']['L'])),oblique_length=o['trapezoid'],
      maximum_path_shortfall=float(max(0,np.max(r['p']['signed']),o['signed_shortfall']/o['true_far_chord'])),
      separator=r['sep']['sampled_minimum'],chart_inverse=r['inverse_error'])
