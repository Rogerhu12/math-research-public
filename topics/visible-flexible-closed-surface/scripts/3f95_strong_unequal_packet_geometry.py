"""Whole closed reach, frame, holding set and unequal signed endpoint volumes of the new inlay."""
import inspect,importlib.util,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v
S=load('3f95_strong_eight_packet_geometry');M=load('3f95_strong_unequal_packet_seed');J=S.J;P=S.P;I=S.I
T=Q('.0406');W=Q('.0097');L=Q('.309');R=Q('.673')
FL=Q('.111');END=Q('.420');A=Q('.425');B=Q('.699');GRIP=Q('.2219998');RAD=Q('.1107')
def rebind(fn,changes,extra=None):
    raw=inspect.getsource(fn)
    for old,new in changes:
        if raw.count(old)!=1:raise ValueError(('source',old))
        raw=raw.replace(old,new)
    ns=dict(fn.__globals__);ns.update(extra or {});exec(compile(raw,str(__file__),'exec'),ns);return ns[fn.__name__]
def phases():
    return [(I(1),I(0)),(I(0),I(-1)),(I(0),I(R)),(I(-R),I(0))]
def configure():
    S.T=T;S.W=W;S.L=L;S.H=[Q.from_float(x) for x in M.ENV];S.phases=phases
    P.moments=rebind(P.moments,[('e=Q(1,25);r=Q(47,100)','e=Q(3,200);r=Q(119,250)'),('m=[Q(3,50)]','m=[1-2*r]'),('m[1]==Q(53,100)','m[1]==1-r')])
    S.C.pieces=rebind(S.C.pieces,[('e=Q(1,25);r=Q(47,100)','e=Q(3,200);r=Q(119,250)')])
    S.C.W=W;S.C.TH=T
configure()
def native():
    if J.filehash(S.__file__)!='69a0ab94555d1da16737b2c53ad1e2f7bc25326d6939da15629139a38eaae15e':raise ValueError('eight-input source')
    raw=inspect.getsource(S.proof)
    if raw.count('slope=1/(Q(47,100)*Q(24,25)*W)')!=1:raise ValueError('native curvature source')
    raw=raw.replace('slope=1/(Q(47,100)*Q(24,25)*W)','slope=1/(Q(119,250)*Q(197,200)*W)')
    raw=raw[:raw.index('    K=Q(9345,1000)')]+'''    return locals()
'''
    ns=dict(vars(S));exec(compile(raw,str(__file__),'exec'),ns);return ns['proof']()
def proof():
    n=native();xi,eta,lam=n['nx'],n['ny'],n['lam']
    hI=Q('.11394034610710');hS=Q('.11402823673215');hR=Q('.11501479516')
    b=n['b'];m1=n['m1'];height=4*W*T*n['avg']*(m1+b*n['q1'])
    diameter=max(2*A,S.maxq(I(A*A+(B+Q('.04'))**2).sqrt()))+Q('.024')+2*max(hR,hS+height)
    supp=(1-xi*xi-eta*eta)*(hI-height)-A*xi-Q('.04')*eta
    # The extended static flat top contains the same disk of radius .052, its
    # width is at most diam(new true polygon)+.024 and the same quarter curve
    # still has K < 8.950406421 and minimum radial support > .1139403454.
    K=Q('9.025')
    if not (n['det']>0 and END+n['a1']*n['U']<A and 4*W<=Q('.04') and
            min(K-n['kxx'],K-n['kyy'])>0 and (K-n['kxx'])*(K-n['kyy'])>n['kxy']**2 and
            K*RAD<1 and supp>RAD and RAD>diameter/10):raise ValueError(('whole geometry',*[float(n[v]) for v in ('kxx','kxy','kyy')],float(supp),float(diameter)))
    Qj=[Q(1),Q(0),Q(0),-R]
    # For the positive half Z(y)=-integral_y^rim Z_y. At phase zero
    # the weighted primitive is -(w^2 m1) sum_j (j+1/2)c_j.
    mu=-(sum((i+Q(1,2))*c for i,c in enumerate(Qj)))
    osc=sum((i+Q(1,2))*abs(c) for i,c in enumerate(Qj));rel=b+lam*T*T/6
    detdiff=lam*n['dx']+b+T*T/2+n['dy']*n['a1']*n['y1']
    vg=mu-osc*rel-16*lam*detdiff
    # At the grip center only half the first plus the final packet remain.
    zgr=W*T*m1*(abs(Q(1,2)-R)+(Q(1,2)+R)*rel)
    ygr=W*lam/2
    held=(B-ygr)*(2*T-(2*T)**3/6)-2*hS*(2*T)**2/2-2*zgr
    if not (vg>0 and held>diameter/20 and GRIP>diameter/5):raise ValueError(('movement',float(vg),float(held),float(diameter)))
    vol=2*2*2*FL*T*W*W*m1*vg
    vv=dict(K=K,support=supp,reach=RAD,D=diameter,reach_ratio=RAD/diameter,held=held,held_ratio=held/diameter,
            H_ratio=GRIP/diameter,volume_difference=vol,volume_sign=vg,det=n['det'],a1=n['a1'],a2=n['a2'],a3=n['a3'],
            kxx=n['kxx'],kxy=n['kxy'],kyy=n['kyy'],nx=xi,ny=eta,height=height)
    return dict(seed=J.filehash(M.__file__),values={k:float(v) for k,v in vv.items()},directed={k:[I(v).l,I(v).h] for k,v in vv.items()},units=P.D)
if __name__=='__main__':print(json.dumps(proof()),flush=True)
