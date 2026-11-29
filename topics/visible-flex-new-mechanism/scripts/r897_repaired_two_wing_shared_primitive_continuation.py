"""Continue the original full R897 solve at its first missing outward integral block."""
import argparse,io,json,zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,raw,sha,aid,put,unpack
from r896_complete_two_speed_clocks_and_cone_free_waist import TwoClocks,Growth,Extrema
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import make_labels
from r897_full_two_wing_material_and_moving_shape_observations import World
from r897_both_unfilled_wing_operators_and_cone_shape_derivative import operator
from r897_actual_whole_two_wing_immutable_band_and_closed_shell_solver import state,snapshots,eligible
from r897_repaired_whole_circle_certificate_and_material_trace_debits import sectors,compare_registered_points


class Continuation(Book):
    def __init__(self,root,ident,seconds,receipt,archive):
        super().__init__(root,ident,seconds)
        self.ancestor=receipt;self.archive=archive;self.hits=0;self.first_new=None
        self.previous={row[0] for row in map(json.loads,(root/'originals'/'failed-cost.jsonl').read_bytes().splitlines())}
        self.restarted=(root/'cost.jsonl').exists()
    def unit(self,kind,key,call):
        ancestor=self.ancestor
        token=sha(raw([ancestor['identity'],kind,key]))
        if token in self.previous:
            start=monotonic_ns()
            try:
                with np.load(io.BytesIO(self.archive.read(ancestor['prefix']+'units/'+token+'.npz')),allow_pickle=False) as z:
                    meta=json.loads(z['meta'].tobytes())
                    if meta['id']!=token or meta['identity']!=ancestor['identity'] or meta['kind']!=kind or raw(meta['key'])!=raw(key):
                        raise ValueError('incompatible retained parent operand')
                    if 'failure' in meta:raise ValueError(meta['failure'])
                    self.hits+=1;return unpack(meta['value'],z)
            finally:self.io+=monotonic_ns()-start
        if self.first_new is None:
            self.first_new=[kind,key]
            if not self.restarted and raw(self.first_new)!=raw(ancestor['first_unpaid']):
                raise ValueError('first new calculation is not the failed original operand')
        return super().unit(kind,key,call)

def parent(root,pins):
    base=root/'originals';rec=json.loads((base/'r896-receipt.json').read_bytes())
    st=json.loads((base/'failed-checkpoint.json').read_bytes());info=st['parent']
    if rec['pins']!=pins or info['pins']!=pins or info['clock_token']!=rec['clock_token']:
        raise ValueError('different original R896 donor')
    with np.load(base/'paid-clocks.npz',allow_pickle=False) as z:
        meta=json.loads(z['meta'].tobytes())
        if meta['id']!=rec['clock_token'] or meta['identity']!=pins['identity'] or 'failure' in meta:
            raise ValueError('different original paid clock')
        paid=unpack(meta['value'],z)
    clock=TwoClocks.__new__(TwoClocks);clock.left,clock.right=paid['waist']
    def restore(r):
        g=Growth.__new__(Growth);g.__dict__.update(r['data'])
        g.E=Extrema.__new__(Extrema);g.E.__dict__.update(r['envelope']);return g
    clock.inner,clock.outer=map(restore,paid['coefficients'])
    return clock,list(zip(map(tuple,info['labels']),map(float,info['q']),strict=True)),info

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
    if sha(cli.config.read_bytes())!=req['source_sha256'][str(cli.config)]:raise ValueError('unbound original config')
    root=Path('r897-repaired-state');base=root/'originals'
    receipt=json.loads((base/'failed-receipt.json').read_bytes())
    if receipt['pins']!=req['scope']['r897_failed']:raise ValueError('wrong original113 failure receipt')
    ident=sha(raw([opt,req['source_sha256'],receipt['identity'],receipt['pins'],receipt['first_unpaid']]))
    ip=root/'identity.json'
    if ip.exists() and json.loads(ip.read_bytes())['identity']!=ident:raise ValueError('changed successor identity')
    put(ip,dict(identity=ident,source_sha256=req['source_sha256'],failed=receipt['pins'],original_parent=req['scope']['r896_complete']))
    cp=root/'checkpoint.json'
    if not cp.exists():cp.write_bytes((base/'failed-checkpoint.json').read_bytes())
    begin=monotonic_ns();failed=None
    with zipfile.ZipFile(base/'failed-r897.zip') as archive:
        book=Continuation(root,ident,opt['seconds'],receipt,archive)
        try:st=solve(book,root,req,opt)
        except Pause:st=json.loads(cp.read_bytes())
        except Exception as exc:
            failed=type(exc).__name__+': '+str(exc);st=json.loads(cp.read_bytes())
            import traceback
            traceback.print_exc()
    out=dict(identity=ident,current=st,checked_error=failed,exact_next_operand=book.next,new_units=book.new,reused=book.old,
        exclusive_scientific_ns=book.ns,archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,
        parent=req['scope']['r896_complete'],original_failed=receipt,old_exact_reads=book.hits,
        original_scientific_ns=receipt['original_ns'],original_paid_units=receipt['original_count'],first_new=book.first_new,
        analytic_middle_exact=True,whole_surface_continuous_certificate=False)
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
    print('R897_REPAIRED_FINAL '+raw(short).decode(),flush=True)
    if failed:raise RuntimeError(failed)

if __name__=='__main__':main()
