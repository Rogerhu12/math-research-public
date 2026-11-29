"""Closed marked shell using complete three-component donor metrics and all spatial and material columns."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,aid,raw,put,sha
from r891_separator_mesh_and_stationary_disks import surface,ply
from r891_actual_separator_support_and_metric_search import xgrid
from r891_separator_support_and_whole_radial_target import SUPPORT
from r892_closed_heat_cap_tube_and_all_path_bounds import tube
from r892_two_free_material_maps_and_all_traces import labels
from r892_three_component_latitude_metric import gram,finite_optimum,score,frozen_clock_band
from r892_paid_separator_world_and_old_chart import Source
from r892_complete_cap_material_and_heat_observations import field,read,full_geometry,vector,report,address
from r892_full_shape_and_fixed_metric_operator import operator

def seal(src,labs,q,opt):
    f=dict(parent_identity=src.identity,chart=src.level,blend=src.blend,base_q=aid(src.q),
           labels=list(map(list,labs)),q=q.tolist(),angles=opt['donor_angles'],
           angle_formula='theta_j=2*pi*j/N,j=0..N-1',weights='each exact 1/N',hard_disks='R891-original-static-material')
    f['identity']=sha(raw(f))
    return f

def certificate(book,src,labs,q):
    names,v=src.controls(labs,q);bounds={}
    for (family,i,j,par),a in zip(names,v):
        name=family+str(i)
        if family in SUPPORT and a and name not in bounds:bounds[name]=src.basis(book,family,i)
    return book.unit('true_thermal_and_full_original_support_all_phase_bounds',address(names,v),
                     lambda:tube(names,v,bounds))

def grid(n,ind):
    return xgrid(n[0],ind),2*np.pi*np.arange(n[1])/n[1]

def hgrid(n):
    return 2*np.pi*np.arange(n)/n

def state(book,src,labs,q,level,opt,freeze):
    def single(size,ind):
        x,phi=grid(size,ind);mode='independent' if ind else 'work'
        heat_phi=hgrid(opt[mode+'_heat_angles'])
        r=read(book,src,labs,q,x,phi,opt[mode+'_paths'],opt,freeze,heat_phi)
        geom=full_geometry(book,src,labs,q,x,phi,r)
        return x,phi,heat_phi,r,geom
    x,phi,h,w,g=single(opt['work'][level],False)
    xi,phii,hi,i,gi=single(opt['independent'][level],True)
    ft=[] if freeze is None else freeze['identity']
    def evaluate():
        A=vector(w,g,None,opt['weights'])[0]
        B=vector(i,gi,None,opt['weights'])[0]
        return dict(work=report(w,g),independent=report(i,gi),norm=float(np.linalg.norm(A)),
                    verify_norm=float(np.linalg.norm(B)))
    scorecard=book.unit('two_complete_independent_material_grids_and_heat_circles',
                        [address(labs,q),level,ft],evaluate)
    return scorecard,x,phi,h,w,g

def allowed(new,old,opt):
    return new['norm']<old['norm']*(1-1e-8) and new['verify_norm']<old['verify_norm']*(1-1e-8) and all(
        new[k]['whole_metric_peak']<=1.015*old[k]['whole_metric_peak']+1e-7 and
        new[k]['physical']<=max(opt['physical_slack'],old[k]['physical']+1e-8) and
        new[k]['shortfall']<=old[k]['shortfall']+5e-4 and
        new[k]['sampled_separator']>new[k]['separator_critical'] for k in ('work','independent'))

def observations(book,src,labs,q,x,phi,work,freeze,opt):
    G=gram(work['world']['six'])
    def bounds():
        return dict(radii=x,finite_minimax=[finite_optimum(v) for v in G],
                    current_three_component=work['metric']['mean_tensor'])
    tag=[address(labs,q),aid(x),aid(phi),None if freeze is None else freeze['identity']]
    result=book.unit('true_finite_angle_minimax_tensors_at_every_material_radius',tag,bounds)
    original=None;cone=None
    if src.target is not None:
        L=src.target.length;D=src.target.values(L*x)[0]
        orig=np.stack((np.full_like(D,L*L),np.zeros_like(D),D*D),axis=-1)
        original=book.unit('same_trials_against_literal_parent_diagonal_target',
                           [address(labs,q),aid(x),aid(phi)],lambda:score(G,orig))['eta']
        def cones():
            return [[frozen_clock_band(r,d*d,w,eta) for w in opt['old_twist_probes']]
                    for r,d in zip(G,D,strict=True)]
        eta=opt['old_clock_eta']
        cone=book.unit('old_diagonal_target_ringwise_frozen_clock_feasibility',
                       [tag,eta,opt['old_twist_probes']],cones)
        cone=dict(eta=eta,twist_probes=opt['old_twist_probes'],
                  feasible_radii=sum(any(a['feasible'] for a in row) for row in cone),total=len(cone))
    return dict(worst_finite_optimum=float(max(v['finite_eta'] for v in result['finite_minimax'])),
                original_diagonal_eta=original,original_diagonal_clock_probe=cone,continuous_minimax_certified=False)

def snapshots(book,root,src,labs,q,opt):
    x=xgrid(9,False);phi=hgrid(32);first=None;out=[]
    for idx,alpha in enumerate(opt['phases']):
        w=field(book,src,labs,q,x,phi-alpha)
        m=book.unit('complete_fixed_label_phase_mesh',[address(labs,q),aid(x),aid(phi),alpha],
                    lambda:surface(w['six'],phi,alpha))
        H=m['P'][m['hold']]
        if first is None:first=H
        err=float(np.max(abs(H-first)))
        if err>1e-9:raise ValueError('physical static material grip moved')
        name='model-'+aid(q)[-1][:16]+'-'+str(idx)+'.ply'
        if not (root/name).exists():(root/name).write_bytes(ply(m))
        out.append(dict(file=name,phase=alpha,grip_displacement=err,rim_error=float(m['cap_rim_error']),
                        world=aid(m['P']),faces=aid(m['F'])))
    return out

def solve(book,root,opt):
    cp=root/'checkpoint.json'
    st=json.loads(cp.read_bytes()) if cp.exists() else dict(level=0,it=0,labels=[],q=[],accepted=[],
        trials=[],levels=[],frozen=None,warm=None,next=['recover complete original separator world'])
    save=lambda:put(cp,st)
    save()
    src=Source(root,opt,book)
    st['parent']=src.info
    for l in range(st['level'],len(opt['levels'])):
        labs=labels(*opt['levels'][l])
        labs+= [k for k,a in src.actual.items() if a and k not in labs]
        old=dict(zip(map(tuple,st['labels']),st['q']))
        q=np.array([old.get(k,0.) for k in labs])
        if st['warm'] is None:
            candidates=[]
            # Keep the actual final R891 shape in the parent. Also build an
            # independent full heat seed with every other spatial coefficient zero.
            for kind,heat,pure,chart in [('unchanged_R891',0.,False,0.),('thermal_on_actual_R891',1.,False,0.),
                                   ('thermal_on_exact_separator',1.,True,0.),
                                   ('thermal_on_exact_separator_with_registered_heat_chart',1.,True,np.pi/2)]:
                v=q.copy()
                for j,k in enumerate(labs):
                    if k[0].startswith('heat_'):v[j]=heat
                    elif k[0]=='thermal_chart':v[j]=chart
                    elif pure and k in src.actual:v[j]=-src.actual[k]
                # All nonzero inherited shape controls are present in this level.
                leftover=[list(k) for k,a in src.actual.items() if pure and a and k not in labs]
                try:
                    result=state(book,src,labs,v,l,opt,None)[0]
                    cert=certificate(book,src,labs,v)
                    candidates.append(dict(kind=kind,q=v.tolist(),leftover_parent_controls=leftover,
                                           score=result,space=cert))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    candidates.append(dict(kind=kind,leftover_parent_controls=leftover,error=str(err)))
            valid=[v for v in candidates if 'score' in v]
            if not valid:raise ValueError('all complete whole-cap design seeds failed')
            safe=[v for v in valid if v['space']['strict'] and all(v['score'][k]['physical']<=opt['physical_slack']
                                                                  for k in ('work','independent'))]
            pick=min(safe or valid,key=lambda v:max(v['score']['norm'],v['score']['verify_norm']))
            q=np.asarray(pick['q']);st['warm']=candidates;st['selected']=pick['kind']
        st.update(level=l,labels=list(map(list,labs)),q=q.tolist());save()
        for it in range(st['it'],opt['iterations'][l]):
            scorecard,x,phi,heat,w,g=state(book,src,labs,q,l,opt,st['frozen'])
            st.update(score=scorecard,space=certificate(book,src,labs,q))
            if st['frozen'] is None and max(scorecard[k]['whole_metric_peak'] for k in ('work','independent'))<opt['freeze_eta']:
                st['frozen']=seal(src,labs,q,opt);st['freeze_reason']='qualified design threshold';save()
                scorecard,x,phi,heat,w,g=state(book,src,labs,q,l,opt,st['frozen'])
            st['next']=['complete signed world/donor operator',l,it];save()
            op,checks=operator(book,src,labs,q,x,phi,opt,st['frozen'],w,g,heat)
            st['last_operator']=dict(shape=list(op['J'].shape),singular=op['s'].tolist(),checks=checks)
            save()
            if max(max(c[1:]) for c in checks)>opt['tolerance']:
                st['next']=['complete directional verification failed',l,it];save();return st
            accepted=False
            for lam in opt['dampings']:
                def step():
                    s=op['s'];v=-(op['Vh'].T@(op['b']*s/(s*s+(lam*max(s[0],1e-12))**2)))
                    return v*min(1.,opt['trust'][l]/max(1e-14,np.linalg.norm(v)))
                ft=None if st['frozen'] is None else st['frozen']['identity']
                v=book.unit('one_full_spectrum_physical_search_direction',[address(labs,q),l,ft,lam],step)
                for scale in opt['rates']:
                    trial=q+scale*v
                    try:
                        new=state(book,src,labs,trial,l,opt,st['frozen'])[0]
                        ok=allowed(new,scorecard,opt);out=dict(score=new,space=certificate(book,src,labs,trial))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                        ok=False;out=dict(error=str(err))
                    st['trials'].append(dict(level=l,it=it,damping=lam,rate=scale,id=aid(trial),accepted=bool(ok),**out))
                    save()
                    if ok:
                        q=trial;st.update(q=q.tolist(),it=it+1,score=new)
                        st['accepted'].append([l,it,aid(q)]);accepted=True;save();break
                if accepted:break
            if not accepted:break
        if st['frozen'] is None and l>=opt['last_design_level']:
            st['frozen']=seal(src,labs,q,opt);st['freeze_reason']='scheduled design boundary';save()
        result,x,phi,hh,w,gg=state(book,src,labs,q,l,opt,st['frozen'])
        diag=observations(book,src,labs,q,x,phi,w,st['frozen'],opt)
        st['mesh']=snapshots(book,root,src,labs,q,opt)
        st['levels'].append(dict(level=l,score=result,finite_fit=diag,space=certificate(book,src,labs,q)))
        st.update(level=l+1,it=0,q=q.tolist(),score=result);save()
    st['next']=None;save();return st

def main():
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--request-path',type=Path,required=True);a=p.parse_args()
    req=json.loads(a.request_path.read_bytes());opt=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('changed full material config')
    root=Path('r892-paid-state');root.mkdir(exist_ok=True)
    ident=sha(raw([opt,req['source_sha256'],req['scope']['r891_complete'],req['scope']['r890_complete']]))
    path=root/'identity.json'
    if path.exists() and json.loads(path.read_bytes())['identity']!=ident:raise ValueError('different scientific identity')
    put(path,dict(identity=ident,source_sha256=req['source_sha256'],parent=req['scope']['r891_complete']))
    book=Book(root,ident,opt['seconds']);failed=None;begin=monotonic_ns()
    try:st=solve(book,root,opt)
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
        failed=type(err).__name__+': '+str(err);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,exact_next_operand=book.next,checked_error=failed,new_units=book.new,
        reused=book.old,exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,
        original_complete=req['scope']['r891_complete'],entire_old_archives_preserved=True,
        continuous_isometry_certified=False)
    put(root/'final.json',out);short=dict(out)
    short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','mesh')}
    print('R892_FINAL '+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
