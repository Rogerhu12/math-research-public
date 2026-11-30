"""Read the immutable MATRIX rows and gauge. Certify a positive root-mean charge. """
import argparse
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
S=2**80
sha=lambda b:hashlib.sha256(b).hexdigest()
def floor(x):return F(x.numerator//x.denominator,1)
def ceil(x):return -floor(-x)
def lo(x):return floor(x*S)/S
def hi(x):return ceil(x*S)/S
def exp_abs(l):
    assert 0<=l<=32
    z=l/128; term=tot=F(1)
    for i in range(1,29):
        term=term*z/i;tot+=term
    low=lo(tot);up=hi(tot+2*term*z/29)
    for i in range(7):
        low=lo(low*low);up=hi(up*up)
    return low,up
def exp_pair(l):
    a,b=exp_abs(abs(l));return (a,b) if l>=0 else (1/b,1/a)
def envelope(rows,mask):
    assert len(rows)==len(mask)==4650
    rootlo=F(1191984371497,5000000000000);rootup=F(2383968743003,10**13)
    l=lo(F(1,2)+64*(F(rows[0][1])-rootup));u=hi(F(1,2)+64*(F(rows[0][1])-rootlo))
    ll=uu=F(0);maxq=u;mins=F('.83');gain=[F(81,64)/F('.83'),F(81,64)/F('.83'),F(1,31)]
    card=[];last=None;ch=hashlib.sha256()
    for r,mm in zip(rows,mask):
        i,k,_=mm; assert r[0]==i and k in (0,1) and (last is None or last==r[1]); last=r[2]
        dt=F(r[2])-F(r[1]);A,B,D,rate,e,g,h=map(lambda s:F.from_float(float.fromhex(s)),r[4+k]['1'])
        A=max(0,A);D=max(0,D); W=F(1,100000);assert g>0 and h>0
        for _ in range(40):
            a=max(0,l-W);b=min(1,u+W)
            slope=hi(max(A+(2*B-rate)*q+D*q*q for q in (a,b))+e+1)
            nl=lo(l+dt*slope);nu=hi(u+dt*slope)
            if a<=nl<=nu<=b:break
            W*=2
        else: raise ArithmeticError(i)
        assert 0<=a<=l<=u<=b<=1
        maxq=max(maxq,b)
        V=max(0,max(A+2*B*q+D*q*q for q in (a,b)))
        sig=min(h,g/(1+V+g));mins=min(mins,sig)
        nrlo=lo(ll+dt*k*F(r[3][0]));nru=hi(uu+dt*k*F(r[3][1]))
        wlo=exp_pair(min(ll,nrlo))[0]; whi=exp_pair(max(uu,nru))[1]
        gains=[F(81,64)*whi/h,F(81,64)*whi*(1+V)/g,whi*b*b]
        gain=list(map(max,zip(gain,gains)))
        ch.update((json.dumps([i,k,int(slope*S),str(a),str(b)])+'\n').encode())
        card.append((wlo,sig,g,V,h))
        l,u,ll,uu=nl,nu,nrlo,nru
    assert maxq < F('.825182') and u < F('.216288') and mins > F('.00488912')
    for actual,bound in zip(gain,('2.88918','4.62436','.84164')):
        assert actual<F(bound)**2
    assert max(gain[0],gain[1]+gain[2]) < F('4.70032')**2
    digest=ch.hexdigest()
    assert digest=='49c32a5297388b21821854e978135db2b2688c37c63681a6c5f9d0ab68d6a4a9'
    return card,dict(rows=len(rows),root_mean_charge='1/2',body_mean_margin=1,
                     max_q=str(maxq),terminal_q_upper=str(u),raw_lower=str(mins),
                     dual_squares=list(map(str,gain)),mask_chain=digest)

def read_inputs(rows_path,mask_path):
    r=rows_path.read_bytes()
    m=mask_path.read_bytes()
    assert len(r)==17525848 and sha(r)=='4e484ea66cee635b83b022d75839ab371e4d4b445d36e267ce5cada6248c36fe'
    assert len(m)==418664 and sha(m)=='95b8839379543e7e9323953eb9b818d6a8753ffb7047e8eaa49807d5719f5502'
    return list(map(json.loads,r.splitlines())),json.loads(m)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('rows',type=Path)
    ap.add_argument('mask',type=Path)
    opts=ap.parse_args()
    _,answer=envelope(*read_inputs(opts.rows,opts.mask))
    print(json.dumps(answer,separators=(',',':'),sort_keys=True))
