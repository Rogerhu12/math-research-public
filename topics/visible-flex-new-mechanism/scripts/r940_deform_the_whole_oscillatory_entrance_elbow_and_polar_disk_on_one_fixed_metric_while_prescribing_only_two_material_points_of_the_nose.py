"""Fit actual Cartesian positions on one closed surface. Only two upper material points move by prescription."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.integrate import quad
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree

import closed
import inclined


EY=np.array([0.,1.,0.])
EZ=np.array([0.,0.,1.])
EX=np.array([1.,0.,0.])
PI=np.pi


def quintic(t):
    t=np.clip(t,0.,1.)
    return t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)


def turn_data(turn,t):
    c,s,d=turn.at(float(t));e=turn.eps
    if t<e: dd=turn.length*6*(t/e)*(1-t/e)/e
    elif t>1-e: dd=-turn.length*6*((1-t)/e)*(1-(1-t)/e)/e
    else: dd=0.
    return c,s,d,dd


class Body:
    def __init__(self,cfg):
        self.cfg=cfg
        self.body=inclined.Sphere(dict(cfg['shape'],initial_angles=[PI/2],terminal_angles=[PI/2]),inclined.collar(layers=15))
        o=self.body;self.rn=cfg['shape']['nose'];self.R=cfg['shape']['bend'];self.rf=cfg['shape']['flare']
        self.a=o.rad;self.qend=1/128;self.kt=math.hypot(1.,self.qend)
        self.lengths=np.array([self.kt*(o.r0-o.r1),self.rf*o.flare.length,cfg['vertical'],
                               self.R*o.nose.length,cfg['horizontal'],self.rn*o.nose.length])
        self.edges=np.r_[0.,np.cumsum(self.lengths)]
        A,B=o.nose.curve(1.);self.xe=self.R*B;self.ze=o.zv+cfg['vertical']+self.R*A
        self.pole=np.array([self.xe+cfg['horizontal']+self.rn*A,0.,self.ze])
        self.ht=o.r0*o.collar['normalized_height']
        self.cumulative={};total=0.
        for j in range(19,-1,-1):
            self.cumulative[j]=total;ell=.125/2**j
            total+=self.tail_height(ell,1.)
        self.tail_closure=abs(total-self.ht)
        self.fit_end=self.edges[-2]+cfg['polar_chart']*self.lengths[-1]
        # Every entry and exit controls the same material section. The final
        # affine patch includes a complete open neighborhood of the pole.
        fractions=cfg['radial_knots']
        grid=np.unique(np.concatenate([self.edges[i]+self.lengths[i]*np.asarray(f) for i,f in enumerate(fractions)]))
        grid=grid[(grid>0)&(grid<self.fit_end)]
        self.knots=np.r_[[0.]*6,grid,[self.fit_end]*6]
        self.num=len(self.knots)-6;eye=np.eye(self.num)[:,3:-3]
        self.bs=BSpline(self.knots,eye,5,extrapolate=False)
        self.maxmode=cfg['modes'];self.fnum=1+2*self.maxmode
        self.n=(self.num-6)*self.fnum+4

    def tail_height(self,ell,v):
        o=self.body
        def f(x):
            Q=closed.slope_value(ell,x,True,128.)[0]
            return o.r0*.125*ell**3*math.exp(-ell*(1+x))*Q
        return quad(f,0.,v,points=[w for w in [.375,.5,.875] if 0<w<v],epsabs=4e-15,limit=100)[0]

    def tail(self,x):
        o=self.body;r=o.r0-x/self.kt
        if x<=2e-15:return r,0.,0.,0.
        sig=-math.log1p(-x/(self.kt*o.r0));j=max(0,math.ceil(math.log2(.125/sig)))
        ell=.125/2**j;v=min(1.,max(0.,sig/ell-1));Q=closed.slope_value(ell,v,True,128.)[0]
        low=ell**2/128.;high=0.;dw=0.
        if .375<v<.5:
            z=1-(v-.375)/.125;high=1.;dw=-quintic(z)[1]/.125
        if .875<v<1.:
            z=(v-.875)/.125;high=4.;dw=quintic(z)[1]/.125
        Qv=0. if high==0. else 2*dw*(high-low)*Q/(Q+high*low/Q)
        return r,self.cumulative.get(j,0.)+self.tail_height(ell,v),.125*ell**2*Q,.125*ell*Qv/(r*self.kt**2)

    def sample(self,x,angle):
        # The six rows use (x,u), with a polar Cartesian affine chart at the collapsed endpoint.
        c0=np.cos(angle);s0=np.sin(angle);nang=len(angle);out=np.empty((len(x),nang,6,3))
        for row,xx in enumerate(x):
            i=min(5,max(0,np.searchsorted(self.edges[1:],xx,side='right')));d=xx-self.edges[i]
            t=min(1.,max(0.,d/self.lengths[i]))
            if i in (0,1,2):
                n=EX;T=EZ;c=np.zeros(3);r=self.a;cs=1.;rs=0.;css=0.;rss=0.
                if i==0:
                    r,h,q,css=self.tail(xx);c[2]=h;rs=-1/self.kt;cs=q/self.kt
                elif i==1:
                    cphi,sphi,rate,_=turn_data(self.body.flare,t);A,B=self.body.flare.curve(t)
                    r=self.body.r1-self.rf*A;c[2]=self.ht+self.rf*B
                    rs=-cphi;cs=sphi;rss=sphi*rate/self.lengths[i];css=cphi*rate/self.lengths[i]
                else:c[2]=self.body.zv+d
            elif i==3:
                cc,ss,rate,dr=turn_data(self.body.nose,t);kap=rate/self.lengths[i]
                T=ss*EX+cc*EZ;n=cc*EX-ss*EZ
                A,B=self.body.nose.curve(t)
                c=self.R*B*EX+(self.body.zv+self.cfg['vertical']+self.R*A)*EZ
                er=c0[:,None]*n+s0[:,None]*EY;et=-s0[:,None]*n+c0[:,None]*EY
                h=1-self.a*kap*c0
                out[row]=np.stack([c+self.a*er,h[:,None]*T,self.a*et,
                        h[:,None]*kap*n-self.a*(dr/self.lengths[i]**2)*c0[:,None]*T,
                        self.a*kap*s0[:,None]*T,-self.a*er],axis=1)
                continue
            else:
                n=-EZ;T=EX
                c=self.xe*EX+self.ze*EZ;r=self.a;cs=1.;rs=0.;css=0.;rss=0.
                if i==4:c=c+d*EX
                else:
                    cc,ss,rate,_=turn_data(self.body.nose,t);A,B=self.body.nose.curve(t)
                    c=c+(self.cfg['horizontal']+self.rn*A)*EX;r=self.a-self.rn*B
                    cs=cc;rs=-ss;css=-ss*rate/self.lengths[i];rss=-cc*rate/self.lengths[i]
            er=c0[:,None]*n+s0[:,None]*EY;et=-s0[:,None]*n+c0[:,None]*EY
            out[row]=np.stack([c+r*er,cs*T+rs*er,r*et,css*T+rss*er,rs*et,-r*er],axis=1)
        return out

    def layout(self,points,angles,offset):
        edges=list(self.knots)+list(self.edges)
        # Include every retained change of the balanced tail and every polynomial
        # turn front. Unmoved exterior and the limiting endpoint have exact charts.
        for j in range(self.cfg['layout_tail_depth']):
            ell=.125/2**j
            for v in [0,.375,.5,.875,1]:
                edges.append(self.kt*self.body.r0*(-math.expm1(-ell*(1+v))))
        for i in [1,3,5]:
            for f in [.024,.976]:edges.append(self.edges[i]+f*self.lengths[i])
        E=np.unique(np.round(edges,14));E=E[(E>=0)&(E<=self.edges[-1]+1e-14)]
        E[0]=0.;E[-1]=self.edges[-1]
        gauss=np.polynomial.legendre.leggauss(points)[0]
        X=(E[:-1,None]+np.diff(E)[:,None]*(1+gauss)/2).ravel()
        return Mesh(self,X,(np.arange(angles)+offset)*2*PI/angles)

    def hard(self):
        z=[]
        for f,g in [(34/52,72/144),(45/52,123/144)]:
            x=self.edges[-2]+f*self.lengths[-1]
            z.append(Mesh(self,np.array([x]),np.array([2*PI*g])))
        return z


class Mesh:
    def __init__(self,o,x,u):
        self.x=x;self.u=u
        raw=o.sample(x,u)
        self.raw=raw.reshape(-1,6,3);self.nx=len(x);self.nu=len(u)
        mats=[]
        w0=(x-o.edges[2])/(o.edges[-2]-o.edges[2]);w,wx,wxx=quintic(w0)
        wx/=o.edges[-2]-o.edges[2];wxx/=(o.edges[-2]-o.edges[2])**2
        omega=np.arange(1,o.maxmode+1)
        phase=u[:,None]*omega[None,:];C=np.cos(phase);S=np.sin(phase);ones=np.ones((len(u),1))
        f=[np.c_[ones,C,S],np.c_[0*ones,-S*omega,C*omega],np.c_[0*ones,-C*omega**2,-S*omega**2]]
        K=[]
        for j in range(3):
            B=o.bs(np.clip(x,0.,o.fit_end),nu=j)
            B[x>=o.fit_end]=0.;K.append(sparse.csr_matrix(B))
        X=raw[:,:,0]-o.pole
        def affine(typ):
            w0=w[:,None,None];w1=wx[:,None,None];w2=wxx[:,None,None]
            Z=[w0*X,w1*X+w0*raw[:,:,1],w0*raw[:,:,2],
               w2*X+2*w1*raw[:,:,1]+w0*raw[:,:,3],
               w1*raw[:,:,2]+w0*raw[:,:,4],w0*raw[:,:,5]][typ]
            const=[w,wx,0*w,wxx,0*w,0*w][typ]
            return sparse.csr_matrix(np.c_[np.repeat(const,len(u)),Z.reshape(-1,3)])
        for h,(xr,ur) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            mats.append(sparse.hstack([sparse.kron(K[xr],sparse.csr_matrix(f[ur]),format='csr'),affine(h)],format='csr'))
        self.B=mats;self.p=np.linalg.norm(self.raw[:,2],axis=1);self.h=np.linalg.norm(self.raw[:,1],axis=1)
        if min(self.p)<=0 or min(self.h)<=0:raise ValueError('nonregular layout')
        self.D=[mats[1].multiply((1/self.h)[:,None]).tocsr(),mats[2].multiply((1/self.p)[:,None]).tocsr()]
        self.d0=[self.raw[:,1]/self.h[:,None],self.raw[:,2]/self.p[:,None]]

    def evaluate(self,c):
        return self.raw+np.stack([b@c for b in self.B],axis=1)

    def gram(self,c):
        A=self.d0[0]+self.D[0]@c;B=self.d0[1]+self.D[1]@c
        g=np.c_[np.sum(A*A,axis=1)-1,np.sum(B*B,axis=1)-1,np.sum(A*B,axis=1)]
        peak=(abs(g[:,0]+g[:,1])+np.hypot(g[:,0]-g[:,1],2*g[:,2]))/2
        return A,B,g,peak

    def jac(self,A,B,idx):
        D,E=self.D[0][idx],self.D[1][idx];A=A[idx];B=B[idx]
        def cols(a,b):
            return sparse.hstack([D.multiply(a[:,i,None])+E.multiply(b[:,i,None]) for i in range(3)],format='csr')
        return sparse.vstack([cols(2*A,0*B),cols(0*A,2*B),cols(B,A)],format='csr')

    def geometry(self,c,rad):
        a=self.evaluate(c);Y,P,Q,H,I,J=a.transpose(1,0,2)
        C=np.cross(Q,P);nu=np.linalg.norm(C,axis=1);N=C/np.maximum(nu,1e-40)[:,None]
        E=(P*P).sum(1);F=(P*Q).sum(1);G=(Q*Q).sum(1)
        l=(N*H).sum(1);m=(N*I).sum(1);n=(N*J).sum(1)
        den=np.maximum(E*G-F*F,1e-50);tr=(l*G+n*E-2*m*F)/den;ga=(l*n-m*m)/den
        bend=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*ga,0)))/2
        # Deliberately keep close directed neighbors; this screen also sees local focal excess.
        tree=cKDTree(Y);dst,ind=tree.query(Y,k=min(85,len(Y)));D=Y[ind[:,1:]]-Y[:,None,:]
        rr=dst[:,1:]**2;val=2*rad*np.abs(np.einsum('ijk,ik->ij',D,N))/np.maximum(rr,1e-30)
        val[dst[:,1:]<1e-4]=0.
        return dict(kmax=float(bend.max()),ball_ratio=float(val.max()),min_area_relative=float(np.min(nu/(self.p*self.h))))

def rowscaled(matrix,f):
    return matrix.multiply(np.asarray(f)[:,None]).tocsr()


def optimize(mesh,c,E,target,cfg):
    n=c.size;z=c.T.ravel().copy();E=sparse.block_diag([E]*3,format='csr')
    b=target.T.ravel();log=[]
    for step in range(cfg['iterations']):
        c=z.reshape(3,-1).T
        A,B,g,p=mesh.gram(c);old=float(p.max());level=np.quantile(p,.72)
        # Keep a uniform background and weight actual high-error material points.
        wt=.14+np.minimum(1.,(p/(max(level,old*.25,1e-11)))**2)
        idx=np.arange(len(p))[::cfg['background_stride']]
        hi=np.flatnonzero(p>=np.quantile(p,.85));idx=np.union1d(idx,hi)
        weights=np.tile(np.sqrt(wt[idx]),3);J=rowscaled(mesh.jac(A,B,idx),weights)
        residual=(g[idx].T.ravel())*weights;de=b-E@z
        reg=cfg['regularization']*max(1.,len(idx)/250.)
        N=(J.T@J).tocsc()+reg*sparse.eye(n,format='csc')
        S=sparse.bmat([[N,E.T],[E,None]],format='csc')
        dz=spsolve(S,np.r_[-J.T@residual,de])[:n]
        merit=float(np.mean(p**4)**.25+.35*old)
        trials=[]
        for scale in [1.,.5,.25,.125,.0625]:
            if np.linalg.norm(de)>1e-7 and scale<1:continue
            zz=z+scale*dz;cc=zz.reshape(3,-1).T;pk=mesh.gram(cc)[-1]
            trials.append((float(np.mean(pk**4)**.25+.35*pk.max()),scale,zz,float(pk.max())))
        if not trials:break
        score,a,zz,mv=min(trials,key=lambda v:v[0])
        if np.linalg.norm(de)<1e-7 and score>=merit*(1-1e-7):break
        z=zz;log.append([step,a,mv,score,float(np.max(abs(E@z-b)))])
    return z.reshape(3,-1).T,log


def complements(o,count):
    # Unchanged closed exterior from the old exact surface: annular plate,
    # complete rounded shell and bottom disk. Normal sign never enters |N.D|.
    angle=np.arange(count)*2*PI/count
    er=np.c_[np.cos(angle),np.sin(angle),0*angle];cfg=o.cfg['shape'];b=cfg['shell_radius']
    C=np.array([cfg['shell_offset'],0.,0.]);ro=cfg['outer_roll'];Y=[];N=[]
    rim=b*er+C
    for t in np.linspace(0.,1.,9):
        Y.append((1-t)*o.body.r0*er+t*rim);N.append(np.broadcast_to(EZ,er.shape))
    for t in np.linspace(.01,1.,37):
        A,B=o.body.full.curve(t);co,si,_=o.body.full.at(t)
        Y.append(C+(b+ro*A)*er-ro*B*EZ);N.append(si*er+co*EZ)
    _,B=o.body.full.curve(1.)
    for t in np.linspace(0,.98,16):
        Y.append(C+b*t*er-ro*B*EZ);N.append(np.broadcast_to(-EZ,er.shape))
    return np.vstack(Y),np.vstack(N)


def ball_report(mesh,coeff,static,rad):
    a=mesh.evaluate(coeff)
    X=a[:,0];normal=np.cross(a[:,2],a[:,1])
    normal/=np.maximum(np.linalg.norm(normal,axis=1),1.e-40)[:,None]
    X=np.vstack([X,static[0]]);normal=np.vstack([normal,static[1]])
    tr=cKDTree(X);best=np.zeros(4)
    for start in range(0,len(X),256):
        Y=X[start:start+256];N=normal[start:start+256]
        for dd in [rad,-rad]:
            center=Y+dd*N
            dist,ii=tr.query(center,k=1)
            worst=int(np.argmin(dist));ratio=(rad-dist[worst])/rad
            if ratio>best[0]:best=[float(ratio),float(dd),start+worst,int(ii[worst])]
    return list(best)


def checkpoint(mesh,held,hard,E,o,coeff,t,target,cfg,static,steps,out):
    stats=[]
    for a in (mesh,held):
        pk=a.gram(coeff)[-1];arg=int(np.argmax(pk));st=a.geometry(coeff,cfg['ball_radius'])
        st.update(gram=float(pk[arg]),rms=float(np.sqrt(np.mean(pk**2))),
                  material_x=float(a.x[arg//a.nu]),angle=float(a.u[arg%a.nu]),
                  open_ball_witness=ball_report(a,coeff,static,cfg['ball_radius']))
        stats.append(st)
    ends=[float(np.max(abs(E@coeff-target))),float(np.linalg.det(np.eye(3)+coeff[-3:].T))]
    if ends[0]>1.e-7:raise ArithmeticError(('lost true hard constraint',ends))
    af=[a.evaluate(coeff) for a in (mesh,held)]
    np.savez_compressed(out/f'actual-two-points-frame-{t:.8f}.npz',time=t,coeff=coeff,
        x0=mesh.x,u0=mesh.u,x1=held.x,u1=held.u,actual0=af[0],actual1=af[1],
        hard_target=target,step_history=steps)
    result=dict(time=t,accepted=len(steps),hard_residual=ends[0],polar_affine_det=ends[1],layouts=stats)
    print('ACTUAL_WHOLE_BENT_NOSE',json.dumps(result),flush=True)
    return result


def run(cfg,prior,out):
    out.mkdir(parents=True,exist_ok=True)
    old=json.loads(next(prior.rglob('actual-labelled-diagonal-paths.json')).read_text())
    if [v['name'] for v in old][-3:-1]!=['hausdorff_mark','procrustes_mark']:raise ValueError('source labels')
    o=Body(cfg);mesh=o.layout(cfg['work_gauss'],cfg['work_angles'],0.)
    held=o.layout(cfg['held_gauss'],cfg['held_angles'],.376)
    hard=o.hard();E=sparse.vstack([h.B[0] for h in hard],format='csr')
    X=np.vstack([h.raw[0,0] for h in hard]);coeff=np.zeros((o.n,3))
    static=complements(o,cfg['held_angles']);report=[]
    print('ACTUAL_FIXED_BODY',o.n,mesh.raw.shape,held.raw.shape,o.tail_closure,X.tolist(),flush=True)
    np.savez_compressed(out/'fixed-shared-geometry.npz',X0=mesh.raw,X0held=held.raw,knots=o.knots,
                         working_x=mesh.x,working_u=mesh.u,held_x=held.x,held_u=held.u,
                         stationary_points=static[0],stationary_normals=static[1],initial_hard=X)
    for t in cfg['times']:
        target=inclined.spin(X,2.38*t)-X+np.array([0.,0.,-.96*t*t*(3-2*t)])
        if t==0:steps=[]
        else:coeff,steps=optimize(mesh,coeff,E,target,cfg)
        report.append(checkpoint(mesh,held,hard,E,o,coeff,t,target,cfg,static,steps,out))
        (out/'whole-nose-material-family.json').write_text(json.dumps(report,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
