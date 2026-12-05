"""Fit the actual disk pitch, marked disk spin, pose and eccentric subdisk using both endpoint turn charges."""
import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import arb,ctx
import r939_move_the_complete_pitched_polar_rims_agrees_with_the_true_initial_distances_to_the_new_equal_perimeter_waist as prior
import r939_price_both_endpoint_tangent_planes_on_the_new_bidirectionally_separated_waist_and_its_marked_screw_disks as directed


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-14)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def disk(sphere,q,quad):
    c=np.cos(q[10]);s=np.sin(q[10])
    X=sphere.copy()
    X[:,0]=c*sphere[:,0]-s*sphere[:,1]
    X[:,1]=s*sphere[:,0]+c*sphere[:,1]
    return prior.disk(X,q[:10],quad)


class Screen:
    r=.29627

    def __init__(self,c,waist,caps,held):
        self.c=c
        tan=unit(np.roll(c,-1,axis=0)-np.roll(c,1,axis=0))[::4]
        self.N=np.c_[-tan[:,1],tan[:,0],np.zeros(len(tan))]
        self.X=c[::4];self.tree=cKDTree(c)
        self.U=waist[:48]*np.sqrt(1.000001/.999999)
        self.op=caps[:48,48:]*np.sqrt(1.000001/.999999)
        self.same=caps[:48,:48]*np.sqrt(1.000001/.999999)
        self.held=held
        # If a true geodesic of the common hard disk supplies this upper length, the
        # within-disk turning inequality follows directly from its own curvature.
        u=np.arange(48)*np.pi/24
        self.rim=prior.cap.sphere(np.full(48,.83),u)
        dist=prior.S*np.arccos(np.clip(self.rim@self.rim.T,-1,1))
        self.same=np.where(self.same<dist+1.e-8,self.same,np.inf)
        np.fill_diagonal(self.same,np.inf)
        m,n=(9,79) if held else (5,40)
        t,p=np.meshgrid(np.linspace(0.,prior.CUT,m),(np.arange(n)+(.391 if held else 0))*2*np.pi/n)
        self.body=np.r_[self.rim,prior.cap.sphere(t.ravel(),p.ravel())]
        a,w=np.polynomial.legendre.leggauss(24 if held else 17);self.quad=((a+1)/2,w/2)

    def blocks(self,Y,N):
        R=Y[:48];M=N[:48];T=R*prior.SIG;O=M*prior.SIG
        return ((self.X,self.N,np.r_[R,T],np.r_[M,O],self.U),
                (R,M,T,O,self.op),(R,M,R,M,self.same))

    def cuts(self,X,N,Y,M,U):
        D=Y[None]-X[:,None];d=np.linalg.norm(D,axis=-1)
        # The total of both charges is always at most 2r(pi/2-1).
        near=(U-d<.365)&np.isfinite(U)&(d>1.e-8);i,j=np.nonzero(near)
        if len(i)==0:return np.empty(0),np.empty((0,5))
        delta=D[i,j];p=N[i];q=M[j];W=unit(delta);s=np.where(dot(W,p)>0,1.,-1.)
        t=np.where(dot(W,q)>0,1.,-1.);a=s[:,None]*p;b=t[:,None]*q
        dirs=[W,a,b,unit(W+.25*a),unit(W+.25*b)]
        # Optimize the supporting direction on the sphere. Its unit tangent gradient
        # uses (1-cos(alpha))/cos(alpha), with the tangent projection at the same time.
        # Normal directions are inserted separately, including each cusp.
        V=unit(W+.24*(a+b))
        limit=U[i,j]/(2*self.r)
        def price(v):
            loss=0.;grad=delta.copy()
            for normal in (p,q):
                co=np.clip(dot(v,normal),-1.,1.);ab=np.abs(co)
                angle=np.arcsin(ab);gamma=np.minimum(angle,limit)
                loss+=self.r*(gamma-np.sin(gamma))
                c=np.sqrt(np.maximum(1.e-16,1-co**2))
                factor=np.where(angle<limit,self.r*np.sign(co)*(1-c)/c,0.)
                grad+=factor[:,None]*(normal-co[:,None]*v)
            return U[i,j]-dot(v,delta)-loss,grad
        for _ in range(5 if self.held else 3):
            z,g=price(V)
            gv=g-dot(V,g)[:,None]*V
            nxt=unit(V+.53*gv/np.maximum(d[i,j],.2)[:,None])
            value,_=price(nxt);V=np.where((value<z)[:,None],nxt,V)
        dirs.append(V);allz=[];records=[]
        for v in dirs:
            z,_=price(v);k=np.argsort(z)[:18];allz.extend(z[k])
            records.extend(np.c_[i[k],j[k],v[k]])
        p0=np.argsort(allz)[:32]
        return np.asarray(allz)[p0],np.asarray(records)[p0]

    def rows(self,q,active=None):
        Y,N=disk(self.body,q,self.quad);out=[];ids=[];low=[]
        for k,(X,P,Z,M,U) in enumerate(self.blocks(Y,N)):
            if active is None:
                z,key=self.cuts(X,P,Z,M,U);ids.append(key)
            else:
                key=active[k]
                if not len(key):z=np.empty(0)
                else:
                    i,j=key[:,:2].astype(int).T;v=key[:,2:];z=U[i,j]-dot(v,Z[j]-X[i])
                    for normal in (P[i],M[j]):
                        ang=np.minimum(np.arcsin(np.minimum(1.,np.abs(dot(normal,v)))),U[i,j]/(2*self.r))
                        z-=self.r*(ang-np.sin(ang))
            out.extend(z);low.append(float(np.min(z)) if len(z) else 5.)
        if active is None:
            d,nn=self.tree.query(Y);ix=np.argsort(d)[:20];ci=np.c_[ix,nn[ix]]
            zi=np.argsort(Y[:,2])[:10];ri=np.argsort(-np.linalg.norm(Y,axis=1))[:10]
            ids.extend((ci,zi,ri))
        else:ci,zi,ri=active[3:]
        for z in (np.linalg.norm(Y[ci[:,0]]-self.c[ci[:,1]],axis=1)-2*self.r-.008,
                  Y[zi,2]-.307,1.346-np.linalg.norm(Y[ri],axis=1)):
            low.append(float(np.min(z)));out.extend(z)
        return np.asarray(out),ids,low


def optimize(work,held,q):
    size=np.array([.085,.085,.075,.14,.14,.15,.19,.22,.18,.10,.30])
    gate=np.array([-.94,-.94,.64,-1.1,-1.1,-3.22,-.95,-.983,-.78,-.34,-2.9])
    top=np.array([.94,.94,1.72,1.1,1.1,3.22,.95,.983,.78,.34,2.9])
    trace=[];trust=1.;qw=np.array(q,copy=True);I=np.eye(len(q))
    for step in range(55):
        _,keys,lo=work.rows(qw);_,check,hi=held.rows(qw);current=min(lo+hi)
        if current>.0018:break
        def base(t):return np.r_[work.rows(t,keys)[0],held.rows(t,check)[0]]
        z=base(qw);eps=8.e-6
        D=np.stack([(base(qw+eps*e)-base(qw-eps*e))/(2*eps) for e in I],axis=1)
        h=trust*size
        bd=list(zip(np.maximum(-1,(gate-qw)/h),np.minimum(1,(top-qw)/h)))+[(None,.003)]
        sol=linprog(np.r_[np.zeros(len(q)), -1.],A_ub=np.c_[-D*h,np.ones(len(z))],b_ub=z,bounds=bd,method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        dq=h*sol.x[:-1];best=None
        for fraction in (1.,.57,.31,.16,.08,.035):
            v=qw+fraction*dq;real=min(work.rows(v)[2]+held.rows(v)[2])
            if real>current+2.e-8 and (best is None or real>best[0]):best=(real,fraction,v)
            if real>max(.002,current+.4*(sol.x[-1]-current)):break
        trace.append(dict(step=step,before=current,accepted=None if best is None else best[0],trust=trust))
        if best is None:
            trust*=.47
            if trust<.012:break
        else:
            _,f,qw=best;trust=min(1.,trust*(1.2 if f>.6 else .9))
    h,l,_=prior.state(qw)
    return dict(q=qw.tolist(),h=float(h),pitch=float(l*prior.S),work=work.rows(qw)[2],held=held.rows(qw)[2],trace=trace)


def verify(f,waist,U,C):
    h=directed.hard;frame=h.Time(arb(1),f);rad=h.ar(Fraction(83,100));a=rad.sin()
    positions=[];normals=[]
    for j in range(48):
        u=arb.pi()*j/24+h.ar(f['q'][10])
        x,n=frame.local(a*u.sin(),-a*u.cos(),rad.cos())
        positions.append([p+b for p,b in zip(frame.orient([xx-yy for xx,yy in zip(x,frame.pole)]),frame.P)])
        normals.append(frame.orient(n))
    p=directed.midpoint(positions);n=directed.midpoint(normals)
    w=directed.midpoint(waist);T=unit(np.roll(w,-1,axis=0)-np.roll(w,1,axis=0))[::4]
    wn=np.c_[-T[:,1],T[:,0],np.zeros(len(T))];bottom=list(map(directed.reflect,positions));bn=list(map(directed.reflect,normals))
    rows=[]
    for mode,X,NA,Y,NB,L in (('waist',waist[::4],wn,positions+bottom,np.r_[n,n*prior.SIG],U[:48]),
                                 ('opposite',positions,n,bottom,n*prior.SIG,C[:48,48:]),
                                 ('same',positions,n,positions,n,C[:48,:48])):
        trials=directed.select(directed.midpoint(X),NA,directed.midpoint(Y),NB,L);best=None
        for _,i,j,v in trials:
            s0=(lambda d:directed.waist_angle(waist,4*i,d)) if mode=='waist' else (lambda d:abs(sum(y*b for y,b in zip(normals[i],d))))
            targets=normals+bn if mode=='waist' else (bn if mode=='opposite' else normals)
            s1=lambda d:abs(sum(y*b for y,b in zip(targets[j],d)))
            ans=directed.turn(X[i],Y[j],s0,s1,v,L[i,j])
            if ans is not None and (best is None or ans['gap_lower']>best['gap_lower']):best=dict(i=i,j=j,**ans)
        rows.append(dict(kind=mode,witness=best))
    return rows


def main(a):
    ctx.prec=144;t=time.perf_counter()
    with np.load(a.input/'route_caps'/'registered-initial-upper-bounds.npz') as f:U,C=f['waist'],f['cap']
    poses=json.loads((a.input/'saved_cap'/'summary.json').read_bytes())['fits']
    result=dict(fits=[],status='terminal-geometry');out=a.out/'summary.json'
    def flush():result['seconds']=time.perf_counter()-t;out.write_text(json.dumps(result,allow_nan=False)+'\n')
    with np.load(a.input/'waist_partial'/'new-waist-certified-fields.npz') as w:
        for v in poses:
            ph=Fraction(v['phase']);key=f"{v['template']}_{ph.numerator}_{ph.denominator}"
            l,h=w['lo_'+key],w['hi_'+key];c=(l+h)/2
            work=Screen(c,U,C,False);held=Screen(c,U,C,True)
            old=np.array(v['fit']['q']);f=optimize(work,held,np.r_[old,0.])
            real=verify(f,directed.arr(l,h),U,C)
            result['fits'].append(dict(template=v['template'],phase=v['phase'],waist_mark=v['waist_mark'],fit=f,directed=real));flush()
    result['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a)
