"""Complete material fields, one immutable angular donor and all real path positions."""
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha
from r888_admissible_path_lengths_and_all_world_columns import paths
from r891_separator_fixed_material_world_and_paths import path_and_shape,separator_shape
from r891_separator_closed_shell_and_all_radius_budgets import geometry,frozen_scores
from r892_three_component_latitude_metric import gram,average,score,relative
from r892_two_free_material_maps_and_all_traces import actual,Assignment,inverse_triangular
from r892_two_sided_thermal_raw_material_chart import transform
from r892_physical_heat_support_and_whole_cap_shape import SPATIAL

def address(labs,q):
    return [list(map(list,labs)),aid(q)]

def field(book,src,labs,q,x,phi,scattered=False):
    def make():
        return actual(src.space(labs,q),Assignment(labs,q),src.chart,x,phi,scattered)
    key=[address(labs,q),aid(x),aid(phi),scattered]
    if not scattered and not np.any(q):
        original=src.old_field(x,phi)
        if original is not None:
            return dict(six=original['six'],old_material_u=x,old_material_phi=phi,
                        raw_u=original['world_u'],raw_normal_angle=original['world_theta'],
                        parent_inverse_residual=original['inverse_residual'],
                        triangular_derivative_floors=np.ones(2),parent_chart_floor=original['chart_floor'])
    return book.unit("complete_current_registered_six",key,make)

def donor(book,src,labs,q,x,opt,freeze):
    if freeze is not None:
        labs=list(map(tuple,freeze['labels']));q=np.asarray(freeze['q'])
        if sha(raw({k:v for k,v in freeze.items() if k!='identity'}))!=freeze['identity']:
            raise ValueError('frozen donor record or positive angle rule changed')
        if freeze['parent_identity']!=src.identity or freeze['angles']!=opt['donor_angles']:
            raise ValueError('different complete fixed angular donor')
    n=opt['donor_angles'];phi=2*np.pi*np.arange(n)/n
    world=field(book,src,labs,q,x,phi)
    key=[address(labs,q),aid(x),aid(phi),n]
    return book.unit('whole_positive_angular_material_tensor',key,
                     lambda:average(gram(world['six']),np.ones(n)))

def heat_labels(book,src,labs,q,angles):
    # All signed derivative columns also include the motion of the heat-labelled
    # material points. Distinct fixed-graph rows are evaluated separately.
    reg=[(k,v) for k,v in zip(labs,q) if k[0] not in SPATIAL]
    key=[address([k for k,v in reg],np.asarray([v for k,v in reg])),aid(angles),aid(src.raw_cuts)]
    def compute():
        v,a=np.meshgrid(src.raw_cuts,angles,indexing='ij')
        ass=Assignment(labs,q)
        vv,aa=transform(v,a,ass.thermal,True) if ass.thermal else (v,a)
        old=src.chart.parts(vv,aa,[(0,0)])[0]
        u,phi=inverse_triangular(ass,old[...,0]/src.chart.length,old[...,1])
        return dict(u=u,phi=phi,raw_u=v,raw_phi=a)
    return book.unit('all_physical_heat_cuts_in_current_material',key,compute)

def heat_rows(book,src,labs,q,angles,opt,freeze):
    heat=heat_labels(book,src,labs,q,angles);u=heat['u'];phi=heat['phi']
    f=field(book,src,labs,q,u,phi,True)
    us,ix=np.unique(u,return_inverse=True)
    # Use the actual donor formula at every distinct queried radius. Cache in
    # small blocks so interruption preserves completed donor rows.
    chunk=opt['donor_radius_block']
    ms=np.concatenate([donor(book,src,labs,q,us[i:i+chunk],opt,freeze)
                       for i in range(0,len(us),chunk)])
    M=ms[ix.reshape(-1)]
    F=np.moveaxis(f['six'],-2,1)
    G=gram(F).reshape(-1,1,3)
    ft=[] if freeze is None else freeze['identity']
    key=[address(labs,q),aid(angles),ft,aid(us)]
    def combine():
        out=score(G,M)
        out.update(rows=out['rows'].reshape(u.shape+(3,)),material_u=u,material_phi=phi,
            actual_raw_u=f['raw_u'],actual_raw_phi=f['raw_normal_angle'],
            raw_inverse_error=float(max(np.max(abs(f['raw_u']-heat['raw_u'])),
                 np.max(abs(np.arctan2(np.sin(f['raw_normal_angle']-heat['raw_phi']),
                                      np.cos(f['raw_normal_angle']-heat['raw_phi'])))))))
        return out
    return book.unit('three_Gram_on_every_requested_true_heat_circle',key,combine)

def path_fields(book,src,labs,q,x,n):
    original=None
    if not np.any(q) and src.level is not None:
        original=src.unit('full_unchanged_labelled_path_schedule',[src.control,src.level,aid(x),n,src.blend])
    theta,omega=[np.stack(a) for a in zip(*[paths(float(z),n) for z in x],strict=True)]
    U=np.broadcast_to(x[:,None],theta.shape)
    f=None if original is not None else field(book,src,labs,q,U,theta,True)
    key=[address(labs,q),aid(x),n]
    def assemble():
        W=f['six']
        speed=np.linalg.norm(W[...,1,:]+omega[...,None]*W[...,2,:],axis=-1)
        L=np.trapezoid(speed,x,axis=0)
        chord=np.hypot(.585,.545)
        return dict(lengths=L,speed=speed,positions=W[...,0,:],signed=1-L/chord,
                    polyline=np.linalg.norm(np.diff(W[...,0,:],axis=0),axis=-1).sum(axis=0))
    p=original if original is not None else book.unit('entire_registered_closed_cap_path_schedule',key,assemble)
    shape_l,shape_q=src.controls(labs,q)
    sk=address(shape_l,shape_q);sh=src.space(labs,q)
    oblique=book.unit('original_oblique_curve_on_current_spatial_section',[sk,aid(src.grid)],
                      lambda:path_and_shape(sh,dict(grid=src.grid)))
    return p,oblique

def read(book,src,labs,q,x,phi,n,opt,freeze,heat_phi):
    w=field(book,src,labs,q,x,phi)
    m=donor(book,src,labs,q,x,opt,freeze)
    ft=[] if freeze is None else freeze['identity']
    key=[address(labs,q),aid(x),aid(phi),ft]
    g=book.unit('full_current_three_Gram_against_one_global_donor',key,
                lambda:score(gram(w['six']),m))
    p,o=path_fields(book,src,labs,q,x,n)
    sh_l,sh_q=src.controls(labs,q)
    sep=None
    if all(v==0 for k,v in zip(labs,q,strict=True) if k[0] in SPATIAL):
        sep=src.unit('full_physical_separator_ring',[src.control,aid(phi)])
    if sep is None:
        sep=book.unit('entire_current_spatial_separator',[address(sh_l,sh_q),aid(phi)],
                      lambda:separator_shape(src.space(labs,q),phi))
    heat=heat_rows(book,src,labs,q,heat_phi,opt,freeze)
    return dict(world=w,metric=g,path=p,oblique=o,separator=sep,heat=heat)

def full_geometry(book,src,labs,q,x,phi,r):
    if not np.any(q) and src.level is not None:
        previous=src.unit('all_ordered_shell_budgets',[src.control,src.level,aid(x),aid(phi),src.blend])
        if previous is not None:return previous
    return book.unit('new_complete_closed_world_and_all_original_physical_rows',
                     [address(labs,q),aid(x),aid(phi)],lambda:geometry(r['world']['six'],phi,x))

def vector(r,geom,mask,pw):
    error=r['metric']['rows'].ravel();heat=r['heat']['rows'].ravel()
    o=r['oblique']
    d=np.r_[r['path']['signed'],o['signed_shortfall']/o['true_far_chord'],r['separator']['row']]
    use=d>0 if mask is None else mask
    h=frozen_scores(r['world']['six'],geom)
    return np.r_[error/np.sqrt(len(error)),pw['physical']*h/np.sqrt(len(h)),
                 pw['heat']*heat/np.sqrt(len(heat)),pw['paths']*d*use/np.sqrt(len(d))],use

def report(r,g):
    m=r['metric'];h=r['heat'];p=r['path'];o=r['oblique'];s=r['separator']
    return dict(eta=m['eta'],rms=m['rms'],peak=m['peak'],peak_three=m['peak_three'].tolist(),
                heat_eta=h['eta'],heat_max_raw_inverse_error=h['raw_inverse_error'],
                whole_metric_peak=max(m['eta'],h['eta']),
                physical=g['max_violation'],physical_budgets=g['budget'],
                shortest=float(np.min(p['lengths'])),oblique_length=o['trapezoid'],
                shortfall=float(max(0.,np.max(p['signed']),o['signed_shortfall']/o['true_far_chord'])),
                sampled_separator=s['sampled_minimum'],separator_critical=s['critical_support'],
                triangular_floors=np.asarray(r['world']['triangular_derivative_floors']).tolist())
