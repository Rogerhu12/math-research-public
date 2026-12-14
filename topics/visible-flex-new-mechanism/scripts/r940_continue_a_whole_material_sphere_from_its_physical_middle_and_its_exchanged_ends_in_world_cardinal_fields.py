"""Two-sided shape continuation on a fixed realized middle, using reference-world cubic fields."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

def dot(x,y):
    return np.einsum('ij,ij->j',x,y)

def cardinal(x,step):
    t=x/step
    raw=np.floor(t).astype(int)[:,None]+np.arange(-1,3)
    d=t[:,None]-raw;r=abs(d)
    outer=np.maximum(2-r,0.)
    val=np.where(r<=1,2/3-r*r+.5*r**3,outer**3/6)
    first=np.where(r<=1,-2*d+1.5*d*r,-.5*np.sign(d)*outer**2)/step
    second=np.where(r<=1,-2+3*r,outer)/step**2
    return raw,val,first,second

def rows(M,axis,step,n):
    blocks=[cardinal(y,step) for y in M[0]]
    count=M.shape[-1]
    indices=np.empty((count,64),np.int32)
    data=np.empty((6,count,64))
    u,v,uu,uv,vv=M[1:]
    for k in range(64):
        ids=np.unravel_index(k,(4,4,4))
        ix=[blocks[a][0][:,i] for a,i in enumerate(ids)]
        signs=np.sign(ix[axis])
        indices[:,k]=(abs(ix[0])*n+abs(ix[1]))*n+abs(ix[2])
        w=[blocks[a][1][:,i] for a,i in enumerate(ids)]
        g=[blocks[a][2][:,i] for a,i in enumerate(ids)]
        h=[blocks[a][3][:,i] for a,i in enumerate(ids)]
        grad=np.array([g[a]*w[(a+1)%3]*w[(a+2)%3] for a in range(3)])
        def hessian(z,t):
            ret=sum(h[a]*w[(a+1)%3]*w[(a+2)%3]*z[a]*t[a] for a in range(3))
            for a,b,c in ((0,1,2),(1,2,0),(0,2,1)):
                ret+=g[a]*g[b]*w[c]*(z[a]*t[b]+z[b]*t[a])
            return ret
        data[:,:,k]=signs*np.array([w[0]*w[1]*w[2],dot(grad,u),dot(grad,v),
                     dot(grad,uu)+hessian(u,u),dot(grad,uv)+hessian(u,v),dot(grad,vv)+hessian(v,v)])
    assert indices.min()>=0 and indices.max()<n**3
    out=[]
    for d in data:
        B=sparse.csr_matrix((d.ravel(),indices.ravel(),np.arange(count+1,dtype='int32')*64),
                            shape=(count,n**3))
        B.sum_duplicates();B.eliminate_zeros()
        out.append(B)
    return out

class Sphere:
    def __init__(self,records,r,p,step):
        self.nr,self.na=len(r),len(p)
        Y=records.reshape(3,6,3,-1)
        self.V=(Y[0]-Y[2])/2
        self.M=Y[1]
        self.W=(Y[0]+Y[2])/2-self.M
        n=int(np.ceil(abs(self.M[0]).max()/step))+4
        self.B=[];self.sizes=[]
        for c in range(3):
            B=rows(self.M,c,step,n)
            active=np.unique(B[0].indices)
            self.B.append([b[:,active].tocsr() for b in B])
            self.sizes.append(len(active))
        self.offsets=np.r_[0,np.cumsum(self.sizes)]
        self.r=r;self.phi=p
        self.left=0;self.right=self.na-1
        mv,mf=self.M[1:3]
        self.e=np.sqrt(dot(mv,mv));self.b=dot(mv,mf)/self.e
        self.d=np.sqrt(dot(mf,mf)-self.b**2)
        self.D=[];raw=[]
        for c,B in enumerate(self.B):
            u=B[1].multiply((1/self.e)[:,None]).tocsr()
            v=(B[2]-u.multiply(self.b[:,None])).multiply((1/self.d)[:,None]).tocsr()
            self.D.append((u,v))
            raw.append(self.B[c][0][self.left] if c==0 else
                       -self.B[c][0][self.right] if c==1 else sparse.csr_matrix((1,self.sizes[c])))
        ax=[]
        for c,index in ((0,self.left),(1,self.right)):
            ax.append(sparse.hstack([b[3][index] if i==c else sparse.csr_matrix((1,self.sizes[i]))
                                     for i,b in enumerate(self.B)]))
        self.C=sparse.vstack([sparse.hstack(raw),*ax]).tocsr()
        self.chord=self.increment(self.V)
        print('REFERENCE_WORLD_BASIS',step,self.sizes,self.chord,flush=True)
    def increment(self,Y):
        return Y[0,0,self.left]-Y[0,1,self.right]
    def apply(self,c):
        return np.array([[der[d]@c[self.offsets[i]:self.offsets[i+1]] for i,der in enumerate(self.B)]
                          for d in range(6)])
    def normalized(self,Y):
        u=Y[1]/self.e;v=(Y[2]-u*self.b)/self.d
        return u,v
    def metric(self,Y):
        u,v=self.normalized(Y)
        return np.array([dot(u,u)-1,np.sqrt(2.)*dot(u,v),dot(v,v)-1])
    def operator(self,Y):
        u,v=self.normalized(Y);a,b,c=[],[],[]
        for i,(P,Q) in enumerate(self.D):
            a.append(P.multiply((2*u[i])[:,None]))
            b.append(np.sqrt(2.)*(P.multiply(v[i,:,None])+Q.multiply(u[i,:,None])))
            c.append(Q.multiply((2*v[i])[:,None]))
        return sparse.vstack([sparse.hstack(a),sparse.hstack(b),sparse.hstack(c)],format='csr')
    def stats(self,Y):
        m=self.metric(Y);a,b,c=m
        price=.5*abs(a+c)+np.hypot(.5*(a-c),b/np.sqrt(2))
        X,U,V,A,B,C=Y
        n=np.cross(V.T,U.T).T;cross=np.sqrt(dot(n,n));n/=cross
        E=dot(U,U);F=dot(U,V);G=dot(V,V);dg=cross**2
        aa=-dot(n,A);bb=-dot(n,B);cc=-dot(n,C)
        mean=(aa*G+cc*E-2*bb*F)/(2*dg);K=(aa*cc-bb**2)/dg
        curvature=abs(mean)+np.sqrt(np.maximum(0.,mean**2-K))
        radmax=np.sqrt(dot(X,X)).max()
        return dict(maxppm=1.e6*price.max(),rmsppm=1.e6*np.sqrt(np.mean(m*m)),
                    radius=radmax,focus=.298648*curvature.max(),axes_K=K[[self.left,self.right]].tolist(),
                    marked=self.increment(Y),support=float(dot(n,X).min()))
    def solve(self,Y,residual,weights,mu):
        J=self.operator(Y);ww=np.tile(weights,3)
        W=J.multiply(ww[:,None]);H=(J.T@W).tocsc()
        diag=np.maximum(H.diagonal(),.1)
        H+=sparse.diags(mu*diag,format='csc')
        fac=splu(H)
        dx=fac.solve(-np.asarray(W.T@residual.ravel()).ravel())
        C=self.C.toarray();C/=np.maximum(np.linalg.norm(C,axis=1)[:,None],1.e-20)
        aux=fac.solve(C.T);dx-=aux@np.linalg.pinv(C@aux,rcond=1.e-10)@(C@dx)
        return dx
    def project_parity(self,Y,sign):
        shape=Y.reshape(6,3,self.nr,self.na)
        return .5*(shape+sign*shape[:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]).reshape(Y.shape)
    def derivative_tests(self):
        MV=self.normalized(self.V);base=self.normalized(self.M)
        def L(V):
            m,n=self.normalized(V);u,v=base
            return np.array([2*dot(m,u),np.sqrt(2.)*(dot(m,v)+dot(n,u)),2*dot(n,v)])
        def sq(V):
            m,n=self.normalized(V)
            return np.array([dot(m,m),np.sqrt(2.)*dot(m,n),dot(n,n)])
        V=self.V.copy();W=self.W.copy();vals=[]
        for sig,label,T in ((-1,'velocity',V),(1,'second_coefficient',W)):
            f=L(T)+(sq(V) if sig==1 else 0)
            for mu in (.00001,.0000003,.00000001):
                dx=self.solve(self.M,f,np.ones(len(self.e)),mu)
                update=self.project_parity(self.apply(dx),sig)
                dt=L(update);ratio=np.clip(-np.sum(dt*f)/max(np.sum(dt*dt),1.e-30),0.,1.)
                T+=ratio*update;f+=ratio*dt
            vals.append(float(np.max(abs(f))))
            print('FULL_DISK_COEFFICIENT',label,float(np.max(abs(f))),np.sqrt(np.mean(f*f)),self.increment(T),flush=True)
        return V,W
    def traverse(self,sequence,baseV,baseW,label):
        coeff=np.zeros(self.offsets[-1]);results=[]
        for t in sequence:
            Y=self.M+t*baseV+t*t*baseW+self.apply(coeff)
            initial=self.stats(Y)
            for it in range(18):
                f=self.metric(Y);a,b,c=f
                pe=.5*abs(a+c)+np.hypot(.5*(a-c),b/np.sqrt(2))
                weight=1+12*(pe/max(pe.max(),1.e-15))**3
                dc=self.solve(Y,f,weight,3.e-5 if it<4 else 2.e-6)
                delta=self.apply(dc);alpha=min(1.,.018/max(np.sqrt(dot(delta[0],delta[0])).max(),1.e-15))
                before=np.sum(f*f*weight)
                took=False
                for j in range(19):
                    nxt=Y+alpha*delta;st=self.stats(nxt)
                    cost=np.sum(self.metric(nxt)**2*weight)
                    if (cost<before*(1.-1.e-10) and st['maxppm']<=max(1.,self.stats(Y)['maxppm']*1.015)
                            and st['focus']<max(1.001,self.stats(Y)['focus']*1.00015)):
                        coeff+=alpha*dc;Y=nxt;took=True;break
                    alpha*=.5
                if not took:break
            st=self.stats(Y);st['t']=t
            print('OPEN_DISK_CONTINUATION',label,t,initial['maxppm'],json.dumps(st),flush=True)
            results.append(st)
        return results

def main():
    source=np.load('three-complete-spheres.npz',allow_pickle=False)
    r=source['v'][:-1];phi=source['theta'];idx=np.unique(np.r_[np.arange(0,len(r),2),len(r)-1])
    r=r[idx];phi=phi[::2]
    records=np.take(source['registered'],idx,axis=3)[:,:,:,:,::2]
    S=Sphere(records,r,phi,.145)
    V,W=S.derivative_tests()
    # Continue from the genuine symmetric middle at a prescribed marked rate.
    path=S.traverse([.001,.003,.01,.025,.05,.10,.18,.30,.46,.64,.82,1.],V,W,'from_middle')
    # Continue from the actual macro endpoint on the same material and metric.
    alt=S.traverse([1.,.995,.98,.95,.88,.76,.60,.42,.25,.12,.04,.01],S.V,S.W,'from_endpoint')
    Path('center-and-endpoint-continuation.json').write_text(json.dumps(dict(center=path,endpoint=alt)))

if __name__=='__main__':
    main()
