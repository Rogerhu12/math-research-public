"""New odd meridian Dirichlet-to-growth counts in the original exact threefold bracket."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,ZERO,DEN
from r935_signed_meridian_energy_gaps_by_two_oriented_sturm_counts import transition,differential,sign


def dirichlet_shot(b,k,lam,cfg):
    gamma=Q(k*k-1)/(1-lam)
    positive_ceiling=1/Q(b.a,DEN)-2
    z=Q(0)
    # Normalized physical state (f,f'/k)=(0,1). The just-right sign is positive.
    state=(1,ZERO,1)
    previous_z=Q(0)
    previous_sign=1
    brackets=[];nodes=[];failures=[]
    while z<Q(cfg['last_center']):
        step=min(Q(1,cfg['steps_per_unit']),Q(cfg['last_center'])-z)
        while True:
            try:
                state=transition(b,k,gamma,z,step,state,cfg)
                break
            except ValueError as ex:
                failures.append([str(z),str(step),str(ex)])
                if step<=Q(1,cfg['smallest_step_denominator']):
                    return dict(proved=False,exception=str(ex),nodes=nodes,refinements=failures)
                step/=2
        z+=step
        i,ratio,orientation=state
        value=orientation if i==0 else orientation*sign(ratio)
        if gamma*positive_ceiling*(z-previous_z)**2>=9:
            return dict(proved=False,exception='uncertain zero separation',nodes=nodes,refinements=failures)
        if value:
            if value!=previous_sign:
                if previous_z==0:
                    raise ArithmeticError('the zero at the equator and a second zero contradict the separation bound')
                brackets.append([str(previous_z),str(z)])
            previous_z,previous_sign=z,value
        _,H=differential(b,z,gamma)
        nodes.append([str(z),i,ratio.serialized(),orientation,value])
        if H.b<0 and ratio.a>0 and value:
            return dict(proved=True,energy=str(lam),end=str(z),signed_H=H.serialized(),nodes=nodes,
                        zeros=len(brackets),zero_brackets=brackets,refinements=failures)
    return dict(proved=False,exception='did not reach the pole growth cone',nodes=nodes,refinements=failures)


def run(cfg,parent,out):
    start=time.monotonic_ns();io_ns=0
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],parity='odd at the original equator, transported by U',new_channels={})
    def save():
        doc['exclusive_science_ns']=time.monotonic_ns()-start-io_ns
        def write():
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads(parent.read_text()))
        if old['exclusive_science_ns']!=cfg['signed_archive']['fee'] or old['restored_H1_gap_count']!=20:
            raise ValueError('wrong paid whole-ground bracket')
        lo,hi=map(Q,old['true_ground_interval']);b=Box.bounds(lo,hi)
        doc.update(source=cfg['signed_archive'],ground=[str(lo),str(hi)],previous_even_count=20);save()
        spec=cfg['opposite_parity']
        for k in spec['harmonics']:
            row=dict(proved=False,attempts=[]);doc['new_channels'][k]=row
            for width in spec['gap_radii']:
                d=Q(width)
                left=dirichlet_shot(b,k,-d,spec)
                right=dirichlet_shot(b,k,d,spec)
                row['attempts'].append(dict(width=width,left=left,right=right));save()
                if left['proved'] and right['proved'] and left['zeros']==right['zeros']:
                    row.update(proved=True,inverse_energy_upper=str(1/d),common_count=left['zeros']);break
            print('PROJECTIVE_ODD_BOUND',k,row['proved'],row.get('inverse_energy_upper'),
                  [(a['width'],a['left'].get('zeros'),a['right'].get('zeros'),
                    a['left'].get('exception'),a['right'].get('exception')) for a in row['attempts']],flush=True)
            save()
        doc['status']='returned all new opposite-parity attempts';save()
        print('OPPOSITE_PARITY_COMPLETE',sum(v['proved'] for v in doc['new_channels'].values()),
              len(doc['new_channels']),doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','inputs','output'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.inputs,args.output)
