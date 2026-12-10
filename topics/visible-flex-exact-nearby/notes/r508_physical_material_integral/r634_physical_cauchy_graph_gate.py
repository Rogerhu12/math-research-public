"""Continue the same nonlinear middle Cauchy solution on the real physical circle."""
import hashlib,io,json,sys,zipfile
from pathlib import Path
import numpy as np

U=1.0000000002
T=1e-80
S,M,N=4.671418214845624,5.45176731631273,6.230920331077978

def gauss(path):
    with zipfile.ZipFile(path) as z: raw=z.read('negative-gauss-time-budgets.npz')
    assert hashlib.sha256(raw).hexdigest()=='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
    with np.load(io.BytesIO(raw)) as d:
        l,r=d['left'],d['right'];v=d['upper'].copy();C=d['terms']
        for i,b in enumerate([0,.0027,.0054]):
            v[i]=np.minimum(v[i],(np.exp(-294*b)*U*C[i,:,0]+np.exp(-288*b)*U*C[i,:,1]+C[i,:,2:].sum(axis=1))*1.000003)
        v+=np.array([1.885001e-9,2.023817e-9,2.545088e-9])[:,None]
    return l,r,v*U

def run(table,clock,forcing,initial_speed=0.,initial_slope=None,initial_frame=0.):
    q=json.loads(clock.read_text());a=np.load(table);fl,fr,F=gauss(forcing)
    ql=np.array([v['l'] for v in q]);qr=np.array([v['r'] for v in q])
    assert a[0,0]<=S-2.1*8.449e-13 and a[-1,1]>=N+2.1*8.449e-13
    n=np.unique(np.r_[a[:,0],a[:,1],fl,fr,ql,qr]);n=n[(n>=a[0,0])&(n<=a[-1,1])]
    lo,hi=n[:-1],n[1:];ia=a[:,0].searchsorted(lo,'right')-1
    ig=fl.searchsorted(lo,'right')-1;ic=ql.searchsorted(lo,'right')-1
    assert len(a[0])==24 and np.all(hi<=a[ia,1]) and np.all(hi<=fr[ig]) and np.all(hi<=qr[ic])
    results=[]
    for dr,inds in [(-1,np.where(hi<=M)[0][::-1]),(1,np.where(lo>=M)[0])]:
        dmin=(1/5.227-initial_speed/.393)/U;dmax=(1.976+initial_speed/.393)*U;E=initial_speed;lift=initial_frame;rec=[]
        first=a[ia[inds[0]]];slope=first[16]*U+T;mean=first[17]/U-T
        if initial_slope is not None:
            # Only slope/mean occurs, so normalize both by the same new initial q average.
            slope=initial_slope;mean=1.
        initial=dict(dmin=dmin,dmax=dmax,slope=slope,qMean=mean)
        fulld=dmin;defect=0.;bmin=mean;gt=0.
        for i in inds:
            row=a[ia[i]];v=q[ic[i]];h=(hi[i]-lo[i])*U+T;u0,u1=v['u'];k0,k1=v['q'];j0,j1=v['qt']
            asp=(j1 if dr>0 else -j0)
            if asp<0: den=k1
            else: den=k0
            assert den>0
            mix=max(0,(u1 if dr>0 else -u0)+asp/(2*den)+2e-12)*U
            m=max(row[2],row[3])*U+T;f=F[0,ig[i]];df=F[2,ig[i]]/.0018*U
            forcingRate=(row[14]*f+row[15]*df)*U+T
            cap=E+.002
            g=(max(0,row[12 if dr>0 else 13]+mix)+u1*cap*(3*m+cap))*U+T
            ex=np.exp(g*h)*U
            e1=(E+h*forcingRate)*ex+T
            if e1>cap:raise ValueError('failed speed bootstrap')
            ma=m+e1;pa=row[19]+e1*(2*m+e1)
            # Real derivative growth and signed q-average evolution on the true Y circle.
            rate=(max(0,u1*(4*pa+ma*ma+(1 if dr<0 else 0)))+mix)*U+T
            slope*=np.exp(rate*h)*U
            mean/=np.exp(u1*pa*h)*U
            le=slope/mean*U;exd=np.exp(u1*pa*h)*U
            fixed=row[8]-e1/(np.sqrt(k0)/U) if k0>0 else -1e100
            drift=dmin/exd-h*le*U-T
            lower=max(drift,fixed)/U-T
            dmax=(dmax+h*le)*exd+T
            if k0>0:dmax=min(dmax,(row[21]+e1*U/np.sqrt(k0))*U+T)
            dd=min(max(dmax-row[8],row[21]-lower)+1e-13,e1*U/np.sqrt(k0) if k0>0 else 1e10)*U+T
            # Along theta'=the true c, the affine velocities agree. U+cV has entries cu,k*d,0.
            oldM=1.726*1.142/np.sqrt(.630)
            driftFrame=(np.sqrt(max(0,k1))+oldM+1/row[8])*e1+1.726*f/(np.sqrt(.630)*.386)
            lift+=2.70*h*driftFrame*U+T
            E=e1;gt+=h*g;defect+=h*forcingRate;dmin=lower;fulld=min(fulld,lower);bmin=min(bmin,mean)
            rec.append((lo[i],hi[i],dmin,dd,E,slope,le,lift))
        results.append(dict(direction=dr,initial=initial,speed=E,minimumD=fulld,terminalD=dmin,
                        qMeanFloor=bmin,maximumFrameChange=lift,growthIntegral=gt,forceIntegral=defect,
                        terminalSlope=slope,minimumCell=list(rec[int(np.argmin(np.array(rec)[:,2]))])))
    return results

if __name__=='__main__':
    paths=tuple(Path(s) for s in sys.argv[1:4]); print(json.dumps({'original':run(*paths),'open':run(*paths,initial_speed=1e-5,initial_slope=6.,initial_frame=.01)},indent=2))
