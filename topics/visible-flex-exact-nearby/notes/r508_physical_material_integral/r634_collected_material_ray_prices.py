"""Collect the two true labeled material reads; every positive price is outward inflated."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def up(x):return np.nextafter(np.asarray(x)*(1+2e-8)+1e-160,np.inf)
def join(folder,stem):
    paths=sorted(folder.glob(stem+'*.npz'))+sorted(folder.glob('pilot-*.npz'))
    vs=[];es=[];ids=[];need=None
    for p in paths:
        with np.load(p) as f:
            if need is not None and not np.array_equal(need,f['need']):raise ValueError('support')
            need=f['need'];ids.extend(f['indices']);vs.extend(f['stats']);es.extend(f['edges'])
    ids=np.array(ids);j=ids.argsort()
    if not np.array_equal(ids[j],need):raise ValueError('overlap or gap')
    v=np.array(vs)[j]
    if not np.isfinite(v).all() or np.min(v)<0:raise ValueError('invalid bound')
    return need,np.array(es)[j],v,{p.name:sha(p) for p in paths}
def run(foot,rates,core,out,angle=None,four=None):
    m=.73697;M=1.21687
    clk=core/'r607-wave-clock.json'
    if sha(clk)!='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599':raise ValueError('clock')
    g=sorted(json.loads(clk.read_text()),key=lambda j:j['l'])
    fs,e,v,ft=join(foot,'law-')
    if len(fs)!=3483 or list(fs)!=list(range(3483)):raise ValueError('incomplete true trajectory')
    a=up(v[:,:7].sum(axis=0));p=up(v[:,7:].max(axis=0))
    D=up(3*M/m*a[0]);hq=p[3];delta0=up(hq+a[1]+D*a[2])
    logjac=up(delta0+hq+86.1/m*D);clog=up(delta0+172.2/m*D)
    du=up(M*D);dv=up(2*du);ds=up(dv/6)
    rs,re,b,rt=join(rates,'crossing-')
    if not np.array_equal(re,e[rs]):raise ValueError('different clock')
    dt=up(re[:,1]-re[:,0]);z=np.sqrt(np.maximum([g[j]['q'][1] for j in rs],0))
    zs=up(z*b[:,0]);x4=np.full(len(rs),np.inf)
    if four is not None:
        with np.load(four) as f: finer=f['rows']
        if finer.shape!=(256,9) or not np.isfinite(finer).all():raise ValueError('four-cell shape')
        if set(finer[:,0])!={2165,2175,2538,2547}:raise ValueError('four-cell indices')
        for ix in sorted(set(finer[:,0])):
            jj,=np.flatnonzero(rs==ix);t=finer[finer[:,0]==ix]
            if len(t)!=64 or t[0,1]!=re[jj,0] or t[-1,2]!=re[jj,1] or not np.array_equal(t[:-1,2],t[1:,1]):
                raise ValueError('incomplete four-cell subdivision')
            if np.any(t[:,2]<=t[:,1]) or np.any(t[:,3:]<0):raise ValueError('invalid prices')
            widths=up(t[:,2]-t[:,1]);den=(re[jj,1]-re[jj,0])*(1-1e-9)
            cell=np.minimum(t[:,3:7],b[jj,:4])
            zs[jj]=min(zs[jj],up(widths@(cell[:,0]*t[:,8])/den))
            x4[jj]=up(widths@t[:,7]/den)
            b[jj,0]=min(b[jj,0],up(cell[:,0].max()))
            b[jj,1:4]=np.minimum(b[jj,1:4],up((widths@cell[:,1:4])/den))
    U=up(b[:,0].max()); integ=up(dt@b[:,:4])
    diag=up(np.sqrt(M/m)*(2*U+integ[3])/6)
    Az=up(m*m*(dt@zs));Xz=up(m*m*integ[1]/3)
    tv=up((2*U+integ[3])/6);pure=up(np.sum(b[:,4]))
    qr=np.array([k['q'] for k in g]);tt=e[:,1]-e[:,0]
    ls=tt*np.sqrt(np.maximum(qr[:,0],0))*m*(1-1e-9)
    hs=tt*np.sqrt(np.maximum(qr[:,1],0))*M*(1+1e-9)
    lo=np.maximum(np.r_[0,np.cumsum(ls[:-1])]*(1-1e-9),.685-np.cumsum(hs[::-1])[::-1]*(1+1e-9))-1e-7
    hi=np.minimum(np.cumsum(hs)*(1+1e-9),.700-np.r_[np.cumsum(ls[:0:-1])[::-1],0]*(1-1e-9))+1e-7
    extended=(lo<=5/8+3*ds)&(hi>=1/16-3*ds)
    if not np.array_equal(np.flatnonzero(extended),rs):raise ValueError('boundary enlargement')
    coeff=up((D*Xz+np.expm1(delta0)*Az)/m)
    density=up(np.expm1(clog)*np.exp(clog)*Az/m);translation=up(dv*tv)
    d=dict(fullClock=len(fs),body=len(rs),mass=a.tolist(),peak=p.tolist(),D=D,
           label=du,otherFoot=dv,opticalCut=ds,sameLaunchLogR=delta0,
           samePointLogJac=logjac,oppositeIncomingLogR=clog,Pband=U,
           differentialMass=integ.tolist(),crossingArm=diag,pureCentral=pure,
           Az=Az,Xz=Xz,kernelTV=tv,transportedCoefficient=coeff,
           rowJacobian=density,rowTranslation=translation,
           commonFootPlaneError=up(coeff+density+translation),foot=ft,derivative=rt)
    # All new prices use the same northern terminal normalization. The
    # upper endpoint of each suffix includes its entire starting cell.
    reverse=lambda x: up(np.cumsum(x[::-1],dtype=float)[::-1])
    distance=up((3*M/m)*reverse(v[:,0]))
    delta=up(2*M*distance)
    h_error=up(hq+reverse(v[:,1]+distance*v[:,2]))
    other_r=up(h_error+(172.2/m)*distance)
    xy=np.minimum(up(m*m*b[:,1]/3),x4)
    source=up(m*m*zs)
    if angle is not None:
        ag,ae,av,at=join(angle,'angular-')
        if not np.array_equal(ag,rs) or not np.array_equal(ae,re):
            raise ValueError('angular reader used a different closed support')
        xy=np.minimum(xy,av[:,0])
        d['angularFiles']=at
    if four is not None:d['fourCellSource']=sha(four)
    d['integratedAngular']=float(up(dt@xy))
    match=up((dt@(distance[rs]*xy+np.expm1(h_error[rs])*source))/m)
    distortion=up((dt@(np.expm1(other_r[rs])*source))/m)
    transport=up((dt@(delta[rs]*b[:,3])+2*np.max(delta[rs]*b[:,0]))/6)
    d.update(localMatchedDensity=float(match),localJacobian=float(distortion),
             localTranslation=float(transport),
             localOppositePlaneError=float(up(match+distortion+transport)),
             localHalfRayEndpoint=float(up(np.max(delta[rs]*b[:,0])/6)))
    out.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
    print('R634_FOOT_PRICES',json.dumps({k:v for k,v in d.items() if k not in ('foot','derivative','angularFiles')}))
    print('R634_FOOT_SHA',sha(out))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('foot','derivative','core','out'):p.add_argument(key,type=Path)
    p.add_argument('--angle',type=Path);p.add_argument('--four',type=Path)
    a=p.parse_args();run(a.foot,a.derivative,a.core,a.out,a.angle,a.four)
