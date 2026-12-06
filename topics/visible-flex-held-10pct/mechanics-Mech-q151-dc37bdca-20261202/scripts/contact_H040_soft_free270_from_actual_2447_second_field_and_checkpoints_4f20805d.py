"""Continue the measured H040 surface-peak field and store each original scalar material trial tile."""
import argparse
import inspect
import json
from pathlib import Path
import traceback
from types import FunctionType
import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as original
import numpy as np

HERE=Path(__file__).resolve()
check,raw,digest,save=original.check,original.raw,original.digest,original.save
PHYSICAL='343c58985ea2511c843e3e77e2fe8f77e38931a83f8726e261b44f8573de647d'
ACCUMULATOR='800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'


def once(body, before, after):
    check(body.count(before)==1,'Changed original numerical operation: '+before)
    return body.replace(before,after)


def restore(a,p):
    reg=json.loads(a.resume.read_bytes())
    check(digest(a.resume)==a.resume_sha256 and digest(original.BASE/reg['receipt_path'])==reg['receipt_sha256'],
          'Different signed original restart')
    meta=json.loads((original.BASE/reg['receipt_path']).read_bytes())
    genuine=digest(Path(original.__file__))
    expected=digest(HERE)
    check(meta['script_sha256'] in (genuine,expected) and genuine==PHYSICAL,
          'Different source for local 2447-coordinate equilibrium')
    if meta['script_sha256']==genuine:
        check((reg['artifact_id'],reg['zip_bytes'],reg['zip_sha256'],reg['checkpoint'],reg['x_sha256'])==
              (15997198770,485050,'ab1c61de5dba0e560544a0d760176c5abea836e4c1d52ce6ce274ccbd2a2d84f',
               '34311314fe0c02b63ea5f670f7cbe6bce28825fcf3db8f7cde78dc5d1ca95f3f',
               '565b7ca0a07c128e5e693d21ea8134189efbe71e68df1c68eba74a5f1a064ecb') and
              meta['outputs']['peak_field/saved_g5_'+reg['x_sha256']+'.npz']['sha256']==reg['gradient'],
              'Different original second accepted point and complete G5 derivative')
    owner=Path(original.__file__) if meta['script_sha256']==genuine else HERE
    fn=BASE_RESTORE
    bound=FunctionType(fn.__code__,dict(fn.__globals__,HERE=owner),fn.__name__,fn.__defaults__,fn.__closure__)
    bound(a,p)
    ptr=json.loads((a.out/'peak_field/progress.json').read_bytes())
    check((reg['x_sha256'],reg['d_sha256'],reg['checkpoint'])==(ptr['x_sha256'],ptr['d_sha256'],ptr['state_sha256'])
          and digest(a.out/'peak_field'/ptr['file'])==ptr['state_sha256'] and ptr['rule']=='g5t4096',
          'Different restored held state')
    save(a.out/'received_2447_material_cursor.json',dict(archive=reg['artifact_id'],state=ptr['state_sha256'],
         x=ptr['x_sha256'],g=reg['gradient'],projected_inf=ptr['observed']['projected_inf']))


BASE_RESTORE=original.restore


def checked_scalar():
    import contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d as source
    import contact_parent_stream_rule_4f20805d as kernel
    check(digest(Path(source.__file__))==ACCUMULATOR and digest(Path(kernel.__file__))==source.STREAM,
          'Different measured material summation')
    body=inspect.getsource(source.accumulator)
    for old,new in [
        ('stream.size == 2439 and ctrl.W.shape == (2439,2433)','stream.size == 2451 and ctrl.W.shape==(2451,2445)'),
        ('len(stream.u) == 8192','len(stream.u) == 4096'),
        ("folder/'independent/g5t8192'","folder"),
        ('endpoint=ENDPOINT,',"endpoint=terminal['candidate'],")]:
        body=once(body,old,new)
    scope=dict(source.accumulator.__globals__,HERE=HERE)
    exec(compile(body,str(HERE)+'::material_sums','exec'),scope)
    return scope['accumulator']


class Trials:
    def __init__(self,folder,ctrl,rule,contract,origin):
        from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
        self.pack,self.unpack=packed,unpack
        self.ctrl,self.rule,self.origin=ctrl,rule,origin
        self.scalar=checked_scalar()
        self.folder=folder/'current_4096_trials'
        self.folder.mkdir(parents=True,exist_ok=True)
        self.frame=dict(operator=ctrl.operator_identity,contract=contract,theta=ctrl.theta,
                        W=raw(ctrl.W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference),requested=rule.name)
        check((ctrl.soft,ctrl.p.end,ctrl.p.h,ctrl.shell.size,ctrl.W.shape,ctrl.A.shape,rule.name)==
              (True,'free',.4,2451,(2451,2445),(6,2451),'g5t4096'),'Different physical grip or source')

    def entry(self,x,d):
        folder=self.folder/('source_'+raw(x)+'_'+raw(d))
        folder.mkdir(exist_ok=True)
        return folder/'direction.npz',dict(frame=self.frame,x=raw(x),d=raw(d))

    def proposal(self, x, d, v):
        path,key=self.entry(x,d)
        if not path.is_file():
            return None
        arrays,meta=self.unpack(path,key)
        delta=arrays['direction']
        check(delta.shape==v[1].shape==(2447,) and np.isfinite(delta).all() and
              np.allclose(arrays['projected'],v[1],rtol=2e-7,atol=2e-8) and
              abs(arrays['energy'][0]-v[0])<2e-8 and meta['search'] in ('g5t512','g5t4096'),
              'Different resumed physical trial direction')
        return (delta,meta['shift'],meta['quadratic'],meta['radius'],meta['search'],meta['at'],
                meta['assemblies'],meta['age'],meta['bad'],dict(active_set_sha256=meta['active']))

    def remember(self,x,d,v,delta,shift,quad,radius,search,at,assemblies,age,bad,meta):
        path,key=self.entry(x,d)
        self.pack(path,key,dict(direction=delta,projected=v[1],energy=np.array([v[0]])),
                  shift=float(shift),quadratic=float(quad),radius=float(radius),search=search,at=at,
                  assemblies=assemblies,age=age,bad=bad,active=meta['active_set_sha256'])

    def clear(self,x,d):
        path,_=self.entry(x,d)
        path.unlink(missing_ok=True)

    def evaluate(self,x,d):
        ctrl,rule=self.ctrl,self.rule
        if raw(x) in rule.values:
            return ctrl.read(rule,x,d)
        folder=self.folder/('tiles_'+raw(x)+'_'+raw(d))
        header=dict(final=dict(x_sha256=raw(x),d_sha256=raw(d)),operator=ctrl.operator_identity,
                    origin=self.origin,candidate=raw(x))
        before=rule.stream.evaluate
        try:
            self.scalar(folder,ctrl,header,rule.stream)
            return ctrl.read(rule,x,d)
        finally:
            rule.stream.evaluate=before


def solver_body(body):
    start='            t=monotonic()'
    end='            if not np.isfinite(slope) or slope>=0:'
    check(body.count(start)==body.count(end)==1,'Different original proposal loop')
    i,j=body.index(start),body.index(end)
    inner=body[i:j]
    original=''.join('    '+line if line.strip() else line for line in inner.splitlines(keepends=True))
    beginning="""            parent_x,parent_d=x,d
            resumed=trials_book.proposal(x,d,v)
            if resumed is None:
"""
    tail="""                quad=float(delta@H@delta) if np.isfinite(slope) and slope<0 else 0.
                if np.isfinite(slope) and slope<0:
                    trials_book.remember(x,d,v,delta,shift,quad,radius,tangent_rule,at,assemblies,age,bad,meta)
            else:
                delta,shift,quad,radius,tangent_rule,at,assemblies,age,bad,meta=resumed
                slope=float(delta@v[1]);trials=[];accepted=False
"""
    body=body[:i]+beginning+original+tail+body[j:]
    body=once(body,'try:trial=ctrl.read(high,px,pd)','try:trial=trials_book.evaluate(px,pd)')
    body=once(body,'*(delta@H@delta)','*quad')
    body=once(body,'            if not accepted:\n                bad+=1;',
              '            trials_book.clear(parent_x,parent_d)\n            if not accepted:\n                bad+=1;')
    return body


def measured(solver,reader,folder,ctrl,rule,start,seed,origin,contract,guard,make,face):
    check(digest(Path(inspect.getsourcefile(solver)))=='feb08079b495f13860d15d1b11e22d99c5e866b076d60df168435aa9ce7d7179'
          and digest(Path(inspect.getsourcefile(reader)))=='c1ded65f5cfba3b6f9b5711f0cc39a274ad3abb16de72e0d963072e49b9c422b',
          'Different equilibrium assembly or face measurement')
    book=Trials(folder,ctrl,rule,contract,origin)
    body=once(inspect.getsource(reader),'scope=dict(original_solver.__globals__)',
              'body=solver_body(body)\n    scope=dict(original_solver.__globals__,trials_book=book)')
    env=dict(reader.__globals__,solver_body=solver_body,book=book)
    exec(compile(body,str(HERE)+'::measure','exec'),env)
    return env['correct_and_read'](solver,folder,ctrl,rule,start,seed,origin,contract,guard,make,face)


def run(a):
    check(digest(Path(original.__file__))==PHYSICAL,'Different 2447-coordinate producer')
    body=once(inspect.getsource(original.run),'terminal,face=correct_and_read(original_solver,',
              'terminal,face=measured(original_solver,correct_and_read,')
    env=dict(original.run.__globals__,measured=measured,restore=restore)
    exec(compile(body,str(HERE)+'::original_producer','exec'),env)
    return env['run'](a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan','resume'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('plan','resume'):
        parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as error:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_2447_source_trials.json',dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-5200:]))
        raise
