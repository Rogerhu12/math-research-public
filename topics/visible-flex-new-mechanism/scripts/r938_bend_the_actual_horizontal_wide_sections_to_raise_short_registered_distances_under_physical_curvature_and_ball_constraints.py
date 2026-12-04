"""Move the physical horizontal sections of the wide surface on one vertical interval, preserving both hard donors."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r938_average_the_true_contracted_nonround_polar_disks_and_recover_each_spatial_support_center as disk
import r938_separate_short_registered_paths_on_convex_mixtures_of_the_true_nonround_wide_supports as chains

J=disk.J

class Bending:
    def __init__(self,radius,low,high,nctrl,modes):
        self.rb=radius;self.low=low;self.high=high;self.modes=modes
        knots=np.r_[np.zeros(5),np.linspace(0,1,nctrl-4),np.ones(5)]
        self.bas=BSpline(knots,np.eye(nctrl)[:,3:-3],5);self.radial=nctrl-6
        self.size=self.radial*(modes+1)
    def columns(self,f):
        k,n,_=f.shape
        out=np.zeros((self.size,6,n,3))
        mask=(f[0,:,2]>self.low)&(f[0,:,2]<self.high)
        if not np.any(mask):return out
        x,y,z=disk.base.jets.vector_jet(f[:,mask]);r=(x*x+y*y)**.5
        ceiling=(self.rb**2-z*z)**.5
        frac=(z-self.low)*(1/(self.high-self.low));value=frac.val()
        c=(x*x-y*y)*(r**-2);cs=[1+0*c,c]
        for j in range(2,self.modes+1):cs.append(2*c*cs[-1]-cs[-2])
        room=1-r*(ceiling**-1)
        vals=[self.bas(value,nu=i) for i in range(3)]
        for i in range(self.radial):
            b=disk.base.compose_scalar(frac,*[v[:,i] for v in vals])*room
            for j in range(self.modes+1):
                scale=b*cs[j];idx=i*(self.modes+1)+j
                out[idx][:,mask]=disk.base.jets.arr((x*scale,y*scale,z*0))
        return out
    def point_columns(self,X):
        # Direct point evaluations are used on the saved chain nodes.
        z=X[:,2];r=np.linalg.norm(X[:,:2],axis=1);mask=(z>self.low)&(z<self.high)
        out=np.zeros((self.size,len(X),3))
        if not mask.any():return out
        Y=X[mask];s=(Y[:,2]-self.low)/(self.high-self.low)
        c=(Y[:,0]**2-Y[:,1]**2)/(r[mask]**2);cs=np.polynomial.chebyshev.chebvander(c,self.modes)
        B=self.bas(s)*(1-r[mask]/np.sqrt(self.rb**2-Y[:,2]**2))[:,None]
        W=np.einsum('ni,nj->ijn',B,cs).reshape(self.size,-1)
        out[:,mask,:2]=W[:,:,None]*Y[None,:,:2];return out
    def norm(self,v):return float(max(abs(v.reshape(self.radial,-1)).sum(1)))

def changes(base,columns,v):
    return base+np.tensordot(v,columns,axes=1)

def geometry(f):
    T,U=f[1:3];cross=np.cross(U,T);area=np.linalg.norm(cross,axis=1)
    if np.min(area)<=1e-12:raise ValueError('Degenerate physical tangent frame')
    N=cross/area[:,None];D=np.stack((T,U),axis=2);metric=np.einsum('nia,nib->nab',D,D)
    b=np.stack([-np.einsum('ni,ni->n',N,s) for s in f[3:]],axis=1)
    II=b[:,[0,1,1,2]].reshape(-1,2,2);C=np.linalg.inv(np.linalg.cholesky(metric))
    k,R=np.linalg.eigh(C@II@C.transpose(0,2,1));rays=C.transpose(0,2,1)@R
    return N,D,area,k,rays

def curvature_rows(f,cols):
    N,D,ar,k,ray=geometry(f);dT,dU=cols[:,1],cols[:,2]
    dn=np.cross(dU,f[1])+np.cross(f[2],dT);dn-=np.einsum('kni,ni->kn',dn,N)[:,:,None]*N;dn/=ar[None,:,None]
    A=[]
    for j in range(2):
        a,b=ray[:,0,j],ray[:,1,j]
        T=D[:,:,0]*a[:,None]+D[:,:,1]*b[:,None];dV=dT*a[:,None]+dU*b[:,None]
        W=f[3]*a[:,None]**2+2*f[4]*(a*b)[:,None]+f[5]*b[:,None]**2
        dW=cols[:,3]*a[:,None]**2+2*cols[:,4]*(a*b)[:,None]+cols[:,5]*b[:,None]**2
        dg=2*np.einsum('ni,kni->kn',T,dV)
        A.append(-np.einsum('ni,kni->kn',W,dn)-np.einsum('ni,kni->kn',N,dW)-dg*k[:,j])
    return k,np.stack(A,axis=1),dn

def ball_rows(f,cols,fixed,r,keep):
    N,D,a,k,rays=geometry(f)
    dn=np.cross(cols[:,2],f[1])+np.cross(f[2],cols[:,1]);dn-=np.einsum('kni,ni->kn',dn,N)[:,:,None]*N;dn/=a[None,:,None]
    xp=np.vstack([f[0],*fixed[:1]]);np0=np.vstack([N,*fixed[1:]])
    dx=np.pad(cols[:,0],((0,0),(0,len(fixed[0])),(0,0)));dN=np.pad(dn,((0,0),(0,len(fixed[0])),(0,0)))
    sig=np.array([1.,1.,-1.]);X=np.vstack([xp,xp*sig]);nor=np.vstack([np0,np0*sig]);tree=cKDTree(X)
    xx=np.concatenate((dx,dx*sig),axis=1);nn=np.concatenate((dN,dN*sig),axis=1)
    varying=(np.max(abs(xx),axis=(0,2))+np.max(abs(nn),axis=(0,2)))>1e-12;rows=[]
    for sign in (-1.,1.):
        centers=X+sign*r*nor;dist,ids=tree.query(centers,k=min(22,len(X)))
        src=np.broadcast_to(np.arange(len(X))[:,None],ids.shape)
        chord=X[ids]-X[src];length=np.linalg.norm(chord,axis=2)
        ok=(length>.045)&(varying[src]|varying[ids])&(dist<r+.026)
        ii,jj=src[ok],ids[ok]
        if not len(ii):continue
        D=X[jj]-X[ii];norm2=np.sum(D*D,axis=1)
        q=2*sign*r*np.sum(nor[ii]*D,axis=1)/norm2
        for h in np.argsort(-q)[:keep]:
            i,j=ii[h],jj[h];d=D[h];dd=xx[:,j]-xx[:,i]
            dq=(2*sign*r*(nn[:,i]@d+dd@nor[i])-2*q[h]*(dd@d))/norm2[h]
            rows.append((float(q[h]),dq))
    return rows

def graph_at(X,columns,needs,n,world_index,opt,phase):
    class Reader(chains.FiniteChains):
        def read_at(self,v,rows=False):return self.read(np.r_[1.,v],rows)
    g=Reader.__new__(Reader);g.points=np.concatenate((X[None],columns));g.n=n;g.r=opt['necessary_reach'];g.last=len(X)-n;g.needed=np.array(needs)
    return g

def line_problem(model,g,v,states,o,r,step,mirrors):
    report,net=g.read_at(v,True);n=len(v);quality=report['worst'][0]['ratio']
    # Variables are the actual increments, an objective lower bound, and
    # absolute values of resulting coefficients for the continuous warp guard.
    A=[];b=[];m=2*n+1
    for grad,one,i,path in net:
        row=np.zeros(m);row[:n]=-grad[1:];row[n]=1
        A.append(row);b.append(one+grad@np.r_[1.,v])
    for original,df,weights,old in mirrors:
        T=original+np.einsum('k,kni->ni',v,df)
        length=old+weights@(np.linalg.norm(T,axis=1)-np.linalg.norm(original,axis=1))
        grad=np.einsum('n,ni,kni->k',weights,T/np.linalg.norm(T,axis=1)[:,None],df)
        row=np.zeros(m);row[:n]=-grad/g.needed[0];row[n]=1.;A.append(row);b.append(length/g.needed[0])
    kcount=0;pc=0
    for f0,cols,fixed in states:
        f=changes(f0,cols,v);k,dK,_=curvature_rows(f,cols)
        for j in range(2):
            ok=np.max(abs(dK[:,j]),axis=0)>1e-12
            dirs=dK[:,j,ok].T;values=k[ok,j]
            for s in (1.,-1.):
                room=o['working_curvature']-s*values
                risk=room/np.maximum(1e-9,np.linalg.norm(dirs,axis=1))
                chosen=np.argsort(risk)[:o['curvature_rows_per_sign']]
                for jj in chosen:
                    row=np.zeros(m);row[:n]=s*dirs[jj];A.append(row);b.append(max(0.,room[jj]));kcount+=1
        for val,grad in ball_rows(f,cols,fixed,r,o['contact_rows_per_side']):
            row=np.zeros(m);row[:n]=grad;A.append(row);b.append(max(0.,1-val)+o['contact_linear_tolerance']);pc+=1
    for i in range(n):
        for sign in (-1.,1.):
            row=np.zeros(m);row[i]=sign;row[n+1+i]=-1;A.append(row);b.append(-sign*v[i])
    for i in range(model.radial):
        row=np.zeros(m);start=n+1+i*(model.modes+1);row[start:start+model.modes+1]=1.;A.append(row);b.append(o['amplitude_cap'])
    objective=np.r_[np.zeros(n),-1.,np.full(n,1.e-7)]
    lp=linprog(objective,A_ub=np.array(A),b_ub=b,bounds=[(-step,step)]*n+[(0.,1.6)]+[(0.,o['amplitude_cap'])]*n,method='highs')
    return (lp.x[:n] if lp.success else None),dict(success=bool(lp.success),reason=str(lp.message),chain_rows=len(net),k_rows=kcount,
            ball_rows=pc,lp_rows=len(A),quality=quality,linear_ratio=float(lp.x[n]) if lp.success else None)
