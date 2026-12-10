"""The scalar squared-radius equation of a fixed sphere, in its actual material frame."""
import numpy as np
import clarabel
from scipy import sparse
from scipy.interpolate import BSpline
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import inverse_frame,pk
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import raw,normalized

def square_jet(X):
    p=X[:,0];T=X[:,1:3];G=T@T.transpose(0,2,1)
    return np.c_[.5*(p*p).sum(axis=1),np.einsum('na,nia->ni',p,T),
                np.einsum('na,nia->ni',p,X[:,3:])+G[:,[0,0,1],[0,1,1]]]

def sym(x):
    return x[:,[0,1,1,2]].reshape((len(x),2,2)+x.shape[2:])

class Disk:
    def __init__(self,maximum=7):
        edges=[0.,.023,.055,.095,.16,.25,.36,.49,.64,.79,.91,.97,1.]
        knots=np.r_[[0.]*5,edges,[1.]*5];self.rad=BSpline(knots,np.eye(len(knots)-6),5)
        self.jets=[self.rad,self.rad.derivative(),self.rad.derivative(2)]
        self.angular=[(0,0)]+[(k,s) for k in range(1,maximum+1) for s in (0,1)]
        self.n=self.rad.c.shape[0]*len(self.angular)
    def table(self,y,u,w):
        # y^3 clamps the complete waist two-jet. Each polar factor is a Cartesian harmonic polynomial.
        p,d,h=[f(y) for f in self.jets];y0=y[:,None];x=np.maximum(1-y0,1e-16)
        b=y0**3*p;by=y0**3*d+3*y0*y0*p;byy=y0**3*h+6*y0*y0*d+6*y0*p
        vals=[]
        for m,phase in self.angular:
            a=.5*m;rad=x**a;d1=-a*rad/x;d2=a*(a-1)*rad/(x*x)
            c=np.cos(m*u+phase*np.pi/2)[:,None];s=-m*np.sin(m*u+phase*np.pi/2)[:,None]
            f=b*rad;g=by*rad+b*d1;h=byy*rad+2*by*d1+b*d2
            vals.append(np.stack((f*c,g*c,f*s,h*c,g*s,-m*m*f*c),axis=1))
        return normalized(w,np.concatenate(vals,axis=2))
    def __call__(self,y,u,w):return self.table(y,u,w)

class Metric:
    def __init__(self,A):
        self.A=A;T=A[:,1:3];U=inverse_frame(T);self.L=U;self.E=U@T
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        Ginv=U.transpose(0,2,1)@U
        self.Gamma=A[:,3:]@T.transpose(0,2,1)@Ginv
        self.II=U@sym(np.einsum('nia,na->ni',A[:,3:],N))@U.transpose(0,2,1)
        self.K=np.linalg.det(self.II)
    def intrinsic(self,J):
        H=J[:,0];v=self.L@J[:,1:3]
        A=sym(J[:,3:] - self.Gamma@J[:,1:3]);D=np.einsum('nai,nijk,nbj->nabk',self.L,A,self.L)
        return H,v,D
    def price(self,X,loads,c):
        J=square_jet(X)+(loads@c if loads is not None else 0)
        h,v,D=self.intrinsic(J[:,:,None]);h=h[:,0];v=v[:,:,0];D=D[:,:,:,0]-np.eye(2)
        p2=2*h-(v*v).sum(axis=1);f=np.linalg.det(D)-self.K*p2
        return h,v,D,p2,f
    def translation_test(self,X):
        H=self.price(X,None,None);p2=H[3];R=H[4];w=1+abs(self.K)*np.maximum(abs(p2),.1)+np.linalg.norm(H[2],axis=(1,2))**2
        return float(np.max(abs(R)/w))

def proposal(tables,sets,c,r,trust,tolerance):
    n=len(c);sites=sum(len(ids) for ids in sets);dim=n+1+sites;rows=[];rhs=[];cones=[];k0=n+1
    def put(V,v,C):
        rows.append(sparse.csc_matrix(-V));rhs.extend(np.ravel(v));cones.append(C)
    def vector():return np.zeros(dim)
    def square(cap,b,J):
        # cap+b@dc >= |J dc|^2, with all rows and signs in physical units.
        if not len(J):put(b[None,:],[cap],clarabel.NonnegativeConeT(1));return
        W=np.zeros((2+len(J),dim));W[0]=W[1]=b;W[2:,:n]=2*J
        put(W,np.r_[1+cap,cap-1,np.zeros(len(J))],clarabel.SecondOrderConeT(2+len(J)))
    for B,idx in zip(tables,sets):
        idx=np.asarray(sorted(idx),int);M=Metric(B.initial[idx]);X=B.X[idx];loads=B.loads[idx]
        h,v,D,p2,f=M.price(X,loads,c);L,A,S=M.intrinsic(loads)
        for i in range(len(idx)):
            K=M.K[i];sca=B.scale[idx[i]]
            grad=D[i,1,1]*S[i,0,0]+D[i,0,0]*S[i,1,1]-2*D[i,0,1]*S[i,0,1]-2*K*(L[i]-v[i]@A[i])
            pos=[(S[i,0,0]+S[i,1,1])/2];neg=[(S[i,0,0]-S[i,1,1])/2,S[i,0,1]]
            if K: (pos if K>0 else neg).extend(np.sqrt(abs(K))*A[i])
            for sg,terms in ((1,pos),(-1,neg)):
                b=vector();b[:n]=-sg*grad/sca;b[n]=1.;square(-sg*f[i]/sca,b,np.array(terms)/np.sqrt(sca))
            # SOC: |(2v,2tau,2H-1)| <= 2H+1.
            b=np.zeros((5,dim));b[0,:n]=b[4,:n]=2*L[i];b[1:3,:n]=2*A[i];b[3,k0]=2.
            put(b,np.r_[2*h[i]+1,2*v[i],0,2*h[i]-1],clarabel.SecondOrderConeT(5))
            for sign in (-1.,1.):
                p=sign*r*D[i];V=np.zeros((3,dim));V[:,:n]=pk((sign*r*S[i]).transpose(2,0,1)).T;V[0,k0]=1.
                put(V,pk(p),clarabel.SecondOrderConeT(3))
            b=vector();b[k0]=1.;put(b[None,:],[-r-tolerance],clarabel.NonnegativeConeT(1));k0+=1
    for sg in (-1.,1.):
        V=sparse.hstack((sg*sparse.eye(n),sparse.csc_matrix((n,dim-n))))
        put(V,np.full(n,trust),clarabel.NonnegativeConeT(n))
    b=vector();b[n]=1.;put(b[None,:],[0.],clarabel.NonnegativeConeT(1))
    obj=vector();obj[n]=1.;opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=110
    prob=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.08),np.zeros(dim-n)],format='csc'),obj,sparse.vstack(rows,format='csc'),np.asarray(rhs),cones,opt)
    result=prob.solve()
    return np.array(result.x[:n]) if str(result.status) in ('Solved','AlmostSolved') else None
