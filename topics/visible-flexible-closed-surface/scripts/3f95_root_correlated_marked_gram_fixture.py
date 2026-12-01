"""Independent rational Cartesian and actual native-patch checks of marked Gram algebra."""
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess

import numpy as np

HERE=Path(__file__).resolve().parent
def add(*xs):return [[sum(x[i][j] for x in xs) for j in range(3)] for i in range(2)]
def gram(x):return [sum(x[i][k]*x[j][k] for k in range(3)) for i,j in ((0,0),(0,1),(1,1))]
def serial(x):return [[[str(v.numerator),str(v.denominator)] for v in col] for col in x]
def literal(x):return [[Q(float(v)) for v in col] for col in x]
def run(cases):
    js="""const fs=require('fs'),I=require(process.argv[1]+'/3f95_r262_binary_interval.cjs');
const K=require(process.argv[1]+'/3f95_root_correlated_marked_gram.cjs');
const cases=JSON.parse(fs.readFileSync(0,'utf8'));
let ans=[];
for(const q of cases){
  const d={};for(const n of ['plane','staticMark','later','reference','motion'])
    d[n]=q[n].map(v=>v.map(([a,b])=>I.rat(BigInt(a),BigInt(b))));
  if(q.shared)d.later=d.reference;
  d.epsilon=I.rat(BigInt(q.epsilon[0]),BigInt(q.epsilon[1]));d.sign=q.sign;
  const r=K.upper(d);
  ans.push({exact:r.exact,relaxed:r.relaxed,upper:r.upper});
}
const z=I.rat(0),o=I.rat(1),v=[I.rat(-1,100)[0],I.rat(1,100)[1]];
const C=[[I.rat(1,10),I.rat(1,20),z],[z,I.rat(1,8),I.rat(1,12)]];
const q=K.signed({plane:[[o,z,z],[z,o,z]],staticMark:[[v,v,v],[v,v,v]],
  later:C,reference:C,motion:[[z,z,z],[z,z,z]],epsilon:z,sign:1});
if(q.exact.some(a=>a[0]!==0n||a[1]!==0n))throw Error('static common-field cancellation failed');
process.stdout.write(JSON.stringify({scale:I.S,rows:ans,static_exact_zero:true},
  (k,v)=>typeof v==='bigint'?String(v):v));"""
    r=subprocess.run(['node','-e',js,str(HERE)],input=json.dumps(cases),text=True,capture_output=True)
    if r.returncode:raise RuntimeError(r.stderr)
    return json.loads(r.stdout)

def exact_case(P,M,C,R,T,epsilon,sign,shared=False):
    return dict(plane=serial(P),staticMark=serial(M),later=serial(C),reference=serial(R),
                motion=serial(T),epsilon=[str(epsilon.numerator),str(epsilon.denominator)],
                sign=sign,shared=shared)

def verify(cases,raw):
    result=run(cases);scale=int(result['scale']);entries=0;psd=0
    for (P,M,C,R,T,e,s),row in zip(raw,result['rows']):
        a=gram(add(P,M,C,T));b=gram(add(P,M,R));base=gram(P)
        direct=[s*(x-y)-e*(y-z) for x,y,z in zip(a,b,base)]
        relaxation=[x+e*y for x,y in zip(direct,gram(M))]
        for key,values in [('exact',direct),('relaxed',relaxation)]:
            for interval,v in zip(row[key],values):
                assert Q(int(interval[0]),scale)<=v<=Q(int(interval[1]),scale)
                entries+=1
        u=Q(int(row['upper']),scale);a=u-direct[0];b=-direct[1];c=u-direct[2]
        assert a>=0 and c>=0 and a*c-b*b>=0
        psd+=1
    return dict(directed_rational_entries=entries,exact_largest_eigenvalue_psd_checks=psd,
                static_common_field_exact_zero=result['static_exact_zero'])

def rational_fixture():
    cases=[];raw=[]
    for n in range(1,258):
        P=[[Q(1),Q(n%7,31),Q(n%3,47)],[Q(n%5,37),Q(1),Q(n%11,53)]]
        def mat(shift,den):
            return [[Q(((n+shift)*(7*i+3*j+5))%29-14,den) for j in range(3)] for i in range(2)]
        M=mat(1,20000);R=mat(2,91);C=R if n%3==0 else mat(3,89)
        T=mat(4,50000);e=Q(n%13,1000000)
        for s in (-1,1):
            cases.append(exact_case(P,M,C,R,T,e,s,C is R));raw.append((P,M,C,R,T,e,s))
    return verify(cases,raw)

def native_fixture():
    source=HERE/'3f95_strong_waist_four_frenet_marked_positions.py'
    spec=spec_from_file_location('actual_four_patch_fixture',source)
    F=module_from_spec(spec);spec.loader.exec_module(F);family=F.Family()
    cases=[];raw=[];motion_error=0.;actual_gram_error=0.;points=0
    def correction(r,u,h):
        cr=np.array([.02*r,.012*h,.007*np.cos(u)+.009*h*h])
        cu=np.array([-.026*np.sin(2*u),.033*np.cos(3*u),-.007*r*np.sin(u)+.016*h*np.cos(2*u)])/r
        return np.stack((cr,cu))
    for j,index in ((1,0),(1,1),(1,2),(4,0)):
        angle=index*2*np.pi/3;step=-family.flat if j==1 else family.flat
        for r in (1.0033,1.0092,1.0166):
            for du in (-.0051,.0007,.0042):
                u=angle+du;x=(r-(family.rf if j==1 else 1.))/step
                initial=family.six(j,np.array([x]),np.array([u]),0.)[:,0,0]
                P=np.array([[np.cos(u),np.sin(u),0.],[-np.sin(u),np.cos(u),0.]])
                M=np.stack((initial[1]/step,initial[2]/r))-P
                cut=F.cut(np.array([r]),np.array([u]),angle,1.)[:,0,0]
                R=correction(r,u,0.)
                for h in (.071,.337,np.pi/3):
                    native=family.six(j,np.array([x]),np.array([u]),h)[:,0,0]
                    N=np.stack((native[1]/step,native[2]/r))
                    T=np.zeros((2,3));T[:,2]=(1 if j==1 else -1)*F.displacement*h/(np.pi/3)*np.array([cut[1],cut[2]/r])
                    motion_error=max(motion_error,float(np.max(abs(N-P-M-T))))
                    C=correction(r,u,h)
                    full=N+C;zero=P+M+R
                    actual=full@full.T-zero@zero.T
                    model=(P+M+C+T)@(P+M+C+T).T-zero@zero.T
                    actual_gram_error=max(actual_gram_error,float(np.max(abs(actual-model))))
                    pp,mm,cc,rr,tt=map(literal,(P,M,C,R,T));e=Q(1,1000000)
                    for s in (-1,1):
                        cases.append(exact_case(pp,mm,cc,rr,tt,e,s));raw.append((pp,mm,cc,rr,tt,e,s))
                    points+=1
    assert motion_error<2e-13 and actual_gram_error<5e-13
    return dict(native_material_time_points=points,native_motion_derivative_error=motion_error,
                independent_native_gram_difference=actual_gram_error,
                literal_binary_derivative_algebra=verify(cases,raw),
                native_source_sha256=sha256(source.read_bytes()).hexdigest(),
                whole_continuous_native_enclosure=False,optimization_acceptance=False)

if __name__=='__main__':
    print(json.dumps(dict(rational=rational_fixture(),actual_native=native_fixture()),allow_nan=False))
