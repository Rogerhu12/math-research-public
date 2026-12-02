"""All-longitude bounds for the actual child and rank-one correction on the other three belts."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,pack,rot,scale,plus,cross,dot,norm2,vals
from other_parabolic_formulas import original_jets,spline_jets
from outer_jet_bounds import bounds as cuff_bounds


def six(j):
    x=j(0,0);v=j(1,0);b=j(0,1)
    return [x,v,plus(b,rot(x)),j(2,0),plus(j(1,1),rot(v)),plus(plus(j(0,2),scale(rot(b),2)),rot(rot(x)))]

def harmonics(record,extra,y,h,cu):
    cf={}
    def add(key,kn,c,z):
        t=spline_jets(kn,[0.]*z+list(c)+[0.]*z,y,h,2);key=tuple(key)
        if key in cf:t=[a+b for a,b in zip(cf[key],t)]
        cf[key]=t
    for j,(m,c,p) in enumerate(record['desc']):
        add((int(m),int(c),int(p)),record['knots'],record['coeff'][:,j],int(record['zero_controls']) if 'zero_controls' in record else 3)
    for b in extra:
        l=F(float(b['left']));r=F(float(b['right']))
        if y+h<l or y-h>r:continue
        assert l<y-h and y+h<r
        lines=b.get('terms') or [dict(m=0,pol=0,component=j,coefficients=b[k]) for k,j in [('radial',0),('vertical',2)]]
        for t in lines:add((t['m'],t['component'],t['pol']),b['knots'],t['coefficients'],3)
    def j(d,k):
        out=[I(0.) for _ in range(3)]
        for (m,c,p),a in cf.items():out[c]=out[c]+a[d]*(cu[m,p],m*(1 if p else -1)*cu[m,1-p],-m*m*cu[m,p])[k]
        return tuple(out)
    return six(j)

def run():
    src=Path(__file__).resolve().parent;opt=src.parent/'resonant-nonlinear-work'
    rr=np.load(opt/'window-fixed01-4.npz');ch=np.load(opt/'window-parabolic01-8.npz');bands=src/'parabolic-ring-fields-01.json'
    for r,sha in ((rr,'253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'),(ch,'ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762')):
        assert sha256(r['coeff'].astype('<f8').tobytes()).hexdigest()==sha
    assert sha256(bands.read_bytes()).hexdigest()=='faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f'
    bands=json.loads(bands.read_text());n=2048;M=iv.mpf;iv.dps=32
    u=[M([j,j+1])*2*iv.pi/(3*n) for j in range(n)]
    cu={(m,p):pack([(iv.sin(q*m) if p else iv.cos(q*m)) for q in u])[None,:] for m in range(0,25,3) for p in (0,1)}
    for y in map(F,('.06041659577','.19662580091','.96802310697')):
        h=F(1,10000);original=six(original_jets(y,h,cu));B=harmonics(rr,[],y,h,cu);local=harmonics(ch,bands,y,h,cu)
        actual=[plus(plus(a,b),c) for a,b,c in zip(original,B,local)]
        if y>F(9,10):
            assert F('.966')<y-h<y+h<F('.985')
            (N,Nu,Nuu),_,_=cuff_bounds(rr,n,fields=True)
            x,v,w,a,b,c=B
            P=dot(x,N);Py=dot(v,N);Pu=dot(w,N)+dot(x,Nu)
            Pyy=dot(a,N);Pyu=dot(b,N)+dot(v,Nu);Puu=dot(c,N)+2*dot(w,Nu)+dot(x,Nuu)
            projection=[scale(N,P),scale(N,Py),plus(scale(N,Pu),scale(Nu,P)),scale(N,Pyy),plus(scale(N,Pyu),scale(Nu,Py)),plus(plus(scale(N,Puu),scale(Nu,2*Pu)),scale(Nuu,P))]
            actual=[plus(a,scale(p,-1)) for a,p in zip(actual,projection)]
        _,v,w,a,b,c=actual;cr=cross(v,w);D=norm2(cr);area=D.sqrt();H=dot(cr,c);C=H/area;B=dot(cr,b)/area;A=dot(cr,a)/area
        print('center',str(y),'halfwidth',str(h),'D',vals(D),'IIuu',vals(C),flush=True)
        assert H.b.max()<0 or H.a.min()>0
        az=B.sq()/C;alpha=az-A;ks=(norm2(w)*az-2*dot(v,w)*B+norm2(v)*C)/D
        print('alpha',vals(alpha),'only nonzero principal curvature',vals(ks),flush=True)
        assert max(np.max(abs(ks.a)),np.max(abs(ks.b)))<7.9
if __name__=='__main__':run()
