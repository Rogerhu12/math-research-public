"""A physical constant-area elbow, compared throughout in the same original material coordinates."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
import closed
import inclined
import marks


def P(t):
    g=np.clip(t,0.,1.)
    return g**3*(10+g*(-15+6*g))


def dP(t):
    g=np.clip(t,0.,1.)
    return 30*g*g*(1-g)**2


def IP(t):
    g=np.clip(t,0.,1.)
    return g**4*(2.5-3*g+g*g)+np.maximum(0.,t-1)


def bisect(low,high,equation):
    low,high=np.broadcast_arrays(low,high)
    for _ in range(56):
        x=(low+high)/2;g=equation(x)
        low=np.where(g<0,x,low);high=np.where(g<0,high,x)
    return (low+high)/2


class Motion:
    def __init__(self,shape,L,Lh,relative,top_phase,yaw,extension):
        self.c=shape;self.L=L;self.Lh=Lh;self.delta=relative;self.phase=top_phase;self.yaw=yaw
        self.R=shape.cfg['bend'];self.a=shape.rad;self.e=shape.nose.eps
        self.b0=np.pi/2
        # The material interface preceding the straight terminal sleeve
        # remains the same station for every time and retains the same angle.
        self.end=L+self.R*self.b0/(1-self.e);self.S=self.end+extension
        self.klo=.1*self.S;self.khi=.73*self.S;self.kt=.11*self.S
        self.znorm=self.khi-self.klo-self.kt
        if self.a*(self.b0+max(0,relative))>=self.znorm:raise ValueError('surrogate focus')
        self.surfaces=shape.turns

    def turn(self,beta):
        if beta not in self.surfaces:self.surfaces[beta]=closed.Turn(0.,beta)
        return self.surfaces[beta]

    def kappa(self,x,beta):
        x1=(x-self.klo)/self.kt;x2=(x-self.khi+self.kt)/self.kt
        w=(P(x1)-P(x2))/self.znorm
        wp=(dP(x1)-dP(x2))/(self.kt*self.znorm)
        W=(IP(x1)-IP(x2))*self.kt/self.znorm
        return beta*w,beta*wp,beta*W

    def angle(self,s,beta):
        e=self.e;length=self.R*beta/(1-e);left=self.end-length
        t=np.clip((s-left)/length,0,1)
        def ease(z):return z**3*(1-z/2)
        def de(z):return z*z*(3-2*z)
        leftx=np.minimum(1,t/e);rightx=np.minimum(1,(1-t)/e)
        g=np.where(t<e,e*ease(leftx),np.where(t>1-e,(1-e)-e*ease(rightx),t-e/2))
        rate=np.where(t<e,de(leftx),np.where(t>1-e,de(rightx),1.))
        return beta*g/(1-e),rate/self.R,left,length

    def get(self,x,u,t):
        beta=self.b0+t*self.delta;psi=t*self.yaw;phase=t*self.phase;a=self.a
        k,kx,B=self.kappa(x,beta)
        t0=.12*self.S;t1=.68*self.S;tt=(x-t0)/(t1-t0)
        al=psi+(phase-psi)*P(tt);alx=(phase-psi)*dP(tt)/(t1-t0)
        z=u+al
        v=bisect(z-a*k-1e-13,z+a*k+1e-13,lambda v:v-a*k*np.sin(v)-z)
        sn,co=np.sin(v),np.cos(v);K=1-a*k*co
        vx=(alx+a*kx*sn)/K;vu=1/K
        rhs=x-a*co*B
        s=bisect(np.zeros_like(x),np.full_like(x,self.S),lambda ss:ss-a*co*self.angle(ss,beta)[0]-rhs)
        th,kr,left,length=self.angle(s,beta);h=1-a*kr*co
        sx=(K+a*sn*(B-th)*vx)/h;su=a*sn*(B-th)*vu/h
        turn=self.turn(beta)
        A,Bc=turn.curve(np.clip((s-left)/length,0.,1.).ravel()).reshape((2,)+s.shape)
        cn=np.stack([np.cos(th),th*0,-np.sin(th)],axis=-1)
        T=np.stack([np.sin(th),th*0,np.cos(th)],axis=-1);ey=np.array([0.,1.,0.])
        ctr=np.stack([self.R*Bc+np.maximum(s-self.end,0)*np.sin(beta),th*0,
            self.c.zv+np.minimum(s,left)+self.R*A+np.maximum(s-self.end,0)*np.cos(beta)],axis=-1)
        N=co[...,None]*cn+sn[...,None]*ey;f=-sn[...,None]*cn+co[...,None]*ey
        point=ctr+a*N;Ds=h[...,None]*T;Du=a*f
        dx=Ds*sx[...,None]+Du*vx[...,None];du=Ds*su[...,None]+Du*vu[...,None]
        return tuple(inclined.spin(q,psi) for q in (point,dx,du,N))

    def upper(self,t,az,section):
        beta=self.b0+t*self.delta;psi=t*self.yaw;phase=t*self.phase
        turn=self.turn(beta);A,B=turn.curve(1.);L=self.end-self.R*turn.length
        T=np.array([np.sin(beta),0.,np.cos(beta)]);cn=np.array([np.cos(beta),0.,-np.sin(beta)])
        ctr=np.array([self.R*B,0.,self.c.zv+L+self.R*A])
        a,b=self.c.nose.curve(section);ax=np.r_[0.,self.Lh+self.c.nscale*a]
        rad=np.r_[self.a,self.a-self.c.nscale*b]
        v=az+t*self.phase
        return inclined.spin(ctr+ax[:,None,None]*T+rad[:,None,None]*(np.cos(v)[None,:,None]*cn+
                                      np.sin(v)[None,:,None]*[0.,1.,0.]),psi)


def gram(P,Q):
    D=np.stack([P,Q],axis=-1)
    return D.swapaxes(-1,-2)@D


def spectrum(g,I):
    L=np.linalg.inv(np.linalg.cholesky(g))
    return np.linalg.eigvalsh(L@I@L.swapaxes(-1,-2))


def path_gate(mot):
    az=2*np.pi*np.arange(48)/48;tc=np.array([0.,.24,.48,.72,.9,1.]);body=mot.c
    P=mot.upper(1.,az,tc);E=np.c_[body.r0*np.cos(az),body.r0*np.sin(az),az*0]
    angle=np.abs(np.angle(np.exp(1j*(az[:,None]-az[None,:]))))
    U=((body.r0-body.r1)*math.hypot(1.,body.collar['q'])+body.cfg['flare']*body.flare.length+
       mot.end-body.rad*np.pi/2*np.cos(az)[None,None,:]+body.rad*angle[:,None,:]+
       np.r_[0.,mot.Lh+body.nscale*body.nose.length*tc][None,:,None])
    d=np.linalg.norm(P[None,:,:,:]-E[:,None,None,:],axis=-1);g=d-1.00000101*U
    ij=np.unravel_index(np.argmax(g),g.shape)
    return float(g[ij]),list(map(int,ij))


def basis_stops(mot,times):
    q=[0.,mot.S,mot.klo,mot.klo+mot.kt,mot.khi,mot.khi-mot.kt,.12*mot.S,.68*mot.S]
    for t in times:
        b=mot.b0+t*mot.delta
        L=mot.R*b/(1-mot.e);lo=mot.end-L
        q+=list(lo+L*np.array([0.,mot.e,1-mot.e,1.]))
    return np.unique(q)


def screen(cfg,prior,exact,out):
    out.mkdir(exist_ok=True,parents=True)
    proofs=json.loads(next(exact.rglob('directed.json')).read_text())
    candidates=json.loads(next(prior.rglob('changed.json')).read_text())['cases']
    table=[];selected={};nz=cfg['samples']
    for proof in proofs:
        row=candidates[proof['index']];p=row['proposed_pose'];c=dict(cfg['shape'])
        c.update(shell_radius=row['b'],shell_offset=row['offset'],initial_angles=[np.pi/2],terminal_angles=[np.pi/2])
        body=inclined.Sphere(c,inclined.collar());L=p['length'];Lh=p['horizontal']
        hard=np.load(next(prior.rglob(f"full-hard-marks-{row['marked_model']}.npz")))
        I=hard['active'];w=hard['weights'];X=hard['initial'];Y0=X.copy()
        for delta in cfg['angle_changes']:
            b1=np.pi/2+delta;L1=L-body.cfg['bend']*delta/(1-body.nose.eps)
            if L1<=0:continue
            geometry=body.tube(np.pi/2,b1,L,L1,Lh)
            for yaw in cfg['yaws']:
                for phase in cfg['phases']:
                    mot=Motion(body,L,Lh,delta,phase,yaw,cfg['extension'])
                    az=2*np.pi*np.arange(144)/144
                    moving=mot.upper(1.,az,np.arange(53)/52).reshape(-1,3);Y=Y0.copy();Y[53*144:]=moving
                    mw=marks.fit(X[I],Y[I],w)[0]**.5;u=Y[:53*144:18]
                    mm=Y[53*144::18];hd=max(np.max(np.linalg.norm(u-q,axis=1)) for q in mm)
                    path,idx=path_gate(mot)
                    g=dict(shell=row['index'],delta=delta,yaw=yaw,phase=phase,L1=L1,
                          Dupper=proof['Dupper'],solid=geometry,path=path,path_indices=idx,
                          weighted_lower=mw,marked_room=mw-.3*proof['Dupper'],unmarked_lower=(hd-proof['Dupper'])/2)
                    table.append(g)
        available=[g for g in table if g['shell']==row['index']]
        feasible=[g for g in available if g['solid']>0 and g['path']<0 and g['unmarked_lower']>0]
        # If a hard inequality fails, retaining the least offending complete
        # case locates the actual defect and still exercises the formula.
        rank=lambda g:min(g['solid'],-g['path'],g['unmarked_lower'],g['marked_room'])
        pick=max(feasible or available,key=rank);selected[row['index']]=pick
        print('CONSTANT_AREA_POSE_SCREEN',row['index'],len(available),len(feasible),
              len([g for g in feasible if g['marked_room']>0]),json.dumps(pick),flush=True)
        (out/'constant-area-poses.json').write_text(json.dumps(table)+'\n')
        # The complete material maps on the attached rigid pieces preserve
        # the old tensors exactly. All nonrigid jets occur on the following pipe.
        best=Motion(body,L,Lh,pick['delta'],pick['phase'],pick['yaw'],cfg['extension'])
        times=np.linspace(0.,1.,9);br=basis_stops(best,times)
        roots,weights=np.polynomial.legendre.leggauss(4)
        xx=np.unique(np.r_[np.linspace(0.,best.S,nz),br,
                   ((br[:-1]+br[1:])[:,None]/2+np.diff(br)[:,None]*roots/2).ravel()])
        XX,UU=np.meshgrid(xx,np.arange(113)*2*np.pi/113,indexing='ij')
        ref=best.get(XX,UU,0.);G=gram(ref[1],ref[2]);allrows=[]
        for i,t in enumerate(times):
            P=best.get(XX,UU,t);K=gram(P[1],P[2]);mu=spectrum(G,K)
            de=float(np.max(abs(np.linalg.det(K)/np.linalg.det(G)-1)))
            ar=float(np.max(abs(np.linalg.det(K)-best.a**2)))
            pe=np.unravel_index(np.argmax(abs(mu-1)),mu.shape)
            res=dict(t=t,whole_sampled_gram_error=np.max(abs(mu-1)),area_determinant_residual=de,
                     absolute_constant_determinant=ar,at=[float(XX[pe[:2]]),float(UU[pe[:2]]),int(pe[2])])
            allrows.append(res)
            np.savez_compressed(out/f'constant-area-entire-pipe-{row["index"]}-{i}.npz',
                        x=xx,u=UU[0],xyz=P[0],dx=P[1],du=P[2],normal=P[3],spectrum=mu)
        print('CONSTANT_AREA_TRUE_FAMILY',row['index'],json.dumps(allrows),flush=True)
        (out/f'all-time-read-{row["index"]}.json').write_text(json.dumps(allrows)+'\n')


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());prior=Path(sys.argv[2]);exact=Path(sys.argv[3])
    screen(cfg,prior,exact,Path(sys.argv[4]))
