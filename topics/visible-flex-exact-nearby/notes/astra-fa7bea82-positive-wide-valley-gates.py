"""True pointwise and separate low-mean L2 costs on the widened positive valley domain."""
import argparse
import bisect
import gzip
import json
import runpy
from fractions import Fraction as F
from pathlib import Path
import numpy as np

base=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-charged-periodic-gates.py')))
cap,loc=base['cap'],base['loc']
up,dn,mul,div,shells,S,GRID=(cap[k] for k in ('up','dn','mul','div','shells','S','GRID'))
slo,shi,sha=base['slo'],base['shi'],base['sha']
L,R=F('.26'),F('2.1');A,B=F(3,8),F(1,2)
X,WIDE,Z,E=F('5.6e-7'),F('1e-5'),F('6.667889e-9'),F('4.83e-9')
L2L,L2R=F('.29'),F('.59')


def original_jets(directory):
    ind=(directory/'original-row-parts-index.json').read_bytes()
    assert sha(ind)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    out=[]
    for z in json.loads(ind)['parts']:
        if z['indices'][1]<=2700:continue
        raw=(directory/z['file']).read_bytes();assert sha(raw)==z['sha256'] and len(raw)==z['bytes']
        for row in json.loads(gzip.decompress(raw))['rows']:
            l,r=map(F,row['interval'])
            if r<=L or l>=R:continue
            w,m=row['intrinsic_whole_third_jets'],row['intrinsic_midpoint_jets']
            def ti(k,der):
                kl,kh=loc['ends'](w[k]);a,b=loc['ends'](m[k])
                slope=max(map(abs,loc['ends'](w[der]))) if der else max(map(abs,(kl,kh)))*max(map(abs,loc['ends'](w['beta'])))
                return max(kl,a-slope*(r-l)/2),min(kh,b+slope*(r-l)/2)
            out.append((l,r,sum((ti(k,dy) for k,dy in [('K','K1'),('K1','K2'),('gamma','gamma1'),('beta','beta1'),('s','s1'),('a',None)]),())))
    return out


def inputs(opt):
    loc['sources'].__globals__.update(L=L,R=R)
    src=loc['sources'](opt.primitive)
    base['cubics'].__globals__.update(L=L,R=R)
    C=base['cubics'](opt.original_parts)
    loc['grams'].__globals__.update(L=L,R=R)
    gr=loc['grams'](opt.grams,opt.mask)
    # Check the true full unweighted form on the enlarged interval, independently
    # of the completed-square nonmean lower used in each convolution.
    import fourfold_codazzi_free_root_mean_gram as old
    rows=list(map(json.loads,gzip.decompress(opt.grams.read_bytes()).splitlines()))
    card,_=old.envelope(rows,json.loads(opt.mask.read_bytes()))
    sigmin=min(q[1] for z,q in zip(rows,card) if F(z[1])<B and F(z[2])>A)
    assert sigmin>F('.156') and F(1343)*WIDE+F(305)*F('2.32e-9')+F(79)*F('2.59e-8')+F(6750)*F('1.5e-8')<F('.14')*sigmin
    tables=(original_jets(opt.original_parts),src,C,gr)
    for t in tables:
        assert t[0][0]<=L and t[-1][1]>=R and all(a[1]==b[0] for a,b in zip(t,t[1:]))
    labels=sorted({L,R,L2L,L2R,*[F(j,256) for j in range(67,538) if L<F(j,256)<R],
                   *[F(j,2048) for j in range(768,1025)]})
    marks=sorted({*labels,*[v for t in tables for row in t for v in row[:2] if L<v<R]})
    ks=[[v[0] for v in tab] for tab in tables]
    cells=[]
    for l,r in zip(marks,marks[1:]):
        vs=[]
        for t,k in zip(tables,ks):
            ll,rr,v=t[bisect.bisect_right(k,l)-1];assert ll<=l<r<=rr
            vs.append(v)
        (kl,kh,pl,ph,gl,gh,bl,bh,sl,sh,al,ah),(g0,_,_),(ub,vb,md,du,dv),(wc,H)=vs
        assert 0<kl<=kh and 0<-sh<=-sl and gl>0 and al>0
        x=WIDE if A<=l<r<=B else X
        ml,mh=slo(kl),shi(kh);q=max(1,mh);sig=gl*(-sh-md-Z)*ml;assert sig>0
        h0=al**2/(sl**2*shi(mh));h1=ah**2/(sh**2*slo(ml))
        ell0,ell1=kl*sh**2,kh*sl**2;be=max(abs(bl),abs(bh))
        U=ub+x;W=mh*(vb+md+x);br=mh*(-sl)
        react=U**2+W**2+2*br*W+2*U*(br+W)+max(2*U**2,4*br*W+2*W**2)
        G=max(abs(v*(1-ell)+kp/(4*k)) for v in (bl,bh) for ell in (ell0,ell1)
              for kp in (pl,ph) for k in (kl,kh))
        drift=be*(U**2+kh*(2*(-sl+md+Z)*(vb+2*x)+(vb+2*x)**2))
        der=shi(du**2+(mh*dv)**2)
        G+=be*react+(1+F(22,7))*drift+F('.454')*be*der*2*shi(U**2+(br+W)**2)
        known=q*g0+gh*mh*der*Z
        row=[dn(sig),dn(h0),up(h1),up(G),up(known),dn(ml),up(mh),up(q),dn(wc),up(H)]
        if l in labels:cells.append(row)
        else:cells[-1]=[(min if j in (0,1,5,8) else max)(a,b) for j,(a,b) in enumerate(zip(row,cells[-1]))]
    assert len(cells)+1==len(labels)
    return labels,cells,sigmin


def l2_gate(labels,cells,ro,hr):
    peaks=[]
    for i,c in enumerate(cells):
        if not A<=labels[i]<B:continue
        tot=0;var=0
        for j,d in enumerate(cells):
            l,r=labels[j:j+2]
            if l<L2L or r>L2R:continue
            rho=min(1,(r-L2L)/F('.05'),(L2R-l)/F('.05'))
            r1=F(20) if l<L2L+F('.05') or r>L2R-F('.05') else F(0)
            ds=max(0,ro[i]-ro[j+1],ro[j]-ro[i+1])
            e=shells(ds*GRID//S)[2]
            # Every source subcell is integrated only once, including the target
            # subcell split by its actual unknown observation radius.
            k=div(mul(d[2],e),c[1]);v=mul(k,mul(d[7],mul(up(rho),d[3])+up(r1)))
            tot+=up((r-l)*F(mul(v,hr[j])+mul(k,mul(up(rho),d[4])),S))
            var+=up((r-l)*F(v,S)**2/F(d[8],S))
        peaks.append((F(tot,S)+E*shi(F(var,S)))/min(1,F(c[5],S)))
    bound=max(peaks)
    print('honest independent nonmean L2',float(bound),flush=True)
    assert bound<F('6.5e-7')


def main():
    pp=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):pp.add_argument(k,type=Path)
    lab,c,tau0=inputs(pp.parse_args());n=len(c);ro=[0]
    for j,d in enumerate(c):ro.append(ro[-1]+int(d[0]*(lab[j+1]-lab[j])//1))
    hr=[mul(d[9],up(Z+F('3.84e-10')))+up(F('2.32e-9')) for d in c]
    l2_gate(lab,c,ro,hr)
    ramp=[up(min(1,(r-L)/F('.06'))) for r in lab[1:]]
    rp=[dn(min(1,(l-L)/F('.06'))) for l in lab[:-1]]
    G=[mul(d[3],s)+(up(1/F('.06')) if l<L+F('.06') else 0) for d,s,l in zip(c,ramp,lab)]
    ff=[mul(d[4],s) for d,s in zip(c,ramp)]
    v0=[mul(d[7],up(WIDE if A<=l<r<=B else F('4.78e-7') if l>=F(55,32) else X))
        for l,r,d in zip(lab[:-1],lab[1:],c)]
    ts=[F(2)**k*F('1e-9') for k in range(-15,10)]
    tsup=[up(t/2) for t in ts];fixedtau=[up(E**2/(2*t)) for t in ts]
    Tfloat=np.array(ts) .astype(float)
    fees=[];raw=[];gains=[];extra=[];numeric=[]
    for i,di in enumerate(c):
        near=(ro[-1]-ro[i+1])*GRID//S
        fix=div(mul(c[-1][2],mul(shells(near)[3],v0[-1])),di[1]) if near else v0[i]
        fix+=mul(di[6],up(Z));rw=[];jg=[];je=[]
        for j,d in enumerate(c):
            dt=lab[j+1]-lab[j]
            near=max(0,ro[i]-ro[j+1],ro[j]-ro[i+1])*GRID//S;width=int(-(-d[0]*dt*GRID//S))
            mass=max(0,shells(near)[1]-shells(near+width)[0])
            ka=div(div(mul(d[2],mass*(2 if i==j else 1)),d[0]),di[1])
            rw.append(mul(ka,G[j]));fix+=mul(ka,ff[j])
            if near:
                q=shells(near)[2];den=dn(slo(1-F(q,S)**2));assert den>0
                aa=div(mul(d[2],mul(div(q,den),mul(d[7],G[j]))),di[1])
                jg.append(up(dt*F(aa,S)**2/F(d[8],S)))
                je.append(up(dt*F(mul(hr[j],aa),S)))
            else:jg.append(0);je.append(-1)
        raw.append(rw);gains.append(jg);extra.append(je);fees.append(fix)
        # The floats propose one of 25 positive Young parameters only. All fees
        # for the chosen partition, all inequalities and final gates use integers.
        gf=np.array(jg,dtype=float)/S;ef=np.array(je,dtype=float)/S
        ef[np.array(je)<0]=np.inf
        numeric.append(ef[None,:]+Tfloat[:,None]*gf[None,:]/2)
    for _ in range(12):
        nxt=[]
        for i,(rw,jg,je,fl) in enumerate(zip(raw,gains,extra,numeric)):
            if not rp[i]:nxt.append(v0[i]);continue
            rr=[mul(x,y) for x,y in zip(rw,v0)]
            opts=(np.minimum(fl,np.array(rr,dtype=float)[None,:]/S).sum(axis=1)+float(E)**2/(2*Tfloat))
            it=int(np.argmin(opts))
            z=fixedtau[it]+sum(r if e<0 else min(r,e+mul(tsup[it],g)) for r,e,g in zip(rr,je,jg))
            nxt.append(min(v0[i],div(fees[i]+min(z,sum(rr)),rp[i])))
        v0=nxt
    print('full valley Gram',float(tau0),'all optical cells',n,flush=True)
    for l,r,gate in [(F(21,64),A,X),(A,B,WIDE),(B,F(55,32),X)]:
        peak=max(mul(b,S+div(S,d[5])) for x,b,d in zip(lab,v0,c) if l<=x<r)
        print('radial interval',l,r,'pointwise',float(F(peak,S)),'gate',float(gate),flush=True)
        assert F(peak,S)<gate


if __name__=='__main__':main()
