"""Verify a freshly regenerated ring with the R1348 and R1351 directed inequalities."""
import argparse
import hashlib
import importlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from c9e73f4a_native_cartesian import restored
from c9e73f4a_mobile_embedding import Spline
from c9e73f4a_core_metric_bound import add as addpoly,mul as mulpoly,spline_piece
kern=importlib.import_module('199e704e_normal_shoulder_gram')
tube=importlib.import_module('199e704e_normal_shoulder_tube')
rc,gram,vector=kern.rc,kern.gram,kern.vector
bcoef,prod,elevate,controls=kern.bcoef,kern.prod,kern.elevate,kern.controls
strict_angle,restrict,certified_angles,test_psd=kern.strict_angle,kern.restrict,kern.certified_angles,kern.test_psd
dn,up,add,sub,mul,sq=tube.dn,tube.up,tube.add,tube.sub,tube.mul,tube.sq
enclose,cross,root,norm,dot,boundary,neg=tube.enclose,tube.cross,tube.root,tube.norm,tube.dot,tube.boundary,tube.neg
RADIAL_FILE='806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376'
METRIC='61eac05bf02afe9bf64999cec839fff548cf632ce9ee84c29c2f928cf94d6511'
def check_identity(a):
    sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
    if sha(a.world)!=a.expected_world:raise ValueError('fresh physical manifest identity')
    module=importlib.import_module('199e704e_normal_quarter_rings')
    if module.install(a.metric,1.).target_key!=METRIC:raise ValueError('canonical fixed radial identity')
    with np.load(a.world,allow_pickle=False) as data:
        H=data['jet_coefficients'];v=data['knots']
        if (H.dtype!=np.complex128 or v.dtype!=np.float64 or len(v)<2 or H.shape!=(len(v),3,129,3)
            or v[0]!=.169 or v[-1]!=.44 or not np.all(np.diff(v)>0) or not np.isfinite(H).all()
            or np.any(H[:,:,[0,-1]].imag!=0) or str(data['target'])!=METRIC):
            raise ValueError('replay requires a full quintic by real 256-point angular map and the declared metric')
        if a.task!='ports' and not (0<=a.first<min(len(v)-1,a.end)):raise ValueError('empty requested work')
    print(json.dumps(dict(physical_sha256=a.expected_world,radial_file=sha(a.metric),target=METRIC,first=a.first,stop=a.end,knots=len(v))),flush=True)
def gram_check(a,extra_edges=(),extra_radius=None,target=METRIC):
    if rc.KEY!='2559619f7fdd2bd189bdcbf9636d456e5dbb6360cb9a22f4dd96a31b15c37b9d':raise ValueError('R1339 parent')
    if not (a.angular>=2048 and 0<=a.first<a.end):raise ValueError('range')
    inp=Path('continuation-inputs');_,ch,c=restored(SimpleNamespace(**{key:inp/name for key,name in vector.FILES.items()}));ed,profile=gram.profile(ch,c)
    dm=np.load(a.metric);new=Spline(list(map(Q,dm['knots'])),np.array([Q(float(t)) for t in dm['c']],dtype=object))
    ed=sorted(set(ed+rc.EDGES+list(map(Q,dm['knots']))+list(extra_edges)))
    data=np.load(a.world);v=list(map(Q,data['knots']));H=data['jet_coefficients']
    if H.shape!=(len(v),3,129,3) or str(data['target'])!=target or not np.isfinite(H).all() or v!=sorted(set(v)):raise ValueError('physical representation')
    k=np.arange(H.shape[2]);amp=1/math.cos(2*max(k)*math.pi/a.angular);table=certified_angles(a.angular,k);limit=Q(1,10**6)*(1-20*Q(2*int(max(k)),a.angular)**2);success=True;fromfra=np.vectorize(lambda t:Q(float(t)),otypes=[object])
    worst=(0,None);nbox=0
    for i in range(a.first,min(len(v)-1,a.end)):
        l,r=v[i:i+2];hh=H[i:i+2];Hq=fromfra(np.stack((hh.real,hh.imag),axis=-1));P,V=controls(*Hq,r-l);U=P[...,::-1].copy();U[...,0]*=-1;U=U*k[None,:,None,None]
        cuts=[l,*[t for t in ed if l<t<r],r]
        for x,y in zip(cuts[:-1],cuts[1:]):
            subV=strict_angle(restrict(V,(x-l)/(r-l),(y-l)/(r-l)),table);subU=strict_angle(restrict(U,(x-l)/(r-l),(y-l)/(r-l)),table)
            A,R=profile(x,y);R=addpoly(R,rc.correction(x,y))
            if x>=Q(dm['knots'][3]) and y<=Q(dm['knots'][-4]):R=addpoly(R,spline_piece(new,x,y))
            if extra_radius is not None:R=addpoly(R,extra_radius(x,y))
            amin=np.nextafter(min(bcoef(A,len(A)-1)),-np.inf);rmin=np.nextafter(min(bcoef(R,len(R)-1)),-np.inf);n=max(10,2*(len(A)-1),2*(len(R)-1));
            if min(amin,rmin)<.5 or n>16 or np.max(abs(bcoef(mulpoly(A,A),n)))>32 or np.max(abs(bcoef(mulpoly(R,R),n)))>32:raise ArithmeticError('radial arithmetic budget')
            E=(elevate(prod(subV,subV),n)-bcoef(mulpoly(A,A),n)[:,None])/amin**2
            F=elevate(prod(subV,subU),n)/(amin*rmin)
            G=(elevate(prod(subU,subU),n)-bcoef(mulpoly(R,R),n)[:,None])/rmin**2
            success=success and test_psd(E,F,G,limit);peak=amp*np.max(abs((E+G)/2)+np.hypot((E-G)/2,F));nbox+=1
            if peak>worst[0]:worst=peak,(i,float(x),float(y))
        if i%70==0:print(json.dumps(dict(done=i,envelope=worst,certified=success)),flush=True)
    if not nbox:raise ValueError('empty span')
    print(json.dumps(dict(status='directed_psd',envelope_diagnostic=worst,boxes=nbox,verified_whole_chunk=success,first=a.first,end=min(a.end,len(v)-1))),flush=True)
    if not success:raise ArithmeticError('positive-semidefinite comparison has not certified this chunk')
def tube_check(a):
    d=np.load(a.world);H=d['jet_coefficients'];v=list(map(Q,d['knots']));k=np.arange(H.shape[2]);N=a.angles;tab=kern.certified_angles(N,k)
    h0=H[0,0,:,1:];M=np.stack((2*h0[1].real,-2*h0[1].imag),axis=1);mat=[[Q(float(t)) for t in row] for row in M]
    det=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0];fro=sum(t*t for row in mat for t in row)
    tail=np.concatenate((h0[:1],2*h0[2:-1],h0[-1:]));err=sum(Q(float(abs(t))) for s in (tail.real,tail.imag) for t in s.ravel())
    if det<=0 or err*err*fro>=det*det:raise ValueError('angular winding comparison')
    delta=up(3.141592653589794/N);C=(dn(3.85),up(3.85));radius=(dn(1.29),up(1.29));fromfra=np.vectorize(lambda t:Q(float(t)),otypes=[object])
    mins=np.full(9,np.inf);bad=[];reach=up(.2581)
    if a.ports:
        z=[boundary(H[i],side,k,tab,delta,reach) for side,i in enumerate((0,-1))];m=min(min(p[0]) for p in z);gap=dn(z[1][1]-z[0][2]);print(json.dumps(dict(ports=z,x_separation=gap)),flush=True)
        if not (m>0 and gap>0):raise ArithmeticError('uncertified terminal offset tubes')
        return
    for i in range(a.first,min(a.end,len(v)-1)):
        h=v[i+1]-v[i];arr=H[i:i+2];P,V=kern.controls(*fromfra(np.stack((arr.real,arr.imag),axis=-1)),h)
        S=4*(V[1:]-V[:-1])/h
        X,U,Z=enclose(P,k,tab,delta,2);VV,M=enclose(V,k,tab,delta,1);A,=enclose(S,k,tab,delta,0)
        nor=cross(VV,U);length=root(norm(nor));den=mul(length,C)
        E,G,F=mul(den,norm(VV)),mul(den,norm(U)),mul(den,dot(VV,U));ee,gg,ff=dot(nor,A),dot(nor,Z),dot(nor,M)
        omega=sub(mul(X[1],U[2]),mul(X[2],U[1]))
        det=sub(mul(VV[0],omega),mul(U[0],sub(mul(X[1],VV[2]),mul(X[2],VV[1]))))
        rows=[add(E,ee),sub(mul(add(E,ee),add(G,gg)),sq(add(F,ff))),sub(E,ee),sub(mul(sub(E,ee),sub(G,gg)),sq(sub(F,ff))),sub(sq(radius),norm(X)),omega,det,length,sub(neg(add(mul(nor[1],X[1]),mul(nor[2],X[2]))),mul((reach,reach),length))]
        cur=np.array([np.min(q[0]) for q in rows])
        if not np.isfinite(cur).all():raise ArithmeticError('nonfinite interval')
        mins=np.minimum(mins,cur)
        if min(cur)<=0:bad.append((i,int(cur.argmin()),min(cur)))
        if i%100==0:print(json.dumps(dict(i=i,lower=mins.tolist(),bad=bad[:2])),flush=True)
    print(json.dumps(dict(first=a.first,end=min(a.end,len(v)-1),minima=mins.tolist(),bad=bad[:6],count=len(bad))),flush=True)
    if bad:raise ArithmeticError('one or more geometry boxes unresolved')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=('gram','geometry','ports'));p.add_argument('world',type=Path)
    p.add_argument('metric',type=Path);p.add_argument('expected_world')
    p.add_argument('--first',type=int,default=0);p.add_argument('--end',type=int,default=10**8)
    p.add_argument('--angles',type=int)
    a=p.parse_args();a.ports=a.task=='ports';a.angles=a.angles or (8192 if a.task in ('gram','ports') else 2048);a.angular=a.angles
    check_identity(a)
    if a.task=='gram':gram_check(a)
    else:tube_check(a)
