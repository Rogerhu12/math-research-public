"""Phase-dependent Cartesian fields on the actual nineteen-step C sphere, including the formerly fixed disk."""
import numpy as np
from scipy import sparse
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import polar_origin,reference
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import rotation
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target,L,UPPER
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_true_phase_dependent_material_alignment_and_metric_spatial_directions import Model,vector
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('R940C19_identify_full_closed_target_and_actual_parent_two_jets_at_named_material_rings')
def source(w,n,k,off,hot):
    regs=[('tube',np.linspace(0,L,n)),('upper',np.unique(np.r_[np.linspace(0,1,n//2+1),.35,.4375,.45,.575,.60])),
          ('lower',np.linspace(0,1,n//2+1)),('lower-flat',np.linspace(0,.32,9)),
          ('upper-flat',np.linspace(1.13,UPPER,15)),('upper-disk',np.r_[0.,.012,.08,.15,.205,.265,.305,.55,.9,1.13])]
    rr=[(nm,vs,2*np.pi*off/k) for nm,vs in regs]
    rr.extend((nm,np.array([t]),p) for nm,t,p in hot)
    # Include the true shallow relief and the three marked upper regions.
    for x,y,r in ((.15,0.,.115),(0.,0.,.002),(.012,0.,.002),(0.,.012,.002)):
        for d in (-.5,.5):
            rr.append(('upper-disk',np.array([np.hypot(x+d*r,y)]),np.arctan2(y,x+d*r)))
    ys=[];gg=[];names=[];lab=[]
    for nm,v,phase in rr:
        t,p=np.meshgrid(v,phase+2*np.pi*np.arange(k)/k,indexing='ij');t=t.ravel();p=p.ravel()
        if nm=='upper-disk':
            Y=reference(w,nm,t,p).copy();
            # The upper C carrier is z=1.24, its B upper carrier is CAP+R.
            from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import CAP,R
            Y[:,0,2]+=1.24-(CAP+R)
        else:Y=w.six(nm,t,p).copy()
        pole=(t==0)&(nm in ('lower-flat','upper-disk'))
        polar_origin(Y,pole,k)
        if nm=='upper-disk':h=Y[:,1:3]@Y[:,1:3].swapaxes(1,2)
        else:
            raw=target(nm,t,p);h=np.zeros((len(t),2,2));h[:,0,0]=raw[:,0];h[:,1,1]=raw[:,1]
            if np.any(pole):h[pole]=np.eye(2)
        ys.append(Y);gg.append(h);names.extend([nm]*len(t));lab.extend(zip(t,p,strict=True))
    return np.concatenate(ys),np.concatenate(gg),np.array(names),np.array(lab)


def supports(Y,names,material,g):
    X=Y[:,0];j=np.argmax(np.linalg.norm(X-X.mean(axis=0),axis=1));ids=[j];d=np.linalg.norm(X-X[j],axis=1)
    for _ in range(30):
        j=int(d.argmax());ids.append(j);d=np.minimum(d,np.linalg.norm(X-X[j],axis=1))
    cen=[];radii=[];vec=[]
    for rad in (1.25,2.65):
        for j in ids:cen.append(X[j]);radii.append(rad);vec.append(np.zeros(3))
    E,K,V,_,N=spectra(Y,g);score=np.max(abs(K),axis=1);margin=np.max(abs(E),axis=1)
    for values in (score,margin):
        centres=[]
        for j in np.argsort(-values):
            if any(np.linalg.norm(X[j]-X[t])<.32 for t in centres):continue
            centres.append(j)
            which=np.argmax(abs(K[j]));e=V[j,:,which]@Y[j,1:3];e/=np.linalg.norm(e)
            for phase in np.arange(4)*np.pi/2 if names[j]!='upper-disk' else [0.]:
                Q=rotation(phase)
                for rad in (.32,.66):
                    cen.append(Q@X[j]);radii.append(rad);vec.append(Q@e)
            if len(centres)==5:break
    return np.array(cen),np.array(radii),np.array(vec),X.mean(axis=0)


def bump_basis(Y,data):
    centres,radii,vec,origin=data
    x=Y[:,0];d=x[:,None]-centres;ir=1/radii
    q=1-np.sum(d*d,axis=2)*ir**2;plus=np.maximum(q,0.)
    w=plus**4;dh=[];ddh=[]
    for i in (1,2):dh.append(-2*np.einsum('nkd,nd->nk',d,Y[:,i])*ir**2)
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        ddh.append(-2*(np.einsum('nkd,nd->nk',d,Y[:,k])+np.sum(Y[:,i]*Y[:,j],axis=1)[:,None])*ir**2)
    wd=[w]+[4*plus**3*s for s in dh]
    wd.extend(12*plus**2*dh[i]*dh[j]+4*plus**3*ddh[k] for i,j,k in ((0,0,0),(0,1,1),(1,1,2)))
    a=np.einsum('nkd,kd->nk',d,vec)*ir
    ad=[(Y[:,i]@vec.T)*ir for i in range(1,6)]
    mask=np.linalg.norm(vec,axis=1)>0
    b=np.where(mask,a*a,1.)
    bd=[b]+[2*a*ad[i] for i in range(2)]
    bd.extend(2*(ad[i]*ad[j]+a*ad[k]) for i,j,k in ((0,0,2),(0,1,3),(1,1,4)))
    out=[wd[0]*bd[0],wd[1]*bd[0]+wd[0]*bd[1],wd[2]*bd[0]+wd[0]*bd[2]]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out.append(wd[k]*bd[0]+wd[i]*bd[j]+wd[j]*bd[i]+wd[0]*bd[k])
    return [sparse.csr_matrix(np.column_stack((np.full(len(x),float(i==0)),
             ((Y[:,0]-origin) if i==0 else Y[:,i])/10,v))) for i,v in enumerate(out)]


class Grid:
    @measured('R940C19_initialize_complete_phase_grid_and_global_spatial_columns')
    def __init__(self,data,angles,bank):
        self.Y,self.metric,self.names,self.material=data
        self.angles=angles;self.n=len(self.Y);self.moving=self.names!='upper-disk'
        self.orientation=np.where(np.isin(self.names,['upper','lower-flat']),-1.,1.)
        self.bank=bank;self.count=4+len(bank[0]);self.cache={}

    def shift(self,ix,j):return ix//self.angles*self.angles+(ix%self.angles-j)%self.angles

    def target(self,ix,j,new):return self.metric[self.shift(ix,j)]

    def world(self,y,ix,j):return y

    @measured('R940C19_true_spatial_phase_and_all_six_ambient_basis_derivatives')
    def phase(self,j):
        if j not in self.cache:
            ix=np.arange(self.n);c=self.shift(ix,j);Y=self.Y[np.where(self.moving,ix,c)].copy()
            Y[self.moving]=Y[self.moving]@rotation(2*np.pi*j/self.angles).T
            self.cache[j]=(Y,bump_basis(Y,self.bank))
        return self.cache[j]

    def parts(self,co):return co.reshape(3,self.count,3)

    def actual(self,co,ix,j,new):return self.value(self.parts(co),ix,j,new)

    def value(self,fields,ix,j,new):
        y,B=self.phase(j);a=2*np.pi*j/self.angles
        c=fields[0]+np.sin(a)*fields[1]+(1-np.cos(a))*fields[2]
        return y[ix]+np.stack([b[ix]@c for b in B],axis=1)

    def ops(self,ix,j,new):
        y,B=self.phase(j);a=2*np.pi*j/self.angles
        return [sparse.hstack((b[ix],np.sin(a)*b[ix],(1-np.cos(a))*b[ix]),format='csr') for b in B],ix


class SpatialModel(Model):
    def position(self,ix,j,e):return vector(self.d.ops(ix,j,self.new)[0][0],e)

    def normal(self,i,j,e):
        ix=np.array([i]);y=self.d.value(self.parts,ix,j,self.new);T=y[:,1:3]
        n=self.d.orientation[i]*np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n)
        coef=np.linalg.solve((T@T.swapaxes(1,2))[0],T[0]@e)
        op,_=self.d.ops(ix,j,self.new)
        return vector(-coef[0]*op[1]-coef[1]*op[2],n)
