"""Directed exact-rational marked/visible bounds on the new cropped endpoint. No free-surface or graph solve."""
from fractions import Fraction as F
import json,math,sys,time
from pathlib import Path
from flint import arb,ctx
import r940_certify_every_turn_duration_the_full_initial_bounding_radius_and_four_material_witnesses_of_the_shortened_closed_longitude_band as g
Q=g.Q
def partial(delta,angle,t,length,N=1536):
    # All of the source clock is monotone, including its two end-easing intervals.
    lo=max(F(0),F(math.floor((float(t.lower())-1.e-12)*10**10),10**10))
    hi=min(F(1),F(math.ceil((float(t.upper())+1.e-12)*10**10),10**10))
    assert t>=Q(lo) and t<=Q(hi)
    s=Q(0);target=(lo+hi)/2
    cuts=sorted(set([F(0),target]+[x for x in [g.e,1-g.e] if 0<x<target]))
    for a,b in zip(cuts[:-1],cuts[1:]):
        count=max(1,math.ceil(float(b-a)*N))
        for j in range(count):
            u=a+(b-a)*F(j,count);v=a+(b-a)*F(j+1,count)
            theta=angle+delta*g.hull(g.S(u),g.S(v))
            s+=Q(v-u)*theta.cos()
    return length*(s+g.I(-(hi-lo)/2,(hi-lo)/2))
def station(lam,v):
    A,B,X,Z,parts,turns,eta=g.pose(lam,lam);start=Q(0);vv=Q(v)
    for j,((a,b),(length,dx,dz)) in enumerate(zip(parts,turns)):
        if vv<start+length:
            assert vv>=start
            return X+partial(b-a,a,(vv-start)/length,length),f'turn-{j}'
        X+=dx;start+=length
        if j==2:break
        line=(A,B)[j]
        if vv<start+line:
            assert vv>=start
            return X+(vv-start)*b.cos(),f'straight-{j}'
        X+=line*b.cos();start+=line
    raise ArithmeticError('outside return')
def main(out):
    ctx.prec=176;start=time.perf_counter()
    t0=F(261125,262144);u=F(59,25);v=F(7,2);D0=Q(F(4989,500))+4*Q(F(1,10**18))
    LH=2*(g.CUT+g.END)+g.L;L=LH+2*g.H
    a,branch0=station(t0,u)
    runs=[]
    for t in [F(77,100),F(39,50),F(79,100),F(4,5),F(81,100),F(41,50)]:
        b,branch1=station(t,u);w,branch2=station(t,v)
        # x is positive on this pair; reflection in x gives its exact opposite mate.
        assert min(a.lower(),b.lower(),w.lower())>0
        dm=b-a;span=2*w;di=(span-D0)/2
        runs.append(dict(phase=str(t),initial_first_chord=str(2*a),terminal_first_chord=str(2*b),marked_lower=str(dm.lower()),
            terminal_diameter_witness=str(span),unmarked_lower=str(di.lower()),macro_margin=str((dm-Q(F(3,10))*D0).lower()),
            three_branches=[branch0,branch1,branch2]))
        if t==F(4,5):assert dm>Q(F(317,100)) and di>Q(F(96,100))
    rec=dict(initial_phase=str(t0),initial_D_upper=str(D0.upper()),material_s=[str(LH+u),str(L-u)],diameter_s=[str(LH+v),str(L-v)],runs=runs,
             scope='Two same-time lower bounds valid for any closed completion containing the prescribed true return points and satisfying the initial diameter bound; continuous thickness and common area and open product collar inherited on the explicitly cropped original family. The full common metric remains open.',seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CROP_FOUR_FIFTHS_STRICT_WORLD',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
