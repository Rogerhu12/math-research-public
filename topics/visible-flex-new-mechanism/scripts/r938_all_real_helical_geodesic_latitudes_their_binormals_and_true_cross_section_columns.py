"""Slice-by-slice Frenet vector residuals on the complete finite helical cylinder."""
import numpy as np
from r938_the_spinning_nonplanar_helical_shell_and_its_complete_cartesian_derivatives import MobileSections
from r938_spatial_spin_and_eighteen_cartesian_section_modes_on_the_helical_plateau import radial_modes
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import EDGE,L,R,prod,canonical,smooth,constant

def transverse_columns(material):
    modes=radial_modes(material)
    z=(material[:,:,1]+1j*material[:,:,2])/R
    z2=prod(z,z);z3=prod(z2,z)
    columns=[prod(modes[:,:,j],a) for j in range(6) for a in (z2.real,z2.imag,z3.real,z3.imag)]
    u,y,h=np.moveaxis(material,-1,0)
    for side in (-1,1):
        cap=smooth((side*u-constant(.29))/.091)
        columns.extend((cap,prod(cap,(u-constant(side*L/2))/R),prod(cap,y/R),prod(cap,h/R)))
    return np.stack(columns,axis=2)

class FrenetShell(MobileSections):
    def __init__(self,size,kind,hot,independent=False):
        warm=set(hot);allcirc=[]
        radial=np.linspace(-EDGE,EDGE,9 if independent else 7)
        for u in radial:
            phi=2*np.pi*(np.arange(22 if independent else 20)+(.39 if independent else .17))/(22 if independent else 20)
            labels=[canonical((u,R*np.cos(a),R*np.sin(a))) for a in phi]
            warm.update(labels);allcirc.append(labels)
        super().__init__(size,kind,warm,independent)
        self.spun_cart=self.parent_n;self.nvar+=32;self.parent_n+=32
        new=transverse_columns(self.material)
        self.b=np.concatenate((self.b[:,:,:-6],new,self.b[:,:,-6:]),axis=2)
        self.coefficient_bound+=9.
        # The same material functions enter every integrated close chord, including both derivative orders.
        for table in self.short.tables:table.B=np.concatenate((table.B,table.reduce(transverse_columns(table.raw))),axis=2)
        loc={tuple(self.labels[i]):j for j,i in enumerate(self.side)}
        self.ringrows=[np.array([loc[k] for k in v]) for v in allcirc]
        self.caprows=[np.flatnonzero(side*self.material[:,0,0]>=L/2) for side in (-1,1)]

    def sample(self,q,dummy,tau):
        row,pack=super().sample(q,dummy,tau)
        key=(self.phase,q[0].tobytes())
        if getattr(self,'frenet_key',None)==key:return self.frenet_pair
        row=dict(row)
        Y=pack[0][self.side]
        U=np.einsum('ni,nid->nd',self.ax,Y[:,1:3])
        P=np.einsum('ni,nid->nd',self.tr,Y[:,1:3])
        A=np.einsum('ni,nid->nd',self.PP,Y)
        cross=np.cross(P,A);den=np.linalg.norm(cross,axis=1)
        good=den>1.e-8/R
        B=np.divide(cross,den[:,None],out=np.zeros_like(cross),where=good[:,None])
        sign=np.where(np.einsum('ij,ij->i',B,U)>=0.,1.,-1.)
        defect=U-sign[:,None]*B
        norm=np.linalg.norm(defect,axis=1)
        active=np.flatnonzero(good)
        if not len(active):raise ArithmeticError('no resolved Frenet binormal on the entire cylinder')
        worst=active[np.argmax(norm[active])]
        self.geodata=(U,P,A,B,den,good,sign,defect)
        row['weighted_binormal_vector_debit']=[float(norm[worst]),self.label(self.side[worst]),defect[worst].tolist()]
        row['two_global_frenet_signs_maximum']=[float(np.linalg.norm(U[active]-s*B[active],axis=1).max()) for s in (1.,-1.)]
        row['positive_negative_and_unresolved_frenet_sites']=[int(np.sum(good&(sign>0))),int(np.sum(good&(sign<0))),int(np.sum(~good))]
        rings=[]
        for ids in self.ringrows:
            if np.all(good[ids]):
                mean=defect[ids].mean(axis=0)
                rings.append([float(np.linalg.norm(mean)),self.label(self.side[ids[0]]),mean.tolist(),int(np.sum(sign[ids]<0))])
        row['closed_ring_center_velocity_debit']=max(rings,key=lambda v:v[0]) if rings else None
        row['merit']+=.83*np.log1p(norm[worst])+.37*float(np.mean(norm[active]))
        caps=[]
        for ids in self.caprows:
            old=self.f[ids,0];new=pack[0][ids,0]
            A=old-old.mean(axis=0);Y0=new-new.mean(axis=0)
            U0,sv,Vt=np.linalg.svd(A.T@Y0)
            diag=np.ones(3);diag[-1]=np.linalg.det(U0@Vt)
            rot=(U0*diag)@Vt
            target=self.f[ids]@rot
            target[:,0]+=new.mean(axis=0)-old.mean(axis=0)@rot
            caps.append((ids,target,float(np.max(np.linalg.norm(target[:,0]-new,axis=1)))))
        self.cap_targets=caps
        row['two_free_cap_pose_position_errors']=[v[2] for v in caps]
        row['merit']+=.30*sum(min(2.,v[2]/R) for v in caps)
        if self.phase==1.:row['merit']+=34.*max(0.,.283-row['genuine_material_pair_lower'])
        self.frenet_key=key;self.frenet_pair=(row,pack)
        return self.frenet_pair
