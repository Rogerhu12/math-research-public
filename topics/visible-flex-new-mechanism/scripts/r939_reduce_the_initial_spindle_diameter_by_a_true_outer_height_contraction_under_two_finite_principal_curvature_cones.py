"""Compress the actual outer height of the certified spindle under finite two-sided bending and complete-section size constraints."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss

import r939_deform_the_entire_certified_initial_spindle_by_two_genuinely_moving_tilted_polar_caps_and_check_the_complete_material_reference as moving


class Profile:
    def __init__(self,parts,A):
        self.lo,self.hi=parts[0],parts[-1];self.parts=np.asarray(parts)
        k=np.r_[np.repeat(self.lo,5),self.parts,np.repeat(self.hi,5)]
        self.c=np.arange(3,len(k)-6-3);self.n=len(self.c)
        self.s=BSpline(k,np.eye(len(k)-6)[:,self.c],5)
        self.integral=self.s.antiderivative();self.A=A

    def table(self,z):
        z=np.asarray(z);x=np.clip(z,self.lo,self.hi);i=(z>=self.lo)&(z<=self.hi)
        return self.s(x)*i[:,None],self.s(x,nu=1)*i[:,None],self.integral(x)-self.integral(self.lo)

    def shift(self,z,c,order=24):
        z=np.asarray(z);x=np.clip(z,self.lo,self.hi)
        # One shared primitive over every physical height breakpoint.
        g,q=leggauss(order);v=np.r_[0.,np.cumsum(np.diff(self.parts)*.5*
            ((1-1/np.sqrt(1+self.s((self.parts[:-1,None]+self.parts[1:,None]+np.diff(self.parts)[:,None]*g)/2)@c))@q))]
        j=np.clip(np.searchsorted(self.parts,x,side='right')-1,0,len(self.parts)-2)
        d=x-self.parts[j];out=v[j].copy()
        for first in range(0,len(x),600):
            p=slice(first,first+600);arg=self.parts[j[p],None]+d[p,None]*(1+g)/2
            out[p]+=d[p]*.5*((1-1/np.sqrt(1+self.s(arg)@c))@q)
        return out


class Geometry:
    def __init__(self,W,profile,R):
        self.W=W;self.P=profile;F=moving.fields(W);F=moving.cap.form(F,F)
        self.X=F['X'];self.N=F['N'];self.z=self.X[:,2];self.G=F['I']
        L=np.linalg.inv(np.linalg.cholesky(self.G));self.II=L@F['II']@L.transpose(0,2,1)
        w=(L@F['T'])[:,:,2];self.Z=w[:,:,None]*w[:,None,:]
        self.b,self.db,self.ib=profile.table(self.z)
        self.xy=np.linalg.norm(self.X[:,:2],axis=1)
        self.req=self.z-np.sqrt(np.maximum(0.,R*R-self.xy**2))
        self.R=R

    def linear_matrices(self,c,B):
        a=self.b@c;da=self.db@c;n=self.N[:,2]
        # sqrt(1+n^2 a)>=1+c0 a stratified by the nonnegative spline's pointwise cap.
        A=self.b.sum(axis=1)*self.P.A
        c0=n*n/(1+np.sqrt(1+n*n*A))
        eye=np.eye(2);K=(eye-self.Z)+c0[:,None,None]*eye
        result=[]
        for sign in (-1,1):
            base=B*eye+sign*self.II
            aa=B*K+sign*self.II
            ap=sign*.5*n[:,None,None]*self.Z
            result.append((base+aa*a[:,None,None]+ap*da[:,None,None],base,aa,ap))
        return result

    def true(self,c):
        a=self.b@c;da=self.db@c;n=self.N[:,2]
        I=np.eye(2)-((a/(1+a))[:,None,None])*self.Z
        II=(self.II+(.5*n*da/(1+a))[:,None,None]*self.Z)/np.sqrt(1+a*n*n)[:,None,None]
        L=np.linalg.inv(np.linalg.cholesky(I));A=L@II@L.transpose(0,2,1);mu=np.linalg.eigvalsh(A)
        dz=self.P.shift(self.z,c);Y=self.X.copy();Y[:,2]-=dz
        NN=self.N.copy();NN[:,2]*=np.sqrt(1+a);NN/=np.linalg.norm(NN,axis=1)[:,None]
        joined=np.concatenate((Y,Y*moving.SIG));normal=np.concatenate((NN,NN*moving.SIG))
        viol=moving.contact(joined,normal,.2821)
        return dict(radius=float(np.linalg.norm(Y,axis=1).max()),critical_origin=self.X[np.argmax(np.linalg.norm(Y,axis=1))].tolist(),
                    horizontal=float(self.xy.max()),principal=[float(mu.min()),float(mu.max())],rolling=viol,
                    true_speed_min=float((1/np.sqrt(1+a)).min()),sampled_minimum_focal=float(1/max(abs(mu.min()),abs(mu.max())))),Y,NN,mu


def solve(g,R,B):
    p=g.P;n=p.n;M=2*n+1
    rows=[];values=[]
    def add(a,b,group):
        a=np.atleast_2d(a);block=np.zeros((len(a),M));block[:,group:group+n]=a
        rows.append(block);values.append(np.broadcast_to(b,len(a)))
    def tangent(x):
        x=np.broadcast_to(x,(n,));s=.5/(1+x)**1.5;f=1-1/np.sqrt(1+x)
        rows.append(np.column_stack((-np.diag(s),np.eye(n),np.zeros(n))));values.append(f-s*x)
    for x in (0.,.1,.35,.8,1.6,p.A):tangent(x)
    # Only the largest required height loss at a given height need be kept.
    bad=np.flatnonzero(g.req>0)
    data=np.column_stack((np.zeros((len(bad),n)),-g.ib[bad],-np.ones(len(bad))))
    rows.append(data);values.append(-g.req[bad])
    c=np.zeros(n);v=np.zeros(n);it=[]
    for j in range(30):
        violation=0
        for H,H0,H1,H2 in g.linear_matrices(c,B):
            eig,V=np.linalg.eigh(H);worst=eig[:,0];violation=max(violation,-worst.min())
            # Add rays from all height zones so the next program can change the whole profile.
            select=[]
            for i in range(len(p.parts)-1):
                ii=np.flatnonzero((g.z>=p.parts[i])&(g.z<=p.parts[i+1]))
                if len(ii):select.extend(ii[np.argsort(worst[ii])[:8]])
            select=np.unique(select);r=V[select,:,0]
            project=lambda A:np.einsum('ni,nij,nj->n',r,A[select],r)
            # Negate the real lowest directional slack.
            add(-project(H1)[:,None]*g.b[select]-project(H2)[:,None]*g.db[select],project(H0),0)
        phi=1-1/np.sqrt(1+c);root_gap=np.max(v-phi)
        if j and violation<2e-8 and root_gap<2e-8:break
        tangent(c)
        opt=linprog(np.r_[np.full(n,.00001/n),np.zeros(n),1.],
                    A_ub=np.vstack(rows),b_ub=np.concatenate(values),
                    bounds=[(0.,p.A)]*n+[(0.,1.)]*n+[(0.,None)],method='highs-ipm')
        if not opt.success:raise ArithmeticError(opt.message)
        c=opt.x[:n];v=opt.x[n:2*n]
        it.append(dict(hard_height_shortfall=float(opt.x[-1]),previous_cone_excess=float(violation),
                       previous_scalar_excess=float(root_gap)))
    return c,it


def loadref(args,cfg,key):
    with np.load(args.input/'whole_return'/cfg['whole_return'][key]['name']) as a:
        return a['W'].reshape(6,-1,3)


def main(args,cfg):
    tic=time.perf_counter();opt=cfg['pure_vertical_contraction']
    base=[loadref(args,cfg,k) for k in ('work','held')]
    op=opt['height_knots'];p=Profile(op,opt['alpha_upper'])
    goals=opt['origin_radii'];B=1/opt['tube_radius']
    doc=dict(status='running',z_knots=op,states=[]);saved={}
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    for j,R in enumerate(goals):
        active=Geometry(base[0],p,R);held=Geometry(base[1],p,R)
        cs,ex=solve(active,R,B);news=[a.true(cs) for a in (active,held)]
        tail=p.shift(np.array([p.hi]),cs,48)[0]
        row=dict(origin_target=R,curvature_limit=B,source_horizontal_max=[active.xy.max(),held.xy.max()],
                 cone_rounds=ex,cap_translation=float(tail),true_pole_height=float(1.44-tail),layouts=[v[0] for v in news])
        for l,n in enumerate(news):
            _,Y,N,mu=n;saved[f'X_{j}_{l}']=Y;saved[f'N_{j}_{l}']=N;saved[f'principal_{j}_{l}']=mu
        saved[f'controls_{j}']=cs;doc['states'].append(row);flush()
    file=args.out/'contracted-outer-spindles.npz';np.savez_compressed(file,**saved)
    doc.update(status='complete',field=moving.v.f.donor.digest(file));flush()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('input','out','config'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
