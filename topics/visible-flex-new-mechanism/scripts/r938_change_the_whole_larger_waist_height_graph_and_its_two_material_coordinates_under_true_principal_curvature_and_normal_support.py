"""Change the physical log radius and both material coordinates on one complete registered height graph."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet

orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


def pull(a,x,u):
    v,s,h,ss,sh,hh=a
    _,xs,xu,xss,xsu,xuu=x
    _,us,uu,uss,usu,uuu=u
    if v.ndim==2:
        xs,xu,xss,xsu,xuu,us,uu,uss,usu,uuu=[k[:,None] for k in (xs,xu,xss,xsu,xuu,us,uu,uss,usu,uuu)]
    return np.stack((v,s*xs+h*us,s*xu+h*uu,ss*xs**2+2*sh*xs*us+hh*us**2+s*xss+h*uss,
        ss*xs*xu+sh*(xs*uu+xu*us)+hh*us*uu+s*xsu+h*usu,ss*xu**2+2*sh*xu*uu+hh*uu**2+s*xuu+h*uuu))


class Basis:
    def __init__(self,knots,modes,odd):
        t=np.r_[np.repeat(knots[0],5),knots,np.repeat(knots[-1],5)]
        self.B=BSpline(t,np.eye(len(t)-6)[:,3:-3],5)
        self.freq=2*np.arange(1 if odd else 0,modes+1)
        self.odd=odd;self.size=self.B.c.shape[1]*len(self.freq)
    def fields(self,s,p,coef=None,all_six=True):
        b=[self.B(s,nu=j) for j in range(3 if all_six else 2)]
        theta=p[:,None]*self.freq
        wave=np.sin if self.odd else np.cos
        f=[wave(theta+j*np.pi/2)*self.freq**j for j in range(3 if all_six else 2)]
        oo=orders if all_six else orders[:3]
        if coef is None:return np.stack([np.einsum('ni,nj->nij',b[i],f[j]).reshape(len(s),self.size) for i,j in oo])
        c=coef.reshape(b[0].shape[1],len(self.freq))
        return np.stack([np.einsum('ni,ni->n',b[i]@c,f[j]) for i,j in oo])
    def bound(self,c):
        a=np.pad(c.reshape(self.B.c.shape[1],len(self.freq)),((3,3),(0,0)))
        n=len(a);den=self.B.t[6:6+n-1]-self.B.t[1:n]
        return np.array([np.max(np.sum(abs(5*np.diff(a,axis=0)/den[:,None]),axis=1)),
                         np.max(np.sum(abs(a*self.freq),axis=1))])


class World:
    def __init__(self,parent,clock,knots,modes):
        self.parent=parent;self.clock=clock;self.L=parent.L
        self.B,self.Bx,self.Bu=[Basis(knots,m,odd) for m,odd in zip(modes,[False,False,True])]
        self.ns=self.B.size;self.nx=self.Bx.size;self.nu=self.Bu.size;self.size=self.ns+self.nx+self.nu
    def split(self,y):return y[:self.ns],y[self.ns:self.ns+self.nx],y[self.ns+self.nx:]
    def physical(self,s,p,y,columns=False):
        v,_,_=self.split(y);s=np.asarray(s);p=np.asarray(p)
        ta,ph=Jet(s,1.,0.),Jet(p,0.,1.);raw=self.parent.radial_graph(ta,ph)
        factor=Jet.array(self.B.fields(s,p,v)).exp()
        F=raw.copy()
        for i in range(2):F[:,:,i]=(Jet.array(raw[:,:,i])*factor).a
        if not columns:return F
        b=self.B.fields(s,p);horizontal=F.copy();horizontal[:,:,2]=0.
        a,x,u,xx,xu,uu=[q[:,None,:] for q in b]
        g,gs,gu,gss,gsu,guu=[q[:,:,None] for q in horizontal]
        return F,np.stack((a*g,a*gs+x*g,a*gu+u*g,a*gss+2*x*gs+xx*g,a*gsu+x*gu+u*gs+xu*g,a*guu+2*u*gu+uu*g))
    def material(self,x,u,y,columns=False):
        sh,ca,cb=self.split(y);qa=self.Bx.fields(x,u,ca);qb=self.Bu.fields(x,u,cb)
        qa[0]+=x;qa[1]+=1;qb[0]+=u;qb[2]+=1
        if qa[0].min()<-1e-12 or qa[0].max()>1+1e-12:raise ValueError('Material radius left its closed interval')
        # Use exact old material coordinate jets to pull the true physical world to the new labels.
        t,ph,_=self.parent.material_chart(Jet(qa[0],1,0),Jet(qb[0],0,1))
        Pa,Pb=pull(t.a,qa,qb),pull(ph.a,qa,qb)
        F=self.physical(t.a[0],ph.a[0],y);W=pull(F,Pa,Pb)
        jac=Pa[1]*Pb[2]-Pa[2]*Pb[1]
        if not columns:return W,jac
        source=pull(F,t.a,ph.a)
        bx=self.Bx.fields(x,u,all_six=False);bu=self.Bu.fields(x,u,all_six=False);b=self.B.fields(Pa[0],Pb[0],all_six=False)
        mats=[]
        for i in (1,2):
            dx=source[3]*qa[i,:,None]+source[4]*qb[i,:,None]
            du=source[4]*qa[i,:,None]+source[5]*qb[i,:,None]
            a=dx[:,:,None]*bx[0,:,None,:]+source[1,:,:,None]*bx[i,:,None,:]
            c=du[:,:,None]*bu[0,:,None,:]+source[2,:,:,None]*bu[i,:,None,:]
            f=W[i,:,:,None]*b[0,:,None,:]+W[0,:,:,None]*(Pa[i,:,None]*b[1]+Pb[i,:,None]*b[2])[:,None,:];f[:,2]=0.
            mats.append(np.concatenate([f,a,c],axis=2))
        return W,jac,np.stack(mats)
    def control_bound(self,y):
        _,a,b=self.split(y)
        return float(np.linalg.norm(np.array([self.Bx.bound(a),self.Bu.bound(b)]),2))


def eigensystem(W):
    X,T,U,A,B,C=W
    cross=np.cross(U,T);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
    D=np.stack((T,U),axis=1);I=D@D.transpose(0,2,1)
    b0,b1,b2=[-np.einsum('ij,ij->i',N,v) for v in (A,B,C)]
    II=np.stack((np.stack((b0,b1),axis=1),np.stack((b1,b2),axis=1)),axis=1)
    J=np.linalg.inv(np.linalg.cholesky(I));v,Q=np.linalg.eigh(J@II@J.transpose(0,2,1))
    ray=J.transpose(0,2,1)@Q
    return N,area,v,ray


def normal_columns(W,V,N,area):
    T,U=W[1:3];dt,du=[v.transpose(0,2,1) for v in V[1:3]]
    cr=np.cross(du,T[:,None])+np.cross(U[:,None],dt)
    return ((cr-np.einsum('nvi,ni->nv',cr,N)[:,:,None]*N[:,None])/area[:,None,None]).transpose(0,2,1)


def sites(val,x,p):
    # Retain a local extreme in every quarter-angle and radial band, plus the global worst.
    radial=np.clip((x*14).astype(int),0,13);angle=np.arccos(np.clip(abs(np.cos(p)),0,1))
    box=radial*9+np.clip((angle*9/(np.pi/2)).astype(int),0,8)
    order=np.argsort(val)[::-1];return order[np.sort(np.unique(box[order],return_index=True)[1])]


class Layout:
    def __init__(self,world,r,hard,physical,material):
        self.world=world;self.r=r;self.hard=hard
        self.s,self.ph=[q.ravel() for q in np.meshgrid(*physical,indexing='ij')]
        self.x,self.u=[q.ravel() for q in np.meshgrid(*material,indexing='ij')]
    def read(self,y):
        w=self.world;r=self.r;W=w.physical(self.s,self.ph,y);N,area,kap,ray=eigensystem(W)
        X=W[0];support=np.einsum('ij,ij->i',X,N);nr=np.linalg.norm(X,axis=1)
        Z,J=w.material(self.x,self.u,y);P=np.exp(w.clock(self.x));D=np.stack((Z[1]/w.L,Z[2]/P[:,None]),axis=1)
        G=D@D.transpose(0,2,1);eig,Q=np.linalg.eigh(G)
        src=np.vstack((X,self.hard[0]));nn=np.vstack((N,self.hard[1]));flip=np.array([1,1,-1])
        nbase=len(src);src=np.vstack((src,src*flip));nn=np.vstack((nn,nn*flip));tree=cKDTree(src);B=[];pairs=[]
        for sign in (-1,1):
            dst,idx=tree.query(src+sign*r*nn,k=7);d=src[idx]-src[:,None]
            lensq=np.einsum('nki,nki->nk',d,d);act=lensq>3e-14
            gap=r-np.where(act,dst,np.inf)
            pen=np.max(gap)
            row=(2*sign*r*np.einsum('nki,ni->nk',d,nn)-lensq)/np.maximum(lensq,.045**2)
            # At least one endpoint must be free for a pair to affect the physical variation.
            movable=(np.arange(len(src))%nbase<len(X))[:,None]|(idx%nbase<len(X))
            row[~(act&movable)]=-1e4
            j=np.argmax(row,axis=1);ind=np.arange(len(src));rr=row[ind,j]
            order=np.argsort(rr)[::-1];seen=set();chosen=[]
            for i in order:
                k=idx[i,j[i]];key=(int(i%nbase),int(k%nbase),bool((i<nbase)==(k<nbase)))
                if key in seen:continue
                seen.add(key);chosen.append((int(i),int(k),sign,float(rr[i])))
                if len(chosen)>=38:break
            B.append((float(pen),float(np.max(rr))));pairs.extend(chosen)
        j=int(np.argmax(abs(kap).max(axis=1)));m=int(np.argmax(abs(eig-1).max(axis=1)))
        report=dict(gram=float(abs(eig-1).max()),gram_rms=float(np.sqrt(np.mean((eig-1)**2))),gram_site=[self.x[m],self.u[m]],
            min_eigen=float(eig.min()),max_eigen=float(eig.max()),curvature=float(abs(kap).max()),shape_site=[self.s[j],self.ph[j]],
            shape_excess=float(r*abs(kap).max()-1),min_support=float(support.min()),max_norm=float(nr.max()),ordered_balls=B,
            minimum_material_jac=float(J.min()),added_chart_derivative=w.control_bound(y))
        return report,(W,N,area,kap,ray,support,nr,Z,Q,eig,src,nn,nbase,pairs)
    def rows(self,y,cache):
        W,N,area,kap,ray,support,nr,Z,Q,eig,src,nn,nbase,pairs=cache
        w=self.world;r=self.r;I=[];M=[]
        for j in range(2):
            for sign in (-1,1):
                I.extend(sites(sign*kap[:,j],self.s,self.ph));M.extend(sites(sign*(eig[:,j]-1),self.x,self.u))
        I.extend(sites(-support,self.s,self.ph));I.extend(sites(nr,self.s,self.ph))
        for i,k,_,_ in pairs:I.extend(v%nbase for v in (i,k) if v%nbase<len(N))
        I=np.unique(I);M=np.unique(M)
        F,V=w.physical(self.s[I],self.ph[I],y,True);dN=normal_columns(F,V,N[I],area[I]);out=[]
        def add(v,g,group):
            if g.shape[-1]<w.size:g=np.pad(g,((0,0),(0,w.size-g.shape[1])))
            out.append((v,g,group))
        for j in range(2):
            a,b=ray[I,:,j].T;v=a[:,None]*F[1]+b[:,None]*F[2]
            dv=a[:,None,None]*V[1]+b[:,None,None]*V[2]
            acc=a[:,None]**2*F[3]+2*(a*b)[:,None]*F[4]+b[:,None]**2*F[5]
            dacc=a[:,None,None]**2*V[3]+2*(a*b)[:,None,None]*V[4]+b[:,None,None]**2*V[5]
            dk=-np.einsum('nik,ni->nk',dN,acc)-np.einsum('ni,nik->nk',N[I],dacc)-2*kap[I,j,None]*np.einsum('ni,nik->nk',v,dv)
            for sign in (-1,1):add(sign*r*kap[I,j]-1,sign*r*dk,1)
        h=np.einsum('ni,nik->nk',F[0],dN)+np.einsum('ni,nik->nk',N[I],V[0])
        add((r-support[I])/r,-h/r,3)
        add(nr[I]/r-5,np.einsum('ni,nik->nk',F[0],V[0])/(r*nr[I,None]),3)
        def cols(i):
            j=i%nbase
            if j>=len(N):return np.zeros((3,w.ns)),np.zeros((3,w.ns))
            q=np.searchsorted(I,j);f=np.array([1,1,-1 if i>=nbase else 1])[:,None]
            return V[0,q]*f,dN[q]*f
        bg=[];bv=[]
        for i,j,sg,val in pairs:
            d=src[j]-src[i];den=max(d@d,.045**2);a,da=cols(i);b,_=cols(j);diff=b-a
            dl=2*d@diff
            bg.append((2*sg*r*(nn[i]@diff+d@da)-dl-val*dl*(d@d>.045**2))/den);bv.append(val)
        add(np.array(bv),np.stack(bg),2)
        field,_,C=w.material(self.x[M],self.u[M],y,True)
        p=np.exp(w.clock(self.x[M]));F0,F1=field[1]/w.L,field[2]/p[:,None]
        d0,d1=C[0]/w.L,C[1]/p[:,None,None]
        for k in range(2):
            a,b=Q[M,:,k].T
            z=a[:,None]*F0+b[:,None]*F1;v=a[:,None,None]*d0+b[:,None,None]*d1
            exact=2*np.einsum('ni,nik->nk',z,v)
            for sign in (-1,1):add(sign*(eig[M,k]-1),sign*exact,0)
        return out


def score(a,weights,r):
    components=np.array([a['gram'],max(0.,a['shape_excess']),max(0.,*(t[1] for t in a['ordered_balls'])),
        max(0.,a['max_norm']/r-5,1-a['min_support']/r)])
    return weights@components+.11*a['gram_rms']


def step(w,y,rows,weights,limits):
    A=[];rhs=[];n=w.size
    for v,g,j in rows:
        ext=np.zeros((len(v),4));ext[:,j]=-1
        A.append(np.column_stack((g,ext)));rhs.append(-v)
    bound=np.r_[np.full(w.ns,limits[0]),np.full(w.nx,limits[1]),np.full(w.nu,limits[2])]
    lp=linprog(np.r_[np.zeros(n),weights],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=list(zip(-bound,bound))+[(0,None)]*4,method='highs')
    if not lp.success:raise ValueError(lp.message)
    return lp.x[:n],dict(predicted=lp.x[n:],row_count=sum(len(v) for v,_,_ in rows),objective=lp.fun)
