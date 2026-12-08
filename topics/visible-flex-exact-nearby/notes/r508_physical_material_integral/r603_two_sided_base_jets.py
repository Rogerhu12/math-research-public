"""New R596 base radial jets on BOTH sides of the two R603 moving roots.
Consumes the unchanged original scalar, R590/R592 six jets and current low
parameters. No old positive-collar result or original jet producer is replayed.
"""
from pathlib import Path
import hashlib,json,math,sys
import numpy as np
from r508_material_scalar import Ball,Scalar
from nonlinear_positive_collar import ThirdAngle,fields
from projected_root_third import T,Pair,determinant,bp

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def mag(x):return float(np.max(x.mag()))
def low(x):return float(np.min(np.nextafter(x.c-x.r,-np.inf)))
def up(x):return float(np.nextafter(x*(1+5e-13)+1e-16,np.inf))
def sym(x):return Ball(0.,up(x))
def total(x):return x.a+x.b
def pair(t,b,d):return Pair(t,T([sym(b),sym(d)]))

def observe(af,row,i,side):
    base=fields(af,row,i,side)
    (v,p,q),(a,pa,qa),(aa,paa,qaa),(aaa,_,_)=base
    u=T(list(map(bp,row['u'][:2])));k=T(list(map(bp,row['k'][:2])))
    wr=bp(row['w']);w=T([wr,wr*u.a[0]])
    F,C,W=determinant(v,p,a,q,aa,pa,w,u,k)
    # Conservative common envelope of the two complete R539 groups 33/56
    # at R596; physical degree 138. The high Cauchy lift and d1 A3 vanish here.
    zv,zpn,zan,zX,zM,zC=3.673e-10,1.217e-8,2.151e-9,3.834e-6,9.743e-7,2.128e-7
    wu=mag(wr)*(1+row['dlogw']*1.000001);uu=mag(u.a[0])+mag(bp(row['du'][0]))
    zp=up(wu*zpn);za=up(wu*zan)
    zpp=up(wu*wu*zX+uu*zp);zpa=up(wu*wu*zM+uu*za);zaa=up(wu*wu*zC+uu*zp)
    v1=pair(v,zv,zp);p1=pair(p,zp,zpp);a1=pair(a,za,zpa)
    q1=pair(q,zpp,0.);aa1=pair(aa,zaa,138*zpa);pa1=pair(pa,zpa,138*zpp)
    du=T(list(map(bp,row['du'][:2])));u1=Pair(u,du)
    k1=Pair(k,T(list(map(bp,row['dk'][:2]))))
    dw=sym(wu*row['dlogw']*(1+1e-8))
    w1=Pair(w,T([dw,dw*(u.a[0]+du.a[0])+wr*du.a[0]]))
    f,c,ww=determinant(v1,p1,a1,q1,aa1,pa1,w1,u1,k1)
    WT=total(ww);wT=total(w1);CT=total(c);J=wT*wT/(WT*WT.sqrt())
    masslo=low((-CT/(WT*WT.sqrt())).a[0])
    if masslo<=.01:raise ValueError('positive compressed radial mass')
    # Base F_t and the finite change are paired before the modulus.
    force=J.a[0]*(F.a[1]+f.b.a[1])+J.a[1]*(sym(1.885000000001e-9)+f.b.a[0])
    # The frozen harmonic profile is unchanged. Its cutoff is one in these
    # root neighborhoods, |Z|<2 and |Z_tau|<2.237 (R556 harmonic slope).
    ratio=C/C;factor=w*w*W.sqrt()/(4*v*v)
    bare=2*mag(factor.a[1])+2.237*mag(factor.a[0])
    ext=up(max(1.,mag(ratio.a[0]))*bare+2*mag(factor.a[0])*mag(ratio.a[1]))
    z3=up(math.sqrt(93.)*(mag(force)+8.137e-12*ext)/masslo)
    # Restore the true field's time jets. All coefficients of T are divided
    # by the radial factorial; theta derivatives remain physical derivatives.
    V=T([v.a[0]+sym(zv),p.a[0]+sym(zp),(q.a[0]+sym(zpp))/2])
    P=T([p.a[0]+sym(zp),q.a[0]+sym(zpp),(q.a[1]+sym(z3))/2])
    A=T([a.a[0]+sym(za),pa.a[0]+sym(zpa),(qa.a[0]+sym(138*zpp))/2])
    AA=T([aa.a[0]+sym(zaa),paa.a[0]+sym(138*zpa),(qaa.a[0]+sym(19044*zpp))/2])
    PA=T([pa.a[0]+sym(zpa),qa.a[0]+sym(138*zpp),(qa.a[1]+sym(138*z3))/2])
    UT=T([bp(x)+bp(y) for x,y in zip(row['u'],row['du'])])
    wrt=total(w1).a[0];wwt=T([wrt,wrt*UT.a[0],wrt*(UT.a[0]*UT.a[0]+UT.a[1])/2])
    wt2=wwt*wwt
    WF=2*V-(P*P+A*A)/wt2
    CF=(AA+UT*P)/wt2-1
    MF=(PA-UT*A)/wt2
    out=dict(massLower=masslo,lowThird=up(z3),baseFtau=up(mag(F.a[1])),
        frozenColumnPrime=ext,fullThird=up(mag(q.a[1])+z3),
        fullThirdTheta=up(mag(qa.a[1])+138*z3),
        WLower=low(WF.a[0]),minusCLower=low(-CF.a[0]))
    for name,jet in [('v',V),('p',P),('a',A),('aa',AA),('pa',PA),
                     ('W',WF),('C',CF),('M',MF),('u',UT),('w',wwt)]:
        for j,x in enumerate(jet.a):out[name+('_tau'*j)]=up(mag(x)*math.factorial(j))
    return out

def main():
    inp,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
    metas=list(inp.rglob('meta.json'));jets=list(inp.rglob('jets.bin'))
    metas=[x for x in metas if digest(x)=='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b']
    jets=[x for x in jets if digest(x)=='55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5']
    if len(metas)!=1 or len(jets)!=1:raise ValueError('unique unchanged physical inputs required')
    metric=out/'root-two-sided-metric.json';data=json.loads(metric.read_text())
    N=1024;af=ThirdAngle(Scalar(metas[0],jets[0]),N);sides=[];rows=[]
    for sideitem in data['sides']:
        side=sideitem['side'];allvalues=[]
        for row in sideitem['rows']:
            l,r=row['time']
            for i in np.flatnonzero((af.Z.times[1:]>l)&(af.Z.times[:-1]<r)):
                a=max(l,float(af.Z.times[i]));b=min(r,float(af.Z.times[i+1]))
                if not a<b:continue
                cell=dict(row,time=[a,b]);value=observe(af,cell,int(i),side)
                rows.append(dict(side=side,time=[a,b],**value));allvalues.append(value)
        names=allvalues[0].keys()
        result={key:(min if key.endswith('Lower') else max)(x[key] for x in allvalues) for key in names}
        sides.append(dict(side=side,panels=len(allvalues),span=[sideitem['rows'][0]['time'][0],sideitem['rows'][-1]['time'][1]],**result))
    (out/'root-two-sided-jets.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
    report=dict(scope='actual R596 base only; each root plus/minus .00015, all physical angles',
       oldRootMetricEtaInclusion=1.351e-12,physicalLowDegree=138,angularClosedArcs=N,
       knownLowSixJet=[3.673e-10,1.217e-8,2.151e-9,3.834e-6,9.743e-7,2.128e-7],
       auxiliaryKappaUpper=8.137e-12,sides=sides,
       hashes={str(p.name):digest(p) for p in [metas[0],jets[0],metric,out/'root-two-sided-jets.json',Path(__file__)]},
       exclusions=['not a bound on unknown scalar radial third jets','not yet a full metric/field phase remainder','no nonlinear-zero assertion'])
    (out/'root-two-sided-summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('R603_TWO_SIDED_BASE',json.dumps(report))
if __name__=='__main__':main()
