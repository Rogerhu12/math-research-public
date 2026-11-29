"""Complete two-sided bridge search with the prescribed stationary co-axial return and disks."""
import argparse,json,zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,aid,raw,put,sha
from r891_actual_separator_support_and_metric_search import xgrid
from r896_actual_moving_bridge_cells_and_free_capacity import World
from r896_complete_coaxial_world_and_two_ended_spatial_columns import label_set
from r896_coaxial_cut_waist_and_full_material_fields import representation,field,read,freeze_record,residual,summary
from r896_entire_closed_shell_contacts_and_stationary_return import full_geo,mesh,return_samples,joined,ply
from r896_complete_two_ended_shape_and_metric_operator import complete_operator

def parent(root,opt):
    base=root/'originals';report=json.loads((base/'r892-receipt.json').read_bytes())
    if report['pins']!=opt:raise ValueError('R892 receiver pins differ')
    with zipfile.ZipFile(base/'r892.zip') as z:
        nat=json.loads(z.read(report['final_member']));ck=json.loads(z.read(report['checkpoint_member']))
        if nat['identity']!=opt['identity'] or ck!=nat['current']:raise ValueError('different R892 checkpoint')
        if len(ck['labels'])!=35 or len(ck['labels'])!=len(ck['q']):raise ValueError('R892 phase-space labels differ')
    return dict(identity=nat['identity'],actual_labels=ck['labels'],actual_q=ck['q'],selected=ck['selected'],
                actual_next=ck['next'],actual_operator=ck['last_operator'],actual_score=ck['score'],
                actual_frozen=ck['frozen'],receipt=report)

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
        g=book.unit('all_true_changed_shell_ordered_normal_contacts_and_diameter',key,lambda:full_geo(t['six'],p,t['fixed'],xn,t['cut']))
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
        and b['maximum_path_shortfall']<=a['maximum_path_shortfall']+.0005
        for a,b in zip(old,new,strict=True))

def snapshots(book,root,W,pars,lev,C,opt):
    u=xgrid(11,False);p=2*np.pi*np.arange(36)/36;first=None;out=[]
    for j,a in enumerate(opt['phases']):
        U,T=np.meshgrid(u,p-a,indexing='ij')
        f=field(book,W,pars,lev,C,U,T)['six']
        fixed=return_samples(book,p-a,opt['return_independent'])
        upper,_=joined(np.moveaxis(f,-2,1),fixed)
        key=[W.tag(pars),lev,aid(C.c),C.width,C.blend,j]
        m=book.unit('complete_closed_coaxial_shell_at_actual_stationary_material_labels',key,lambda:mesh(upper,p,a))
        held=m['P'][m['hold']]
        if first is None:first=held.copy()
        delta=float(np.max(abs(held-first)))
        if delta>1.e-9:raise ArithmeticError('pointwise rigid grip moved')
        name='shell-'+sha(raw(key))[:20]+'.ply';file=root/name
        if not file.exists():file.write_bytes(ply(m))
        if file.stat().st_size>=5_000_000:raise ArithmeticError('phase mesh exceeds size limit')
        out.append(dict(file=name,bytes=file.stat().st_size,phase=a,grip=delta,
            points=aid(m['P']),faces=aid(m['F']),full_tiny_mark_offsets=aid(m['marked_height_offset'])))
    return out

def solve(book,root,opt,pins):
    cp=root/'checkpoint.json';st=json.loads(cp.read_bytes()) if cp.exists() else dict(
        level=0,it=0,labels=[],q=[],warm=None,accepted=[],trials=[],levels=[],frozen=None,next=['complete paid parent'])
    save=lambda:put(cp,st)
    save();old=parent(root,pins);W=World(book,old,opt);st['parent']=old;st['clocks']={**W.profile,'knots':W.profile['knots'].tolist()};save()
    for n in range(st['level'],len(opt['levels'])):
        lev=opt['elliptic'][n];labs=label_set(*opt['levels'][n])
        prior=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
        q=np.array([prior.get(k,0.) for k in labs])
        if st['warm'] is None:
            C,sol,guard,r=state(book,W,(labs,q),opt,n,None)
            st['warm']=dict(name='certified narrow waist with two-ended physical space',q=q.tolist(),
                rows=[a[4] for a in r],reference_reach=.085,diameter_upper=2.784,
                witness_lower=.84,whole_fixed_return=True,immutable_R892_source=old['identity'])
        st.update(level=n,labels=list(map(list,labs)),q=q.tolist());save()
        for j in range(st['it'],opt['iterations'][n]):
            pars=labs,q;C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
            cards=[v[4] for v in r]
            if st['frozen'] is None and max(c['worst_eta'] for c in cards)<opt['freeze_eta']:
                st['frozen']=freeze_record(W,pars,lev,C,opt);st['freeze_reason']='design tolerance';save()
                C,sol,guard,r=state(book,W,pars,opt,n,st['frozen']);cards=[v[4] for v in r]
            st.update(score=cards,next=['full signed bridge operator',n,j]);save()
            x,p,r0,g,_=r[0];op,ch=complete_operator(book,W,pars,lev,opt,x,p,st['frozen'],r0,g,C)
            st['operator']=dict(shape=list(op['J'].shape),labels=list(map(list,labs)),singular=op['s'].tolist(),checks=ch)
            save()
            if max(max(d['row'],d['six']) for d in ch)>opt['tolerance']:
                st['directional_failure']=[n,j,ch];save();break
            accepted=False
            for lam in opt['dampings']:
                def change():
                    s=op['s'];v=-(op['Vh'].T@(op['b']*s/(s*s+(lam*max(1.e-12,s[0]))**2)))
                    return v*min(1.,opt['trust'][n]/max(1.e-15,np.linalg.norm(v)))
                v=book.unit('full_two_ended_waist_changing_proposal',[W.tag(pars),n,j,
                              None if st['frozen'] is None else st['frozen']['identity'],lam],change)
                for rate in opt['rates']:
                    z=q+rate*v;pp=labs,z
                    try:
                        C1,s1,g1,rr=state(book,W,pp,opt,n,st['frozen']);sc=[a[4] for a in rr]
                        rec=dict(rows=sc,guard=g1);ok=allows(cards,sc,opt)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:ok=False;rec=dict(error=str(e))
                    st['trials'].append(dict(q=aid(z),level=n,it=j,lambda_factor=lam,rate=rate,
                                             accepted=bool(ok),**rec));save()
                    if ok:
                        q=z;st.update(q=q.tolist(),it=j+1,score=sc);st['accepted'].append([n,j,aid(q)])
                        save();accepted=True;break
                if accepted:break
            if not accepted:break
        pars=labs,q;C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
        if st['frozen'] is None and n>=opt['last_design_level']:
            st['frozen']=freeze_record(W,pars,lev,C,opt);st['freeze_reason']='fixed design boundary';save()
            C,sol,guard,r=state(book,W,pars,opt,n,st['frozen'])
        C2,s2,g2,rr=state(book,W,pars,opt,n,st['frozen'],opt['independent_elliptic'][n],False)
        x,p,z,_,card=r[-1];x2,p2,z2,_,card2=rr[0]
        if not np.array_equal(x,x2) or not np.array_equal(p,p2):raise ValueError('independent material coordinates differ')
        key=[W.tag(pars),lev,opt['independent_elliptic'][n],aid(C.c),aid(C2.c),
             None if st['frozen'] is None else st['frozen']['identity']]
        delta=book.unit('actual_same_label_independent_Ritz_and_fixed_donor_differences',key,
                       lambda:dict(six=z2['six']-z['six'],metric=z2['m']['rows']-z['m']['rows']))
        st['models']=snapshots(book,root,W,pars,lev,C,opt)
        st['levels'].append(dict(level=n,score=[v[4] for v in r],independent_elliptic=card2,
             capacity=sol['capacity'],second_capacity=s2['capacity'],raw_floor=guard,second_raw_floor=g2,
             same_labels_six=float(np.max(abs(delta['six']))),same_labels_metric=float(np.max(abs(delta['metric']))),
             stationary_return_exact_independent_of_q=True))
        st.update(level=n+1,it=0,q=q.tolist(),score=[v[4] for v in r]);save()
    st['next']=None;save();return st

def main():
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--request-path',type=Path,required=True);a=p.parse_args()
    req=json.loads(a.request_path.read_bytes());opt=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('changed full material config')
    root=Path('r896-paid-state');root.mkdir(exist_ok=True)
    ident=sha(raw([opt,req['source_sha256'],req['scope']['r892_complete'],req['scope']['r891_complete']]))
    path=root/'identity.json'
    if path.exists() and json.loads(path.read_bytes())['identity']!=ident:raise ValueError('different scientific identity')
    put(path,dict(identity=ident,source_sha256=req['source_sha256'],parent=req['scope']['r892_complete']))
    book=Book(root,ident,opt['seconds']);failed=None;begin=monotonic_ns()
    try:st=solve(book,root,opt,req['scope']['r892_complete'])
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
        failed=type(err).__name__+': '+str(err);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,exact_next_operand=book.next,checked_error=failed,new_units=book.new,
        reused=book.old,exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,
        original_complete=req['scope']['r892_complete'],entire_old_archives_preserved=True,
        continuous_isometry_certified=False)
    put(root/'final.json',out);short=dict(out)
    short['current']={k:v for k,v in st.items() if k not in ('trials','warm','labels','models','parent','frozen')}
    short['frozen_identity']=None if st.get('frozen') is None else st['frozen']['identity']
    print('R896_FINAL '+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
