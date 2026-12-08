"""New uniform scalar/eta/xi velocity 2-jet on every retained middle row.
The scalar slot is the norm of an arbitrary analytic C2 direction. Input
curvature is the already successful new control-window certificate."""
from pathlib import Path
import json,sys
import numpy as np
from r508_material_scalar import Ball
from r603_middle_metric_speed import one,digest,b,rad,outer,so,upper,lo,expH

def join(s,x):
    return Ball(np.concatenate(([float(s.c)],np.asarray(x.c))),np.concatenate(([float(s.r)],rad(x))))
def block(s,cross,tail):
    c=np.zeros((3,3));r=np.zeros((3,3));c[0,0]=float(s.c);r[0,0]=float(s.r)
    c[0,1:]=cross.c;c[1:,0]=cross.c;r[0,1:]=rad(cross);r[1:,0]=rad(cross)
    c[1:,1:]=tail.c;r[1:,1:]=rad(tail)
    return Ball(c,r)

def run(root,out):
    expected={'metric.json':'6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e',
      'tube-0.03.npy':'d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571',
      'variation-0.03.npy':'a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107',
      'clipped-curvature.json':'f248a2f18ea2294f6315be15d8f2a3e8a843b1e7620b68da7ddb8955c112694f'}
    files={n:one(root,n) for n in expected}
    for n,p in files.items():
        if digest(p)!=expected[n]:raise ValueError(n)
    helper=Path(__file__).with_name('r603_middle_metric_speed.py')
    if digest(helper)!='3e91ab50b823cf78530e9382f5549fa8238975ad05fa826a30fc4b74682c2cce':raise ValueError('original helper identity')
    rows=json.loads(files['metric.json'].read_text())
    T=np.load(files['tube-0.03.npy']);V=np.load(files['variation-0.03.npy'])
    curve=json.loads(files['clipped-curvature.json'].read_text())
    if len(rows)!=2952 or T.shape!=(2952,7) or V.shape!=(2952,13) or len(curve['rows'])!=2949:raise ValueError('whole middle identity')
    e=b(.001);pw=b(1.514);aw=b(.515);pa=pw+e;aa=aw+e;R=pa*pa+aa*aa
    deltaW=2*e+2*(pw+aw)*e+2*e*e
    mr=Ball(np.array([1e-7,1e-4]));KH=expH()
    ky=b(float(np.max(V[:,7])))*KH
    kp=3*b(1.042496)*b(1.138)*KH/b(.739814705)
    P1=Ball(np.zeros(3));P2=Ball(np.zeros((3,3)))
    Y1=Ball(np.zeros(3));Y2=Ball(np.zeros((3,3)))
    N1=Ball(np.zeros(3));N2=Ball(np.zeros((3,3)))
    output=[];minima={'C':1e99,'W':1e99,'k':1e99}
    for kr in curve['rows']:
        i=kr['index'];row=rows[i];active=kr['pulse']
        G=Ball(np.array([1.2351,.00342**2 if active else 0.]))
        GP=Ball(np.array([max(map(abs,row['c'])),.00342 if active else 0.]))
        GPP=Ball(np.array([max(map(abs,row['dc'])),1. if active else 0.]))
        gam=(G*mr).sum();gamt=(GP*mr).sum();en=(1-2*gam).recip()
        B=b(float(T[i,5]));W=b(float(T[i,6]));w=b(float(row['w'][0]))*(1-b(1e-9))
        crel=(en-1)*(1+B.recip())+en*e/B+en*pa*gamt/(w*B)
        Cmin=B*(1-crel);Wmin=W-deltaW-(en-1)*R
        if float(lo(Cmin))<=.4 or float(lo(Wmin))<=.6:raise ValueError(('joint field tube',i))
        mc=en*(b(float(V[i,10]))+e/B+gamt*aa/(w*B))/(1-crel)
        iq=b(float(V[i,7]))*(1+(deltaW+(en-1)*R)/W).sqrt()*en/(1-crel)
        km=b(float(kr['minusK'][0]));kM=b(float(kr['minusK'][1]))
        if float(lo(km))<=0:raise ValueError('curvature sign')
        z=kM.sqrt()*iq;cs=mc+z
        Pc=pa*en/(w*Cmin);Ac=aa*en/(w*Cmin)
        cr=Pc*GP+2*(1+Cmin.recip())*G
        mm=Ac*GP+2*mc*G
        ch=en*(1+gamt)/Cmin
        cmix=(2*en*(1+gamt)*G+en*GP)/Cmin
        c1=join(ch,cr);m1=join(ch,mm)
        c2=block(Ball(0.),cmix,4*Pc*so(G,GP)+4*(1+Cmin.recip())*outer(G,G))
        m2=block(Ball(0.),cmix,4*Ac*so(G,GP)+4*mc*outer(G,G))
        wg=join(2+2*en*(pa+aa),2*en*R*G)/Wmin
        wh=block(4*en,4*en*(pa+aa)*G,4*en*R*outer(G,G))/Wmin
        kg=join(Ball(0.),GPP/km);gg=join(Ball(0.),G)
        t1=kg/2+gg+wg/2
        t2=outer(kg,kg)/2+wh/2+outer(wg,wg)/2+outer(t1,t1)
        v1=m1+cs*c1+z*t1
        v2=m2+z*t2+cs*c2+2*so(v1,c1)
        dt=b(float(T[i,0]))*(1+b(1e-11));qi=b(float(T[i,4]))
        P1=P1+dt*v1;P2=P2+dt*v2
        Y1=Y1+dt*qi*ky*v1;Y2=Y2+dt*qi*ky*v2
        N1=N1+dt*qi*kp*v1;N2=N2+dt*qi*kp*v2
        minima['C']=min(minima['C'],float(lo(Cmin)));minima['W']=min(minima['W'],float(lo(Wmin)))
        minima['k']=min(minima['k'],float(lo(km)))
        output.append({'index':i,'time':kr['time'],'pulse':active,'first':upper(v1).tolist(),
          'second':upper(v2).tolist(),'timeWeight':float(upper(dt)),
          'basePartialWeight':float(upper(qi*ky)),'baseNorthWeight':float(upper(qi*kp))})
    out.mkdir(parents=True,exist_ok=True)
    p=out/'middle-joint-velocity-jets.json';p.write_text(json.dumps(output,separators=(',',':'))+'\n')
    summary={'session':'Astra-exact-e68bc6c3-20261206','slots':['arbitrary scalar eight-jet norm','delta_eta','delta_xi'],
      'radii':[.001,1e-7,1e-4],'angularDomain':'physical |Im X|<=.0027, X=3 theta; velocity field only',
      'rows':len(output),'minima':minima,'plainFirst':upper(P1).tolist(),'plainSecond':upper(P2).tolist(),
      'basePartialFirst':upper(Y1).tolist(),'basePartialSecond':upper(Y2).tolist(),
      'baseNorthFirst':upper(N1).tolist(),'baseNorthSecond':upper(N2).tolist(),
      'hashes':{**expected,p.name:digest(p),Path(__file__).name:digest(Path(__file__))},
      'scope':['all independent scalar directions, not an eight-frame span','whole state box in the indicated complex field strip',
        'no root platform or shoulder substituted by middle data','actual new flow domain and Gi response terms still required',
        'per-row values allow the true nonuniform correction jets to be inserted later']}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('R603_MIDDLE_JOINT_VELOCITY',json.dumps(summary),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
