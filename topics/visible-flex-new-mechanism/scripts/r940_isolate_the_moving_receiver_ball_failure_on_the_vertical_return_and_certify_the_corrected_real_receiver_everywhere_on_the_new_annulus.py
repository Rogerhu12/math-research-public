"""Change the receiver radius, isolate the old physical witness and remove the vertical parameter exactly on the terminal leg."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as old

Q=old.Q
def pair(d,kind,z,s):
    X,n,_=old.state(d,kind,z,s,8)
    r=Q(1.10)
    signs=[old.dist_to_ring(old.add(X,old.mul(sign,n)),r) for sign in (-1,1)]
    signs.extend(old.dist_to_ring(X,r+sign) for sign in (-1,1))
    fullnative=X[1]-abs(n[1])>2 and X[1]>Q(2.205)
    original_budget=True
    if kind==2:
        target=Q(1.15);cost=Q(.991)
        signed=[old.dist_to_ring(old.add(X,old.mul(sign*cost,n)),target) for sign in (-1,1)]
        signed.extend(old.dist_to_ring(X,target+sign*cost) for sign in (-1,1))
        original_budget=all(value>cost**2 for value in signed)
        signs.extend(signed)
    return all(value>1 for value in signs[:4]) and original_budget,bool(fullnative),signs

def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);tic=time.perf_counter();report=[]
    old_witness=old.data(F(527,625),F(527,625))
    X,n,_=old.state(old_witness,2,Q(1),Q(0),1)
    radial=(old.sq(X[0])+old.sq(X[1]-Q(4.4))).sqrt()
    distance=abs(radial-Q(2.15))
    # Both points are on the same z=h section exactly. The receiver's outer normal is horizontal.
    assert distance<Q(.999) and radial>Q(2.15)
    print('OLD_TRUE_RECEIVER_FAILURE',str(radial),str(distance),flush=True)
    (out/'old-terminal-contact.json').write_text(json.dumps(dict(phase='527/625',s=0,z='-1.015',foot=[str(j) for j in X[:2]],radial=str(radial),distance=str(distance)))+'\n')
    g=old.data(F(1),F(1));U=g['U'];v=Q(.01)
    # The two constant-kernel-direction pencils on open neighborhoods of y=.84 and v=.01.
    # Their intersection uses the hard arc-length difference, at most ystar-.84.
    travel=g['om']*g['angle']*(1-(old.arb.pi()*v).cos())/(2*old.rate)+old.extra*v
    ceiling=(Q(.9974)-Q(.84)+g['first']+travel)/U
    assert ceiling<Q(.365) and g['first']>Q(.15)*U and U>Q(.995)
    flat=dict(width_limit=str(ceiling),remaining_from_W=str(ceiling-Q(.15)),U=str(U),first=str(g['first']),arc_sample=str(travel))
    (out/'flat-collar-ruling-collision.json').write_text(json.dumps(flat)+'\n')
    print('FINITE_FLAT_WIDTH_OBSTRUCTION',json.dumps(flat),flush=True)
    for kind in range(3):
        # On the final leg X_h and N_h are constant in the longitudinal coordinate, N_z=0.
        # The least distance is attained at the common mirror height, which belongs to the receiver.
        v0=F(1) if kind==2 else F(0)
        tasks=[(F(1,50),F(1),v0,F(1),F(0),F(3,20),0)]
        passed=[];remaining=[];calls=0
        while tasks and calls<cfg['budget']:
            lo,hi,v,w,s,t,dep=tasks.pop();calls+=1
            a,b,vals=pair(old.data(lo,hi),kind,old.interval(v,w),old.interval(s,t))
            if a and (kind!=2 or b):
                passed.append([str(j) for j in (lo,hi,v,w,s,t)])
                continue
            if dep>=30:
                remaining.append([[str(j) for j in (lo,hi,v,w,s,t)],a,b,[str(j) for j in vals]]);continue
            widths=[float(hi-lo)*4,float(w-v)*2,float(t-s)*.65]
            k=widths.index(max(widths));L=[lo,v,s];R=[hi,w,t];mid=(L[k]+R[k])/2
            for side in (0,1):
                ll=L.copy();rr=R.copy()
                if side:ll[k]=mid
                else:rr[k]=mid
                tasks.append((ll[0],rr[0],ll[1],rr[1],ll[2],rr[2],dep+1))
        record=dict(piece=kind,calls=calls,proved=len(passed),undecided=len(remaining),queued=len(tasks))
        report.append(record)
        (out/f'directed-changed-receiver-{kind}.json').write_text(json.dumps(dict(passed=passed,remaining=remaining,queued=[[str(j) for j in a] for a in tasks]))+'\n')
        (out/'summary.json').write_text(json.dumps(report)+'\n')
        print('DIRECTED_CHANGED_RECEIVER',json.dumps(record),'seconds',time.perf_counter()-tic,flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
