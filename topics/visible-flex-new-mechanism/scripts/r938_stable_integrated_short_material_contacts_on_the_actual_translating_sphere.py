"""Evaluate both orders of true translating-sphere contacts from the same spatial field on tiny material arcs."""
from fractions import Fraction
import numpy as np
from scipy.spatial import cKDTree
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
import r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere as original_sphere

def ray(label):
    axis,side,x,y=label
    q=np.empty(3);q[axis]=side;q[[j for j in range(3) if j!=axis]]=[x,y]
    return q

class StableContacts:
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
        self.tables=[Moments(edges,n) for n in (4,8)] if edges else []
        self.recent=None;self.last_summary={}

    def attach(self,companion):
        for obj in self.tables:obj.attach(companion)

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
                zero_integrated_tangent_average=int((rr==0).sum()),
                numerical_classification="integrated same-chart for distinct true materials; exact rational ray for chart aliases")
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
        self.last_summary['largest_alias_position_discrepancy']=max((float(np.linalg.norm(P[i]-P[j])) for i,j in self.same),default=0.)
        return sorted(pool,reverse=True)[:number],float(np.sqrt(D2)),diam,zeros
    def log_row(self,i,j,n,dual):
        ix,branch=self.index[i,j]
        tangent,fw,back,projections,rr,phase,_,_=self.recent
        vec=(fw if branch==1 else back)[ix]
        base=self.tables[-1].coeff
        normal_var=(dual[i]@vec)@self.mesh.b[i,1:3]
        return ((base[ix,branch]-normal_var)[:,None]*n[i]/projections[ix,branch-1]
                -2*base[ix,0,:,None]*tangent[ix]/rr[ix])

class Moments:
    def __init__(self,edges,order):
        nodes,w=np.polynomial.legendre.leggauss(order)
        self.s=np.concatenate([(j+(nodes+1.)/2)/4 for j in range(4)])
        self.weights=np.tile(w/8,4)
        self.k=len(self.s);self.count=len(edges)
        self.labels=[(ax,side,float(z[0]),float(z[1])) for _,_,ax,side,a,d,h in edges
                     for z in a+self.s[:,None]*d]
        self.e=np.array([row[-2]/row[-1] for row in edges])
        self.H=np.stack((self.e[:,0]**2,2*self.e[:,0]*self.e[:,1],self.e[:,1]**2),axis=1)
        self.compressed={}

    def attach(self,companion):
        self.companion=companion
        lookup={k:i for i,k in enumerate(companion.labels)}
        self.indices=np.asarray([lookup[k] for k in self.labels],dtype=np.int64)
        self.labels=[]

    def reduce(self,X):
        shape=X.shape[2:];Z=X.reshape(self.count,self.k,6,-1)
        v=np.einsum('pqaD,pa->pqD',Z[:,:,1:3],self.e)
        acc=np.einsum('pqaD,pa->pqD',Z[:,:,3:],self.H)
        out=np.stack((self.weights@v,(self.weights*(1-self.s))@acc,(self.weights*self.s)@acc),axis=1)
        return out.reshape((self.count,3)+shape)

    def moments(self,phase,seed,angles,coef):
        if phase not in self.compressed:
            self.companion.select(phase)
            # Contract a bounded number of scalar position columns at once.
            ix=self.indices
            full=self.companion.b
            lo=self.companion.splines.shape[2]
            hi=lo+20
            if not hasattr(self,'coeff'):
                terms=[self.reduce(full[ix,:,j:j+32]) for j in range(0,full.shape[2],32)]
                self.coeff=np.concatenate(terms,axis=2)
            # Only the twenty registered-clock columns change with phase.
            self.compressed[phase]=(self.reduce(self.companion.primitives[phase][ix]),
                                    self.reduce(full[ix,:,lo:hi]))
            self.dynamic=slice(lo,hi)
            current=(self.companion.strength,float(phase))
            self.companion.packets={current:self.companion.packets[current]}
        initial,time_columns=self.compressed[phase]
        self.coeff[:,:,self.dynamic]=time_columns
        Y=initial+self.coeff@coef
        return Y[:,0],Y[:,1],Y[:,2]

class StableRolling(FourMobile):
    def attach_contacts(self):
        self.short=StableContacts(self)

    def sample(self,q,dummy,tau):
        old=original_sphere.ball_table
        def whole(P,N,r,number):
            return self.short.table(P,N,r,number,q[0],self.phase,(),np.empty(0))
        try:
            original_sphere.ball_table=whole
            row,packet=super().sample(q,dummy,tau)
        finally:
            original_sphere.ball_table=old
        row=dict(row)
        row['integrated_translating_sphere_contacts']=dict(self.short.last_summary)
        return row,packet

def attach(meshes,centers,newcenters,peaks,strength,amplitude):
    union=set()
    for mesh in meshes:
        mesh.attach_contacts()
        for quad in mesh.short.tables:union.update(quad.labels)
    if not union:return 0
    companion=FourMobile(2,union,centers,newcenters,peaks,[],independent=False)
    companion.choose(strength);companion.choose_section(amplitude)
    if any(companion.nvar!=m.nvar for m in meshes):
        raise ArithmeticError('short-path spatial basis differs from its physical surface')
    for mesh in meshes:mesh.short.attach(companion)
    return len(union)
