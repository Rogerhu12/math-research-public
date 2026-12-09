"""A time-dependent anisotropic affine change of the actual raw spline world before its two released conformal endpoints.

One common set of world coefficients determines every material site at a given
time. Line searches reevaluate the integer knot nets, both signed curvatures,
all registered tensor entries and the current extreme ordered secants.
"""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from end_fixed_conformal import receiver,coordinates,time_row,Basis,points,SH,DEN,compiled,mapped,mix,reference,area_and_gradient
from exact_periods import Periods
from endpoint_conformal_proof import end_proof
from conformal_weighted_area import actual
from constant_area_parallel_repair import report

Q=2**24
E=np.array([[[1,0,0],[0,0,0],[0,0,-1]],[[0,0,0],[0,1,0],[0,0,-1]],
            [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]],float)
vclass=np.array([11.,12.])/np.sqrt(265.)
def matrix(c):
    return np.eye(3)+np.tensordot(c,E,axes=1)

def metric(T):
    return T@T.swapaxes(-1,-2)

def rational_jets(Z,b):
    x=Z[:,0];b2=b@b
    d=(x*x).sum(axis=1);w=1-2*x@b+b2*d
    if w.min()<.4:raise ArithmeticError('map too near its pole')
    P=np.empty_like(Z);P[:,0]=(x-d[:,None]*b)/w[:,None]
    d1=2*(x[:,None]*Z[:,1:3]).sum(axis=2)
    w1=-2*(Z[:,1:3]@b)+b2*d1
    P[:,1:3]=(Z[:,1:3]-d1[:,:,None]*b-w1[:,:,None]*P[:,0,None,:])/w[:,None,None]
    for h,(a,j) in enumerate(((0,0),(0,1),(1,1)),3):
        if h>=Z.shape[1]:break
        d2=2*(Z[:,1+a]*Z[:,1+j]+x*Z[:,h]).sum(axis=1)
        w2=-2*Z[:,h]@b+b2*d2
        P[:,h]=(Z[:,h]-d2[:,None]*b-w2[:,None]*P[:,0]
               -w1[:,a,None]*P[:,1+j]-w1[:,j,None]*P[:,1+a])/w[:,None]
    return P

class Sheet:
    def __init__(self,P,t,ctx_,exact_h=True):
        self.t=t;self.g=ctx_
        btime=ctx_['maps']['knots'];k,z=time_row(btime,t)
        B=ctx_['maps']['centers'];self.b=z@(B[k:k+2]/int(ctx_['maps']['denominator']))
        self.wa=ctx_['BA'].jets(P)
        q=ctx_['q']
        if 'material_map' in ctx_:y,self.J=ctx_['material_map'](q,t)
        else:y,self.J=mapped(q,t,ctx_['f'],ctx_['c'],ctx_['ix'],ctx_['chart'])
        self.wm=Basis(y,*SH,1).jets(P);self.wg=ctx_['BG'].jets(P)
        self.wh=ctx_['BH'].jets(P)[:,1:3];self.exact_h=exact_h
        self.ids=None
        self.ip=None
    def shape(self,c,with_h=True,adj=False,find=False):
        A=matrix(c)
        if np.linalg.eigvalsh(A)[0]<.6:raise ArithmeticError('affine degeneracy')
        ta=(self.wa[:,1:3]@A.T);x=self.wa[:,0]@A.T;w,_=coordinates(self.b,x)
        measure=np.linalg.norm(np.cross(ta[:,0],ta[:,1]),axis=1)/w**2
        s=np.sqrt(self.g['astar']/measure.mean())
        Wm=rational_jets(self.wm@A.T,self.b)
        U=self.g['Hinv']@(self.J@(s*Wm[:,1:3]))
        lam=np.linalg.eigvalsh(metric(U));spect=np.column_stack((1-lam[:,0],lam[:,1]-1))
        W=s*rational_jets(self.wg@A.T,self.b)
        T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        L=np.linalg.inv(np.linalg.cholesky(metric(T)))
        II=(W[:,3:]@N[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        kap=np.linalg.eigvalsh(L@II@L.swapaxes(1,2));X=W[:,0]
        if self.ids is None or find:
            ed=np.empty((len(X),2));idx=np.empty((len(X),2),dtype=np.int32)
            self.g['fun'](len(X),np.ascontiguousarray(X),np.ascontiguousarray(N),ed,idx)
            self.ids=idx
        d=X[self.ids]-X[:,None]
        den=(d*d).sum(axis=2)
        edge=2*(N[:,None]*d).sum(axis=2)/np.maximum(den,1.e-24)
        geom=self.g['D']/10*np.column_stack((-kap[:,0],kap[:,1],-edge[:,0],edge[:,1]))
        if self.ip is None:
            ip=set()
            for i in np.linspace(0,len(X)-1,32,dtype=int):
                for _ in range(4):
                    j=int(np.argmax(((X-X[i])**2).sum(1)));ip.add(tuple(sorted((int(i),j))));i=j
            self.ip=np.asarray(sorted(ip))
        diam=np.linalg.norm(X[self.ip[:,0]]-X[self.ip[:,1]],axis=1)
        log=None;der=None
        if with_h:
            raw=self.wh@A.T
            ph=Periods(raw.reshape(*self.g['hgrid'],2,3))
            alpha=ph.D@vclass;q=ph.inverse@alpha[...,None]
            sq=(alpha*q[...,0]).sum(axis=-1)
            en=np.mean(ph.density*sq);log=np.log(en)
            if adj:
                stress=.5*sq[...,None,None]*ph.inverse-q@q.swapaxes(-1,-2)
                grad=(2*ph.density[...,None,None]*(stress@raw.reshape(*self.g['hgrid'],2,3))/(en*ph.density.size)).reshape(raw.shape)
                der=np.asarray([np.sum(grad*(self.wh@D.T)) for D in E])
        return spect,geom,diam,log,der

def cuts(sheet):
    c=np.zeros(5);z=sheet.shape(c,adj=True)
    flat=[z[0].ravel(),z[1].ravel(),z[2]]
    ids=[]
    for vec,count in zip(flat,(36,50,8)):
        ids.append(np.argsort(-vec)[:min(count,len(vec))])
    rows=[v[i] for i,v in zip(ids,flat)];d=[[] for _ in rows];eps=2.e-6
    for i in range(5):
        step=np.eye(5)[i]*eps;v=sheet.shape(step,False);w=sheet.shape(-step,False)
        for j in range(3):d[j].append((v[j].ravel()[ids[j]]-w[j].ravel()[ids[j]])/(2*eps))
    if sheet.t==0.:
        direction=np.array([.31,-.47,.12,-.22,.17])
        plus=sheet.shape(eps*direction);minus=sheet.shape(-eps*direction)
        err=abs((plus[3]-minus[3])/(2*eps)-z[4]@direction)
        if err>1.e-6:raise ArithmeticError('marked H derivative '+str(err))
        print('actual class derivative residual',err,flush=True)
    return rows,[np.array(x).T for x in d],z[3],z[4]

def propose(data,tn,trust,motion=(),period_weight=.75,geometric_margin=.9990):
    n=len(tn);nbase=5*n;em=nbase;eg=em+1;dg=eg+1;low=dg+1;high=low+1;npv=high+1+n
    I=[];J=[];V=[];rhs=[]
    def add(k,d,c,r):
        m=len(rhs)
        for i,x in enumerate(d):
            if x:I.append(m);J.append(5*k+i);V.append(x)
        for j,x in c:
            if x:I.append(m);J.append(j);V.append(x)
        rhs.append(r)
    Dmax=data[0][0][2].max()
    for k,(vv,ds,h,dh) in enumerate(data):
        for x,d in zip(vv[0],ds[0]):
            add(k,d,[(em,-1)],-x);add(k,d,[(high+1+k,-1)],-x)
        for x,d in zip(vv[1],ds[1]):add(k,d,[(dg,x),(eg,-1)],geometric_margin-x)
        add(k,dh,[(high,-1)],-h);add(k,-dh,[(low,1)],h)
        if k==0:
            for x,d in zip(vv[2],ds[2]):add(k,d/Dmax,[(dg,-1)],1-x/Dmax)
    # Each signed endpoint RMS is measured in initial diameter units. The same
    # relative diameter variable changes the required motion on the right.
    for value,grad0,grad1,threshold in motion:
        row=len(rhs)
        add(0,-grad0,[(dg,threshold)],value-threshold)
        for j,h in enumerate(grad1):
            if h:I.append(row);J.append(5*(n-1)+j);V.append(-h)
    A=coo_matrix((V,(I,J)),shape=(len(rhs),npv)).tocsr()
    costs=np.zeros(npv);costs[em]=1;costs[eg]=26;costs[low]=-period_weight;costs[high]=period_weight;costs[high+1:]=.14/n
    bounds=[(-trust,trust)]*nbase+[(0,None),(0,None),(-.03,.03),(None,None),(None,None)]+[(0,None)]*n
    fit=linprog(costs,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    if not fit.success:raise ArithmeticError(fit.message)
    return fit.x[:nbase].reshape(n,5)
