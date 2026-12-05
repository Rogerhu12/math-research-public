"""Nonlinear contracting sections, with their full true curvature, normalized ball constraints and common polar scale."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_allow_independent_physical_contraction_of_both_horizontal_axes_of_the_reduced_diameter_spindle_and_recheck_its_focal_peaks_on_a_new_material_grid as axes

base=axes.base;dot=base.dot


class Family(axes.Family):
    def __init__(self,parts,radius,order,transverse):
        super().__init__(parts,radius,order)
        x,w=leggauss(transverse);self.tx=(x+1)/2;self.tw=w/2

    def speed(self,c,table):
        return super().speed(c[:4*self.n],table)


class Data(axes.Data):
    def take(self,i):
        old=super().take(i);d=Data.__new__(Data);d.__dict__.update(old.__dict__);return d

    def shape(self,c):
        P=self.family;B,D,U=self.S
        ax,ay,_,_,bx,by=np.split(c,6);ac=np.column_stack((ax,ay));bc=np.column_stack((bx,by))
        xy=self.X[:,:2];u2=(xy/P.radius)**2
        a,b=U@ac,U@bc;s=(B@ac)/P.radius;t=(B@bc)/P.radius
        sd=(D@ac)/P.radius;td=(D@bc)/P.radius
        sig=a+b*u2;k=np.cos(sig);sn=np.sin(sig);kx=-2*xy/P.radius**2*b*sn;kz=-sn*(s+t*u2)
        _,_,_,l,lp=P.speed(c,self.S)
        Xh=np.zeros_like(k);hz=Xh.copy();hzz=Xh.copy()
        for node,w in zip(P.tx,P.tw):
            q=u2*(node*node);angle=a+b*q;v=s+t*q
            cs=np.cos(angle);st=np.sin(angle)
            Xh+=w*cs;hz-=w*st*v;hzz-=w*(cs*v*v+st*(sd+td*q))
        Xh*=xy;hz*=xy;hzz*=xy
        height=P.height(c,self.H)
        X=np.column_stack((Xh,np.where(self.z<=P.parts[0],self.z,height)))
        mh=self.N[:,:2]/k
        M=np.column_stack((mh,(self.N[:,2]-dot(hz,mh))/l));area=np.sqrt(dot(M,M));N=M/area[:,None]
        v=self.T[:,:,2];H=v[:,:,None]*v[:,None,:];vh=self.T[:,:,:2]
        mixed=np.einsum('nsi,ni->ns',vh,kz*mh)
        acc=np.einsum('nai,nbi,ni->nab',vh,vh,kx*mh)
        acc+=mixed[:,:,None]*v[:,None,:]+v[:,:,None]*mixed[:,None,:]
        acc+=(dot(hzz,mh)+lp*M[:,2])[:,None,None]*H
        II=(self.II-acc)/area[:,None,None]
        T=np.concatenate((k[:,None,:]*vh+v[:,:,None]*hz[:,None,:],(l[:,None]*v)[:,:,None]),axis=2)
        return X,N,T@T.transpose(0,2,1),II

    def checks(self,c,r):
        X,N,G,II=self.shape(c);L=np.linalg.inv(np.linalg.cholesky(G))
        mu,V=np.linalg.eigh(L@II@L.transpose(0,2,1));rays=L.transpose(0,2,1)@V
        ns=len(X);s=np.array([1.,1.,-1.]);xx=np.r_[X,X*s];nn=np.r_[N,N*s];tree=cKDTree(xx)
        pairs=[];worst=[];zones=np.unique(self.zone)
        for sign in (-1,1):
            # Evaluate distinct real spatial endpoints, including almost coincident
            # material samples. Ignore duplicate physical locations (<1e-8).
            dist,j=tree.query(X+sign*r*N,k=12,workers=1);d=xx[j]-X[:,None,:];d2=np.sum(d*d,axis=2)
            eligible=d2>1.e-16;ratio=np.where(d2>1.e-7,2*sign*r*np.sum(N[:,None,:]*d,axis=2)/np.maximum(d2,1.e-30),-np.inf)
            depth=np.where(eligible,r-dist,-np.inf);ii=np.arange(ns)
            k1=ratio.argmax(axis=1);k2=depth.argmax(axis=1);values=ratio[ii,k1];dep=depth[ii,k2]
            def select(ids,col):
                for i in ids:
                    if d2[i,col[i]]<=1.e-7:continue
                    pos=int(j[i,col[i]]);pairs.append((int(i),pos%ns,int(pos>=ns),sign))
            for zone in zones:
                ids=np.flatnonzero(self.zone==zone)
                select(ids[np.argsort(values[ids])[-6:]],k1)
                select(ids[np.argsort(dep[ids])[-4:]],k2)
            i=int(values.argmax());ip=int(dep.argmax());jp=int(j[i,k1[i]])
            worst.append(dict(sign=sign,normalized=float(values[i]),depth=float(dep[ip]),source=i,target=jp,
                pair_length=float(np.sqrt(d2[i,k1[i]])),z_at_max=float(self.z[i])))
        rad=np.linalg.norm(X,axis=1)
        run=dict(radius=float(rad.max()),principal=[float(mu.min()),float(mu.max())],rolling=worst)
        return run,rad,mu,rays,list(set(pairs)),(X,N,G,II)


class Rows:
    def __init__(self,d,stage,r,R):
        _,rad,mu,rays,pairs,stuff=stage
        ro=[];ka=[]
        for z in np.unique(d.zone):
            ix=np.flatnonzero(d.zone==z);ro.extend(ix[np.argsort(rad[ix])[-6:]])
            for j in range(2):ka.extend((i,j) for i in ix[np.argsort(np.abs(mu[ix,j]))[-7:]])
        ka=np.asarray(ka,dtype=int);i,j=ka.T;self.ray=rays[i,:,j]
        self.pairs=np.array(pairs,dtype=int);X=stuff[0]
        ii,jj,mirror,_=self.pairs.T;D=X[jj].copy();D[:,2]*=1-2*mirror;D-=X[ii]
        self.den=dot(D,D)
        keep=np.unique(np.r_[ro,i,ii,jj]);lookup=np.full(len(X),-1);lookup[keep]=np.arange(len(keep))
        self.data=d.take(keep);self.radius_id=lookup[ro];self.curve_id=lookup[i];self.pairs[:,:2]=lookup[self.pairs[:,:2]]
        self.r=r;self.R=R

    def values(self,c):
        X,N,G,II=self.data.shape(c);i=self.curve_id;v=self.ray
        m=np.einsum('ni,nij,nj->n',v,II[i],v)/np.einsum('ni,nij,nj->n',v,G[i],v)
        ii,jj,mirror,sign=self.pairs.T;D=X[jj].copy();D[:,2]*=1-2*mirror;D-=X[ii]
        gap=(2*self.r*sign*dot(N[ii],D)-dot(D,D))/self.den
        Y=X[self.radius_id]
        return np.concatenate(((np.sqrt(dot(Y,Y))-self.R)/.0025,(m-1/self.r)/.12,(-m-1/self.r)/.12,gap/.035))


def conditions(P):
    n=P.n;I=np.eye(n);E=np.zeros((n,n));mass=P.maxarg
    F=np.tril(np.ones((n,n)))*mass[None,:];out=[]
    for j in range(2):
        for sign in (-1.,1.):
            for beta in (0.,1.):
                q=[E.copy() for _ in range(6)];q[j]=sign*I;q[2]=-I;q[4+j]=sign*beta*I
                out.append(np.hstack(q))
        for field in (j,4+j):
            q=[E.copy() for _ in range(6)];q[field]=-F;out.append(np.hstack(q))
    eq=np.zeros((3,6*n));eq[0,:n]=mass;eq[0,n:2*n]=-mass
    eq[1,4*n:5*n]=mass;eq[2,5*n:]=mass
    return np.vstack(out),eq


def canonical(c,P):
    # Convert the optimized values to a precise rational definition whose
    # two cap scales match and neither surplus angle is negative.
    x,y,s,b,px,py=[[Q(float(v)) for v in q] for q in np.split(c,6)]
    K=[Q(float(v)) for v in P.s.t];ms=[(K[i+6]-K[i])/6 for i in range(3,len(K)-9)]
    def primitive(v):
        p=[Q(0)]
        for w,j in zip(ms,v):p.append(p[-1]+w*j)
        return p
    def diff(v):
        return [(r-l)/w for l,r,w in zip(v,v[1:],ms)]
    a1,a2,xx,yy=map(primitive,(x,y,px,py))
    end=max(0,(a1[-1]+a2[-1])/2);a1[-1]=a2[-1]=end;xx[-1]=yy[-1]=0
    x,y,px,py=[diff([max(0,v) for v in arr]) for arr in (a1,a2,xx,yy)]
    s=[max(u,abs(i),abs(j),abs(i+t),abs(j+w)) for u,i,j,t,w in zip(s,x,y,px,py)]
    b=[max(0,v) for v in b]
    if max(s)>=Q(91,100):raise ArithmeticError('The transverse deformation exhausts its speed bound')
    return np.array(list(map(float,x+y+s+b+px+py)))


def train(c,allD,op,R,r,steps,track):
    P=allD[0].family;n=P.n;S,E=conditions(P)
    def run(v):
        st=[d.checks(v,r) for d in allD]
        val=max(max((q[0]['radius']-R)/.0025,(max(map(abs,q[0]['principal']))-1/r)/.12,
                    max((k['normalized']-1)/.035 for k in q[0]['rolling'])) for q in st)
        return val,st
    score,states=run(c);trust=.045
    for it in range(steps):
        cards=[Rows(d,st,r,R) for d,st in zip(allD,states)]
        read=lambda x:np.concatenate([s.values(x) for s in cards]);v=read(c);J=np.empty((len(v),len(c)))
        for k in range(len(c)):
            q=c.astype(complex);q[k]+=1.e-24j;J[:,k]=read(q).imag/1.e-24
        if it==0:
            direction=np.sin(np.arange(len(c))+1.);h=4.e-7
            fd=np.abs((read(c+h*direction)-read(c-h*direction))/(2*h)-J@direction)
            # Nearly coincident pairs subtract positions at machine precision.
            # Record their absolute-ratio FD separately from longer checks.
            fd95=float(np.quantile(fd,.95));fdmax=float(np.max(fd))
            if fd95>.12:raise ArithmeticError('Normalized real physical ray derivative fails '+str(fd95))
        lo=np.r_[np.full(2*n,-.90),np.zeros(2*n),np.full(2*n,-1.50)]
        hi=np.r_[np.full(3*n,.90),np.full(n,.65),np.full(2*n,1.50)]
        # A small sup-norm step cost removes arbitrary flat LP directions.
        eye=np.eye(len(c));A=np.vstack((np.column_stack((J,-np.ones(len(v)),np.zeros(len(v)))),
                 np.column_stack((S,np.zeros((len(S),2)))),
                 np.column_stack((np.r_[eye,-eye],np.zeros(2*len(c)),-np.ones(2*len(c))))))
        sol=linprog(np.r_[np.zeros(len(c)),1.,.008],A_ub=A,b_ub=np.r_[-v,-S@c,np.zeros(2*len(c))],
                    A_eq=np.column_stack((E,np.zeros((3,2)))),b_eq=-E@c,
                    bounds=[*zip(np.maximum(-trust,lo-c),np.minimum(trust,hi-c)),(None,None),(0,trust)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        old=score;values=[]
        for a in (1.,.66,.38,.20,.09):
            diff=c+a*sol.x[:-2];new=canonical(diff,P);t,st=run(new);values.append(float(t))
            if t<score-5.e-6:
                c=new;score=t;states=st;trust=min(1.2*trust,.10);break
        else:trust*=.48
        track.append(dict(old_score=old,score=score,trials=values,rows=len(v),fd95=fd95,fdmax=fdmax))
        if score<-.035 or trust<.0016:break
    return c,states


def main(args,cfg):
    tic=time.perf_counter();op=cfg['nonlinear_horizontal'];R=op['radius'];r=op['reach']
    if r<R/5 or R*2>2.8389043449:raise ArithmeticError('Incompatible physical budgets')
    P=Family(op['knots'],1.485,20,7)
    layouts=[];arrays=[]
    for folder,k in (('whole_return','work'),('whole_return','held'),('two_axes_return','fresh')):
        with np.load(args.input/folder/cfg[folder][k]['name']) as ar:
            W=ar['W'].reshape(6,-1,3);arrays.append(W);layouts.append(Data(W,P))
    with np.load(args.input/'two_axes_return'/cfg['two_axes_return']['field']['name']) as ar:initial=ar['controls']
    c=canonical(np.r_[initial,np.zeros(2*P.n)],P)
    doc=dict(status='initial real layers',radius=R,reach=r,stages=[]);out=args.out/'summary.json'
    def save():
        doc['seconds']=time.perf_counter()-tic;out.write_text(json.dumps(doc,allow_nan=False)+'\n')
    doc['previous']=[d.checks(c,r)[0] for d in layouts];save()
    for j,steps in enumerate(op['steps']):
        trace=[];c,s=train(c,layouts,op,R,r,steps,trace)
        if j==0:
            source=axes.native.Source(args,cfg);x,u,W=source.grid(*op['fourth'])
            file=args.out/'fourth-original-material-layout.npz';np.savez_compressed(file,x=x,u=u,W=W)
            doc['fourth']=base.digest(file);W=W.reshape(6,-1,3);arrays.append(W);layouts.append(Data(W,P));save()
        refined=Family(op['knots'],1.485,33,14)
        st=[Data(w,refined).checks(c,r) for w in arrays];res=dict(controls=c,knots=np.asarray(op['knots']))
        for idx,q in enumerate(st):
            for key,w in zip(('X','N','I','II'),q[5]):res[key+'_'+str(idx)]=w
        file=args.out/('nonlinear-horizontal-spindle-'+str(j)+'.npz');np.savez_compressed(file,**res)
        doc['stages'].append(dict(checks=[z[0] for z in st],trace=trace,field=base.digest(file)));save()
    doc['status']='complete';save()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('input','out','config'):cli.add_argument('--'+k,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
