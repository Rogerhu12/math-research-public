"""Whole-cap spatial search of capacity-circle conformal density with both registered physical hard disks."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,aid,raw,put,sha
from r891_separator_mesh_and_stationary_disks import surface,ply
from r891_actual_separator_support_and_metric_search import xgrid
from r891_separator_closed_shell_and_all_radius_budgets import geometry
from r892_three_component_latitude_metric import score,gram
from r892_wide_heat_acceleration_with_two_returned_moments import label_set,SPATIAL,LABEL
from r894_full_natural_world_and_wide_physical_input import World
from r894_doubly_marked_capacity_fields_and_real_paths import representation,field,read,freeze_record,residual,summary
from r894_complete_capacity_shape_responses_and_full_operator import complete_operator

def grids(n,ind):
    return xgrid(n[0],ind),2*np.pi*(np.arange(n[1])+(.13 if ind else 0.))/n[1]

def state(book,world,params,opt,n,frozen,lev=None,twogrid=True):
    if lev is None:lev=opt['elliptic'][n]
    sp,sol,C,guard=representation(book,world,params,lev)
    levels=[]
    for fine in (False,True) if twogrid else (True,):
        xn,p=grids(opt['independent' if fine else 'work'][n],fine)
        P=opt['independent_paths' if fine else 'work_paths']
        t=read(book,world,params,lev,sp,sol,C,guard,xn,p,opt,frozen,P)
        key=[world.tag(params),lev,C.width,C.blend,aid(xn),aid(p),aid(C.c)]
        g=book.unit('all_true_changed_shell_ordered_normal_contacts_and_diameter',key,lambda:geometry(t['six'],p,xn))
        def get_score():
            d=summary(t,g)
            d['value']=float(np.linalg.norm(residual(t,g,None,opt['weights'])[0]))
            return d
        ft=None if frozen is None else frozen['identity']
        card=book.unit('whole_grid_signed_metric_geometry_and_capacity_merit',[key,ft],get_score)
        levels.append((xn,p,t,g,card))
    return C,sol,guard,levels

def allows(old,new,opt):
    return all(b['value']<a['value']*(1-1.e-9) and b['worst_eta']<=1.015*a['worst_eta']+1.e-7
           and b['geometry']<=max(a['geometry']+1.e-8,opt['geometry_slack'])
           and b['maximum_path_shortfall']<=a['maximum_path_shortfall']+.0005 and b['separator']>.681
           for a,b in zip(old,new,strict=True))

def snapshots(book,root,world,params,lev,chart,opt):
    u=xgrid(9,False);phi=2*np.pi*np.arange(32)/32;first=None;out=[]
    for j,a in enumerate(opt['phases']):
        U,T=np.meshgrid(u,phi-a,indexing='ij')
        f=field(book,world,params,lev,chart,U,T)['six']
        key=[world.tag(params),lev,aid(chart.c),chart.width,chart.blend,j]
        m=book.unit('whole_marked_phase_mesh_new_capacity_world',key,lambda:surface(np.moveaxis(f,-2,1),phi,a))
        P=m['P'][m['hold']]
        if first is None:first=P
        diff=float(np.max(abs(P-first)))
        if diff>1.e-9:raise ValueError('material marks moved on the static grip')
        name='shell-'+sha(raw(key))[:20]+'.ply'
        if not (root/name).exists():(root/name).write_bytes(ply(m))
        out.append(dict(file=name,phase=a,rim=float(m['cap_rim_error']),grip=diff,
                        positions=aid(m['P']),triangles=aid(m['F'])))
    return out

def solve(book,root,opt):
    cp=root/'checkpoint.json';st=json.loads(cp.read_bytes()) if cp.exists() else dict(
        level=0,it=0,labels=[],q=[],warm=None,accepted=[],trials=[],levels=[],frozen=None,next=['complete paid parent'])
    save=lambda:put(cp,st)
    save();W=World(book,root,opt);st['parents']=W.parents;save()
    for n in range(st['level'],len(opt['levels'])):
        lev=opt['elliptic'][n]
        labs=[k for k in label_set(*opt['levels'][n],0) if k[0] in SPATIAL]
        labs+=[k for k,x in W.baseline.items() if x and k not in labs]
        old=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
        q=np.array([old.get(k,0.) for k in labs])
        if st['warm'] is None:
            allrows=[]
            for name,pure,wide in [('R892_actual',False,0.),('wide_with_actual',False,1.),
                                    ('all_three_heat_only',True,1.)]:
                z=q.copy()
                if pure:
                    for j,k in enumerate(labs):
                        z[j]=-float(W.baseline.get(k,0.))+(1. if k[0] in ('heat_neck','heat_body') else 0.)
                z[labs.index(LABEL)]=wide
                try:
                    C,sol,guard,r=state(book,W,(labs,z),opt,n,None)
                    cert=W.budget(book,(labs,z));rows=[a[4] for a in r]
                    allrows.append(dict(name=name,q=z.tolist(),results=rows,tube=cert,
                                        cap=sol['capacity'],B=sol['B'],unrepaired_guard=guard,blend=C.blend,width=C.width))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    allrows.append(dict(name=name,q=z.tolist(),error=str(e)))
            valid=[v for v in allrows if 'results' in v]
            if not valid:raise ArithmeticError('no complete marked physical seed')
            safe=[v for v in valid if v['tube']['strict']]
            choice=min(safe or valid,key=lambda v:max(k['value'] for k in v['results']))
            st['warm']=allrows;st['selected']=choice['name'];q=np.asarray(choice['q'])
        st.update(level=n,labels=list(map(list,labs)),q=q.tolist());save()
        for j in range(st['it'],opt['iterations'][n]):
            pars=(labs,q);C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
            scorecard=[v[4] for v in r]
            if st['frozen'] is None and max(c['worst_eta'] for c in scorecard)<opt['freeze_eta']:
                st['frozen']=freeze_record(W,pars,lev,C,opt);st['freeze_reason']='actual design threshold';save()
                C,sol,guard,r=state(book,W,pars,opt,n,st['frozen']);scorecard=[v[4] for v in r]
            st.update(score=scorecard,accepted_space=W.budget(book,pars),current_capacity=sol['capacity'],
                 next=['full true signed space and elliptic response',n,j]);save()
            x,p,r0,g,unused=r[0]
            op,ch=complete_operator(book,W,pars,lev,opt,x,p,st['frozen'],r0,g,C)
            st['operator']=dict(shape=list(op['J'].shape),singular=op['s'].tolist(),checks=ch);save()
            if max(max(d['row'],d['six']) for d in ch)>opt['tolerance']:
                st['next']=['complete full independent direction gate',n,j];save();return st
            accepted=False
            for lam in opt['dampings']:
                def change():
                    s=op['s'];v=-(op['Vh'].T@(op['b']*s/(s*s+(lam*max(1.e-12,s[0]))**2)))
                    return v*min(1.,opt['trust'][n]/max(1.e-15,np.linalg.norm(v)))
                v=book.unit('full_physical_cap_trial_proposal',[W.tag(pars),n,j,
                     None if st['frozen'] is None else st['frozen']['identity'],lam],change)
                for scale in opt['rates']:
                    z=q+scale*v;pp=labs,z
                    try:
                        test=W.budget(book,pp)
                        if not test['strict']:
                            record=dict(space=test,status='continuous spatial tube unresolved');ok=False
                        else:
                            C1,sol1,guard1,rr=state(book,W,pp,opt,n,st['frozen']);sc=[a[4] for a in rr]
                            record=dict(score=sc,space=test,guard=guard1);ok=allows(scorecard,sc,opt)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                        ok=False;record=dict(error=str(e))
                    st['trials'].append(dict(id=aid(z),level=n,it=j,lam=lam,scale=scale,accepted=bool(ok),**record));save()
                    if ok:
                        q=z;st.update(q=q.tolist(),it=j+1,score=sc);st['accepted'].append([n,j,aid(q)]);save()
                        accepted=True;break
                if accepted:break
            if not accepted:break
        pars=labs,q
        C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
        if st['frozen'] is None and n>=opt['last_design_level']:
            st['frozen']=freeze_record(W,pars,lev,C,opt);st['freeze_reason']='scheduled fixed-source boundary';save()
            C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
        # The work-derived chart is also evaluated at every independent material point.
        # A second, independently fitted elliptic chart is an extra truncation comparison.
        fine=opt['independent_elliptic'][n]
        C2,sol2,g2,rr=state(book,W,pars,opt,n,st['frozen'],fine,False)
        x,p,z,g,card=r[-1];x2,p2,z2,gx2,card2=rr[0]
        if not np.array_equal(x,x2) or not np.array_equal(p,p2):raise ValueError('different comparison labels')
        oldkey=[W.tag(pars),lev,fine,aid(C.c),aid(C2.c),None if st['frozen'] is None else st['frozen']['identity']]
        # Load or compute the old frozen tensor separately from its algebraic comparison.
        old=W.original_metric(book,x)
        def comp():
            return dict(same_material_six=z2['six']-z['six'],
                independent_moving_chart_Gram=z2['m']['rows']-z['m']['rows'],
                old_R892_frozen_eta_on_work_chart=None if old is None else score(gram(z['six']),old)['eta'])
        out=book.unit('same_labels_independent_new_capacity_mesh_and_R892_frozen_material',oldkey,comp)
        st['models']=snapshots(book,root,W,pars,lev,C,opt)
        st['levels'].append(dict(level=n,score=[v[4] for v in r],independent_elliptic=card2,
                 tube=W.budget(book,pars),capacity=sol['capacity'],second_capacity=sol2['capacity'],
                 chart_blend=C.blend,chart_width=C.width,raw_floor=guard,second_raw_floor=g2,
                 old_fixed_eta=out['old_R892_frozen_eta_on_work_chart'],
                 same_labels_six_sup=float(np.max(abs(out['same_material_six'])))))
        st.update(level=n+1,it=0,q=q.tolist(),score=[v[4] for v in r]);save()
    st['next']=None;save();return st

def main():
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--request-path',type=Path,required=True);a=p.parse_args()
    req=json.loads(a.request_path.read_bytes());opt=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('changed full material config')
    root=Path('r894-paid-state');root.mkdir(exist_ok=True)
    ident=sha(raw([opt,req['source_sha256'],req['scope']['r892_complete'],req['scope']['r891_complete']]))
    path=root/'identity.json'
    if path.exists() and json.loads(path.read_bytes())['identity']!=ident:raise ValueError('different scientific identity')
    put(path,dict(identity=ident,source_sha256=req['source_sha256'],parent=req['scope']['r892_complete']))
    book=Book(root,ident,opt['seconds']);failed=None;begin=monotonic_ns()
    try:st=solve(book,root,opt)
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
        failed=type(err).__name__+': '+str(err);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,exact_next_operand=book.next,checked_error=failed,new_units=book.new,
        reused=book.old,exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,
        original_complete=req['scope']['r892_complete'],entire_old_archives_preserved=True,
        continuous_isometry_certified=False)
    put(root/'final.json',out);short=dict(out)
    short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','models','parents','frozen')}
    short['frozen_identity']=None if st.get('frozen') is None else st['frozen']['identity']
    print('R894_FINAL '+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
