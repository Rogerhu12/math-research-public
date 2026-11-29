"""Whole R897 candidate family with the co-axial return, marked discs and both prescribed port circles."""
import argparse,json,zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,raw,sha,aid,put,unpack
from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,Growth,Extrema
from r896_entire_closed_shell_contacts_and_stationary_return import full_geo,return_samples,joined,mesh,ply
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import make_labels,LFT,RGT,END,E
from r897_full_two_wing_material_and_moving_shape_observations import World,read,summary
from r897_both_unfilled_wing_operators_and_cone_shape_derivative import operator
from r897_paid_whole_circle_certificate_and_material_trace_debits import sectors,compare_registered_points

def parent(root,pins):
    base=root/'originals';rec=json.loads((base/'r896-receipt.json').read_bytes())
    if rec['pins']!=pins:raise ValueError('different complete R896 source')
    with zipfile.ZipFile(base/'r896.zip') as z:
        full=json.loads(z.read(rec['final_member']));st=full['current']
    with np.load(base/'paid-clocks.npz',allow_pickle=False) as z:
        meta=json.loads(z['meta'].tobytes())
        if meta['id']!=rec['clock_token'] or meta['identity']!=pins['identity'] or 'failure' in meta:
            raise ValueError('different original paid clock calculation')
        paid=unpack(meta['value'],z)
    clock=TwoClocks.__new__(TwoClocks);clock.left,clock.right=paid['waist']
    def restore(r):
        g=Growth.__new__(Growth);g.__dict__.update(r['data'])
        g.E=Extrema.__new__(Extrema);g.E.__dict__.update(r['envelope']);return g
    clock.inner,clock.outer=map(restore,paid['coefficients'])
    return clock,list(zip(map(tuple,st['labels']),map(float,st['q']),strict=True)),dict(
        pins=pins,ancestor=rec['ancestor'],paid_units=rec['paid_original_units'],
        paid_ns=rec['paid_original_exclusive_ns'],clock_token=rec['clock_token'],accepted=st['accepted'],
        labels=st['labels'],q=st['q'],frozen=st['frozen'],actual_next=st['next'],
        checks=st.get('operator',{}).get('checks'),error=full['checked_error'])

def grid(n,m,independent=False):
    t=np.arange(n)/(n-1)
    if independent:t[1:-1]+=.11*np.sin(np.pi*t[1:-1])/(n-1)
    z=.5*(1-np.cos(np.pi*t))
    # Both tiny three-jet matching layers and their inner edges receive actual material labels.
    x=np.unique(np.r_[LFT*z,LFT+(RGT-LFT)*z,RGT+(END-RGT)*z,
                      [v+j*E for v,j in ((0,.5),(0,1),(LFT,-1),(LFT,-.5),
                       (RGT,.5),(RGT,1),(END,-1),(END,-.5))]])
    x[0]=0.;x[-1]=END
    p=2*np.pi*(np.arange(m)+(.157 if independent else 0))/m
    return x,p

def state(W,par,opt,n,frozen,fine):
    x,p=grid(*(opt['independent'] if fine else opt['work'])[n],independent=fine)
    v=read(W,par,x,p,frozen,opt['cut_angles'][int(fine)],opt['return_orders'][int(fine)])
    key=[W.tag(par),aid(x),aid(p),opt['cut_angles'][int(fine)],opt['return_orders'][int(fine)]]
    geo=W.book.unit('all_real_curvatures_and_both_ordered_ball_contacts_of_the_complete_surface',key,
                    lambda:full_geo(v['six'],p,v['fixed'],x,v['cut']))
    ft=None if frozen is None else frozen['identity']
    info=W.book.unit('both_whole_material_wings_and_known_band_finite_merit',[key,ft],
                     lambda:summary(v,geo,opt['weights']))
    return x,p,v,geo,info

def snapshots(W,par,opt,root):
    x,p=grid(7,36);first=None;records=[]
    for j,phase in enumerate(opt['phases']):
        X,T=np.meshgrid(x,p-phase,indexing='ij')
        f=W.read(par,X,T)['six'];ret=return_samples(W.book,p-phase,15)
        body,err=joined(np.moveaxis(f,-2,1),ret)
        key=[W.tag(par),j,float(phase),aid(x),aid(p)]
        m=W.book.unit('physical_phase_on_all_labels_of_the_closed_R897_surface',key,lambda:mesh(body,p,phase))
        held=m['P'][m['hold']]
        if first is None:first=held.copy()
        elif np.max(abs(held-first))>1.e-10:raise ValueError('pointwise grip failed')
        name='closed-'+sha(raw(key))[:24]+'.ply';path=root/name
        if not path.exists():path.write_bytes(ply(m))
        if path.stat().st_size>=5_000_000:raise ValueError('oversize physical phase mesh')
        records.append(dict(file=name,bytes=path.stat().st_size,phase=phase,
            fixed_grip_debit=float(np.max(abs(held-first))),marked_offsets=aid(m['marked_height_offset'])))
    return records

def run_certificate(W,par,opt,st,save,limit):
    key=sha(raw(W.tag(par)));rec=st['ports'].setdefault(key,dict(sectors={},points={},pending=None))
    book=W.book;end=book.end
    if monotonic_ns()>=end:raise Pause
    book.end=min(end,monotonic_ns()+int(limit*1e9))
    try:
        compare_registered_points(W,par,opt,rec['points'],save)
        sectors(book,par,opt,rec['sectors'],save);rec['pending']=None
    except Pause:
        rec['pending']=book.next
        if monotonic_ns()>=end:raise
    finally:book.end=end;save()

def eligible(a,b,opt):
    return all(y['value']<x['value']*(1-1e-8) and y['worst_eta']<=1.012*x['worst_eta']+1e-7
               and y['geometry']<=max(x['geometry']+1.e-8,opt['geometry_slack'])
               and y['path_deficit']<=x['path_deficit']+.0005 for x,y in zip(a,b,strict=True))

def solve(book,root,req,opt):
    cp=root/'checkpoint.json';st=json.loads(cp.read_bytes()) if cp.exists() else dict(
        level=0,it=0,q=[],labels=[],accepted=[],levels=[],trials=[],ports={},warm=None,frozen=None,next=['R896 original'])
    def save():put(cp,st)
    save();clock,old,info=parent(root,req['scope']['r896_complete']);st['parent']=info;save()
    W=World(book,clock,sha(raw([opt['world_id'],info['pins']['identity']])),opt,old)
    for n in range(st['level'],len(opt['levels'])):
        labs=make_labels(*opt['levels'][n],inherited=W.old is not None)
        prior=dict(zip(map(tuple,st['labels']),st['q'],strict=True));q=np.array([prior.get(k,0.) for k in labs])
        if st['warm'] is None:
            candidates=[('new_centered_third_harmonic',q.copy())]
            if W.old is not None:
                p=q.copy();p[0]=1.;candidates.append(('actual_parent_residual_on_both_wings',p))
            state_rows=[]
            for title,v in candidates:
                try:
                    cards=[state(W,(labs,v),opt,n,None,f)[-1] for f in (False,True)]
                    state_rows.append((cards[1]['value'],title,v,cards))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    st['trials'].append(dict(warm=title,error=str(e)));save()
            if not state_rows:raise ValueError('no initial material field completed both full grids')
            _,title,q,first=min(state_rows,key=lambda v:v[0])
            st['warm']=dict(selected=title,options=[dict(name=t,q=v.tolist(),score=c) for _,t,v,c in state_rows])
        st.update(level=n,q=q.tolist(),labels=list(map(list,labs)));save()
        if n==0 and not st.get('initial_ports_attempted'):
            st['next']=['true two-port interval read and floating six-jet debit',0];save()
            run_certificate(W,(labs,q),opt,st,save,opt['first_certificate_seconds'])
            st['initial_ports_attempted']=True;save()
        for j in range(st['it'],opt['iterations'][n]):
            par=labs,q
            rows=[state(W,par,opt,n,st['frozen'],f) for f in (False,True)]
            cards=[v[-1] for v in rows]
            if st['frozen'] is None and max(v['worst_eta'] for v in cards)<opt['freeze_eta']:
                st['frozen']=W.freeze(par);st['freeze_reason']='design tolerance';save()
                rows=[state(W,par,opt,n,st['frozen'],f) for f in (False,True)];cards=[v[-1] for v in rows]
            x,p,v,g,_=rows[0];st.update(next=['complete new signed operator and direction tests',n,j],score=cards);save()
            op,chk=operator(W,par,x,p,v,g,st['frozen'],opt,n)
            st['operator']=dict(shape=list(op['J'].shape),singular=op['s'].tolist(),checks=chk,labels=st['labels']);save()
            tested=('row','six','physical_cuts','mean','port_absolute')
            failures=[dict(seed=seed,component=k,error=d[k]) for seed,d in zip(opt['seeds'],chk,strict=True)
                      for k in tested if not np.isfinite(d[k]) or d[k]>opt['tolerance']]
            if failures:
                st['levels'].append(dict(level=n,it=j,complete_direction_failed=chk,failed_components=failures));save();break
            accepted=False
            for lam in opt['dampings']:
                def proposal():
                    s=op['s'];d=-op['Vh'].T@(op['b']*s/(s*s+(lam*max(s[0],1.e-12))**2))
                    return d*min(1.,opt['trust'][n]/max(np.linalg.norm(d),1e-15))
                key=[W.tag(par),n,j,lam,None if st['frozen'] is None else st['frozen']['identity']]
                direction=book.unit('new_all_spatial_and_material_trial_in_the_two_unfilled_wings',key,proposal)
                for rate in opt['rates']:
                    q1=q+rate*direction
                    try:
                        candidate=[state(W,(labs,q1),opt,n,st['frozen'],f)[-1] for f in (False,True)]
                        ok=eligible(cards,candidate,opt);rec=dict(score=candidate)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:ok=False;rec=dict(error=str(e))
                    st['trials'].append(dict(level=n,iteration=j,damping=lam,rate=rate,q=aid(q1),accepted=ok,**rec));save()
                    if ok:
                        q=q1;st.update(q=q.tolist(),it=j+1,score=candidate);st['accepted'].append([n,j,aid(q)])
                        accepted=True;save();break
                if accepted:break
            if not accepted:break
        par=labs,q
        if st['frozen'] is None and n>=opt['last_design_level']:
            st['frozen']=W.freeze(par);st['freeze_reason']='fixed design boundary';save()
        st['score']=[state(W,par,opt,n,st['frozen'],f)[-1] for f in (False,True)]
        st['models']=snapshots(W,par,opt,root);st['levels'].append(dict(level=n,score=st['score']))
        st.update(level=n+1,it=0,q=q.tolist());save()
    st['next']=['all remaining true analytical port enclosures for the actual final world'];save()
    run_certificate(W,(list(map(tuple,st['labels'])),np.array(st['q'])),opt,st,save,opt['seconds'])
    st['next']=None;save();return st

def main():
    a=argparse.ArgumentParser();a.add_argument('--config',type=Path,required=True);a.add_argument('--request-path',type=Path,required=True)
    cli=a.parse_args();req=json.loads(cli.request_path.read_bytes());opt=json.loads(cli.config.read_bytes())
    if sha(cli.config.read_bytes())!=req['source_sha256'][str(cli.config)]:raise ValueError('unbound R897 configuration')
    root=Path('r897-paid-state');root.mkdir(exist_ok=True)
    ident=sha(raw([opt,req['source_sha256'],req['scope']['r896_complete'],req['scope']['r892_complete']]))
    ip=root/'identity.json'
    if ip.exists() and json.loads(ip.read_bytes())['identity']!=ident:raise ValueError('different whole-world identity')
    put(ip,dict(identity=ident,source_sha256=req['source_sha256'],parent=req['scope']['r896_complete']))
    book=Book(root,ident,opt['seconds']);begin=monotonic_ns();failed=None
    try:st=solve(book,root,req,opt)
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
        failed=type(e).__name__+': '+str(e);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,checked_error=failed,exact_next_operand=book.next,new_units=book.new,reused=book.old,
        exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,
        parent=req['scope']['r896_complete'],analytic_middle_exact=True,whole_surface_continuous_certificate=False)
    put(root/'final.json',out);short=dict(out)
    short['current']={k:v for k,v in st.items() if k not in ('ports','parent','models','trials','levels','warm','frozen','labels')}
    short['frozen_identity']=None if st.get('frozen') is None else st['frozen']['identity']
    short['certificate_counts']={k:dict(visited_sectors=len(v['sectors']),covered_sectors=sum(x['covered'] for x in v['sectors'].values()),
        unresolved_sectors=sum(not x['covered'] for x in v['sectors'].values()),
        unresolved_raw_panels=sum(len(x['pending']) for x in v['sectors'].values()),
        completed_point_comparisons=sum('unresolved' not in x for x in v['points'].values()),
        unresolved_point_comparisons=sum('unresolved' in x for x in v['points'].values()),
        not_yet_visited_sectors=2*opt['certified_sectors']-len(v['sectors']),pending_operand=v['pending'])
        for k,v in st['ports'].items()}
    print('R897_FINAL '+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
