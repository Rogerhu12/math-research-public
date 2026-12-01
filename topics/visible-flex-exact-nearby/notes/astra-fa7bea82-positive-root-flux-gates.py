"""Use original Gram, whole and midpoint jets, and true primitive packets for the odd trace."""
import argparse
import bisect
import gzip
import json
import runpy
from fractions import Fraction as F
from pathlib import Path

shared=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-char-gates.py')))
sqrtlo,sqrthi,up,ends,sha=(shared[k] for k in ('sqrtlo','sqrthi','up','ends','sha'))
rminus,cut=F('0.2383968742994'),F('0.2384058742994')
c,b=F('.242'),F('.26')
E,Z,X=F('4.83e-9'),F('6.667889e-9'),F('5.6e-7')


def jets(directory):
    index=(directory/'original-row-parts-index.json').read_bytes()
    assert sha(index)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    table=[]
    for z in json.loads(index)['parts']:
        if z['indices'][1]<=2700 or z['indices'][0]>=4900:continue
        raw=(directory/z['file']).read_bytes()
        assert len(raw)==z['bytes'] and sha(raw)==z['sha256']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if l>=b or r<=rminus:continue
            w=row['intrinsic_whole_third_jets']
            mid=row['intrinsic_midpoint_jets']
            def tighter(k,der):
                a1,b1=ends(w[k]);ac,bc=ends(mid[k])
                de=max(map(abs,ends(w[der])))*(r-l)/2
                lo,hi=max(a1,ac-de),min(b1,bc+de)
                assert lo<=hi
                return lo,hi
            kl,kr=tighter('K','K1');_,kp=tighter('K1','K2')
            gl,gh=tighter('gamma','gamma1')
            bl,bh=tighter('beta','beta1')
            assert -1<kl<=kr<1 and gl>0
            table.append((l,r,(kr,max(0,kp),gh,max(abs(bl),abs(bh)))))
    return table


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):p.add_argument(k,type=Path)
    a=p.parse_args()
    # Reuse only the input readers. This is a distinct positive-root receiver.
    shared['sources'].__globals__.update(L=rminus,R=b)
    t1,t2=jets(a.original_parts),shared['sources'](a.primitive)
    shared['grams'].__globals__.update(L=cut,R=b)
    t3=[(rminus,cut,(F('.83'),F(1)))]+shared['grams'](a.grams,a.mask)
    tables=(t1,t2,t3)
    marks=sorted({rminus,c,b,*[k for table in tables for row in table for k in row[:2] if rminus<k<b]})
    for t in tables:
        assert t[0][0]<=rminus and t[-1][1]>=b
        assert all(v[1]==u[0] for v,u in zip(t,t[1:]))
    starts=[[row[0] for row in t] for t in tables]
    hi,rem,src,kmax=F(0),F(0),F(0),F(0)
    for l,r in zip(marks,marks[1:]):
        er=[]
        for t,ks in zip(tables,starts):
            j=bisect.bisect_right(ks,l)-1
            assert t[j][0]<=l<r<=t[j][1]
            er.append(t[j][2])
        (k,kp,gh,be),(g0,A,D),(wc,sh)=er
        am=A+X; eta=min(F(1),(b-l)/(b-c))
        drift=2*be*am**2
        bounded=be*(1+3*am**2+D*(2*A+X)/4)
        C=up((1/(b-c) if l>=c else 0)+eta*(drift+kp+2*bounded))
        G=up(eta*(gh*D*Z+g0))
        hi=max(hi,up(C/wc))
        rem+=(r-l)*up(C*(sh*(Z+F('3.84e-10'))+F('2.32e-9'))**2)
        src+=(r-l)*up(G**2/C)
        if l<c:kmax=max(kmax,k)
    P=E*sqrthi(hi)+sqrthi(rem)
    B=sqrthi(P**2+2*P*sqrthi(src)); bulk=sqrthi(B**2+kmax*X**2)
    print('native marks',len(marks)-1,'root odd and sqrt flux',float(B),'full root',float(sqrthi(B**2+Z**2)),'odd through .242',float(bulk))
    assert B<F('8.62e-8') and sqrthi(B**2+Z**2)<F('8.65e-8') and bulk<F('2.07e-7')


if __name__=='__main__':
    main()
