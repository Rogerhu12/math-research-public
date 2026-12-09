"""Marked harmonic differences and full physical loads on a periodic triangular grid."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

def transpose(a):
    return np.swapaxes(a,-1,-2)

def symmetric(a):
    return (a+transpose(a))*.5

class PeriodicMarkedGrid:
    def __init__(self,coords,marks):
        self.z=np.asarray(coords)
        x,y=[np.unique(self.z[:,k]) for k in range(2)]
        self.n,self.m=n,m=len(x),len(y)
        if n*m!=len(self.z) or max(abs(np.diff(np.r_[x,x[0]+1])*n-1).max(),abs(np.diff(np.r_[y,y[0]+1])*m-1).max())>1e-11:
            raise ValueError("a complete uniform shifted material grid is required")
        reg={tuple(p):k for k,p in enumerate(self.z)}
        ids=np.array([[reg[(a,b)] for b in y] for a in x])
        i,j=np.indices((n,m));i=i.ravel();j=j.ravel()
        p,q,r,s=ids[i,j],ids[(i+1)%n,j],ids[i,(j+1)%m],ids[(i+1)%n,(j+1)%m]
        self.face=np.concatenate((np.stack((p,q,r),axis=1),np.stack((s,r,q),axis=1)))
        self.grad=np.repeat(np.array([[[-n,-m],[n,0],[0,m]],[[n,m],[-n,0],[0,-m]]],float),n*m,axis=0)
        self.a=.5/(n*m)
        self.ii=np.repeat(self.face,3,axis=1).ravel()
        self.jj=np.tile(self.face,(1,3)).ravel()
        self.delta=np.zeros(n*m)
        self.markdiff=marks[0]-marks[1]
        for sign,pt in ((1,marks[0]),(-1,marks[1])):
            ij=(pt-np.array([x[0],y[0]]))*np.array([n,m])
            ia,ja=np.floor(ij).astype(int);u,v=ij-np.floor(ij)
            if u+v<=1:
                h=(ia%n)*m+(ja%m);bary=[1-u-v,u,v]
            else:
                h=n*m+(ia%n)*m+(ja%m);bary=[u+v-1,1-u,1-v]
            self.delta[self.face[h]]+=sign*np.array(bary)
        if abs(self.delta.sum())>1e-13:raise ArithmeticError("the two point loads have unequal mass")
    def solve(self,T,loads=True):
        G=T@transpose(T);J=np.sqrt(np.linalg.det(G));I=np.linalg.inv(G);C=J[:,None,None]*I
        Cf=C[self.face].mean(axis=1)
        A=sparse.coo_matrix(((self.a*self.grad@Cf@transpose(self.grad)).ravel(),(self.ii,self.jj)),
                  shape=(len(T),len(T))).tocsc()
        f=np.zeros((len(T),3));f[:,2]=self.delta
        np.add.at(f[:,:2],self.face,-self.a*self.grad@Cf)
        w=np.zeros_like(f);w[1:]=splu(A[1:,1:]).solve(f[1:])
        du=transpose(self.grad)@w[self.face,:2]+np.eye(2)
        H=self.a*np.sum(transpose(du)@Cf@du,axis=0)
        phase=self.markdiff+self.delta@w[:,:2]
        val=np.r_[phase,H[0,0],H[0,1],np.log(J.mean())]
        if not loads:return val,H
        psi=(transpose(self.grad)@w[self.face,2,None])[:,:,0]
        data=[]
        for k in range(4):
            if k<2:
                influence=-symmetric(psi[:,:,None]*du[:,None,:,k])
            else:
                influence=symmetric(du[:,:,0,None]*du[:,None,:,k-2])
            L=np.zeros_like(C)
            for f0 in range(3):np.add.at(L,self.face[:,f0],(self.a/3)*influence)
            LG=.5*np.einsum('pij,pij->p',L,C)[:,None,None]*I - J[:,None,None]*(I@L@I)
            data.append(2*LG@T)
        data.append((J/J.sum())[:,None,None]*(I@T))
        res=np.max(abs(A@w-f));invariance=np.max(abs((np.array(data[:4])*T).sum(axis=(1,2,3))))
        if res>2e-8 or invariance>1e-7:raise ArithmeticError(("period or scale-invariance residual",res,invariance))
        return val,H,np.array(data),float(res)
def world_gradient(T,d,dB):
    local=sum(np.einsum('pf,Kpc->Kfc',b,d[:,:,i],optimize=True) for i,b in enumerate(dB))
    affine=np.einsum('pic,Kpid->Kcd',T,d,optimize=True)
    return np.concatenate((local,affine),axis=1)
def circle_coordinates(x):
    return np.c_[np.cos(2*np.pi*x),np.sin(2*np.pi*x)]
def audit(W,z,t,primary_lookup,held_lookup,model_basis,out_name):
    marks=z[:2]
    reports=[];fields=[];curltests=[]
    rng=np.random.default_rng(93012)
    for k,lookup in enumerate((primary_lookup,held_lookup)):
        reg=PeriodicMarkedGrid(z[lookup],marks)
        B=model_basis(z[lookup])
        result=[];H=[];mat=[];fd=[];relabel=[]
        for it,w in enumerate(W):
            T=w[lookup,1:3]
            if k==0:
                a,h,d,res=reg.solve(T)
                mat.append(world_gradient(T,d,B))
                if it in (0,len(t)//2,len(t)-1):
                    v=.1*rng.uniform(-1,1,(len(B[0][0])+3,3))
                    dv=np.stack([b@v[:-3] for b in B],axis=1)+T@v[-3:]
                    large=[]
                    for step in (2e-5,7e-6):
                        plus=reg.solve(T+step*dv,False)[0];minus=reg.solve(T-step*dv,False)[0]
                        large.append(float(np.max(abs((plus-minus)/(2*step)-np.einsum('kfd,fd->k',mat[-1],v)))))
                    fd.append((it,res,large))
                    if min(large)>3e-6:raise ArithmeticError(("true physical landmark and Hodge derivative",it,large))
            elif it in (0,len(t)//2,len(t)-1):
                a,h,d,res=reg.solve(T)
            else:
                a,h=reg.solve(T,False)
            if it in (0,len(t)//2,len(t)-1):
                x=z[lookup,0,None]
                angle=2*np.pi*(x-marks[:,0][None])
                sn=np.sin(angle);cs=np.cos(angle)
                f=sn[:,0]*sn[:,1]/(4*np.pi)
                fx=.5*(cs[:,0]*sn[:,1]+sn[:,0]*cs[:,1])
                v=np.c_[f,.45*f]
                Dv=np.zeros((len(T),2,2));Dv[:,0]=np.c_[fx,.45*fx]
                second=np.stack((w[lookup,3],w[lookup,4],w[lookup,4],w[lookup,5]),axis=1).reshape(-1,2,2,3)
                dv=np.einsum('pb,pibd->pid',v,second)+Dv@T
                relabel.append([it,np.einsum('kpid,pid->k',d,dv).tolist()])
            result.append(a);H.append(h)
        f=np.array(result);fields.append(f)
        P=circle_coordinates(f[:,:2])
        dist=np.linalg.norm(P[None]-P[:,None],axis=-1)
        i,j=map(int,np.unravel_index(dist.argmax(),dist.shape))
        report=dict(grid=[reg.n,reg.m],largest_two_circle_displacement=float(dist[i,j]),phase_pair=[i,j],
                    phase_values=[t[i],t[j]],marked_lift_difference=f[[i,j],:2].tolist(),period_minmax=[f[:,2:4].min(0).tolist(),f[:,2:4].max(0).tolist()],
                    min_area=float(np.exp(f[:,4].min())),max_area=float(np.exp(f[:,4].max())),derivative_checks=fd,
                    endpoint_phase_vector_difference_mod_period=((f[-1,:2]-f[0,:2]+.5)%1-.5).tolist(),
                    residuals_on_a_smooth_tangential_relabel_fixing_the_two_landmarks=relabel,
                    determinant_energy_range=[float(np.linalg.det(H).min()),float(np.linalg.det(H).max())])
        reports.append(report)
        if k==0:
            np.savez_compressed(out_name+"-marked-loads.npz",phase=np.asarray(t),five_invariants=f,harmonic_energy=H,
                   step_columns=np.asarray(mat),marks=marks,primary_material=z[lookup],
                   derivative_outputs=np.array(["lift_x","lift_y","H00","H01","log_area"]))
    m=np.max(abs(fields[0]-fields[1]),axis=0)
    return dict(phase_banks=reports,maximum_two_grid_component_disagreement=m.tolist(),
        exact_requirement="one genuine isometric registration fixing both materials keeps their entire harmonic-coordinate difference mod the period lattice constant",
        numerical_scope="two separate triangular Galerkin grids and exact derivatives of their discrete physical functionals")
