"""A signed rational Rayleigh witness for the unequal packet metric and any literal refinement."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,inspect,importlib.util,json
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
G=load('3f95_strong_unequal_packet_child_gram');N=G.N;R=load('3f95_strong_eight_child_point');A=R.A
def run(o):
    ids,groups,eps,count=G.inputs(o.files)
    N.P.packet_trig=N.rebind(N.P.packet_trig,[('scale=-c*Q(83,2000)','scale=-c*T'),('I(Q(83,2000)**','I(T**')],dict(T=N.T))
    A.I=R.I=N.I;A.Z=R.Z=N.I(0);A.ONE=R.ONE=N.I(1);A.C=N.S.C;A.P=N.P;fn=N.rebind(A.native,[('a,ap,app=P.get_a(x);sqrt3=I(3).sqrt()','a,ap,app=S.jets((x-FL)/S.L)[:3]'),
                       ('cos=[ct,(-ct-sqrt3*st)/2,(-ct+sqrt3*st)/2]','cos=[ct,st,-R*st,-R*ct]'),
                       ('n=[I(3)-sum','n=[I(4)-sum'),('[(2,-1),(1,-1),(0,-1)]','[(3,-1),(2,-1),(1,-1),(0,-1)]')],
                      dict(S=N.S,FL=N.FL,R=N.R))
    A.native=fn;R.native=lambda:fn;R.C.inputs=lambda f:(ids,groups)
    source=inspect.getsource(R.proof).replace("Q('.108')<x<Q('.374') and abs(y)<Q('.04')","N.FL<x<N.END and 0<=y<4*N.W")
    ns=dict(vars(R),N=N);exec(compile(source,str(__file__),'exec'),ns);return ns['proof'](o)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',nargs='*',type=Path);p.add_argument('--x',type=Q,default=Q('.25314'));p.add_argument('--y',type=Q,default=Q('.0194'));p.add_argument('--cos',type=Q,default=Q(-15,17));p.add_argument('--sin',type=Q,default=Q(8,17));print(json.dumps(run(p.parse_args())),flush=True)
