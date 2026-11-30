"""Whole translated strip with selectable material circulation and freely corrected side walls and faces."""
import numpy as np
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import Sphere
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import (
    R,W,L,EDGE,RAMP,SIGMA,S,material_grid,registered,position,ideal_metric,tip_labels,
    longitudinal_inverse_direction,ring_sites,constant,compose,prod)

def square(x):return prod(x,x)

def exponential(x):
    v=np.exp(x[:,0]);return compose(x,v,v,v)

def forms(material):
    u,y,h=np.moveaxis(material,-1,0)
    mask=constant(np.ones(len(u)))
    for s,k,j in tip_labels():
        distance=square((u-constant(s))/.062)+square((y-constant(k))/.047)+square((h-constant(j))/.047)
        mask=prod(mask,constant(1.)-exponential(-distance))
    exponents=[]
    for s in (-.50,-.28,-.18,-.045,.09,.235,.36,.475):
        for k in (-.07,0.,.07):
            for j in (-.060,0.,.060):
                exponents.append(-.5*(square((u-constant(s))/.104)+square((y-constant(k))/.050)
                                     +square((h-constant(j))/.045)))
    for s in (-EDGE,-EDGE+.27,EDGE,EDGE+.27):
        for k in (-.073,.073):
            for j in (-.040,.040):
                exponents.append(-.5*(square((u-constant(s))/.047)+square((y-constant(k))/.035)
                                     +square((h-constant(j))/.048)))
    offset=constant(np.max(np.stack(exponents,axis=2)[:,0],axis=1))
    w=[exponential(x-offset) for x in exponents];total=sum(w)
    v=total[:,0];g=prod(mask,compose(total,1/v,-1/v**2,2/v**3))
    return mask,np.stack([prod(g,x) for x in w],axis=2)

class RollSphere(Sphere):
    def __init__(self,size,independent=False):
        self.labels,self.material,self.ids=material_grid(size,independent)
        self.s=np.arange(len(self.labels));self.w=[self.ids[0],self.ids[1],self.ids[2]]
        self.f=position(self.material,1.)
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        target=ideal_metric(self.material,1.);self.dh=self.material[:,1:3,2]
        deviation=np.linalg.eigvalsh(self.W@target@self.W.transpose(0,2,1))
        self.initial_difference=float(np.max(abs(deviation-1.)))
        self.mask,self.splines=forms(self.material);self.nvar=self.splines.shape[2]+20
        self.strength=1.;self.phase=None;self.cache=None;self.packets={}
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.rings=[(u,np.where(abs(self.material[:,0,0]-u)<2.e-14)[0]) for u in ring_sites(independent)]
        self.caps=abs(self.material[:,0,0])>=.5
        self.faces=(abs(self.material[:,0,1])<W)&(abs(self.material[:,0,0])<.5)
    def label(self,i):
        a,b,c,d=self.labels[int(i)];return [int(a),int(b),float(c),float(d)]
    def choose(self,c):
        self.strength=float(c);self.phase=None;self.cache=None
    def select(self,t):
        t=float(t);key=(self.strength,t)
        if t==self.phase:return
        if key not in self.packets:
            X,v,f,error=registered(self.material,t,self.strength)
            if t==0.:X=self.f.copy()
            raw=registered(self.material,t,0.)[0] if self.strength!=0. else X
            exact=registered(self.material,t,1.)[0] if self.strength!=1. else X
            dstrength=longitudinal_inverse_direction(self.material,v,f,self.strength)
            u,y,h=np.moveaxis(self.material,-1,0)
            # These are scalar spatial controls in all Cartesian components, including the transverse coordinate.
            delta=exact-raw
            left=exponential(-square((u-constant(-EDGE+.135))/.18))
            right=exponential(-square((u-constant(EDGE+.135))/.18))
            ev=[delta[:,:,0],delta[:,:,2],dstrength[:,:,0],dstrength[:,:,2]]
            multiplier=[constant(np.ones(len(u))),h/R,y/(W+R),left,right]
            columns=np.stack([prod(self.mask,prod(vv,pp)) for pp in multiplier for vv in ev],axis=2)
            self.packets[key]=(X,columns,error)
        X,dynamic,self.inverse_error=self.packets[key]
        self.b=np.concatenate((self.splines,dynamic),axis=2)
        self.primitives={t:X};self.phase=t;self.cache=None
    def ring_read(self,P,tau):
        rows=[]
        for u,ids in self.rings:
            d=P[ids,None,:]-P[None,ids,:]
            dis=np.einsum('ijk,ijk->ij',d,d)
            i,j=np.unravel_index(np.argmax(dis),dis.shape);i,j=int(ids[i]),int(ids[j])
            error=float(np.max(abs(self.material[ids,0,0]-u)))
            cap=2*(W+SIGMA)+np.pi*R-(np.pi-2)*tau+3.1*error
            rows.append((float(np.sqrt(dis.max())),cap,i,j,u,error))
        return rows
    def sample(self,q,dummy,tau):
        r,packet=super().sample(q,dummy,tau);r=dict(r);Y=packet[0]
        r.pop('preserved_tip_z',None);r.pop('marked_fixed_error',None);r.pop('D_gap_lower',None)
        i,j,k,l=self.ids;P=Y[:,0];P0=self.f[:,0]
        r['genuine_material_pair_lower']=float((np.linalg.norm(P[i]-P[j])-np.linalg.norm(P0[i]-P0[j]))/2)
        r['image_diameter_lower_from_preserved_points']=float((np.linalg.norm(P[k]-P[l])-.655)/2)
        r['moving_endcap_horizontal_difference']=float((P[j]-P[i])[0])
        r['largest_displacement_at_four_labels']=float(np.max(np.linalg.norm((self.b@q[0])[self.ids,0],axis=1)))
        r['initial_jet_to_analytic_relative_gram_error']=self.initial_difference
        r['inverse_two_jet_error']=self.inverse_error
        r['cap_and_face_max_gram']=[float(abs(packet[4][s]-1.).max()) for s in (self.caps,self.faces)]
        U,H=self.material[:,:,0],self.material[:,:,2]
        grad=self.W@H[:,1:3,None];grad=grad[:,:,0];norm=np.linalg.norm(grad,axis=1)
        active=norm>1.e-9
        orth=np.column_stack((-grad[active,1],grad[active,0]))/norm[active,None]
        direction=np.einsum('nij,ni->nj',self.W[active],orth)
        dY=np.einsum('ni,nij->nj',direction,Y[active,1:3])
        r['max_measured_constant_height_relative_metric_error']=float(np.max(abs(np.sum(dY*dY,axis=1)-1.)))
        dat=self.ring_read(P,tau);length,bound,i,j,u,error=max(dat,key=lambda z:z[0]-z[1])
        r['merit']+=.8*max(0.,length/bound-1.)
        r['transverse_diameter_necessary_for_exact_reference']=[float(length),float(bound),u,self.label(i),self.label(j),error]
        return r,packet
