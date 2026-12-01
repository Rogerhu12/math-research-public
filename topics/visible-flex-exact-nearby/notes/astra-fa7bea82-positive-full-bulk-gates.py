"""Full positive bulk on the genuinely widened root-through-valley domain."""
import pickle
import tempfile
import math
import runpy
from pathlib import Path
old=runpy.run_path(str(Path(__file__).with_name('astra-fa7bea82-positive-wide-valley-gates.py')))
globals().update({k:old[k] for k in ('np','F','argparse','up','dn','mul','div','shells','S','GRID','slo','E','X','WIDE','Z','L','R','B','inputs')})
A=L
inputs.__globals__.update(A=F('.2383968742994'),L2L=L)

def main():
    pp=argparse.ArgumentParser(description=__doc__)
    for k in ('original_parts','primitive','grams','mask'):pp.add_argument(k,type=Path)
    lab,c,tau0=inputs(pp.parse_args());n=len(c);ro=[0]
    for j,d in enumerate(c):ro.append(ro[-1]+int(d[0]*(lab[j+1]-lab[j])//1))
    hr=[mul(d[9],up(Z+F('3.84e-10')))+up(F('2.32e-9')) for d in c]
    # Target tent is identically one from 5/16 through 1/2.
    old['l2_gate'].__globals__.update(A=F(5,16),L2L=L)
    old['l2_gate'](lab,c,ro,hr)
    ramp=[up(min(1,(r-L)/F('.06'))) for r in lab[1:]]
    rp=[dn(min(1,(l-L)/F('.06'))) for l in lab[:-1]]
    G=[mul(d[3],s)+(up(1/F('.06')) if l<L+F('.06') else 0) for d,s,l in zip(c,ramp,lab)]
    ff=[mul(d[4],s) for d,s in zip(c,ramp)]
    v0=[mul(d[7],up(WIDE if A<=l<r<=B else F('4.78e-7') if l>=F(55,32) else X))
        for l,r,d in zip(lab[:-1],lab[1:],c)]
    ts=[F(2)**k*F('1e-9') for k in range(-15,10)]
    tsup=[up(t/2) for t in ts];fixedtau=[up(E**2/(2*t)) for t in ts]
    Tfloat=np.array(ts) .astype(float)
    work=tempfile.TemporaryFile()
    fees=[]
    for i,di in enumerate(c):
        near=(ro[-1]-ro[i+1])*GRID//S
        fix=div(mul(c[-1][2],mul(shells(near)[3],v0[-1])),di[1]) if near else v0[i]
        fix+=mul(di[6],up(Z));rw=[];jg=[];je=[];l2row=[]
        for j,d in enumerate(c):
            dt=lab[j+1]-lab[j]
            near=max(0,ro[i]-ro[j+1],ro[j]-ro[i+1])*GRID//S;width=int(-(-d[0]*dt*GRID//S))
            mass=max(0,shells(near)[1]-shells(near+width)[0])
            ka=div(div(mul(d[2],mass*(2 if i==j else 1)),d[0]),di[1])
            rw.append(mul(ka,G[j]));fix+=mul(ka,ff[j])
            # The independent uniform unweighted L2 gates give an integrable
            # two-sided k2 alternative even in a source cell touching the pole.
            dd=near*S//GRID
            tr=dd+int(d[0]*dt//1)
            bot=math.isqrt(8*S*S)*(math.isqrt(tr*S)+math.isqrt(dd*S))//S
            mass2=div(up((4 if i==j else 2)*dt),bot)
            amp2=(F('3.855e-7') if lab[j+1]<=F(5,16) else F('2.269e-7')+Z
                  if lab[j]<B else X)
            l2row.append(mul(div(mul(d[2],mass2),di[1]),mul(G[j],mul(d[7],up(amp2)))))
            if near:
                q=shells(near)[2];den=dn(slo(1-F(q,S)**2));assert den>0
                aa=div(mul(d[2],mul(div(q,den),mul(d[7],G[j]))),di[1])
                jg.append(up(dt*F(aa,S)**2/F(d[8],S)))
                je.append(up(dt*F(mul(hr[j],aa),S)))
            else:jg.append(0);je.append(-1)
        fees.append(fix)
        pickle.dump((rw,jg,je,l2row),work,protocol=5)
    shells.cache_clear()
    for _ in range(12):
        nxt=[];work.seek(0)
        for i in range(n):
            rw,jg,je,l2row=pickle.load(work)
            if not rp[i]:nxt.append(v0[i]);continue
            rr=[min(mul(x,y),z) for x,y,z in zip(rw,v0,l2row)]
            # Only the choice of positive rational Young parameter uses floats.
            gf=np.array(jg,dtype=float)/S;ef=np.array(je,dtype=float)/S
            ef[np.array(je)<0]=np.inf
            fl=ef[None,:]+Tfloat[:,None]*gf[None,:]/2
            opts=(np.minimum(fl,np.array(rr,dtype=float)[None,:]/S).sum(axis=1)+float(E)**2/(2*Tfloat))
            it=int(np.argmin(opts))
            z=fixedtau[it]+sum(r if e<0 else min(r,e+mul(tsup[it],g)) for r,e,g in zip(rr,je,jg))
            nxt.append(min(v0[i],div(fees[i]+min(z,sum(rr)),rp[i])))
        v0=nxt
    work.close()
    print('full valley Gram',float(tau0),'all optical cells',n,flush=True)
    for l,r,gate in [(F(5,16),B,WIDE),(B,F(55,32),X)]:
        peak=max(mul(b,S+div(S,d[5])) for x,b,d in zip(lab,v0,c) if l<=x<r)
        print('radial interval',l,r,'pointwise',float(F(peak,S)),'gate',float(gate),flush=True)
        assert F(peak,S)<gate


if __name__=='__main__':main()
