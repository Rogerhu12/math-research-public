"""Complete closed-sphere observations and bounded spatial directions on the rounded strip."""
import numpy as np
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import Sphere
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,W,R,EDGE,RAMP,SIGMA,START,material_grid,position,ideal_metric,tip_labels,S,constant,prod,compose)
from r938_a_closed_arclength_phase_on_the_complete_stadium_section import registered_material

def smooth(x):
    v=np.clip(x[:,0],0.,1.)
    return compose(x,S(v),30*v*v*(1.-v)**2,60*v*(1-v)*(1-2*v))

def expjet(x):
    v=np.exp(x[:,0]);return compose(x,v,v,v)

def square(x):return prod(x,x)

def columns(material):
    u,y,h=np.moveaxis(material,-1,0)
    def absjet(x):return x*np.where(x[:,0]>=0.,1.,-1.)[:,None]
    one=constant(np.ones(len(u)))
    # Keep genuine open patches on each straight upper tail, where their distinct normal lines are known.
    # At |y|>.018 the material phase also equals the identity.
    mask=one-prod(smooth((absjet(u)-constant(.315))/.046),smooth((h-constant(.065))/.025))
    for x,yy,hh in tip_labels():
        n=square((u-constant(x))/.042)+square((y-constant(yy))/.045)+square((h-constant(hh))/.045)
        mask=prod(mask,one-expjet(-n))
    centers=[]
    for x in (-.39,-EDGE+RAMP/2,-.18,0.,.18,EDGE-RAMP/2,.39):
        for yy in (-.095,0.,.095):
            for hh in (-.09,0.,.09):
                centers.append((x,yy,hh,.092,.067,.066))
    for x in (-EDGE+RAMP/2,EDGE-RAMP/2):
        for yy in (-.040,.040):
            for hh in (-.075,.075):centers.append((x,yy,hh,.039,.050,.049))
    # Positive partition on all of the material. The Euclidean displacement is bounded by the largest control.
    exponents=[]
    for x,yy,hh,sx,sy,sh in centers:
        exponents.append(-.5*(square((u-constant(x))/sx)+square((y-constant(yy))/sy)+square((h-constant(hh))/sh)))
    raw=np.stack(exponents,axis=2)
    shift=np.max(raw[:,0],axis=1)
    weights=np.stack([expjet(x-constant(shift)) for x in exponents],axis=2)
    total=weights.sum(axis=2);v=total[:,0];inv=compose(total,1/v,-1/v**2,2/v**3)
    return np.stack([prod(mask,prod(inv,weights[:,:,j])) for j in range(len(centers))],axis=2)

class StripSphere(Sphere):
    def __init__(self,size,kind,independent=False):
        self.kind=kind;self.labels,self.material,self.ids=material_grid(size,independent)
        self.a1=1. if kind=='direct_strong' else .10
        self.s=np.arange(len(self.labels))
        self.f=position(self.material,START)
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        ideal=ideal_metric(self.material,START)
        eig=np.linalg.eigvalsh(self.W@ideal@self.W.transpose(0,2,1))
        self.reference_discrepancy=float(abs(eig-1.).max())
        self.dh=self.material[:,1:3,2]
        self.b=columns(self.material);self.nvar=self.b.shape[-1]
        self.w=[*(self.ids[2:] if kind=='direct_strong' else self.ids[:2]),self.ids[0]]
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.primitives={0.:self.f};self.phase=None;self.cache=None
        self.compensation=None
        if kind=='registered_mild':
            z=registered_material(self.material,0.,self.a1)
            self.compensation=self.f-position(z,START)
        self.inside=np.where(abs(self.material[:,0,1])<.008)[0]

    def label(self,i):
        axis,side,x,y=self.labels[int(i)];return [int(axis),int(side),float(x),float(y)]

    def select(self,t):
        t=float(t)
        if self.phase==t:return
        if t not in self.primitives:
            bent=START+(self.a1-START)*S(t)
            if self.kind=='registered_mild':
                raw=registered_material(self.material,t,self.a1)
                F=position(raw,bent)+(1-S(t))*self.compensation
            else:F=position(self.material,bent)
            self.primitives[t]=F
        self.phase=t;self.cache=None

    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        row=dict(row);Y=packet[0];row.pop('marked_fixed_error',None)
        row.pop('preserved_tip_z',None);row.pop('D_gap_lower',None)
        chords=[]
        for i,j in ((self.ids[0],self.ids[1]),(self.ids[2],self.ids[3])):
            chords.append(float((np.linalg.norm(self.f[i,0]-self.f[j,0])-np.linalg.norm(Y[i,0]-Y[j,0]))/2))
        row['both_preserved_pairs']=chords
        row['genuine_material_pair_lower']=max(chords)
        row['initial_finite_jet_to_analytic_metric_error']=self.reference_discrepancy
        row['max_core_relative_metric']=float(abs(packet[4][self.inside]-1.).max())
        row['actual_displacement_max']=float(np.max(np.linalg.norm(Y[:,0]-self.primitives[self.phase][:,0],axis=1)))
        row['uniform_correction_norm_bound']=float(np.max(np.linalg.norm(q[0],axis=1)))
        row['retained_witness_displacement']=np.linalg.norm((self.b@q[0])[self.ids,0],axis=1).tolist()
        row['initial_clock_reconstruction_six_difference']=0. if self.compensation is None else float(abs(self.compensation).max())
        return row,packet
