"""Record exact meridian labels, whole-initial rolling bounds and the fourth-mode spectral conclusion."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import isolate
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import cover


def main(config,out):
    start=time.process_time_ns()
    io_ns=0;out.mkdir(parents=True,exist_ok=True)
    doc=dict(identity=config['identity'],original_binary_material=config['original_binary_material'],
             true_material='unique zero of the lowest twofold meridian eigenvalue; continuum material',
             tests=[],continuous_macro_qualification=False,costs={},outcome='in progress')
    def save():
        nonlocal io_ns
        doc['exclusive_science_ns']=max(0,time.process_time_ns()-start-io_ns)
        t=time.process_time_ns()
        text=json.dumps(doc,separators=(',',':'),sort_keys=True,allow_nan=False)+'\n'
        tmp=out/'summary.tmp';tmp.write_text(text);tmp.replace(out/'summary.json')
        io_ns+=time.process_time_ns()-t
    def record(d):
        doc['tests'].append(d);save()
        print('MERIDIAN_TEST',d['b'],d['ground_sign'],d['collocation_attempts'],flush=True)
    def pay(name,fn):
        begin=time.process_time_ns();before=io_ns
        try:return fn()
        finally:doc['costs'][name]=time.process_time_ns()-begin-(io_ns-before)
    save()
    try:
        info=pay('new regular-pole collocation proposals and rational whole-meridian sign enclosures',
                 lambda:isolate(config,record));doc['isolation']=info
        if info['isolated']:
            l,r=map(Q,info['bracket'])
            rolling=pay('all physical normal chords on the whole new enclosed continuum parameter interval',
                        lambda:cover(l,r,Q(config['tau']),config['cover_budget']))
            doc.update(initial_rolling=rolling,
                      continuum_second_order_bending_proved=info['m4_invertible_range'],
                      strict_initial_thickness=bool(rolling['whole_initial_reach'] and Q(rolling['tau'])>Q(1,5)))
            print('UNIQUE_CONTINUUM_ROOT',info,rolling,flush=True)
        doc['outcome']='finite certificate schedule complete'
    except Exception as ex:
        doc['outcome']=repr(ex);save();raise
    save()
    print('GROUND_CERTIFICATE_FINAL',doc['exclusive_science_ns'],len(doc['tests']),
          hashlib.sha256((out/'summary.json').read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.output)
