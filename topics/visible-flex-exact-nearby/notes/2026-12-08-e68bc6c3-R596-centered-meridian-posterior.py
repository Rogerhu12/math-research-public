"""Certify the three Bernstein coefficients of the newly centered E46 equation.

The Bernstein controls are signed combinations of independently frozen C2
quintics. Their convex hull covers every real control between the two faces.
"""
from pathlib import Path
import hashlib, json, math, sys
import numpy as np

area=Path(sys.argv[1]).resolve()
case=int(sys.argv[2])
if case not in (0,1,2): raise ValueError('control vertex')
notes=Path(__file__).resolve().parent
pre='2026-12-07-e68bc6c3-'
def script(stem): return (notes/(pre+stem+'.py')).read_text()
def unique(s,a,b):
    if s.count(a)!=1: raise ValueError(a)
    return s.replace(a,b)

# Retain the verified degree-six rows and rebuild only the common input to
# this new residual. Neither historical test of an older trial is called.
hpath=notes/(pre+'R581-sixth-order-signed-residual.py')
prepare=hpath.read_text().split('with tempfile.NamedTemporaryFile')[0]
env=dict(__file__=str(hpath),__name__='prepare')
exec(compile(prepare,str(hpath),'exec'),env)
src=env['s']
shellfile=notes/(pre+'R581-signed-interior-physical-column.py')
shellenv=dict(__file__=str(shellfile),__name__='prepare_shell')
exec(compile(shellfile.read_text().split('validator=notes')[0],str(shellfile),'exec'),shellenv)
if case!=1: shellenv['shell']()

# Import the original two independent residual estimates as functions of a
# common meridian. Both read coefficients of the very same residual here.
graded=script('R581-graded-particular-residual')
graded=graded[graded.index('sector=np.array'):graded.index('fn=here/')]
graded=graded[:graded.index("            first=verified")]+"            return wn,rem\n    return Measure\n"
rates=np.load(area/'local-rates.npy')
if rates.shape!=(19601,8) or not np.all(np.isfinite(rates)) or np.any(rates<=0): raise ValueError('rates')
local=dict(np=np,rates=rates)
exec(graded,local);build=local['build']
pos=script('R581-positive-nodal-residual')
pos=pos[pos.index('def one(a,b):'):pos.index('# Only the new local sources')]
env=dict(src=src);exec(pos,env);src=env['src'].split('rN=math.hypot')[0]

src=unique(src,"kind=sys.argv[2]","kind='negative-newton'")
aa=src.index("blob=(area/");bb=src.index('clock=np.array',aa)
src=src[:aa]+"""files=['negative-newton','unit-shell']+['newton-increment-'+str(k) for k in range(3)]
hashes=['08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10',
        'ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0',
        'acc12057bd99a17096c008ddb79953deaac0bb7a8fc3ce7cd8f960b912062503',
        '81a58f728a1f807f10f7a432e07dd34f552980652aac13936c71beeaf80a585b',
        '937d5e7728ac18520122fba09b574c4f893186bf6839579a5652b2353142dd97']
xi=(case-1)*2.171e-7
weights=[[1.,xi,1.,0.,0.],[1.,0.,-.5,2.,-.5],[1.,xi,0.,0.,1.]][case]
raw=np.zeros(len(grid)*n+2);shapes=[]
for k,(name,digest,w) in enumerate(zip(files,hashes,weights)):
    if not w:continue
    blob=(area/(name+'.bin')).read_bytes()
    if hashlib.sha256(blob).hexdigest()!=digest:raise ValueError(name)
    rr=-np.frombuffer(blob,dtype='<f8')
    yk=rr[:-2].reshape(len(grid),n,1);ds,dds=b.slopes(yk,grid,anchor)
    for f in (ds,dds):
        p=(f[anchor-1,1]+f[anchor,0])/2;f[anchor-1,1]=p;f[anchor,0]=p
    shapes.append((k,w,yk,ds,dds));raw+=w*rr
y=raw[:-2].reshape(len(grid),n,1);eta,exterior=raw[-2]/16,raw[-1]
corrP=sum((w*yk[[0,-1]] for k,w,yk,ds,dds in shapes if k>=2),start=np.zeros((2,n,1)))
"""+src[bb:]
src=unique(src,'    ends,er=data.polar()',"""    ends,er=data.polar()
    if xi:
        c=np.array(data.read('shell-clock.json'))
        fields.extend((c,np.memmap(area/('shell-'+k+'.bin'),dtype='<f8',mode='r',shape=(len(c),n,10))) for k in ('value','flux'))""")
src=unique(src,"measure=scope['SplitResidual'](grid,j)","measure=build(scope['SplitResidual'])(grid,j)")
src=unique(src,"for start in range(0,N,48):","totals=np.zeros(6)\nfor start in range(0,N,48):")
src=unique(src,"    yy,yp,ypp=b.hfield(y,ds,dds,grid,i,tx,second=True)", """    alljets=None;increment=None
    for k,w,yk,dk,ek in shapes:
        term=[b.scale(v,w) for v in b.hfield(yk,dk,ek,grid,i,tx,second=True)]
        alljets=term if alljets is None else [b.plus(x,y) for x,y in zip(alljets,term)]
        if k>=2:increment=term if increment is None else [b.plus(x,y) for x,y in zip(increment,term)]
    yy,yp,ypp=alljets
    def masses(zz):
        v=zz[0].norm()[:,:,0];p=zz[1].norm()[:,:,0]
        return np.stack([np.sum(v*v*nu,axis=1),np.sum(p*p*nu,axis=1),np.sum(v*v*nu*(9*j*j),axis=1)],axis=1)
    h=(R[ix]-L[ix])[:,None];mask=(R[ix]>6.215)&(L[ix]<6.231)
    totals[:3]+=np.sum(h*masses(increment),axis=0)
    totals[3:]+=np.sum((h*mask[:,None])*masses(alljets),axis=0)""")
src=unique(src,"        a,d=samples","        a,d=samples[:2]")
src=unique(src,"        Q=b.plus(Q,f,-1)","""        Q=b.plus(Q,f,-1)
        if xi:
            Q=b.plus(Q,b.scale(samples[2],xi),-1);P=b.plus(P,b.scale(samples[3],xi),-1)""")
src=unique(src,"node,zero=measure.finish(*bound)", """gn=-1.1896288443220617
gk=clock[-1,11:18]
if abs(sum(gk)-gn)+clock[-1,18]+3e-14*np.sum(abs(gk))>1e-7:raise ValueError(('north gain',gk,clock[-1,18]))
bound[-1,0]+=gn*.00000904277924989749*eta
node,zero=measure.finish(*bound)""")
src=unique(src,"edge+=.000011165*abs(eta)+4.283e-8*abs(raw[-2])","edge+=1.71713e-8*abs(eta)+4.283e-8*abs(raw[-2])+1e-25")
# The 1e-25 allowance covers scalar additions in the boundary, gauges and
# parameter combination (<2e-11 total absolute size, coefficients <2).
src=src[:src.index("print('POSITIVE_MATERIAL47_NODAL")]
src+="""wn,rem=measure.report()
incp=np.zeros(2)
for k in range(2,5):
    if weights[k]:incp+=weights[k]*(-np.fromfile(area/(files[k]+'.bin'),dtype='<f8')[-2:])
out=dict(case=case,weights=weights,nodal=small,center=measure.center_norm,positiveRange=newErr,edges=edge,gauges=gr.tolist(),lift=wn,weighted=rem,
    inputThetaTauL2=(np.sqrt(totals[3:])*(1+1e-9)+1e-26).tolist(),deltaH1=math.sqrt(sum(totals[:3])+incp@incp)*(1+1e-9)+1e-25,
    fullTrial=math.sqrt(math.fsum(energy)+raw[-2:]@raw[-2:])*(1+1e-9)+1e-25,scaledEta=abs(raw[-2])*(1+1e-12)+1e-25)
print('R596_CORRECTED_BERNSTEIN_RESIDUAL',json.dumps(out,separators=(',',':')),flush=True)
"""
scope=dict(globals(),__name__='corrected_residual',__file__=str(notes/(pre+'R580-material47-response-certification.py')))
exec(compile(src,scope['__file__'],'exec'),scope)
