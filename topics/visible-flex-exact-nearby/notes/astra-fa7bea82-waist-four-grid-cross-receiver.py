"""Propagate the actual four signed source Grams through the same complete R283 low-input chart."""
import argparse,bisect,hashlib,importlib.util,json
from fractions import Fraction as F
from pathlib import Path

import flint
import numpy as np

def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def A(x):
    f=F(x);return flint.arb(f.numerator)/f.denominator

def upper_matrix(limits,den):
    # The signed symmetric midpoint plus diagonal row-radii encloses in quadratic-form order.
    n=len(limits);m=np.empty((n,n),dtype=object)
    for i,row in enumerate(limits):
        rad=F(0)
        for j,(l,h) in enumerate(row):
            assert l<=h and [l,h]==limits[j][i]
            m[i,j]=F(l+h,2*den);rad+=F(h-l,2*den)
        m[i,i]+=rad
    return m

def round_matrix(m):
    d=1<<160
    a=[[[int(q*d//1),int(-((-q*d)//1))] for q in row] for row in m]
    return upper_matrix(a,d)

def spectral(H,G):
    # H,G are positive semidefinite. HG has the same nonzero eigenvalues as H^(1/2) G H^(1/2).
    V=H@G
    for _ in range(5):
        V=V@V
    tr=sum(V[i,i] for i in range(4));assert tr>=0
    return (A(tr))**(A(1)/64)

def main():
    p=argparse.ArgumentParser()
    for k in ('repo','work','grams'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();w=a.work/'four-grid';n=Path(__file__).parent;flint.ctx.prec=192
    gp=(w/'signed-gram.json').read_bytes();assert sha(gp)=='d00282c26934baf5a67d2e7364cf3bd934e3bbc52eb17b9489f7d1eba2f4fbb9'
    leaf=json.loads(gp);D={k:upper_matrix(rows,leaf['denominator']) for k,rows in leaf['blocks'].items()}
    source=(w/'source-grams-192-224.jsonl').read_bytes();rec=(w/'source-grams-192-224.receipt.json').read_bytes();r=json.loads(rec)
    assert r['range']==[192,224] and r['source']==sha((n/'astra-fa7bea82-waist-four-grid-cross-gram.py').read_bytes())
    assert (len(source),sha(source))==(r['bytes'],r['grams'])
    sci=(w/'continued-192-224.jsonl').read_bytes()
    assert sha(sci)==r['science'] and r['physical_source']==sha((n/'astra-fa7bea82-waist-four-grid-positive-resume.py').read_bytes())
    sr=(w/'continued-192-224.receipt.json').read_bytes();sf=json.loads(sr);assert sf['rows']==sha(sci) and sf['range']==r['range']
    rad=(a.work/'positive-original-radii.json').read_bytes();assert sha(rad)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    radii=list(map(F,json.loads(rad)))
    path=n/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(path.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    spec=importlib.util.spec_from_file_location('original_local_dual',path);dual=importlib.util.module_from_spec(spec);spec.loader.exec_module(dual)
    rates=dual.grams(a.repo,a.grams);ends=[v[1] for v in rates]
    zero=lambda:np.zeros((4,4),dtype=object)
    J,T,O=zero(),zero(),zero();tent2=F(0);
    def tr(m):return sum(m[i,i] for i in range(4))
    glines=source.splitlines(keepends=True);slines=sci.splitlines(keepends=True);assert len(glines)==len(slines)==32
    am=F(2383968743003,10**13);bm=F(1192029371497,5000000000000)+F(3,32)
    for i,(gline,sline) in enumerate(zip(glines,slines,strict=True),192):
        z,y=json.loads(gline),json.loads(sline);assert z['cell']==y['cell']==i and y['r']==list(map(str,radii[i:i+2]))
        assert canon(z)==gline and canon(y)==sline and z['denominator']==1<<112
        h={k:upper_matrix(b,z['denominator']) for k,b in z['gram'].items()}
        assert set(h)=={'low64','high65','mean','tent','whole'}
        lo,hi=radii[i:i+2];v=hi-lo;k=bisect.bisect_right(ends,lo);l,r,gH,gL,ell,mu=rates[k]
        assert l<=lo<hi<=r
        # Signed Grams enclose the directed polynomial state. Add the global affine endpoint correction to its norms below.
        L=tr(h['low64']@D['B']);M=tr(h['mean']@D['B'])
        assert L>=0 and M>=0
        ratio=max(2.**-24,min(2.**24,float(mu/ell)*np.sqrt(float(M/L)))) if L and M and ell else 1.
        eta=F(ratio)
        J+=v*(gH*h['high65']+(gL+(1+eta)*ell**2)*h['low64']+(1+1/eta)*mu**2*h['mean'])
        O+=v*h['whole'];T+=v*h['tent']
        active=min(hi,bm);tent2+=0 if active<=lo else ((bm-lo)**3-(bm-active)**3)/(3*(bm-am)**2)
    # Charge every affine endpoint discrepancy in the same local free-mean form.
    axes=list(map(F,sf['affine_source']))
    eJ=eO=F(0)
    for i in range(192,224):
        lo,hi=radii[i:i+2];v=hi-lo;_,_,gH,gL,ell,mu=rates[bisect.bisect_right(ends,lo)]
        eJ+=v*(gH+gL+(ell+mu)**2);eO+=v
    rowcap=json.loads((a.work/'grid-four-directions.json').read_bytes())['retained_coordinates']
    aff=sum(x*F(y) for x,y in zip(axes,rowcap))
    def bound(m):
        H=round_matrix(m);h=spectral(H,np.eye(4,dtype=int).astype(object))
        q=A('1.00002')*h
        e=A('1.335')/4;eps=q*(A('1.02')*A('1e-18')+60000*A('2e-13'))
        chart=lambda n:(A('.0000111')+A('1.017')*A('.000000246')*4*n)/A('.983').sqrt()
        return (spectral(H,D['B'])+eps+e*(spectral(H,D['B90'])+eps)+(spectral(H,D['T'])+q*A('1e-18'))*
                (chart(96)+e*chart(90)+A('1.017').sqrt()*A('.006214')))/A('.73524916')
    j=bound(J)+A(aff)*A(eJ).sqrt();d=A(tent2).sqrt()*(bound(T)+A(aff)*A(eO).sqrt())
    o=bound(O)+A(aff)*A(eO).sqrt()
    weak=(A('3.877496')*j+d).min(A('19.464492')*o)
    outputs={'J':j,'D':d,'O':o,'weak':weak,'raw':weak*A('7.83')/A('.73524916'),'mean':weak*A('8.120197')}
    def upper(x):return str(F(int((x*(1<<95)).upper().ceil().unique_fmpz()),1<<95))
    result=canon({'source':sha(Path(__file__).read_bytes()),'dual_gram':sha(gp),'physical_gram':sha(source),'physical':sha(sci),'bounds':{k:upper(x) for k,x in outputs.items()}})
    (w/'cross-receiver-192-224.json').write_bytes(result);print({k:str(x) for k,x in outputs.items()},flush=True);print(len(result),sha(result))
if __name__=='__main__':main()
