"""New two-control pure-metric speed Hessian on the fixed middle interval.
The scalar is the actual R596 field. All old 2952 closed inputs are consumed,
not recomputed. Root platforms/shoulders are handled by their separate exact
aligned certificates. Green weights below are the original base weights.
"""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from r508_material_scalar import Ball

def digest(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def one(root,name):
    p=list(root.rglob(name))
    if len(p)!=1:raise ValueError((name,len(p)))
    return p[0]
def b(x):return Ball(x,abs(x)*2e-14+1e-18)
def rad(x):return np.broadcast_to(x.r,np.shape(x.c))
def outer(x,y):return Ball(x.c[:,None],rad(x)[:,None])*Ball(y.c[None,:],rad(y)[None,:])
def so(x,y):
    a=outer(x,y);return (a+Ball(a.c.T,rad(a).T))/2
def upper(x):return np.asarray(x.mag())
def lo(x):return np.asarray(x.c-x.r)*(1-1e-12)-1e-170
def expH():
    x=b(.006102);a=Ball(1.);s=a
    for j in range(1,14):a=a*x/j;s=s+a
    return s+Ball(0.,float((a*x/14/(1-x/15)).mag()))

def run(root,out,curvature):
    files={n:one(root,n) for n in ['metric.json','tube-0.03.npy','variation-0.03.npy']}
    expected={'metric.json':'6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e',
      'tube-0.03.npy':'d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571',
      'variation-0.03.npy':'a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107'}
    for n,p in files.items():
        if digest(p)!=expected[n]:raise ValueError(n)
    rows=json.loads(files['metric.json'].read_text())
    curved=json.loads(curvature.read_text());km={r['index']:r for r in curved['rows']}
    if curved['totalEta']!='1.000014e-7' or curved['totalXi']!='.00010022':raise ValueError('new curvature box')
    T=np.load(files['tube-0.03.npy']);V=np.load(files['variation-0.03.npy'])
    if len(rows)!=2952 or T.shape!=(2952,7) or V.shape!=(2952,13):raise ValueError('whole latitude identity')
    eta=b(1e-7);xi=b(1e-4);radii=Ball(np.array([1e-7,1e-4]))
    total_eta=b(1.000014e-7);total_xi=b(.00010022)
    rs=4.671418214845624;rn=6.230920331077978;pad=1e-10
    pw=b(1.514);aw=b(.515);R0=pw*pw+aw*aw
    KH=expH();ky=b(float(np.max(V[:,7])))*KH
    kp=3*b(1.042496)*b(1.138)*KH/b(.739814705)
    y1=Ball(np.zeros(2));p1=Ball(np.zeros(2));y2=Ball(np.zeros((2,2)));p2=Ball(np.zeros((2,2)))
    plain1=Ball(np.zeros(2));plain2=Ball(np.zeros((2,2)));time=Ball(0.)
    minima={'k':1e99,'C':1e99,'W':1e99};mxmetric=np.zeros(3);output=[]
    for i,row in enumerate(rows):
        l,r=row['l'],row['r']
        # Whole original time weights majorize the clipped fixed middle;
        # overlap with endpoint certificates is permitted and recorded.
        if r<rs+.00014-pad or l>rn-.00014+pad:continue
        active=r>=rn-.018066407-pad and l<=rn-.000976561+pad
        cabs=max(map(abs,row['c']));dcabs=max(map(abs,row['dc']))
        G=Ball(np.array([1.2351,.00342**2 if active else 0.]))
        GP=Ball(np.array([cabs,.00342 if active else 0.]))
        GPP=Ball(np.array([dcabs,1. if active else 0.]))
        gam=(G*radii).sum();gamt=(GP*radii).sum()
        if float(upper(2*gam))>=.01:raise ValueError('exponential reserve')
        en=(1-2*gam).recip()
        B=b(float(T[i,5]));W=b(float(T[i,6]));w=b(float(row['w'][0]))*(1-b(1e-9))
        crel=(en-1)*(1+B.recip())+en*pw*gamt/(w*B)
        if float(upper(crel))>=.01:raise ValueError('cofactor reserve')
        Cmin=B*(1-crel);Wmin=W-(en-1)*R0
        if float(lo(Cmin))<=.2 or float(lo(Wmin))<=.5:raise ValueError('new complex field tube')
        mc=en*(b(float(V[i,10]))+gamt*aw/(w*B))/(1-crel)
        iq=b(float(V[i,7]))*(1+(en-1)*R0/W).sqrt()*en/(1-crel)
        if i not in km or km[i]['pulse']!=active:raise ValueError('curvature closed-row identity')
        kmin=b(float(km[i]['minusK'][0]));kmax=b(float(km[i]['minusK'][1]))
        if float(lo(kmin))<=0:raise ValueError(('middle curvature sign',i,l,r,float(lo(kmin))))
        z=kmax.sqrt();ac=z*iq;cs=mc+ac
        Pc=pw*en/(w*Cmin);Ac=aw*en/(w*Cmin);rw=en*R0/Wmin
        cr1=Pc*GP+2*(1+Cmin.recip())*G
        mr1=Ac*GP+2*mc*G
        kr=GPP/kmin
        tr1=kr/2+(1+rw)*G
        tr2=outer(kr,kr)/2+2*(rw+rw*rw)*outer(G,G)+outer(tr1,tr1)
        cr2=4*Pc*so(G,GP)+4*(1+Cmin.recip())*outer(G,G)
        mr2=4*Ac*so(G,GP)+4*mc*outer(G,G)
        c1=mr1+cs*cr1+ac*tr1
        c2=mr2+ac*tr2+cs*cr2+2*so(c1,cr1)
        dt=b(float(T[i,0]))*(1+b(1e-11));qi=b(float(T[i,4]))
        plain1=plain1+dt*c1;plain2=plain2+dt*c2
        y1=y1+dt*qi*ky*c1;p1=p1+dt*qi*kp*c1
        y2=y2+dt*qi*ky*c2;p2=p2+dt*qi*kp*c2
        time=time+dt
        minima['k']=min(minima['k'],float(lo(kmin)))
        minima['C']=min(minima['C'],float(lo(Cmin)))
        minima['W']=min(minima['W'],float(lo(Wmin)))
        mm=[gam,gamt/w,(GPP*radii).sum()/(w*w)]
        mxmetric=np.maximum(mxmetric,[float(upper(x)) for x in mm])
        output.append(dict(index=i,time=[l,r],pulse=active,
          speedFirst=upper(c1).tolist(),speedSecond=upper(c2).tolist(),
          kLower=float(lo(kmin)),minusCLower=float(lo(Cmin)),WLower=float(lo(Wmin))))
    out.mkdir(parents=True,exist_ok=True)
    target=out/'middle-metric-speed-jets.json';target.write_text(json.dumps(output,separators=(',',':'))+'\n')
    result=dict(session='Astra-exact-e68bc6c3-20261206',scalar='actual R596 fixed field',
      controls=['delta_eta','delta_xi'],radii=[1e-7,1e-4],
      totalControlEnclosureAboutOriginalMetric=[1.000014e-7,.00010022],
      velocityAngularDomain='physical |Im X| <= .0027, X=3 theta; field only, not an asserted new complete flow tube',
      includedClosedRows=len(output),middleWholeWeightTimeUpper=float(upper(time)),minima=minima,
      maxMetricJets=mxmetric.tolist(),unweightedFirstIntegral=upper(plain1).tolist(),
      unweightedSecondIntegral=upper(plain2).tolist(),
      basePartialFootWeightedFirst=upper(y1).tolist(),baseNorthReadoutWeightedFirst=upper(p1).tolist(),
      basePartialFootWeightedSecond=upper(y2).tolist(),baseNorthReadoutWeightedSecond=upper(p2).tolist(),
      hashes={**expected,curvature.name:digest(curvature),target.name:digest(target),Path(__file__).name:digest(Path(__file__))},
      exclusions=['root platforms and shoulders priced separately','not a full foot Hessian: response-derivative terms remain',
        'not a proof that the actual full Newton correction fits this control box',
        'base Green weights require the appropriate real or complex trajectory domain'])
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('R603_MIDDLE_METRIC_SPEED',json.dumps(result),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
