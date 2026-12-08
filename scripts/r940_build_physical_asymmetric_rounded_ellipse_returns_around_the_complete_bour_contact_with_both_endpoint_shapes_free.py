"""Build whole rounded-ellipse returns in the actual moving contact normal planes, freed at both endpoints."""
import json,itertools
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ellipe
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import world as F

def table(a,ratio,r):
    b=ratio*a;n=4096
    t=np.arange(n+1)*2*np.pi/n;c=np.cos(t);s=np.sin(t);E=np.hypot(a*s,b*c)
    speed=E+r*a*b/E**2
    p=4*a*ellipe(1-ratio**2)+2*np.pi*r
    arc=np.r_[0,np.cumsum((speed[:-1]+speed[1:])*np.pi/n)];arc*=2*np.pi/arc[-1]
    x=a*c+r*b*c/E;y=b*s+r*a*s/E;x[-1]=x[0];y[-1]=y[0]
    return CubicSpline(t,arc),CubicSpline(arc,np.stack([x,y],axis=-1),axis=0,bc_type='periodic'),p/(2*np.pi)

def parts(m):
    s=np.linspace(0,2*np.pi,len(m['C']),endpoint=False)
    x=splineC=F.spline(m['C']);return x,m['N'],m['B']

def direct(pose,t,u,q):
    k,phase,amp,base0,delta=pose
    return np.pi/2+base0+amp*np.cos(k*u+phase)+t*delta*np.cos(k*u+phase+.44)

def gridfield(m,tab,pose,t,u,q):
    U=u[:,None];Q=q[None,:];p,shape,bar=tab
    beta=direct(pose,t,U,Q);c=np.cos(beta);s=np.sin(beta)
    t0=np.arctan2(-m['ratio']*s,c)%(2*np.pi);at=p(t0)
    x=shape((at+Q)%(2*np.pi))-shape(at%(2*np.pi));hs=c*x[...,0]-s*x[...,1];vs=s*x[...,0]+c*x[...,1]
    cc,n,b=m['pieces'];return cc(u)[:,None,:]+hs[...,None]*n(u)[:,None,:]+vs[...,None]*b(u)[:,None,:]

def jets(x):
    def diff(x,axis,order=1):
        n=x.shape[axis];kk=(1j*np.fft.fftfreq(n,d=1/n))**order
        dims=[1]*x.ndim;dims[axis]=n
        return np.fft.ifft(np.fft.fft(x,axis=axis)*kk.reshape(dims),axis=axis).real
    U=diff(x,0);Q=diff(x,1)
    return np.stack([x,U,Q,diff(x,0,2),diff(U,1),diff(x,1,2)],axis=-2)

def diag(x,full=False,r=None):
    w=jets(x);G,N,k,area=F.geometry(w)
    xx=x.reshape(-1,3);hull=ConvexHull(xx);D=pdist(xx[hull.vertices]).max()
    if not full:return [float(k),float(area),float(D)]
    n=N.reshape(-1,3);tree=cKDTree(xx);balls=min(tree.query(xx+sign*r*n)[0].min()-r for sign in [-1,1])
    opp=cKDTree(xx+r*n).query(xx-r*n)[0].min()-2*r
    return dict(k=k,area=area,D=float(D),balls=float(balls),opposite=float(opp),Gqq_range=[float(G[...,1,1].min()),float(G[...,1,1].max())])

def prepare(par,t,n):
    R,a,ratio,ratio2,pose=par
    F.R=R;F.P[9]=R;m=F.raw(-.18*t,n);m['pieces']=parts(m)
    rat=ratio+(ratio2-ratio)*t
    aa=a*ellipe(1-ratio**2)/ellipe(1-rat**2)
    m['ratio']=rat;m['ellipse']=table(aa,rat,R);return m

def coarse_models(R,n,ts):
    F.R=R;F.P[9]=R;out=[]
    for t in ts:
        m=F.raw(-.18*t,n);m['pieces']=parts(m);out.append(m)
    return out

def coarse(nu,nq):
    u=np.arange(nu)*2*np.pi/nu;q=np.arange(nq)*2*np.pi/nq;ts=[0,.5,1];rows=[]
    for R in [.29,.34,.395]:
        try:ms=coarse_models(R,1024,ts)
        except ValueError:continue
        for a,ra,rb in [( .26,.26,.26),(.41,.20,.20),(.55,.16,.16),(.63,.16,.36),(.46,.36,.16),(.55,.29,.48)]:
            tabs=[table(a*ellipe(1-ra**2)/ellipe(1-(ra+t*(rb-ra))**2),ra+t*(rb-ra),R) for t in ts]
            for k,ph,am,base,delta in itertools.product([0,1,2],[0.,1.63],[0.,.22],[-.34,.10],[.65,-.78]):
                if k==0 and (ph!=0 or am!=0):continue
                pose=[k,ph,am,base,delta];xs=[]
                for m,t,tab in zip(ms,ts,tabs):
                    m['ratio']=ra+t*(rb-ra);xs.append(gridfield(m,tab,pose,t,u,q))
                ds=[diag(x) for x in xs];d0=ds[0][2];r=d0/10;kc=max(z[0] for z in ds)
                xx=[x[::2,::2].reshape(-1,3) for x in xs];dd0=pdist(xx[0]);mark=float(np.max(abs(pdist(xx[-1])-dd0)))/2
                # This quotient distance uses the same two physically anchored arc-length labels on each original cross section.
                scale=mark/d0;ratio_curv=r*kc
                rows.append(dict(par=[R,a,ra,rb,pose],scale=scale,ratio_curv=ratio_curv,Dinit=d0,diams=[v[2] for v in ds],minimum_area=min(v[1] for v in ds),dshape=abs(ds[-1][2]-d0)/2))
    return rows

def main():
    out=Path('world');out.mkdir(exist_ok=True);rows=coarse(32,48)
    if not rows:raise ValueError('all material frames singular')
    axes=[lambda x:x['ratio_curv'],lambda x:-x['scale']+max(0,x['ratio_curv']-1)*.3,lambda x:-x['dshape']/x['Dinit']+max(0,x['ratio_curv']-1)*.27,lambda x:-x['scale']+max(0,x['ratio_curv']-1)*.09]
    rep={}
    for key in axes:
        for x in sorted(rows,key=key)[:5]:rep[str(x['par'])]=x
    u=np.arange(96)*2*np.pi/96;q=np.arange(128)*2*np.pi/128;ts=np.linspace(0,1,7);held=[]
    for row in rep.values():
        par=row['par'];xs=[];ds=[];g0=None;peak=0;gg=[]
        for t in ts:
            m=prepare(par,t,2048);x=gridfield(m,m['ellipse'],par[-1],t,u,q);xs.append(x)
            D=diag(x)[2];r=(D if not ds else ds[0]['D'])/10
            d=diag(x,True,r);ds.append(d);w=jets(x);G,n,k,ar=F.geometry(w);gg.append(G)
            if g0 is None:
                z,V=np.linalg.eigh(G);g0=(V/np.sqrt(z)[...,None,:])@V.swapaxes(-1,-2)
            peak=max(peak,float(abs(np.log(np.linalg.eigvalsh(g0@G@g0))).max()))
        xx=[x[::3,::4].reshape(-1,3) for x in xs];d0=pdist(xx[0]);mark=float(np.max(abs(pdist(xx[-1])-d0)))/2
        result=dict(parameters=par,marked=mark,sampled_ratio=mark/ds[0]['D'],peak_reference_log=peak,all=ds,shape_diameter_change=abs(ds[-1]['D']-ds[0]['D'])/2)
        held.append(result)
        index=len(held)-1
        np.savez_compressed(out/f'physical-cross-section-{index}.npz',u=u,q=q,t=ts,positions=np.asarray(xs,dtype=np.float32),gram=np.asarray(gg,dtype=np.float32))
        print('ellipse-physical',json.dumps([index,par,mark/ds[0]['D'],peak,max(a['k']*ds[0]['D']/10 for a in ds),min(d['opposite'] for d in ds),result['shape_diameter_change']]),flush=True)
    (out/'full-physical-rolling-ellipse-candidates.json').write_text(json.dumps(dict(coarse=rows,held=held),indent=1))
    print('ellipse-counts',len(rows),len(held),flush=True)
if __name__=='__main__':main()
