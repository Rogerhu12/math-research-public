"""Bound change of every horizontal support from signed radial shoulder coordinates."""
import argparse,hashlib,importlib.util
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from mpmath import iv

def support(base,values,n=1024):
    # r=-q. On BOTH shoulders the planar xy displacement is exactly
    # (cos(beta)*b - sin(beta)*d)*e_r; the true-minus-planar term is unchanged.
    if n%2 or values.shape!=(3,9,13):raise ValueError('wrong dyadic cells or coefficient layout')
    I=base.I
    ss=[Q(j,n) for j in range(n+1)]
    eta=[base.ivbox(iv.sin(base.rat(base.meridian(s))*iv.pi)) for s in ss]
    cosine=[base.ivbox(iv.cos(base.rat(base.meridian(s))*iv.pi)) for s in ss]
    # The source's meridian returns beta/pi on [0, 1/2], reflected for s>1/2.
    # sin(beta) is zero at each end and unimodal, so its minimum is an endpoint.
    cb=base.tensor([I(min(v.l,w.l),max(v.h,w.h)) for v,w in zip(cosine,cosine[1:])]);sb=base.tensor([I(min(v.l,w.l),max(v.h,w.h)) for v,w in zip(eta,eta[1:])])
    rr=base.tensor([I(I(l).l,I(h).h) for l,h in zip(ss,ss[1:])]);acc=I(0);mins=[]
    for z in range(n):
        mins.append(acc.l);acc=acc+I(min(eta[z].l,eta[z+1].l))*Q(1,n)
    rad=np.array(mins)
    groups=[]
    for g in [0,2]:
        val=I(0)
        for j,c in enumerate([.09,.19,.30,.40,.50,.60,.70,.81,.91]):
            h=min(.17,c,1-c);y=(rr-c)/h;B=base.interval_pos_pow(1-y.sq(),4)
            H=Q(0)
            for coeff in values[g,j]:H+=abs(Q(float(coeff)))
            val=val+B*I(H)
        groups.append(val)
    bound=I(0,cb.absup())*groups[0]+I(0,sb.absup())*groups[1]-I(rad)
    loss=float(max(0.,np.max(bound.h)))
    print('ALL_HORIZONTAL_OUTER_SUPPORT',hashlib.sha256(values.astype('<f8').tobytes()).hexdigest(),n,loss,'max_s_cell',int(np.argmax(bound.h)),flush=True)
    return loss

def main():
    p=Path(__file__).with_name('3f95_r262_spatial_two_component_shoulder.py');assert hashlib.sha256(p.read_bytes()).hexdigest()=='5c50447f73b69b856a428a2398feb7358bf72c58c9a94804af7c839804a8697f'
    sp=importlib.util.spec_from_file_location('actual_R402',p);par=importlib.util.module_from_spec(sp);sp.loader.exec_module(par)
    a=argparse.ArgumentParser();a.add_argument('--scripts',type=Path,default=Path(__file__).parent);a.add_argument('--field',choices=['r402','fifteen'],default='r402');a.add_argument('--controls-npy',type=Path);a.add_argument('--hash');args=a.parse_args();c=par.POSITION_CONTROLS
    if args.field=='fifteen':
        path=Path(__file__).with_name('3f95_r262_two_shoulder_minimax_successor.py');assert hashlib.sha256(path.read_bytes()).hexdigest()=='c3a1d25e4e66930d50a6593188385853fa9b0806d723329bbdbd6e10de7e6d34'
        sp=importlib.util.spec_from_file_location('fifteen_actual',path);child=importlib.util.module_from_spec(sp);sp.loader.exec_module(child);c=child.CHILD
        assert hashlib.sha256(c.tobytes()).hexdigest()=='06e1b6b6807a25911046d50dcdbde8d1d3d64f8deb57fe78b9cf97c5058e95ea'
    if args.controls_npy:
        c=np.load(args.controls_npy,allow_pickle=False);assert hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()==args.hash
    loss=support(par.base,c)
    # Any rigid placement of the initial comparison body is centrally symmetric.
    # Its odd horizontal support is linear. Apply the same three directions as R394.
    pulse_file=args.scripts/'3f95_r262_spatial_pulse_descent.py'
    assert hashlib.sha256(pulse_file.read_bytes()).hexdigest()=='2f0700c583c4a062d66838e2c91a66ba666bedb21b3674519b057418827c8d47'
    sp=importlib.util.spec_from_file_location('physical_pulse',pulse_file);pulse=importlib.util.module_from_spec(sp);sp.loader.exec_module(pulse)
    m=pulse.pulse()['m'];bare=Q(3,20)*(Q(1,2)-Q(14,100)*m)/Q(3,2)
    displacement=Q(71,10**6);bound=bare-2*displacement-Q.from_float(loss)
    l=par.base.I(bound).l;print('RIGID_QUOTIENT_FROM_HORIZONTAL_SUPPORT',float(l),'directional_shape_error',loss)
if __name__=='__main__':main()
