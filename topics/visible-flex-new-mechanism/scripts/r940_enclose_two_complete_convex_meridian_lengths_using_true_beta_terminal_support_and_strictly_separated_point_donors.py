"""Enclose both actual meridian lengths by integrating convex support on each entire normal meridian. Point donors remain strictly behind every true contact."""
import hashlib,json,sys,math
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=144
E=3e-10
def mul(a,b,c,d):return np.minimum.reduce([a*c,a*d,b*c,b*d])-E,np.maximum.reduce([a*c,a*d,b*c,b*d])+E
def ends(a):return float(a.lower())-2e-15,float(a.upper())+2e-15
def data_axis(lo,hi,ix,rad,n):
    iz=2;other=1-ix;part=(lo[:,3+other]<=0)&(hi[:,3+other]>=0)&(hi[:,3+ix]>.5);assert part.any()
    yl=lo[part];yh=hi[part];bl=ends(arb(float(yl[:,5].min())).asin())[0];bh=ends(arb(float(yh[:,5].max())).asin())[1]
    # At the fixed reflection meridian the unit direction of increasing latitude is (-Nz,Nh).
    dx=mul(yl[:,ix],yh[:,ix],-yh[:,5],-yl[:,5]);dz=mul(yl[:,2],yh[:,2],yl[:,3+ix],yh[:,3+ix])
    dl=float(np.min(dx[0]+dz[0]))-E;dh=float(np.max(dx[1]+dz[1]))+E
    mid=(bl+bh)/2;pi=arb.pi();step=(pi/2-arb(mid))/n;angle=[arb(mid)+(i+arb(.5))*step for i in range(n)]
    nx=np.array([float(x.cos().mid()) for x in angle]);nz=np.array([float(x.sin().mid()) for x in angle]);w=float(step.mid())
    low=np.empty(n);up=np.empty(n)
    for i in range(0,n,120):
        c=nx[i:i+120,None];ss=nz[i:i+120,None];low[i:i+120]=np.max(np.minimum(c*lo[None,:,ix],c*hi[None,:,ix])+np.minimum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)-E
        up[i:i+120]=np.max(np.maximum(c*lo[None,:,ix],c*hi[None,:,ix])+np.maximum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)+E
    return dict(nx=nx,nz=nz,low=low,up=up,w=w,extra=(bh-bl)*1.48/2+1.18*(math.pi/2-mid)*w/4+1e-7,dl=dl,dh=dh,b=[bl,bh],nb=int(part.sum()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha256']
    ff=np.load(f);lo,hi=ff['lower'],ff['upper'];assert np.isfinite(lo).all() and np.all(lo<=hi)
    s=[data_axis(lo,hi,ix,.296,cfg['nodes']) for ix in [0,1]]
    N=lo[:,3:6];H=hi[:,3:6];Y=lo[:,:3];Z=hi[:,:3];hmin=np.zeros(len(lo))
    for d in range(3):hmin+=mul(N[:,d],H[:,d],Y[:,d],Z[:,d])[0]
    def donors(ix,rc,top):
        D=[]
        for j in range(cfg['levels']+1):
            z=top*j/cfg['levels'];room=hmin-np.maximum(N[:,2]*z,H[:,2]*z)-cfg['gap']-4*E
            if room.min()<0:continue
            a=min(np.sqrt(max(0,rc*rc-z*z)),np.min(room/np.maximum(1e-15,np.maximum(abs(N[:,ix]),abs(H[:,ix])))))-5e-8
            if a<=1e-8:continue
            for sign in [-1,1]:
                p=np.zeros(3);p[ix]=sign*a;p[2]=z;D.append(p)
        D=np.asarray(D)*(1-5e-7);assert len(D)>1
        gap=(hmin[None,:]-(np.maximum(D[:,None,0]*N[None,:,0],D[:,None,0]*H[None,:,0])+np.maximum(D[:,None,1]*N[None,:,1],D[:,None,1]*H[None,:,1])+np.maximum(D[:,None,2]*N[None,:,2],D[:,None,2]*H[None,:,2]))).min()-3*E
        size=np.max(np.linalg.norm(D,axis=1))+E;assert gap>=cfg['gap'] and size<rc
        return D,float(gap),float(size)
    def length(ix,D):
        d=s[ix];en=np.maximum.reduce(d['nx'][:,None]*D[None,:,ix]+d['nz'][:,None]*D[None,:,2],axis=1);v0=d['w']*np.sum(.296+np.maximum(d['low'],en-E));v1=d['w']*np.sum(.296+np.maximum(d['up'],en+E))
        # Smooth support can be selected within the chosen C0 tolerance of the complete hull.
        err=d['extra']+2.3*cfg['support_tol'];return [float(v0-d['dh']-err),float(v1-d['dl']+err)]
    recs=[];bank={}
    for r in cfg['center_radii']:
        for top in cfg['heights']:
            for ix in [0,1]:
                D,g,size=donors(ix,r,top);L=[length(j,D) for j in [0,1]];rec=dict(axis=ix,r=r,top=top,gap=g,size=size,num=len(D),L=L,difference=[L[0][0]-L[1][1]-E,L[0][1]-L[1][0]+E]);recs.append(rec);bank[(r,top,ix)]=D
    high=max(recs,key=lambda r:r['difference'][0]);low=min(recs,key=lambda r:r['difference'][1])
    for r in [high,low]:print(json.dumps(r),flush=True)
    strict=high['difference'][0]>0 and low['difference'][1]<0;print(json.dumps(dict(strict_opposite=strict,axis_boxes=[dict(b=d['b'],derivative=[d['dl'],d['dh']],count=d['nb']) for d in s])),flush=True)
    pick=lambda a:bank[(a['r'],a['top'],a['axis'])];dest=out/'actual-certified-point-donor-carriers-for-the-two-reflection-meridians.npz';np.savez_compressed(dest,upper=pick(high),lower=pick(low));print(json.dumps(dict(member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True);(out/'all-true-meridian-integral-budgets.json').write_text(json.dumps(dict(candidates=recs,high=high,low=low,strict=strict)))
if __name__=='__main__':main()
