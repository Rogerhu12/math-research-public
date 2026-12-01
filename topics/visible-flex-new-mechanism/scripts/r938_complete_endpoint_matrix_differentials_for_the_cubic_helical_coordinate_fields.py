"""Whole endpoint position coordinates supply independent Cartesian columns to every cubic control."""
from fractions import Fraction
from types import SimpleNamespace
import numpy as np
from r938_real_cubic_helical_position_corrections_on_the_material_and_on_short_integral_paths import Physical
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames,columns
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    cartesian,material_label,dot,norm)
from r938_directional_slabs_on_the_full_helical_image_and_strict_moving_material_pairs import EndProof


class AffineControls(Physical):
    def __init__(self,retained,old_changes,centers,radius,tau):
        m=retained.mesh
        self.mesh=m;self.nodes=retained.nodes;self.tau=tau
        self.old=retained.original.copy()
        self.old[:,retained.old_n:retained.old_n+retained.B.shape[2]]=old_changes
        self.old_n=m.parent_n
        FF=frames(centers);E=m.rotated+m.b@self.old[-1]
        self.end=E.copy()
        self.B=np.concatenate((m.f,E-m.f,columns(m.material,FF,radius)),axis=2)
        self.small=[]
        for table in m.short.tables:
            initial=table.start;endpoint=table.end+table.B@self.old[-1,:-6]
            b=table.base.reduce(columns(table.base.raw,FF,radius))
            self.small.append(np.concatenate((initial,endpoint-initial,b),axis=2))
        m.b=np.concatenate((m.b[:,:,:-6],self.B,m.b[:,:,-6:]),axis=2)
        for table,b in zip(m.short.tables,self.small,strict=True):table.B=np.concatenate((table.B,b),axis=2)
        m.parent_n+=self.B.shape[2];m.nvar=m.parent_n+6
        m.phase=m.cache=m.actual_key=m.derivative_key=m.registration_key=m.frenet_key=None
        self.adapter=SimpleNamespace(mesh=m,B=self.B,Bshort=self.small,radius_for_observation=tau)
        self.original=np.concatenate((self.old[:,:-6],np.zeros((len(self.old),self.B.shape[2],3)),self.old[:,-6:]),axis=1)

    def material_support(self,label,c):
        ids={tuple(l):i for i,l in enumerate(self.mesh.labels)}
        if any(tuple(l) not in ids for l in label):return None
        i,j=[ids[tuple(l)] for l in label]
        b=self.B[j,0]-self.B[i,0]
        chord=self.end[j,0]-self.end[i,0]+b@c
        initial=self.mesh.f[j,0]-self.mesh.f[i,0]
        ell=np.linalg.norm(chord);source=np.linalg.norm(initial)
        if ell==0:return None
        return .5*abs(source-ell),.5*np.sign(ell-source)*np.outer(b,chord/ell)


class MovingEnds(EndProof):
    def values(self,M):
        f,g=self.model.positions(M,self.old)
        b=f+[y-x for x,y in zip(f,g,strict=True)]+cartesian(M,self.frames,self.radius)
        return f,g,b

    def __init__(self,model,old,frames,radius,receipt):
        super().__init__(model,old,frames,radius,receipt)
        self.saved=receipt
        self.labels={}
        self.base_lower=Fraction(receipt['image_lower'])

    def exact_pair(self,labels,trial):
        keys=tuple(tuple(x) for x in labels)
        if keys not in self.labels:self.labels[keys]=[self.values(material_label(l)) for l in keys]
        pos=[]
        for f,e,b in self.labels[keys]:
            pos.append((f,[z+dot(b,trial[:,i]) for i,z in enumerate(e)]))
        d,D=[norm([x-y for x,y in zip(pos[0][j],pos[1][j],strict=True)]) for j in (0,1)]
        return max(Fraction(0),(Fraction(float(d.lo))-Fraction(float(D.hi)))/2,
                               (Fraction(float(D.lo))-Fraction(float(d.hi)))/2)

    def certificate(self,trial,labels):
        # The input has |u|<.5, |y|,|h|<=R. Every compact jet slot has
        # absolute value <=1 on its supporting radius and vanishes outside.
        # For the six complete position columns use the existing whole
        # diameters to bound diam(delta). Translation is immaterial.
        d1=self.d1
        for begin,budget in ((0,self.d0),(3,self.d0+self.d1)):
            # The operator norm is at most the entrywise sum, an exact rational.
            bound=sum(abs(Fraction(float(x))) for x in trial[begin:begin+3].flat)
            d1+=budget*bound
        # Constant coordinate at slot 6 cancels for every pair.
        d1+=2*sum(abs(Fraction(float(x))) for x in trial[7:].flat)
        mat,witness=max(((self.exact_pair(l,trial),l) for l in labels),key=lambda z:z[0])
        # Explicit outward movement of a single point is not implied by diam:
        # use the initial chord lower minus the new complete terminal diameter.
        image=max(Fraction(0),(self.l0-d1)/2)
        return dict(initial_diameter_upper=str(self.d0),terminal_diameter_upper=str(d1),
                    initial_diameter_lower=str(self.l0),registered_material_lower=str(mat),material_pair=witness,
                    image_lower=str(image),material_proved=10*mat>=3*self.d0,image_proved=image>0,
                    radius_097_suffices=self.d0<=Fraction(97,100))

def append_pair_rows(physical,shell,endpoint_controls,labels,goal,scale):
    # The ordered-ball epigraph also measures this endpoint support.
    # An active material deficit reaching its ceiling steers that same
    # minimax solve. Its exact own ratio is tested after the actual step.
    e=len(shell.nodes)-2
    if endpoint_controls.shape!=(shell.B.shape[2],3):
        raise ValueError('expected all endpoint coordinate-field coefficients')
    for pair in labels:
        val=shell.material_support(pair,endpoint_controls)
        if val is not None:
            score,J=val
            physical.append((2,scale*(1.+(goal-score)/goal),e,1.,-scale*J/goal))
