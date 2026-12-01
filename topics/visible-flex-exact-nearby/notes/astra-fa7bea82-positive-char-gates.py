"""Read the original positive Gram, source, and native jets for a local Cauchy estimate."""
import argparse
import base64
import bisect
import decimal
import gzip
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
import sys


SCALE=10**23
X=F("5.6e-7")
E=F("4.83e-9")
Z=F("6.667889e-9")
L,R=F(".27"),F(".43")
decimal.getcontext().prec=50


def ceil(x):
    return -((-x.numerator)//x.denominator)


def up(x):
    return F(ceil(x*SCALE),SCALE)


def down(x):
    return F((x*SCALE).__floor__(),SCALE)


def sqrtlo(x):
    assert x>=0
    return F(math.isqrt((x*SCALE**2).__floor__()),SCALE)


def sqrthi(x):
    return sqrtlo(x)+F(1,SCALE)


def loghi(x):
    d=decimal.Decimal(x.numerator)/decimal.Decimal(x.denominator)
    return F(d.next_plus().ln().next_plus())


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ends(v):
    def value(s,sgn):
        if s[0]!='[':
            return F(s)
        c,t,h=s.strip('[]').split()
        assert t=='+/-' and F(h)>=0
        return F(c)+sgn*F(h)
    return value(v['lower'],-1),value(v['upper'],1)


def jets(directory):
    index=(directory/'original-row-parts-index.json').read_bytes()
    assert sha(index)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    parts=json.loads(index)['parts']
    table=[]
    for z in parts:
        # Original row order. The numerical range below is only an I/O optimization.
        if z['indices'][1]<=3600 or z['indices'][0]>=5300:
            continue
        raw=(directory/z['file']).read_bytes()
        assert sha(raw)==z['sha256'] and len(raw)==z['bytes']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if l>=R or r<=L:continue
            t=row['intrinsic_whole_third_jets']
            k0,k1=ends(t['K']); kl,kr=ends(t['K1'])
            gl,gr=ends(t['gamma']);bl,br=ends(t['beta'])
            assert k0>0 and gl>0
            table.append((l,r,(k0,k1,max(abs(kl),abs(kr)),gl,gr,max(abs(bl),abs(br)))))
    return table


def sources(path):
    raw=path.read_bytes()
    assert len(raw)==19396957 and sha(raw)=='658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab'
    table=[];n=0
    for line in raw.splitlines():
        tag=b' R150_PRIMITIVE_MOMENT '
        if tag not in line: continue
        b=json.loads(line.split(tag,1)[1]);p=b['record']
        data=gzip.decompress(base64.b64decode(p['base64'],validate=True))
        assert sha(data)==p['sha256'] and len(data)==p['bytes']
        i,_,_,lo,hi,_,_,_,_,src,cap=json.loads(data)
        assert i==n==b['ordinal'];n+=1
        lo,hi=map(F,(lo,hi))
        if lo>=R or hi<=L:continue
        g,a,d=(F(v,2**112) for v in (src[0],cap[0],cap[1]))
        table.append((lo,hi,(g,a,d)))
    assert n==4656
    return table


def grams(archive,mask):
    # Reconstitute the already registered Gram certificate, without any matrix science production.
    scripts=Path(__file__).resolve().parents[1]/'scripts'
    sys.path.insert(0,str(scripts))
    import fourfold_codazzi_free_root_mean_gram as old
    raw=gzip.decompress(archive.read_bytes());mask=mask.read_bytes()
    assert sha(raw)=='4e484ea66cee635b83b022d75839ab371e4d4b445d36e267ce5cada6248c36fe' and len(raw)==17525848
    assert sha(mask)=='95b8839379543e7e9323953eb9b818d6a8753ffb7047e8eaa49807d5719f5502' and len(mask)==418664
    rows=list(map(json.loads,raw.splitlines()))
    card,receipt=old.envelope(rows,json.loads(mask))
    assert receipt['mask_chain']=='49c32a5297388b21821854e978135db2b2688c37c63681a6c5f9d0ab68d6a4a9'
    table=[]
    for r,(w,sig,g,v,h) in zip(rows,card):
        lo,hi=F(r[1]),F(r[2])
        if hi>L and lo<R:table.append((lo,hi,(w*min(g,h),sqrthi(1+v/g))))
    return table


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):p.add_argument(k,type=Path)
    args=p.parse_args()
    tables=(jets(args.original_parts),sources(args.primitive),grams(args.grams,args.mask))
    anchors=[F(1,3)+(F(3,8)-F(1,3))*n/50 for n in range(51)]
    pts=sorted({L,R,*anchors,*[k for table in tables for row in table for k in row[:2] if L<k<R]})
    starts=[]
    for table in tables:
        assert table[0][0]<=L and table[-1][1]>=R
        assert all(a[1]==b[0] for a,b in zip(table,table[1:]))
        starts.append([v[0] for v in table])
    env=[];op=[F(0)]
    for l,r in zip(pts,pts[1:]):
        values=[]
        for table,ks in zip(tables,starts):
            i=bisect.bisect_right(ks,l)-1
            assert table[i][0]<=l<r<=table[i][1]
            values.append(table[i][2])
        (klo,khi,kp,gl,gh,be),(g0,a,d),(w,h)=values
        mu=sqrtlo(klo);v=sqrthi(khi);q=max(1,v)
        sr=down(gl*F('1.06789')*mu);su=up(gh*(a+Z)*v)
        lc=(be*(1+3*(q*(a+X))**2)+kp/(2*klo))/sr
        dr=2*be*(q*(a+X))**2/sr
        non=be*F('.454')*q*d*max(1,khi)*(2*a+X)/sr
        mean=gh*v*q*d/sr
        env.append((down(w),h,down(mu),up(q),su,up(lc),up(dr),up(non),up(mean),up(q*g0/sr)))
        op.append(op[-1]+(r-l)*sr)
    errs=[]
    for l,r in zip(anchors,anchors[1:]):
        il,ir=pts.index(l),pts.index(r);res=[]
        mumin=min(a[2] for a in env[il:ir])
        for rho in [F(n,200) for n in (3,4,5,6,7,8,9,10,12,14)]:
            left=bisect.bisect_right(op,op[il]-rho)-1
            right=bisect.bisect_left(op,op[ir]+rho)
            if left<0 or right>=len(op):continue
            er=env[left:right]
            wmin=min(v[0] for v in er)
            h,q,su,lc,dr,nl,mg,gg=(max(e[j] for e in er) for j in (1,3,4,5,6,7,8,9))
            pr=E/sqrtlo(wmin)+(h*(Z+F("3.84e-10"))+F("2.32e-9"))*sqrthi(pts[right]-pts[left])
            av=(1+rho*dr)*sqrthi(su/2)*q*pr/rho
            potential=min((dr*2+lc)*(rho/d*q*X+sqrthi(loghi(F(d))*su)*q*pr/2) for d in (4,8,16,32,64,128,256,512,1024))
            rest=2*rho/3*(mg*Z+gg)+F("1.05")*sqrthi(rho*su)*nl*pr
            res.append(up((1+1/mumin)*(av+potential+rest)))
        assert res
        errs.append(min(res))
    print('true original mark intervals',len(env),'output cells',len(errs),'pointwise bound',float(max(errs)))
    assert max(errs)<F('4.961e-7')


if __name__=='__main__':
    main()
