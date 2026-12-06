"""Search different closed reference metrics with a wider throat, a noncircular shell and invariant true area."""
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
import closed
import inclined
import marks


def rot(x,a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[c,-s],[s,c]])@x


class Shell:
    def __init__(self,r0,extra,major,minor,orient,roll):
        self.radius=r0+extra;self.u=np.array([np.cos(orient),np.sin(orient)]);self.v=np.array([-self.u[1],self.u[0]])
        self.major=major;self.minor=minor;self.roll=roll
    def support(self,d):
        a=d@self.u;b=d@self.v
        return self.radius*np.linalg.norm(d,axis=1)+self.major*a+np.hypot(self.major*a,self.minor*b)
    def points(self,turn,nt,nu):
        n=np.c_[np.cos(2*np.pi*np.arange(nu)/nu),np.sin(2*np.pi*np.arange(nu)/nu)]
        a=n@self.u;b=n@self.v;den=np.hypot(self.major*a,self.minor*b)
        base=self.radius*n+self.major*self.u+(self.major**2*a[:,None]*self.u+self.minor**2*b[:,None]*self.v)/den[:,None]
        A,B=turn.curve(np.linspace(0.,1.,nt))
        xy=base[None,:,:]+self.roll*A[:,None,None]*n
        z=-self.roll*B[:,None,None]+np.zeros((nt,nu,1))
        return np.concatenate([xy,z],axis=-1).reshape(-1,3)


def support_body(body,L,Lh,dirs):
    az=dirs[:,:2];dz=dirs[:,2]
    t=np.linspace(0.,1.,75);q=body.nose;rf=body.cfg['flare'];R=body.cfg['bend']
    h0=body.r0*body.collar['normalized_height'];H=body.zv+L
    A,B=body.flare.curve(t)
    f=(body.r1-rf*A)[:,None]*np.linalg.norm(az,axis=1)+(h0+rf*B)[:,None]*dz
    A,B=q.curve(t);cs,sn,_=np.array([q.at(w) for w in t]).T
    b=R*B[:,None]*az[:,0]+(H+R*A)[:,None]*dz+body.rad*np.hypot(cs[:,None]*az[:,0]-sn[:,None]*dz,az[:,1])
    xe=R*B[-1];pe=(body.rad-body.nscale*B)[:,None]*np.hypot(az[:,1],dz)
    cap=(xe+Lh+body.nscale*A)[:,None]*az[:,0]+(H+R*A[-1])*dz+pe
    return np.maximum.reduce([body.r0*np.linalg.norm(az,axis=1)+np.maximum(0,h0*dz),f.max(0),b.max(0),cap.max(0)])


def section(body,L,Lh,beta,phi,t,nose,yaw,phase):
    if beta not in body.turns:body.turns[beta]=closed.Turn(0.,beta)
    q=body.turns[beta];A,B=q.curve(1.);aa,bb=body.nose.curve(t)
    z=body.zv+L+body.cfg['bend']*A;x=body.cfg['bend']*B
    p=body.rad-np.where(nose,body.nscale*bb,0.);ax=np.where(nose,Lh+body.nscale*aa,0.)
    co=np.cos(phi+phase);si=np.sin(phi+phase);ct,st=np.cos(beta),np.sin(beta)
    return inclined.spin(np.stack(np.broadcast_arrays(x+ax*st+p*co*ct,p*si,z+ax*ct-p*co*st),axis=-1),yaw)


def paths(body,L,Lh,routes):
    starts=[];ends=[];tq=[];length=[];sel=[]
    sh=np.arange(24)*np.pi/12;xx,ww=np.polynomial.legendre.leggauss(8)
    for row,(name,t) in zip(routes,[('mouth',0),('side',0),('mid',.5),('w1',34/52),('w2',45/52),('pole',1)]):
        base=np.array(row['angles']);ph=(np.array([1.,-1.])[:,None,None]*base+sh[None,:,None]).reshape(-1,len(base))
        parts=[(3,body.cfg['flare']*body.flare.length,'flare'),(2,L,'straight'),
               (8,body.cfg['bend']*body.nose.length,'elbow')]
        if name!='mouth':
            parts.append((2,Lh,'straight'))
            if t>0:parts.append((4,body.nscale*body.nose.length*t,'nose'))
        total=np.full(len(ph),(body.r0-body.r1)*math.hypot(1.,body.collar['q']))
        offset=0
        for n,l,piece in parts:
            u=ph[:,offset:offset+n];du=np.diff(ph[:,offset:offset+n+1])
            q=(np.arange(n)[:,None]+(1+xx)/2)/n
            if piece=='flare':p=body.r1-body.cfg['flare']*body.flare.curve(q.ravel())[0].reshape(q.shape)
            elif piece=='nose':p=body.rad-body.nscale*body.nose.curve(t*q.ravel())[1].reshape(q.shape)
            else:p=body.rad
            j=(body.rad/(body.cfg['bend']*body.nose.length)*np.array([body.nose.at(w)[2] for w in q.ravel()]).reshape(q.shape) if piece=='elbow' else 0.)
            h=1-j*np.cos(u[:,:,None]+du[:,:,None]*(1+xx)/2)
            total+=l/n*np.sum(np.hypot(h,p*du[:,:,None]*n/l)*ww/2,axis=(1,2))
            offset+=n
        starts.extend(ph[:,0]);ends.extend(ph[:,-1]);tq.extend([t]*len(ph));sel.extend([name!='mouth']*len(ph));length.extend(total)
    return np.c_[body.r0*np.cos(starts),body.r0*np.sin(starts),np.zeros(len(starts))],np.array(ends),np.array(tq),np.array(length),np.array(sel)


def triple(S,P,Q):
    # Place each true labelled three-point orbit in its own Euclidean two-plane.
    # For the two common anchors A and B the optimal planar rotation, and hence
    # the all-O(3) weighted lower bound, is the modulus of one complex covariance.
    n=len(S);i,j=np.triu_indices(n,1)
    d=S[j]-S[i];l=np.linalg.norm(d,axis=1)
    i=i[l>.5];j=j[l>.5];d=d[l>.5];l=l[l>.5]
    if len(i)>96:
        pick=np.argsort(l)[::max(1,len(l)//96)][:96];i=i[pick];j=j[pick];d=d[pick];l=l[pick]
    d/=l[:,None];l=l[:,None]
    X=P[None,:,:]-S[i,None,:];Y=Q[None,:,:]-S[i,None,:]
    a=np.einsum('ijk,ik->ij',X,d);b=np.einsum('ijk,ik->ij',Y,d)
    x=a+1j*np.sqrt(np.maximum(0,(X*X).sum(-1)-a*a));y=b+1j*np.sqrt(np.maximum(0,(Y*Y).sum(-1)-b*b))
    best=(-1.,None)
    for v,w in [(.28,.40),(.40,.35),(.18,.46),(.10,.45),(.50,.36)]:
        cx=v*l+w*x;cy=v*l+w*y
        u0=v*l*l+w*abs(x)**2-abs(cx)**2;u1=v*l*l+w*abs(y)**2-abs(cy)**2
        cov=v*l*l+w*x.conj()*y-cx.conj()*cy
        val=np.maximum(u0+u1-2*abs(cov),0.);a0,a1=np.unravel_index(np.argmax(val),val.shape)
        z=float(np.sqrt(val[a0,a1]))
        if z>best[0]:best=(z,[int(i[a0]),int(j[a0]),int(a1),v,w])
    return best


def run(cfg,prior,out):
    out.mkdir(exist_ok=True,parents=True)
    rows=json.loads(next(prior.rglob('actual-labelled-diagonal-paths.json')).read_text())
    ph=np.linspace(0,2*np.pi,29,endpoint=False);nn=np.linspace(0,np.pi/2,20)
    pp,tt=np.meshgrid(ph,nn);d=np.c_[np.sin(tt.ravel())*np.cos(pp.ravel()),np.sin(tt.ravel())*np.sin(pp.ravel()),np.cos(tt.ravel())]
    dirs=np.vstack([d,-d]);start=cfg['shape'];top=[];stats=[];newbest=[]
    ang=np.tile(2*np.pi*np.arange(20)/20,5);tcap=np.repeat([0,.35,.68,.86,1.],20);iscap=np.full(len(ang),True)
    for rn in cfg['new_nose_scales']:
        q=closed.Turn(0.,np.pi/2);a=rn*q.curve(1.)[1];R=a+1+cfg['elbow_extra']
        shape=dict(start,nose=rn,bend=R,initial_angles=[np.pi/2],terminal_angles=[np.pi/2])
        body=inclined.Sphere(shape,inclined.collar())
        sa,sb=body.full.curve(np.linspace(0,1,75));roll=shape['outer_roll']
        sheet=roll*(sa[:,None]*np.linalg.norm(dirs[:,:2],axis=1)-sb[:,None]*dirs[:,2]).max(0)
        ntries=0;npath=0;nsize=0;nupper=0;bucket=[];closest=[];rejected=[];seen=0;outline=None
        for L,Lh in itertools.product(cfg['vertical'],cfg['horizontal']):
            # Different initial metrics have different meridian lengths and different
            # sectional radii. Reintegrate each changed path once per source.
            entry,pend,mt,U,ms=paths(body,L,Lh,rows)
            source=support_body(body,L,Lh,dirs);P=section(body,L,Lh,np.pi/2,ang,tcap,iscap,0.,0.)
            poses=[];reserve=[];tube_cache={}
            for delta,dx,yaw,phase in itertools.product(cfg['angle_change'],cfg['horizontal_change'],cfg['yaw'],cfg['phase']):
                b1=np.pi/2+delta;L1=L-dx-R*delta/(1-q.eps);H1=Lh+dx
                if L1<.08 or H1<.08:continue
                ntries+=1
                Q=section(body,L1,H1,b1,pend,mt,ms,yaw,phase)
                gap=np.linalg.norm(Q-entry,axis=1)-1.00000101*U
                # The whole mouth is now free. Retain only genuine nose anchors.
                gp=float(gap[ms].max());gm=float(gap.max())
                tag=(delta,dx)
                if tag not in tube_cache:tube_cache[tag]=body.tube(np.pi/2,b1,L,L1,max(Lh,H1))
                tube=tube_cache[tag];npath+=int(gp<=.01);nupper+=int(gp<=.01 and tube>=-.02)
                rec=([delta,dx,yaw,phase,L1,H1],gp,gm,tube)
                if gp>.01 or tube<-.02:reserve.append(rec)
                else:poses.append(rec)
            poses+=sorted(reserve,key=lambda r:max(r[1],-r[3]))[:16]
            poses=[(po,gp,gm,tb,section(body,po[4],po[5],np.pi/2+po[0],ang,tcap,iscap,po[2],po[3])) for po,gp,gm,tb in poses]
            for major,aspect,theta in itertools.product(cfg['ellipse_major'],cfg['aspect'],cfg['orientation']):
                K=Shell(body.r0,cfg['hole_gap'],major,major*aspect,theta,roll)
                support=np.maximum(source,K.support(dirs[:,:2])+sheet)
                di=float(np.max(support[:len(d)]+support[len(d):]))
                if di>=10.02:continue
                nsize+=1
                S=K.points(body.full,3,12)
                ini=np.linalg.norm(S[:,None,:]-P[None,:,:],axis=2)
                for pose,gap,mouth,tube,Q in poses:
                    dd=np.linalg.norm(S[:,None,:]-Q[None,:,:],axis=2)
                    haus=(float(dd.max())-di)/2.;pair=float(abs(dd-ini).max())/2
                    proxy=min(pair-.3*di,haus,-gap,tube,10-di)
                    if outline is None or proxy>outline[0]:outline=[proxy,di,pair,haus,gap,tube,pose,L,Lh,major,aspect,theta]
                    if haus<-.23 or pair<.175*di:continue
                    seen+=1
                    lo,w=triple(S,P,Q);merit=min(lo-.3*di,haus,-gap,tube,10-di)
                    rec=dict(score=merit,marked=lo,pair=pair,haus=haus,witness=w,D=di,path=gap,mouth=mouth,tube=tube,
                        rn=rn,R=R,a=a,L=L,Lh=Lh,major=major,aspect=aspect,orientation=theta,pose=pose)
                    bucket.append(rec)
                    if len(bucket)>54:bucket=sorted(bucket,key=lambda v:v['score'],reverse=True)[:30]
        bucket=sorted(bucket,key=lambda v:v['score'],reverse=True)[:25];top.extend(bucket)
        stats.append([rn,ntries,npath,nupper,nsize,seen,len(bucket),outline])
        print('NEW_WIDER_CLOSED_REFERENCES',json.dumps(dict(counts=stats[-1],best=bucket[:2])),flush=True)
    (out/'wider-shells-and-two-changing-straight-lengths.json').write_text(json.dumps(dict(counts=stats,best=sorted(top,key=lambda t:t['score'],reverse=True)),indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
