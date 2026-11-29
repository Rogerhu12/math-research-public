"""R891 whole closed-cap solver with atomic full directional states and fixed material registration."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import qr,svd
from r885_complete_named_scientific_operands import Book,Pause,aid,raw,put,sha
from r891_separator_closed_shell_and_all_radius_budgets import geometry,frozen_scores
from r891_separator_mesh_and_stationary_disks import surface,ply
from r891_separator_support_and_whole_radial_target import SUPPORT,Shape,derivative_family,label_set
from r891_separator_development_and_shared_material_chart import Chart,integrate
from r891_separator_fixed_material_world_and_paths import rows,path_and_shape,source_rows,scheduled_paths,separator_shape
from r891_paid_parent_and_transferred_world import Parent
from r891_separator_open_geometry_certificate import tube

def controls(labs,q):
    return [list(map(list,labs)),aid(q)]


def xgrid(n,ind):
    x=np.linspace(0.,1.,n)
    if ind:x+=.13*np.sin(np.pi*x)*np.sin(5*np.pi*x)/(n-1)
    return np.unique(np.r_[x,0.,.02,.07,.5,.75,.875,.925,.955,.976,.986,.993,.998,1.])


def operands(book,labs,q,level):
    key=controls(labs,q)
    return book.unit("actual_whole_ODE_development_and_interpolation",[key,level],
            lambda:integrate(Shape(labs,q),derivative_family(labs,q),*level))


def select_blend(book,labs,q,rc,level):
    def choose():
        for a in [1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,0.]:
            low=Chart(rc,a).lower_bounds()
            if low['det']>.012:return dict(blend=a,global_finite_control=low)
        raise ValueError("even the exact hard-jet baseline cannot carry the chosen length")
    return book.unit("admissible_global_material_mixture",[controls(labs,q),level],choose)['blend']


def read(book,labs,q,level,x,phi,npth,blend):
    key=controls(labs,q);rec=operands(book,labs,q,level)
    k=[key,level,aid(x),aid(phi),blend]
    m=book.unit("physical_world_six_at_fixed_full_material_grid",k,
                lambda:rows(Shape(labs,q),derivative_family(labs,q),rec,x,phi,blend))
    p=book.unit("full_unchanged_labelled_path_schedule",[key,level,aid(x),npth,blend],
                lambda:scheduled_paths(Shape(labs,q),rec,x,npth,blend))
    o=book.unit("true_oblique_path_through_changed_support",[key,level],lambda:path_and_shape(Shape(labs,q),rec))
    separator=book.unit("full_physical_separator_ring",[key,aid(phi)],lambda:separator_shape(Shape(labs,q),phi))
    return m,p,o,rec,separator


def geo(book,labs,q,level,x,phi,blend,m):
    return book.unit("all_ordered_shell_budgets",[controls(labs,q),level,aid(x),aid(phi),blend],
                     lambda:geometry(m['six'],phi,x))


def vector(data,geometry0,mask,pw):
    m,p,o,r,sep=data
    g=m['gram'].ravel();s=source_rows(r)
    paths=np.r_[p['signed'],o['signed_shortfall']/o['true_far_chord'],sep['row']]
    use=paths>0 if mask is None else mask
    h=frozen_scores(m['six'],geometry0)
    return np.r_[g/np.sqrt(len(g)),pw['source']*s/np.sqrt(len(s)),
                 pw['paths']*paths*use/np.sqrt(len(paths)),pw['physical']*h/np.sqrt(len(h))],use


def inspect(data,g):
    m,p,o,r,sep=data
    return dict(separator_sampled_minimum=sep['sampled_minimum'],separator_critical=sep['critical_support'],eta=m['eta'],rms=m['rms'],peak=m['peak'],three=m['peak_three'].tolist(),
                physical=g['max_violation'],budgets=g['budget'],where=g['tests'],
                all_curvature_rms=float(np.sqrt(np.mean(r['curvature_density']**2))),
                max_signed_moment=float(np.max(abs(r['gauss_integrals']-1))),
                end_debits=[float(np.max(abs(v))) for v in r['end_defects']],
                oblique_shortfall=o['signed_shortfall'],oblique_length=o['trapezoid'],
                shortfall=float(max(0.,max(p['signed']),o['signed_shortfall']/o['true_far_chord'])),
                shortest=float(np.min(p['lengths'])),chart=m['chart_floor'],inverse=m['inverse_residual'])


def state(book,labs,q,chart,opt,l,blend):
    W,I=opt['work'][l],opt['independent'][l]
    x=xgrid(W[0],False);phi=2*np.pi*np.arange(W[1])/W[1]
    xi=xgrid(I[0],True);phii=2*np.pi*np.arange(I[1])/I[1]
    w=read(book,labs,q,chart,x,phi,opt['work_paths'],blend)
    i=read(book,labs,q,chart,xi,phii,opt['independent_paths'],blend)
    gw=geo(book,labs,q,chart,x,phi,blend,w[0]);gi=geo(book,labs,q,chart,xi,phii,blend,i[0])
    def compare():
        Rw,_=vector(w,gw,None,opt['weights']);Ri,_=vector(i,gi,None,opt['weights'])
        return dict(work=inspect(w,gw),independent=inspect(i,gi),norm=float(np.linalg.norm(Rw)),
                    verify_norm=float(np.linalg.norm(Ri)))
    score=book.unit("two_grid_complete_geometry_and_metric_merit",[controls(labs,q),chart,l,blend],compare)
    return score,w,gw,x,phi


def allowed(new,old,physical_slack):
    return (new['norm']<old['norm']*(1-1e-8) and new['verify_norm']<old['verify_norm']*(1-1e-8)
            and all(new[k]['physical']<=max(physical_slack,old[k]['physical']+1e-8)
                    and new[k]['eta']<=1.015*old[k]['eta']+1e-7
                    and new[k]['shortfall']<=old[k]['shortfall']+5e-4 for k in ('work','independent')))


def mesh(book,root,labs,q,chart,blend,angles):
    rc=operands(book,labs,q,chart);x=xgrid(9,False);phi=2*np.pi*np.arange(32)/32
    out=[];original=None
    for i,phase in enumerate(angles):
        row=book.unit("fixed_label_phase_world",[controls(labs,q),chart,blend,aid(x),aid(phi),phase],
                    lambda:rows(Shape(labs,q),derivative_family(labs,q),rc,x,phi-phase,blend))
        item=book.unit("closed_material_phase_mesh",[controls(labs,q),chart,blend,aid(x),aid(phi),phase],
                     lambda:surface(row['six'],phi,phase))
        held=item['P'][item['hold']]
        if original is None:original=held
        error=float(np.max(abs(original-held)))
        if error>1e-9:raise ValueError("physical hard-grip material labels moved")
        name='model-'+aid(q)[-1][:16]+'-'+str(i)+'.ply'
        if not (root/name).exists():(root/name).write_bytes(ply(item))
        out.append(dict(phase=phase,mesh=name,ordered_faces=aid(item['F']),world=aid(item['P']),
                        hard_material_displacement=error,rim_error=float(item['cap_rim_error'])))
    return out


def certificate(book,labs,q):
    b={}
    for family,i,j,k in labs:
        key=family+str(i)
        if family in SUPPORT and key not in b:
            b[key]=book.parent.basis(book,family,i)
    return book.unit("entire_continuous_mixed_tube_and_motion",[controls(labs,q)],lambda:tube(labs,q,b))


def operator(book,labs,q,chart,opt,stage,x,phi,blend,w,gw,free):
    weights=opt['weights'];key=[controls(labs,q),chart,aid(x),aid(phi),blend,free]
    R,mask=book.unit("base_full_row_and_active_path_branches",key,lambda:vector(w,gw,None,weights))
    geom_id=sha(raw(gw['tests']))
    def diff(d,h,tag):
        side=[]
        for sign in (-1.,1.):
            v=q+sign*h*d
            side.append(read(book,labs,v,chart,x,phi,opt['work_paths'],blend))
        def evaluate():
            vectors=[vector(a,gw,mask,weights)[0] for a in side]
            return dict(col=(vectors[1]-vectors[0])/(2*h),
                        six=(side[1][0]['six']-side[0][0]['six'])/(2*h),
                        plus=aid(q+h*d),minus=aid(q-h*d),h=h)
        return book.unit("entire_parameter_signed_difference",[key,geom_id,tag,h],evaluate)
    cols=[];world_cols=[]
    for i in free:
        d=np.zeros(len(q));d[i]=1.
        a=diff(d,opt['column_step'],["coefficient",i])
        cols.append(a['col']);world_cols.append(a['six'])
    def reduce():
        J=np.stack(cols,axis=-1)
        Q,T=qr(J,mode="economic",check_finite=True)
        u,s,v=svd(T,full_matrices=False,lapack_driver='gesvd')
        return dict(J=J,R=R,s=s,Vh=v,b=u.T@(Q.T@R),active=free)
    op=book.unit("all_active_columns_and_complete_QR_spectrum",[key,geom_id],reduce)
    checks=[]
    for seed in opt['seeds']:
        rng=np.random.default_rng(seed);d=np.zeros(len(q));d[free]=rng.normal(size=len(free))
        d/=np.linalg.norm(d)
        f=diff(d,opt['check_step'],["independent",seed])
        def test():
            fd=f['col'];j=op['J']@d[free];v=sum(world_cols[k]*d[i] for k,i in enumerate(free))
            def rel(a,b):return float(np.linalg.norm(a-b)/max(1e-12,np.linalg.norm(a),np.linalg.norm(b)))
            return dict(direction=d,fd=fd,Jd=j,six_fd=f['six'],six_Jd=v,row_error=rel(fd,j),
                        six_error=rel(f['six'],v))
        a=book.unit("independent_rows_and_all_six_verification",[key,geom_id,seed],test)
        checks.append([seed,a['row_error'],a['six_error']])
    return op,checks


def solve(book,root,opt,req):
    cp=root/'checkpoint.json'
    st=json.loads(cp.read_bytes()) if cp.exists() else dict(level=0,it=0,labels=[],q=[],accepted=[],
            trials=[],levels=[],frozen=None,warm=None,next=["restore genuine completed parent controls"])
    save=lambda:put(cp,st)
    save()

    book.parent=Parent(root)
    for l in range(st['level'],len(opt['levels'])):
        labs=label_set(*opt['levels'][l]);chart=opt['charts'][l]
        by=dict(zip(map(tuple,st['labels']),st['q']))
        q=np.array([by.get(v,0.) for v in labs])
        if st['warm'] is None:
            warm=book.unit("actual_parent_spatial_and_new_target_transfer",list(map(list,labs)),
                           lambda:book.parent.warm(labs))
            info=[]
            for factor in (0.,.05,.2,.5,1.):
                v=factor*warm['q']
                try:
                    rec=operands(book,labs,v,chart)
                    a=select_blend(book,labs,v,rec,chart)
                    score=state(book,labs,v,chart,opt,l,a)[0]
                    info.append(dict(factor=factor,norm=score['norm'],verify_norm=score['verify_norm'],
                                     work=score['work'],independent=score['independent'],blend=a,
                                     all_path_and_geometry=certificate(book,labs,v)))
                except (ValueError,ArithmeticError) as err:info.append(dict(factor=factor,error=str(err)))
            candidates=[v for v in info if 'norm' in v]
            if not candidates:raise ValueError("all parent-projection and original physical seeds failed")
            
            valid=[v for v in candidates if v['all_path_and_geometry']['strict'] and
                   max(v['work']['physical'],v['independent']['physical'])<opt['physical_slack']]
            best=min(valid or candidates,key=lambda v:max(v['norm'],v['verify_norm']))
            q=best['factor']*warm['q'];st['warm']=info
            st.update(q=q.tolist(),labels=list(map(list,labs)),
                      inherited_actual_parent=book.parent.receipt,initial_all_paths=certificate(book,labs,q));save()
        if st['frozen'] is not None:
            for i,k in enumerate(labs):
                if k[0] not in SUPPORT:q[i]=st['frozen']['parameters'].get(str(list(k)),0.)
        free=[i for i,k in enumerate(labs) if k[0] in SUPPORT or st['frozen'] is None]
        st.update(level=l,q=q.tolist(),labels=list(map(list,labs)));save()
        for it in range(st['it'],opt['iterations'][l]):
            st['next']=['complete physical development and true full cap',l,it];save()
            rec=operands(book,labs,q,chart);blend=select_blend(book,labs,q,rec,chart)
            score,w,gw,x,phi=state(book,labs,q,chart,opt,l,blend)
            st.update(score=score,blend=blend,continuous_space=certificate(book,labs,q));save()
            if st['frozen'] is None and max(score['work']['eta'],score['independent']['eta'])<opt['freeze_eta']:
                st['frozen']=dict(reason="threshold",parameters={str(list(k)):float(v) for k,v in zip(labs,q)
                                   if k[0] not in SUPPORT})
                free=[i for i,k in enumerate(labs) if k[0] in SUPPORT];save()
            st['next']=['complete new physical spectrum',l,it];save()
            op,checks=operator(book,labs,q,chart,opt,l,x,phi,blend,w,gw,free)
            st['last_operator']=dict(shape=list(op['J'].shape),all_singular_values=op['s'].tolist(),checks=checks)
            save()
            if max(max(v[1:]) for v in checks)>opt['tolerance']:
                st['next']=['independent difference failed',l,it];save();return st
            accepted=False
            for lam in opt['dampings']:
                def step():
                    s=op['s'];v=-(op['Vh'].T@(op['b']*s/(s*s+(lam*max(s[0],1e-12))**2)))
                    return v*min(1.,opt['trust'][l]/max(1e-14,np.linalg.norm(v)))
                v=book.unit("complete_damped_spectral_step",[controls(labs,q),l,chart,blend,free,lam],step)
                for rate in opt['rates']:
                    trial=q.copy();trial[free]+=rate*v
                    try:
                        ns=state(book,labs,trial,chart,opt,l,blend)[0]
                        cert=certificate(book,labs,trial)
                        ok=allowed(ns,score,opt['physical_slack'])
                        # Keep the exact all-route certificate as an independent physical row.
                        # Broader worlds continue only when the ring support remains above
                        # its separating threshold on work and independent grids.
                        if not cert['strict']:
                            ok=ok and all(ns[k]['separator_sampled_minimum']>ns[k]['separator_critical']
                                          for k in ('work','independent'))
                        out=dict(score=ns,continuous_space=cert)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:ok=False;out=dict(error=str(e))
                    st['trials'].append(dict(level=l,it=it,damping=lam,rate=rate,id=aid(trial),accepted=ok,**out))
                    save()
                    if ok:
                        q=trial;st.update(q=q.tolist(),it=it+1,score=ns)
                        st['accepted'].append([l,it,aid(q)]);save();accepted=True;break
                if accepted:break
            if not accepted:break
        if st['frozen'] is None:
            st['frozen']=dict(reason="scheduled end of design",parameters={str(list(k)):float(v)
                for k,v in zip(labs,q) if k[0] not in SUPPORT});save()
        rec=operands(book,labs,q,chart);blend=select_blend(book,labs,q,rec,chart)
        end=state(book,labs,q,chart,opt,l,blend)[0]
        st['display']=mesh(book,root,labs,q,chart,blend,opt['phases'])
        st['levels'].append(dict(level=l,score=end,blend=blend,shape=certificate(book,labs,q)))
        st.update(level=l+1,it=0,q=q.tolist(),score=end);save()
    st['next']=None;save();return st


def main():
    p=argparse.ArgumentParser();p.add_argument("--config",required=True,type=Path)
    p.add_argument("--request-path",required=True,type=Path);args=p.parse_args()
    req=json.loads(args.request_path.read_bytes());opt=json.loads(args.config.read_bytes())
    if sha(args.config.read_bytes())!=req['source_sha256'][str(args.config)]:raise ValueError("changed config")
    root=Path('r891-paid-state');root.mkdir(exist_ok=True)
    ident=sha(raw([opt,req['source_sha256'],req['scope']['originals'],req['scope']['r890_complete']]))
    fp=root/'identity.json'
    if fp.exists() and json.loads(fp.read_bytes())['identity']!=ident:raise ValueError("different scientific state")
    put(fp,dict(identity=ident,source_sha256=req['source_sha256'],originals=req['scope']['originals'],
                 complete_r890_parent=req['scope']['r890_complete']))
    book=Book(root,ident,opt['seconds']);failed=None;start=monotonic_ns()
    try:st=solve(book,root,opt,req)
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
        failed=type(e).__name__+': '+str(e);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,exact_next_operand=book.next,checked_error=failed,
        new_units=book.new,reused=book.old,exclusive_scientific_ns=book.ns,archive_io_ns=book.io,
        wall_ns=monotonic_ns()-start,originals=req['scope']['originals'],r890=req['scope']['r890_complete'],complete_old_archives_preserved=True,
        continuous_isometry_certified=False)
    put(root/'final.json',out)
    short=dict(out);short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','display')}
    print("R891_FINAL "+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
