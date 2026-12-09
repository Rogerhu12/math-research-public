"""Price the same two-sided C2 position function on the full original material bank."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from actual_paired_coordinates import load,restore,prim,metric_jets,relative
from scipy.interpolate import BSpline

def new_bank(nr,na,offset=0.):
    rad=(np.arange(nr)+1.)/nr
    angle=2*np.pi*(np.arange(na)+offset)/na
    return np.r_[0j,(rad[:,None]*np.exp(1j*angle)).ravel()]

def jets(z,Q,W,corr,pole,primitive,metric,rmax,phase,cut):
    xy=Q[:,0];rr=np.linalg.norm(xy,axis=1)
    sel=(rr>0)&(rr<=rmax)
    out=W.copy()
    if np.any(rr==0):
        inds=rr==0;sp=metric_jets(metric,np.array([0.]))[0][0]
        align=sp*np.array([[np.cos(phase),np.sin(phase)],[-np.sin(phase),np.cos(phase)]])@pole
        out[inds]+=Q[inds]@align
    if not np.any(sel):return out
    R=rr[sel];q=Q[sel];uv=primitive(R);l=uv[:,0]
    u=np.arctan2(q[:,0,1],q[:,0,0])+uv[:,1]+phase
    delta=corr(l,u)
    v=np.stack([np.cos(u),np.sin(u)],axis=1);vv=np.stack([-np.sin(u),np.cos(u)],axis=1)
    x=l/cut;t=np.maximum(0.,1-x*x);aa=l*t**4;ad=t**4-8*x*x*t**3;add=(-24*x*t**3+48*x**3*t**2)/cut
    b=np.stack([aa[:,None]*v,aa[:,None]*vv,ad[:,None]*v,-aa[:,None]*v,ad[:,None]*vv,add[:,None]*v],axis=1)
    delta+=b@pole
    er=q[:,0]/R[:,None];et=np.stack([-er[:,1],er[:,0]],axis=1)
    sp,v1,f,ps,pss=metric_jets(metric,R)
    ri=np.einsum('ni,nji->nj',er,q[:,1:3]);ti=np.einsum('ni,nji->nj',et,q[:,1:3])/R[:,None]
    ui=ti+ps[:,None]*ri;li=sp[:,None]*ri
    w=np.empty_like(delta);w[:,0]=delta[:,0];w[:,1:3]=ui[:,:,None]*delta[:,1,None]+li[:,:,None]*delta[:,2,None]
    dot=lambda a,b:np.einsum('ni,ni->n',a,b)
    for j,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        k=j+3;rq=dot(er,q[:,k])+R*ti[:,a]*ti[:,b]
        tq=(dot(et,q[:,k])-ri[:,a]*ti[:,b]-ri[:,b]*ti[:,a])/R
        uij=tq+pss*ri[:,a]*ri[:,b]+ps*rq;lij=v1*ri[:,a]*ri[:,b]+sp*rq
        w[:,k]=(uij[:,None]*delta[:,1]+lij[:,None]*delta[:,2]+(ui[:,a]*ui[:,b])[:,None]*delta[:,3]+
                (ui[:,a]*li[:,b]+li[:,a]*ui[:,b])[:,None]*delta[:,4]+(li[:,a]*li[:,b])[:,None]*delta[:,5])
    out[sel]+=w
    return out


class Position:
    def __init__(self,d):
        self.l=d['primary_radial'];self.u0=d['primary_angular'][0]
        traces=d['delta_position_and_two_radial_traces'].transpose(0,2,1,3)
        self.n=traces.shape[2]
        self.coeff=np.fft.rfft(traces,axis=2)/self.n
        self.fx=np.arange(self.coeff.shape[2]);self.scale=np.full(len(self.fx),2.);self.scale[[0,-1]]=1.
    def __call__(self,l,u):
        result=np.zeros((len(l),6,3));inside=(l>=self.l[0])&(l<=self.l[-1])
        ids=np.flatnonzero(inside);xx=l[inside];uu=u[inside]
        lo=np.clip(np.searchsorted(self.l,xx,side='right')-1,0,len(self.l)-2)
        for key in np.unique(lo):
            mask=lo==key;ii=ids[mask];L=xx[mask];U=uu[mask];aa=key;bb=key+1
            # Work outward from the nearest endpoint of the true interval.
            anti=L>(self.l[aa]+self.l[bb])/2
            for rev in (False,True):
                take=anti==rev
                if not np.any(take):continue
                i,j=(bb,aa) if rev else (aa,bb);h=self.l[j]-self.l[i];t=((L[take]-self.l[i])/h)[:,None]
                index=ii[take];E=np.exp(1j*(U[take,None]-self.u0)*self.fx[None,:])*self.scale
                for angular in (0,1,2):
                    DD=E*((1j*self.fx)**angular)
                    src=np.concatenate([self.coeff[i],self.coeff[j]],axis=0)
                    views=(DD@src.transpose(1,0,2).reshape(len(self.fx),18)).real.reshape(-1,6,3)
                    y,vy,wy,y1,vy1,wy1=views.transpose(1,0,2);dy=y1-y
                    v=h*vy;v1=h*vy1;w=h*h*wy;w1=h*h*wy1
                    a3=10*dy-6*v-4*v1-1.5*w+.5*w1
                    a4=-15*dy+8*v+7*v1+1.5*w-w1;a5=6*dy-3*v-3*v1-.5*w+.5*w1
                    result[index,(0,1,3)[angular]]=y+t*(v+t*(w/2+t*(a3+t*(a4+t*a5))))
                    if angular<2:result[index,(2,4)[angular]]=(v+t*(w+t*(3*a3+t*(4*a4+t*5*a5))))/h
                    if angular==0:result[index,5]=(w+t*(6*a3+t*(12*a4+t*20*a5)))/(h*h)
        return result


def metrics(W,Q,mt,r,D,orient,ray):
    T=W[:,1:3];g=T@T.transpose(0,2,1)
    cross=np.cross(T[:,0],T[:,1]);nn=np.linalg.norm(cross,axis=1);N=orient*cross/nn[:,None]
    sf=np.einsum('ni,nji->nj',N,W[:,3:]);B=sf[:,[0,1,1,2]].reshape(-1,2,2)
    X=W[:,0];supp=np.einsum('ni,ni->n',N,(X-r*N)*ray);ev=relative(g,mt.pullback(Q))
    return np.stack([np.max(abs(ev-1),axis=1),r*np.max(abs(relative(B,g)),axis=1),
                     -supp,2*np.linalg.norm(X,axis=1)-D],axis=1)


def main():
    config,folder,out=map(Path,sys.argv[1:]);cfg=json.loads(config.read_text());out.mkdir(exist_ok=True,parents=True)
    carrier,chart,metric,co,parent,pair=restore(folder,cfg)
    dense=co.primitive.sol
    co.primitive.sol=lambda v: dense(v) if np.asarray(v).size else np.empty((1,0))
    d=load(folder/'actual-relative-physical-correction.npz')
    if str(d['pair'])!=pair['actual_joint_state_sha256']:raise ValueError('wrong correction parent')
    rmax=brentq(lambda r:float(co.depth(np.array([r*r]))[0])-float(parent['blend_core']),np.sqrt(.97),1.,xtol=4e-15)
    at=prim(metric,rmax);phase=float(co.six(np.array([[rmax,0.]]))[0,0,0])-at([rmax])[0,1]
    corr=Position(d);pole=d['polar_coefficient'];cut=float(d['polar_cutoff'])
    z0=load(folder/'independent-new-Cauchy-cap-witnesses.npz')['material_points']
    old=parent['complete_mandatory_physical_points'];fine=new_bank(*cfg['independent_final_grid'],offset=cfg['independent_final_offset'])
    r,D=float(parent['normal_radius']),float(parent['diameter_bound']);sg=float(parent['outward_sign'])
    ray=parent['positive_ray_numerators']/2**20
    def report(z,baseline,tag):
        rows=[];zs=[];peak_only=[]
        for i in range(0,len(z),8192):
            zz=z[i:i+8192];W=carrier.evaluate(zz);Q=chart(zz)
            if baseline:peak_only.append(metrics(W,Q,metric,r,D,sg,ray).max(axis=0))
            actual=jets(zz,Q,W,corr,pole,at,metric,rmax,phase,cut);vv=metrics(actual,Q,metric,r,D,sg,ray)
            ix=np.unique(np.argsort(vv,axis=0)[-64:].ravel());rows.append(vv[ix]);zs.append(zz[ix])
        vals=np.concatenate(rows);feet=np.concatenate(zs);worst=np.argmax(vals,axis=0);feet=feet[worst];mx=vals[worst,np.arange(4)]
        result=dict(count=len(z),gram_peak=float(mx[0]),focal=float(mx[1]),support=float(-mx[2]),point=float(mx[3]),
                    material_feet=np.stack([feet.real,feet.imag],axis=1).tolist())
        if peak_only:result['restored_parent_maxima']=np.max(peak_only,axis=0).tolist()
        print(tag,json.dumps(result),flush=True)
        (out/(tag+'.json')).write_text(json.dumps(result,indent=2))
        return result
    witness=report(np.unique(np.r_[z0,old]),True,'ALL_RETAINED_PHYSICAL_WITNESSES')
    final=report(fine,False,'EXACT_ORIGINAL_INDEPENDENT_BANK_NEW_WORLD')
    print('ONE_PHYSICAL_WORLD_ON_ORIGINAL_FOOT_BANK',json.dumps(dict(pair=pair['actual_joint_state_sha256'],complete=final)),flush=True)


if __name__=='__main__':main()
