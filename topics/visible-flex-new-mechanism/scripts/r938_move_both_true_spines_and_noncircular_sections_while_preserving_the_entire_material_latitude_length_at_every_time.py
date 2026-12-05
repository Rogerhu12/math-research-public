"""Change the actual supporting sections and spines of a moving sphere with exactly one angular metric coefficient."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r938_distribute_the_true_bishop_bend_through_both_arms_and_move_nonround_sections_on_the_entire_sphere_movie as b


HARM=np.array([2,2,3,3])
CENTER=np.array([-2.66,0.,2.66])
WIDTH=np.array([2.36,2.55,2.36])
NF=3*7
N=3*NF+6


def setup(e):
    b.el.E=e
    b.P=b.el.geometry_budget(1.005,2.04,2.14,.012,.30)
    b.el.prepare(b.P)
    b.A,b.R,b.L=b.P['a'],b.P['R'],b.P['length']
    b.MID,b.CUT,b.POLE=b.P['d']/2,b.P['cut'],b.P['poles']
    b.ARM=np.array([b.MID,b.MID+e*b.L,b.MID+(1-e)*b.L,b.MID+b.L])
    assert max(abs(CENTER)+WIDTH)<b.CUT


def modes(s):
    x=(s[:,None]-CENTER)/WIDTH
    g=np.maximum(0.,1-x*x)
    return np.stack([g**4,-8*x*g**3/WIDTH,(-8*g**3+48*x*x*g*g)/WIDTH**2])


def chosen_times(z,t):
    return (np.array([(1-t)**2,2*t*(1-t),t*t])@z[:3*NF].reshape(3,NF)).reshape(3,7)


def angle_lift(v,coef,r):
    cs=np.cos(v[...,None]*HARM);sn=np.sin(v[...,None]*HARM)
    fun=np.stack([cs[...,0],sn[...,1],cs[...,2],sn[...,3]],axis=-1)
    integ=np.stack([sn[...,0],1-cs[...,1],sn[...,2],1-cs[...,3]],axis=-1)/HARM
    w=1-HARM**2
    return v+np.sum(coef*w*integ,axis=-1)/r, 1+np.sum(coef*w*fun,axis=-1)/r,fun,integ


def plus_axis(scale,vec):
    return scale[...,None]*vec


class Whole:
    def __init__(self,curves,ts,p,s,u):
        self.ts=ts;self.s=s;self.u=u;self.p=p;self.rad=b.shape(s)[1]
        self.rq=b.shape(s)[3];self.rqq=b.shape(s)[5];self.ph=p.jets(s);self.blocks=[]
        self.mode=modes(s)
        for curve in curves:
            zero=s*0
            j,U,T=curve.geometry(s,zero);jpi=curve.geometry(s,zero+np.pi)[0]
            cen=np.stack([(j[t]+jpi[t])/2 for t in [0,1,3]])
            e0=np.stack([U[t] for t in [0,1,3]])
            e1v=curve.geometry(s,zero+np.pi/2)[1]
            e1=np.stack([e1v[t] for t in [0,1,3]])
            self.blocks.append((cen,e0,e1))
        assert min(self.rad)>0

    def read(self,z,full=False):
        outputs=[];jac=1.;gerr=0.
        for frame,(t,(cen,e0,e1)) in enumerate(zip(self.ts,self.blocks)):
            par=chosen_times(z,t)
            cs=self.mode@par
            coef=cs[:,:,3:];c0,c1,c2=coef[:, :, None, :]
            C=cen+cs[:,:,:3]
            q=self.s;u=self.u;r=self.rad[:,None];rq=self.rq[:,None]
            # Every label basis is a function of q only and hence a true rotation of each normalized material circle.
            F,Fq,Fqq=self.ph.T;F=F-np.pi/2
            f0=np.stack([F,np.sin(2*F),np.sin(4*F),q*0+1.,self.mode[0,:,0],self.mode[0,:,2]])
            f1=np.stack([Fq,2*Fq*np.cos(2*F),4*Fq*np.cos(4*F),q*0,self.mode[1,:,0],self.mode[1,:,2]])
            phi=-(t-.5)*(z[-6:]@f0);ps=-(t-.5)*(z[-6:]@f1)
            target=u[None,:]+phi[:,None]
            v=target.copy()
            for it in range(7):
                av,der,fs,ig=angle_lift(v,c0,r)
                if np.min(der)<.10:raise ValueError('angular density too small')
                v-=(av-target)/der
            av,der,fs,ig=angle_lift(v,c0,r);jac=min(jac,float(der.min()))
            if np.max(abs(av-target))>4e-11:raise ValueError('constrained arclength inverse unresolved')
            ss=np.sin(v[...,None]*HARM);cc=np.cos(v[...,None]*HARM)
            fv=HARM*np.stack([-ss[...,0],cc[...,1],-ss[...,2],cc[...,3]],axis=-1)
            vals=lambda x,y:np.sum(x*y,axis=-1)
            h=r+vals(c0,fs);hv=vals(c0,fv);hq=rq+vals(c1,fs);hvq=vals(c1,fv)
            hqq=self.rqq[:,None]+vals(c2,fs);hvqq=vals(c2,fv)
            w=1-HARM**2;D=r+vals(c0,fs*w);Dq=rq+vals(c1,fs*w);Dv=vals(c0,fv*w)
            A_q=vals(c1-c0*(rq/r)[...,None],ig*w)/r
            vs=(ps[:,None]-A_q)/der
            co=np.cos(v);si=np.sin(v)
            E=plus_axis(co[None],e0[:,:,None,:])+plus_axis(si[None],e1[:,:,None,:])
            V=plus_axis(-si[None],e0[:,:,None,:])+plus_axis(co[None],e1[:,:,None,:])
            X=C[0,:,None,:]+plus_axis(h,E[0])+plus_axis(hv,V[0])
            T=C[1,:,None,:]+plus_axis(hq,E[0])+plus_axis(hvq,V[0])+plus_axis(h,E[1])+plus_axis(hv,V[1])
            raw_u=plus_axis(D,V[0]);Yq=T+plus_axis(vs,raw_u);Yu=raw_u/der[...,None]
            G=np.stack([np.sum(Yq*Yq,axis=-1),np.sum(Yq*Yu,axis=-1),np.sum(Yu*Yu,axis=-1)],axis=-1)
            gerr=max(gerr,float(np.max(abs(G[...,2]/r**2-1))))
            mm=np.stack([G[...,0],G[...,1],G[...,1],G[...,2]],axis=-1).reshape(-1,2,2)
            if full:
                SS=C[2,:,None,:]+plus_axis(hqq,E[0])+plus_axis(hvqq,V[0])+2*plus_axis(hq,E[1])+2*plus_axis(hvq,V[1])+plus_axis(h,E[2])+plus_axis(hv,V[2])
                SU=plus_axis(Dq,V[0])+plus_axis(D,V[1]);UU=plus_axis(Dv,V[0])-plus_axis(D,E[0])
                raw=np.stack([X,T,raw_u,SS,SU,UU]).reshape(6,-1,3)
                outputs.append((mm,raw))
            else:outputs.append(mm)
        return outputs if full else np.stack(outputs),jac,gerr

def make(curves,ts,p,n,m,off):
    s=np.unique(np.r_[np.linspace(-b.POLE,b.POLE,n+2)[1:-1],-b.ARM,b.ARM,p.edges,-b.CUT,b.CUT,
                  CENTER,CENTER-WIDTH,CENTER+WIDTH,0.,
                  b.MID+np.array([.21,.49,.76])*b.el.E*b.L,
                  -b.MID-np.array([.27,.53,.81])*b.el.E*b.L])
    return Whole(curves,ts,p,s,(np.arange(m)+off)*b.TAU/m)


def guard(z):
    # All-time Bernstein maximum of the true physical displacement at any section;
    # for hard collars and caps it is identically zero.  Positive radius of curvature
    # and a positive angular lift are independent of the gauge.
    rows=z[:3*NF].reshape(3,3,7)
    dev=np.linalg.norm(rows[:,:,:3],axis=2)+np.sum(abs(rows[:,:,3:])*HARM,axis=2)
    density=(abs(rows[:,:,3:])*(HARM**2-1)).sum(axis=(1,2))
    return float(np.sum(dev[0])),float(np.max(np.sum(dev,axis=1))),float(1-np.max(density)/b.A)


def read_world(world,z,bounds):
    fields,jac,roundoff=world.read(z,True)
    I=np.stack([q[0] for q in fields]);_,ev,_=b.comparison(I)
    dx0,dx,den=guard(z);D0,tip0,tip1=bounds
    D=D0+2*dx0;r=D/10
    worst_curv=0.;defects=[-1.,-1.];phase=[]
    for i,(_,J) in enumerate(fields):
        X,S,U=J[:3];G=b.matrix(J);nn=np.cross(S,U);nn/=np.linalg.norm(nn,axis=1)[:,None]
        second=np.stack([np.sum(nn*k,axis=1) for k in J[3:]],axis=1)
        κ=b.el.profiles.eigen(second,np.stack([G[:,0,0],G[:,0,1],G[:,1,1]],axis=1))
        kc=float(np.max(np.abs(κ)));worst_curv=max(worst_curv,kc)
        tree=cKDTree(X);ds=[]
        for l,sign in enumerate([-1,1]):
            dd,ix=tree.query(X+sign*r*nn,k=2)
            vl=float(r-np.min(np.where(ix[:,0]==np.arange(len(X)),dd[:,1],dd[:,0])))
            ds.append(vl);defects[l]=max(defects[l],vl)
        phase.append([float(np.max(abs(ev[i]-1))),kc,*ds])
    return dict(error=float(np.max(abs(ev-1))),minimum=float(ev.min()),curv=worst_curv,balls=defects,D0=D,
        macro=(tip1-tip0)/2,hausdorff=(tip1-D)/2,angular_derivative=jac,
        exact_angular_coefficient_roundoff=roundoff,positive_density_bound=den,displacement_bound=dx,frames=phase)


def propose(world,z,trust):
    I,jac,_=world.read(z);g,ev,F=b.comparison(I)
    er=abs(ev-1).ravel();ix=np.argsort(er);idx=np.unique(np.r_[ix[-550:],ix[::max(1,len(er)//650)]])
    tt,ii,side=np.unravel_index(idx,ev.shape);vv=F[tt,ii,:,side];sg=np.sign(ev[tt,ii,side]-1);v=ev[tt,ii,side]
    lower=np.linalg.cholesky(g)
    ds=[]
    for k in range(len(z)):
        zz=z.copy();zz[k]+=1.8e-6
        I1=world.read(zz)[0];d=I1[tt,ii]-I[tt,ii]-v[:,None,None]*((I1[0,ii]+I1[-1,ii])/2-g[ii])
        ds.append(sg*np.einsum('ni,nij,nj->n',vv,d,vv)/1.8e-6)
    n=len(z);D=np.stack(ds,axis=1);m=len(idx)
    # Take the actual covariance of the moving first and last worlds into the direction.
    AA=np.block([[D,np.zeros((m,n)),-np.ones((m,1))],
            [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))]])
    bounds=[]
    for k in range(n):
        size=(.048 if k%7<3 else .023 if k%7<5 else .013) if k<3*NF else .067
        bounds.append((-trust*size,trust*size))
    sol=linprog(np.r_[z*0.,np.full(n,.0015),1.],A_ub=AA,b_ub=np.r_[-er[idx],np.zeros(2*n)],
                bounds=bounds+[(0,None)]*n+[(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    return sol.x[:n],float(np.max(er)),float(sol.x[-1])


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);setup(cfg['bend_transition'])
    p=b.Phase(cfg['bend_phase_width'],np.pi);ts=np.linspace(0,1,9);curves=[b.Curve(p,t) for t in ts]
    d0,cx,tip0=b.base_budget();tip1=curves[-1].poles()[1]
    bounds=(d0,tip0,tip1)
    z=np.zeros(N);z[-6]=.30
    # An actual nonround first and last section plus a different three-dimensional center displacement.
    z[:3*NF].reshape(3,3,7)[:,1,3]=[.010,.002,-.009]
    z[:3*NF].reshape(3,3,7)[:,0,1]=[-.012,.004,.014]
    z[:3*NF].reshape(3,3,7)[:,2,5]=[.003,-.001,.002]
    hold=make(curves,ts,p,*cfg['guard'],.143);prior=read_world(hold,z,bounds)
    prev=[];result=dict(parameters=dict(front=b.el.E,length=b.L,cut=b.CUT,pole=b.POLE,mass=p.mass),
        compact_radius_center=cx,base_start_diameter=d0,initial_pole_chord=tip0,final_pole_chord=tip1,
        initial=prior,steps=prev,continuous_angular_metric='g_uu=a(s)^2 at all times by exact integration of the support radii')
    def save():(out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda x:x.item())+'\n')
    clean=lambda q:{k:v for k,v in q.items() if k!='frames'}
    print('SECTION_START',json.dumps(clean(prior)),flush=True);save()
    for it in range(cfg['stages']):
        W=make(curves[::2],ts[::2],p,*cfg['work'],.193+.107*it)
        step,old,lin=propose(W,z,1. if it<4 else .8);best=prior['error'];pick=None;rows=[]
        for amp in [1.,.47,.21,.084,.033]:
            cc=z+amp*step;dx0,dx,dd=guard(cc)
            if dd<.20:
                rows.append([amp,False,'angular-density',dd]);continue
            val=read_world(hold,cc,bounds);D=val['D0']
            ok=(val['curv']*D/10<.998 and max(val['balls'])<2e-6 and
                val['macro']>.3*D+.006 and val['hausdorff']>.009)
            rows.append([amp,ok,val['error'],val['curv'],max(val['balls']),D,dd])
            if ok and val['error']<best-1e-8:best=val['error'];pick=(cc,val)
        if pick is not None:z,prior=pick
        entry=dict(it=it,working=old,linear=lin,accepted=bool(pick is not None),error=prior['error'],trials=rows,
                   controls=z.tolist(),direction=step.tolist())
        prev.append(entry);save()
        print('SECTION_STEP',json.dumps({k:v for k,v in entry.items() if k not in ['controls','direction']}),flush=True)
    result['controls']=z.tolist();result['held']=[read_world(make(curves,ts,p,*lay,ph),z,bounds)
                        for lay,ph in zip(cfg['held'],[.257,.419])]
    print('SECTION_HELD',json.dumps([clean(x) for x in result['held']]),flush=True);save()
    np.savez_compressed(out/'recover.npz',controls=z,times=ts,center=CENTER,width=WIDTH,harmonic=HARM,
                        pole=np.stack([c.poles()[0] for c in curves]))

if __name__=='__main__':main()
