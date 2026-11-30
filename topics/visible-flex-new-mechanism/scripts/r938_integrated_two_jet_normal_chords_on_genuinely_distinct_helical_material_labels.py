"""Directed short-chord integrals on a common helical material face, including both source jets."""
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart,field
from r938_all_cartesian_controls_and_the_helical_axial_shear import spatial_columns
from r938_two_whole_unit_sphere_rotations_and_their_real_closed_polynomial_primitive import radial_modes,prepared,apply

def ray(label):
    axis,side,x,y=label
    q=np.empty(3);q[axis]=side;q[[j for j in range(3) if j!=axis]]=[x,y]
    return q

class IntegratedContacts:
    def __init__(self,mesh):
        self.mesh=mesh;directions=np.array([ray(k) for k in mesh.labels]);edges=[]
        self.same=[];self.index={}
        unit=directions/np.linalg.norm(directions,axis=1)[:,None]
        for i,j in sorted(cKDTree(unit).query_pairs(2.e-5)):
            ax,sg,x,y=mesh.labels[i];others=[k for k in range(3) if k!=ax]
            a=np.array([x,y]);scale=sg*directions[j,ax]
            if scale<=0:continue
            # Convert through exact binary rational directions at a face transition.
            if mesh.labels[j][0]!=ax:
                end=[Fraction.from_float(float(directions[j,z]))/Fraction.from_float(float(scale)) for z in others]
                delta=np.array([float(z-Fraction.from_float(float(v))) for z,v in zip(end,a)])
            else:delta=directions[j,others]-a
            length=np.linalg.norm(delta)
            if length==0.:
                self.same.append((i,j));continue
            self.index[i,j]=(len(edges),1);self.index[j,i]=(len(edges),2)
            edges.append((i,j,ax,sg,a,delta,length))
        self.edges=edges
        self.starts=np.array([r[0] for r in edges],dtype=int)
        self.ends=np.array([r[1] for r in edges],dtype=int)
        self.by_source={}
        for (i,j),v in self.index.items():self.by_source.setdefault(i,[]).append((j,v))
        self.tables=[Quadrature(mesh,edges,n) for n in (4,8)] if edges else []
        self.recent=None;self.last_summary={}
    def table(self,P,N,tau,number,coef,phase,seed,angles):
        if self.edges:
            estimates=[q.moments(phase,seed,angles,coef) for q in self.tables]
            T,F,B=estimates[-1]
            rr=np.einsum('ij,ij->i',T,T)
            normal=np.stack((N[self.starts],N[self.ends]),axis=1)
            proj=np.stack(((N[self.starts]*F).sum(axis=1),(N[self.ends]*B).sum(axis=1)),axis=1)
            scores=np.divide(2*tau*abs(proj),rr[:,None],out=np.zeros_like(proj),where=rr[:,None]>0)
            signs=np.where(proj>=0.,1,-1)
            T0,F0,B0=estimates[0];rr0=(T0*T0).sum(axis=1)
            p0=np.stack(((normal[:,0]*F0).sum(axis=1),(normal[:,1]*B0).sum(axis=1)),axis=1)
            scores0=np.divide(2*tau*abs(p0),rr0[:,None],out=np.zeros_like(p0),where=rr0[:,None]>0)
            self.recent=(T,F,B,proj,rr,phase,seed,angles.copy())
            ix,rev=np.unravel_index(np.argmax(scores),scores.shape);i,j=self.starts[ix],self.ends[ix]
            if rev:i,j=j,i
            self.last_summary=dict(unordered_short_paths=len(rr),identical_rational_rays=len(self.same),
                integration='four panels, four and eight Gauss nodes on each; diagnostic quadrature difference',
                short_peak=[float(scores[ix,rev]),self.mesh.label(i),self.mesh.label(j),int(signs[ix,rev])],
                maximum_four_to_eight_difference=float(np.max(abs(scores-scores0))),
                zero_integrated_tangent_average=int((rr==0).sum()))
        else:self.last_summary=dict(unordered_short_paths=0,identical_rational_rays=len(self.same))
        pool=[];zeros=[];D2=0.;diam=(0,0);direct_peak=0.
        for lo in range(0,len(P),96):
            ids=np.arange(lo,min(len(P),lo+96));d=P[None,:,:]-P[ids,None,:]
            den=np.einsum('ijk,ijk->ij',d,d)
            uv=np.unravel_index(np.argmax(den),den.shape)
            if den[uv]>D2:D2=float(den[uv]);diam=(int(ids[uv[0]]),int(uv[1]))
            den[np.arange(len(ids)),ids]=np.inf
            num=np.einsum('ijk,ik->ij',d,N[ids])
            raw=np.divide(2*tau*abs(num),den,out=np.zeros_like(den),where=den>0)
            direct_peak=max(direct_peak,float(raw.max()))
            sg=np.where(num>=0.,1,-1)
            for i,j in self.same:
                if lo<=i<lo+len(ids):den[i-lo,j]=np.inf;raw[i-lo,j]=0.
                if lo<=j<lo+len(ids):den[j-lo,i]=np.inf;raw[j-lo,i]=0.
            for row,i in enumerate(ids):
                for j,(ix,k) in self.by_source.get(int(i),()):
                    raw[row,j]=scores[ix,k-1];sg[row,j]=signs[ix,k-1];den[row,j]=rr[ix]
            for i,j in np.argwhere(den==0):zeros.append((int(ids[i]),int(j)))
            n=min(number,raw.size);k=np.argpartition(raw.ravel(),-n)[-n:];ii,jj=np.unravel_index(k,raw.shape)
            pool.extend((float(raw[i,j]),int(ids[i]),int(j),int(sg[i,j])) for i,j in zip(ii,jj))
        self.last_summary['original_direct_difference_peak']=direct_peak
        return sorted(pool,reverse=True)[:number],float(np.sqrt(D2)),diam,zeros
    def row(self,i,j,n,dual,sourceD):
        index,branch=self.index[i,j];T,F,B,I,rr,phase,seed,angles=self.recent
        vec=(F if branch==1 else B)[index];v=T[index];den=rr[index];p=I[index,branch-1]
        tab=self.tables[-1]
        co=tab.B[index,branch]-((dual[i]@vec)@self.mesh.b[i,1:3,:self.mesh.parent_n])
        J=np.zeros((self.mesh.nvar,3))
        J[:self.mesh.parent_n]=co[:,None]*n[i]/p-2*tab.B[index,0,:,None]*v/den
        M=tab.angle_moments(phase,seed,angles)
        nterm=(dual[i]@vec)@np.einsum('ajd,d->aj',sourceD[i,1:3],n[i])
        small=(M[index,branch]@n[i]-nterm)/p-2*(M[index,0]@v)/den
        J[-4:]=small.reshape(4,3)
        return J

class Quadrature:
    def __init__(self,mesh,edges,order):
        nodes,weights=np.polynomial.legendre.leggauss(order)
        self.mesh=mesh
        self.s=np.concatenate([(j+(nodes+1.)/2)/4 for j in range(4)])
        self.weights=np.tile(weights/8,4);k=len(self.s)
        labels=[(ax,side,float(z[0]),float(z[1])) for i,j,ax,side,a,d,h in edges for z in a+self.s[:,None]*d]
        witness=[mesh.labels[i] for i in mesh.ids[2:]]
        raw=chart(witness+labels)
        self.raw=raw[2:];self.count=len(edges);self.k=k
        self.e=np.array([d/h for _,_,_,_,_,d,h in edges])
        self.H=np.stack((self.e[:,0]**2,2*self.e[:,0]*self.e[:,1],self.e[:,1]**2),axis=1)
        chunks=[]
        for start in range(0,len(self.raw),1500):
            block=np.concatenate((raw[:2],self.raw[start:start+1500]),axis=0)
            chunks.append(spatial_columns(block,[0,1])[0][2:])
        self.B=self.reduce(np.concatenate(chunks,axis=0))
        self.base={};self.angkey=None;self.ang=None
        self.active=np.flatnonzero(abs(self.raw[:,0,0])<.389)
        self.packet={};self.modes=radial_modes(self.raw[self.active]) if len(self.active) else None
    def reduce(self,X):
        shape=X.shape[2:];Z=X.reshape(self.count,self.k,6,-1)
        v=np.einsum('pqaD,pa->pqD',Z[:,:,1:3],self.e)
        acc=np.einsum('pqaD,pa->pqD',Z[:,:,3:],self.H)
        out=np.stack((self.weights@v,(self.weights*(1-self.s))@acc,(self.weights*self.s)@acc),axis=1)
        return out.reshape((self.count,3)+shape)
    def pack(self,phase,seed):
        key=(phase,tuple(seed),tuple(self.mesh.phases))
        if key not in self.packet:self.packet[key]=prepared(self.raw[self.active],*key)
        return self.packet[key]
    def moments(self,phase,seed,angles,coef):
        key=(phase,tuple(seed))
        if key not in self.base:
            base=np.concatenate([field(self.raw[a:a+1500],phase,seed) for a in range(0,len(self.raw),1500)])
            self.base[key]=self.reduce(base)
        m=self.base[key]+self.B@coef
        if len(self.active) and np.any(angles):
            ix,Y=apply(self.modes,self.pack(phase,seed),angles)
            delta=np.zeros((len(self.raw),6,3));delta[self.active[ix]]=Y
            m=m+self.reduce(delta)
        return m[:,0],m[:,1],m[:,2]
    def angle_moments(self,phase,seed,angles):
        key=(phase,tuple(seed),angles.tobytes())
        if self.angkey!=key:
            if len(self.active):
                v=apply(self.modes,self.pack(phase,seed),angles,True)
                # Derivatives are reduced one component at a time to bound peak allocation.
                out=[]
                for j in range(12):
                    delta=np.zeros((len(self.raw),6,3));delta[self.active]=v[:,:,j]
                    out.append(self.reduce(delta))
                self.ang=np.stack(out,axis=2)
            else:self.ang=np.zeros((self.count,3,12,3))
            self.angkey=key
        return self.ang
