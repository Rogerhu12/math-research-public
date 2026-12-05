"""A nonexpansive full spatial map with an unchanged waist and two homothetic true hard disks."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree


def dot(x,y):
    return np.sum(x*y,axis=-1)


class Family:
    def __init__(self,parts,radius,order):
        self.parts=np.asarray(parts);self.radius=radius
        knots=np.r_[np.repeat(self.parts[0],5),self.parts,np.repeat(self.parts[-1],5)]
        sel=np.arange(3,len(knots)-9)
        self.s=BSpline(knots,np.eye(len(knots)-6)[:,sel],5);self.n=len(sel)
        self.primitive=self.s.antiderivative();self.origin=self.primitive(self.parts[0])
        self.maxarg=self.primitive(self.parts[-1])-self.origin
        self.grid,self.weight=leg.leggauss(order)
        self.width=np.diff(self.parts)
        self.nodes=(self.parts[:-1,None]+self.parts[1:,None]+self.width[:,None]*self.grid)/2
        self.sample=self.table(self.nodes.ravel())
        coeff=leg.legint(np.eye(order),lbnd=-1,axis=0)
        self.weights=coeff@np.linalg.inv(leg.legvander(self.grid,order-1))

    def table(self,z):
        x=np.clip(z,self.parts[0],self.parts[-1]);inside=(z>self.parts[0])&(z<self.parts[-1])
        return (self.s(x)*inside[:,None],self.s(x,nu=1)*inside[:,None],
                (self.primitive(x)-self.origin)/self.radius)

    def primitive_table(self,z):
        x=np.clip(z,self.parts[0],self.parts[-1])
        j=np.clip(np.searchsorted(self.parts,x,side='right')-1,0,len(self.width)-1)
        t=2*(x-self.parts[j])/self.width[j]-1
        w=(self.width[j,None]/2)*(leg.legvander(t,len(self.grid))@self.weights)
        return j,w,np.maximum(0.,z-self.parts[-1])

    def speed(self,c,table):
        a,b=np.split(c,2);B,D,U=table
        s=B@a;theta=U@a;rate=s/self.radius
        k=np.cos(theta);dk=-np.sin(theta)*rate
        ddk=-k*rate*rate-np.sin(theta)*(D@a)/self.radius
        l=k*np.sqrt(1-s*s)*np.exp(-(B@b))
        dl=l*(dk/k-s*(D@a)/(1-s*s)-D@b)
        return k,dk,ddk,l,dl

    def height(self,c,table):
        j,w,tail=table
        v=self.speed(c,self.sample)[3].reshape(self.nodes.shape)
        each=(v@self.weight)*self.width/2
        prefix=np.r_[self.parts[0],self.parts[0]+np.cumsum(each)]
        scale=np.cos(self.maxarg@c[:self.n]/self.radius)
        return prefix[j]+dot(w,v[j])+scale*tail


class Data:
    def __init__(self,W,family):
        self.family=family;self.X=W[0];self.z=self.X[:,2]
        E=W[1:3].transpose(1,0,2)
        N=np.cross(E[:,1],E[:,0]);self.N=N/np.linalg.norm(N,axis=1)[:,None]
        L=np.linalg.inv(np.linalg.cholesky(E@E.transpose(0,2,1)))
        self.T=L@E
        acc=W[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
        self.II=L@(-np.einsum('nijk,nk->nij',acc,self.N))@L.transpose(0,2,1)
        self.xy2=dot(self.X[:,:2],self.X[:,:2])
        self.hn=dot(self.X[:,:2],self.N[:,:2])
        self.zone=np.digitize(self.z,family.parts)
        self.S=family.table(self.z);self.H=family.primitive_table(self.z)

    def take(self,i):
        d=Data.__new__(Data);d.family=self.family
        for key in ('X','z','N','T','II','xy2','hn','zone'):setattr(d,key,getattr(self,key)[i])
        d.S=tuple(t[i] for t in self.S);d.H=tuple(t[i] for t in self.H)
        return d

    def shape(self,c):
        P=self.family;k,kp,kpp,l,lp=P.speed(c,self.S)
        z=P.height(c,self.H)
        z=np.where(self.z<=P.parts[0],self.z,z)
        X=np.column_stack((k[:,None]*self.X[:,:2],z))
        M=np.column_stack((self.N[:,:2]/k[:,None],(self.N[:,2]-kp*self.hn/k)/l))
        area=np.sqrt(dot(M,M));N=M/area[:,None]
        s=self.T[:,:,2];S=s[:,:,None]*s[:,None,:]
        u=self.T[:,:,:2];p=np.einsum('nsi,ni->ns',u,M[:,:2])
        acc=kp[:,None,None]*(p[:,:,None]*s[:,None,:]+s[:,:,None]*p[:,None,:])
        acc+=(kpp*dot(self.X[:,:2],M[:,:2])+lp*M[:,2])[:,None,None]*S
        II=(self.II-acc)/area[:,None,None]
        T=np.concatenate((k[:,None,None]*u+kp[:,None,None]*s[:,:,None]*self.X[:,None,:2],(l[:,None]*s)[:,:,None]),axis=2)
        G=T@T.transpose(0,2,1)
        return X,N,G,II

    def read(self,c,r,angular):
        X,N,G,II=self.shape(c);L=np.linalg.inv(np.linalg.cholesky(G))
        mu,V=np.linalg.eigh(L@II@L.transpose(0,2,1))
        rays=L.transpose(0,2,1)@V
        m=np.array([1.,1.,-1.]);allX=np.r_[X,X*m];allN=np.r_[N,N*m]
        tree=cKDTree(allX);pairs=[];maxima=[]
        for sign in (-1,1):
            dist,ix=tree.query(allX+sign*r*allN,k=4,workers=1)
            dist=np.where(ix!=np.arange(len(allX))[:,None],dist,np.inf)
            sel=dist.argmin(axis=1);row=np.arange(len(allX));best=dist[row,sel];target=ix[row,sel]
            maxima.append(float(r-best.min()))
            # Mirror pairs induce the same inequality in the upper half.
            for region in np.unique(self.zone):
                ids=np.flatnonzero((self.zone==region)&(best[:len(X)]<r-.00003))
                for i in ids[np.argsort(best[ids])[:4]]:
                    pairs.append((i,target[i]%len(X),int(target[i]>=len(X)),sign))
        radial=np.linalg.norm(X,axis=1)
        a=int(np.argmax(radial));i,j=np.unravel_index(np.abs(mu).argmax(),mu.shape)
        record=dict(radius=float(radial[a]),radius_source=self.X[a].tolist(),
                    principal=[float(mu.min()),float(mu.max())],peak_source=self.X[i].tolist(),
                    rolling=maxima,pole_height=float(self.family.height(c,self.family.primitive_table(np.array([1.44])))[0]),
                    cap_scale=float(np.cos(self.family.maxarg@c[:self.family.n]/self.family.radius)),
                    largest_radius_row=int(a//angular),largest_curvature_row=int(i//angular))
        return record,radial,mu,rays,pairs,(X,N,G,II)


class Constraints:
    def __init__(self,data,read,r,R,desired):
        _,rad,mu,ray,pairs,_=read
        choose_r=[];choose_k=[]
        for zone in np.unique(data.zone):
            ix=np.flatnonzero(data.zone==zone)
            choose_r.extend(ix[np.argsort(rad[ix])[-5:]])
            for j in range(2):
                choose_k.extend((i,j) for i in ix[np.argsort(np.abs(mu[ix,j]))[-8:]])
        origin=np.array(choose_r);curvs=np.array(choose_k,dtype=int)
        self.pairs=np.array(pairs,dtype=int).reshape(-1,4);self.r=r
        self.i,self.j=curvs.T;self.ray=ray[self.i,:,self.j]
        use=np.unique(np.r_[origin,self.i,self.pairs[:,:2].ravel()])
        inv=np.full(len(rad),-1);inv[use]=np.arange(len(use))
        self.oid=inv[origin];self.i=inv[self.i]
        self.pairs[:,:2]=inv[self.pairs[:,:2]]
        self.data=data.take(use);self.R=R;self.b=1/r;self.desired=desired

    def rows(self,c):
        X,N,G,II=self.data.shape(c);i=self.i;v=self.ray
        m=np.einsum('ni,nij,nj->n',v,II[i],v)/np.einsum('ni,nij,nj->n',v,G[i],v)
        mat=[(np.sqrt(dot(X[self.oid],X[self.oid]))-self.R)/.012,(m-self.b)/.50,(-m-self.b)/.50]
        if len(self.pairs):
            ii,jj,mirror,sign=self.pairs.T
            d=X[jj].copy();d[:,2]*=1-2*mirror;d-=X[ii]
            norm=np.sqrt(dot(d-sign[:,None]*self.r*N[ii],d-sign[:,None]*self.r*N[ii]))
            mat.append((self.r-norm-.000015)/.002)
        if self.desired:
            mat.append(np.array([(self.data.family.height(c,self.data.family.primitive_table(np.array([1.44])))[0]-1.33)/.1]))
        return np.concatenate(mat)


def price(c,data,angular,r,R):
    a=[d.read(c,r,an) for d,an in zip(data,angular)]
    def score(o):
        return max((o['radius']-R)/.012,(max(map(abs,o['principal']))-1/r)/.50,
                   (max(o['rolling'])-.000015)/.002)
    return max(score(v[0]) for v in a),a


def improve(seed,data,angular,op,save):
    r,R=op['rolling'],op['radius'];P=data[0].family;n=P.n
    c=np.r_[np.full(n,seed),np.full(n,.025)]
    quality,stage=price(c,data,angular,r,R)
    hist=[];trust=.13;attempts=0
    for it in range(op['steps']):
        active=[Constraints(d,w,r,R,False) for d,w in zip(data,stage)]
        def rows(t):return np.concatenate([a.rows(t) for a in active])
        f=rows(c);jac=np.empty((len(f),len(c)))
        for k in range(len(c)):
            test=c.astype(complex);test[k]+=1.e-24j
            jac[:,k]=rows(test).imag/1.e-24
        if it==0:
            direct=np.sin(1+np.arange(len(c)));h=2.e-7
            fd=np.max(np.abs((rows(c+h*direct)-rows(c-h*direct))/(2*h)-jac@direct))
            if fd>3.e-5:raise ArithmeticError('Fixed physical ray/contact finite difference '+str(fd))
        lo=np.maximum(-trust,-c);hi=np.minimum(trust,np.r_[np.full(n,.855),np.full(n,.47)]-c)
        lp=linprog(np.r_[np.zeros(len(c)),1.],A_ub=np.column_stack((jac,-np.ones(len(f)))),b_ub=-f,
                   bounds=[*zip(lo,hi),(None,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        change=lp.x[:-1];old=quality;cache=[]
        for scale in (1.,.65,.4,.22,.10):
            cc=np.clip(c+scale*change,0,np.r_[np.full(n,.855),np.full(n,.47)])
            q,new=price(cc,data,angular,r,R);attempts+=1;cache.append(float(q))
            if q<quality-1.e-5:
                c=cc;quality=q;stage=new;trust=min(.19,1.12*trust);break
        else:trust*=.48
        hist.append(dict(iteration=it+1,old_score=old,accepted=quality<old,candidates=cache,actual=quality,
                         predicted=float(lp.fun),rows=len(f)))
        save(c,quality,stage,hist,attempts,float(fd))
        if quality<-.015 or trust<.0025:break
    return c,stage


def digest(path):
    with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=h)


def main(args,config):
    tic=time.perf_counter();op=config['sectional_contraction'];parts=op['knots']
    P=Family(parts,op['source_cylinder'],18);D=[];angular=[];fields=[]
    for k in ('work','held'):
        with np.load(args.input/config['whole_return'][k]['name']) as arc:
            W=arc['W'];angular.append(W.shape[2]);fields.append(W.reshape(6,-1,3));D.append(Data(fields[-1],P))
    result=dict(status='running',cases=[],sizes=[len(d.X) for d in D]);out=args.out/'summary.json'
    def dump():
        result['seconds']=time.perf_counter()-tic;out.write_text(json.dumps(result,allow_nan=False)+'\n')
    dump()
    for k,seed in enumerate(op['seeds']):
        rec=dict(seed=seed,source_cylinder=op['source_cylinder']);result['cases'].append(rec)
        def save(c,quality,stage,hist,tries,fd):
            rec.update(score=quality,attempts=tries,steps=hist,states=[a[0] for a in stage],first_rows_fd=fd);dump()
        c,stage=improve(seed,D,angular,op,save)
        extra=Family(parts,op['source_cylinder'],31)
        check=[Data(w,extra).read(c,op['rolling'],a) for w,a in zip(fields,angular)]
        rec['integration_order31']=[v[0] for v in check]
        data=dict(controls=c,knots=np.asarray(parts))
        for j,q in enumerate(check):
            for label,value in zip(('X','N','I','II'),q[5]):data[label+'_'+str(j)]=value
        file=args.out/('joint-spindle-'+str(k)+'.npz')
        np.savez_compressed(file,**data);rec['field']=digest(file);dump()
    result['status']='complete';dump()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
