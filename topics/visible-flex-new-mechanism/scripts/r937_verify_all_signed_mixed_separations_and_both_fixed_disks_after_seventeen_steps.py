"""Transfer and refine the true all-time mixed separation and held-image bounds of the seventeen-step shape."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
from r937_transport_all_twelve_accepted_steps_on_the_actual_spatial_cells import (
    SIX,SEVEN,Controls,read_levels,checked,member)
from r937_restore_the_seventeen_actual_cartesian_updates import stages
from r937_discharge_twelve_step_mixed_cells_at_true_cartesian_labels import measure,children,CERT

REFINEMENT='db18d5ca34b6e3a4a68f67a4b408c1de01d415382b9ff603516a37b26b8b754f'


def main():
    p=argparse.ArgumentParser()
    for key in ('six','seven','twelve','seventeen','original_certificate','refined_certificate','out'):
        p.add_argument(key,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    with checked(a.original_certificate,CERT) as f:
        previous=json.loads(member(f,'summary.json'));raw=member(f,'spatial-cells.json')
        if hashlib.sha256(raw).hexdigest()!=previous['cells_sha256'] or previous['source_steps']!=12:
            raise ValueError('different twelve-step spatial partition')
        cells=json.loads(raw)
    with checked(a.refined_certificate,REFINEMENT) as f:
        refine=json.loads(member(f,'summary.json'));improved=json.loads(member(f,'new-cells.json'))
        if not refine['all_mixed_orders_and_signs_all_times'] or refine['actual_steps']!=12:
            raise ValueError('wrong twelve-step refinement')
    with checked(a.six,SIX) as f:
        b=member(f,'spatial-cells.json');s=json.loads(member(f,'summary.json'))
        if hashlib.sha256(b).hexdigest()!=s['spatial-cells_sha256']:raise ValueError('different six-step displacements')
        old={tuple(map(Q,row['cell'])):Q(row['displacement_upper']) for row in json.loads(b)}
    with checked(a.seven,SEVEN) as f:seven=json.loads(member(f,'summary.json'))
    e7=Q(seven['seventh_uniform_displacement_upper'])
    if len(old)!=2592 or set(old)!={tuple(map(Q,z[0])) for z in cells}:raise ValueError('incomplete physical partition')
    new=stages(a.seventeen);new_fields=[Controls(st) for st,_ in new];fields=[Controls(st) for st,_ in read_levels(a.twelve)]+new_fields
    more={tuple(map(Q,k)):Q(v) for k,v in improved}
    work=[];dmax=Q(0)
    for raw,_,bound in cells:
        box=tuple(map(Q,raw));debit=sum((z.bound(*box) for z in new_fields),Q(0));dmax=max(dmax,debit)
        lb=max(Q(bound),more.get(box,Q(0)))-debit;work.append((box,lb))
    D=Q(previous['diameter_upper'])+2*dmax;r=Q(3,100)*D
    # The actual exposed waist source does not move. Only its distance to the opposite image pays the new displacement.
    held=Q(previous['held_lower'])-dmax
    out=dict(run=46337777503,actual_physical_steps=17,actual_new_levels=[rec for _,rec in new],
             original_cells=len(work),new_displacement_upper=str(dmax),whole_diameter_upper=str(D),radius_upper=str(r),
             held_lower=str(held),whole_held_gate=held>Q(3,10)*D,
             two_fixed_disks_diameter_lower='47/20',whole_grip_gate=Q(47,20)>=D/5,
             stronger_single_disk_gate=Q(61,100)>D/5,whole_moving_self_reach=False,whole_metric=False,
             transported=0,refined=0,saved=0,unresolved=0,all_mixed_orders_both_signs_all_times=False)
    done=[];pending=[];low=None
    for box,base in work:
        inner=[(box,base,0)]
        while inner:
            cell,lb,depth=inner.pop();problem=None
            if lb<=2*r:
                out['refined']+=1
                try:
                    good=measure(cell,fields,old[box],e7)
                    lb=max(lb,good)
                except ArithmeticError as ex:problem=str(ex)
            elif depth==0:out['transported']+=1
            if lb>2*r:
                done.append([list(map(str,cell)),str(lb)])
                low=lb if low is None else min(low,lb)
            elif depth<5:
                inner.extend((q,lb,depth+1) for q in children(cell))
            else:pending.append([list(map(str,cell)),str(lb),problem])
    out.update(saved=len(done),unresolved=len(pending),minimum_successful_lower=str(low),
               all_mixed_orders_both_signs_all_times=not pending and Q(86,10)*r<1 and 2*r<Q(9,10))
    # The twelve-step refinement need not have stopped at original cell boundaries. Omitting
    # a tighter child estimate only widens its parent's bound; all such cells were checked anew above.
    def write(name,val):
        b=json.dumps(val,separators=(',',':')).encode();(a.out/name).write_bytes(b)
        return hashlib.sha256(b).hexdigest()
    out['discharged_sha256']=write('discharged.json',done);out['pending_sha256']=write('pending.json',pending)
    write('summary.json',out);print(json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':main()
