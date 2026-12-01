"""Registered support and broad spatial controls on the same four-corner material sphere."""
import numpy as np
from fractions import Fraction
from r938_four_actual_round_corners_and_their_independent_relative_frames_on_the_long_turn import FramedCorners
from r938_true_spatial_directions_on_the_complete_rounded_strip import constant,prod,square,expjet
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import chart
from r938_two_rigid_parities_for_the_labelled_material_amplitude import kabsch,registered,matrix_lower

def full_chord_and_registration(initial,current,label):
    """Use all labelled pairs and convex mixtures of their weights with each registered support."""
    best=(-1.,0,0)
    for lo in range(0,len(initial),80):
        sl=slice(lo,lo+80)
        old=np.linalg.norm(initial[sl,None]-initial[None,:],axis=2)
        new=np.linalg.norm(current[sl,None]-current[None,:],axis=2)
        change=.5*abs(old-new)
        i,j=np.unravel_index(np.argmax(change),change.shape)
        if change[i,j]>best[0]:best=(float(change[i,j]),int(lo+i),int(j))
    half,i,j=best
    record=registered(initial,current,label,exact=True)
    for component in record['components']:
        original=np.asarray(component['support'],dtype=int)
        support=np.union1d(original,[i,j])
        wu=np.zeros(len(support))
        wu[np.searchsorted(support,original)]=component['weights']
        wp=np.zeros(len(support));wp[np.searchsorted(support,[i,j])]=.5
        chosen=None
        for mix in (.25,.5,.75,1.):
            w=(1.-mix)*wu+mix*wp
            nz=(w>0);ids=support[nz];weights=w[nz]
            _,_,res=kabsch(initial[ids],current[ids],weights,component['parity'])
            rms=float(np.sqrt(np.einsum('i,ij,ij->',weights,res,res)/weights.sum()))
            if rms>component['lower'] and (chosen is None or rms>chosen[0]):
                chosen=(rms,ids,weights,mix)
        if chosen is not None:
            rms,ids,w,mix=chosen
            k=max(0,int(np.floor(rms*1.e6))-1)
            supported=matrix_lower(initial[ids],current[ids],component['parity'],w,Fraction(k,10**6))
            if supported and k>=component['binary_lower_millionths']:
                component.update(lower=rms,support=ids.tolist(),weights=w.tolist(),
                    material_labels=[label(int(h)) for h in ids],binary_lower_millionths=k,
                    binary_psd_strict=True,chosen_pair_mixture=mix)
    record.update(lower=min(v['lower'] for v in record['components']),
        binary_lower_millionths=min(v['binary_lower_millionths'] for v in record['components']),
        largest_labelled_half_chord_change=[half,label(i),label(j)])
    return record

def support_centers(donor):
    """Both meshes, both Euclidean components and only labelled probability supports."""
    weights={}
    for group in ('selected','independent'):
        row=next(r for r in donor[group] if r['time']==1.)
        for component in row['both_parities']['components']:
            for label,weight in zip(component['material_labels'],component['weights'],strict=True):
                key=tuple(label)
                weights[key]=weights.get(key,0.)+float(weight)
    labels=sorted(weights,key=lambda key:(-weights[key],key))
    if not labels:
        raise ValueError('the returned material support is empty')
    pts=chart(labels)[:,0]
    centers=[];selected=[]
    for label,point in zip(labels,pts,strict=True):
        if all(np.linalg.norm((point-c)/[.19,.095,.10])>.48 for c in centers):
            centers.append(point);selected.append(label)
            if len(centers)==16:break
    return np.asarray(centers),selected

def supported_fields(M,centers):
    fields=[]
    for center in centers:
        u,y,h=[(M[:,:,j]-constant(center[j]))/width for j,width in enumerate((.22,.105,.11))]
        gaussian=expjet(-square(u)-square(y)-square(h))
        fields.extend((gaussian,prod(u,gaussian)))
    return np.stack(fields,axis=2)

class RegisteredStrong(FramedCorners):
    def __init__(self,size,hot,centers,independent=False):
        super().__init__(size,hot,independent)
        self.previous_fixed=self.fixed.shape[2]
        self.fixed=np.concatenate((self.fixed,supported_fields(self.material,centers)),axis=2)
        self.nvar=self.fixed.shape[2]+3
        self.paths.B=np.column_stack((self.paths.B,supported_fields(self.paths.M,centers)[:,1,:]))

    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        key=(self.phase,q[0].tobytes())
        if getattr(self,'registered_key',None)==key:
            return self.registered_value
        row=dict(row)
        Y=packet[0]
        pairs=[self.ids[:2],self.ids[2:4]]
        lengths=np.asarray([np.linalg.norm(Y[i,0]-Y[j,0]) for i,j in pairs])
        row['free_tip_and_quarter_spatial_chords']=lengths.tolist()
        row['analytic_exact_comparison_chords']=[.509,.344]
        # The analytic chord bounds guide proposals on the finite primitive. Every finite trial is observable.
        deficits=np.maximum(0.,np.array([.511,.346])-lengths)
        row['merit']+=16.*deficits.max()+5.*deficits.sum()
        self.registration_jets=[]
        if self.phase==1.:
            positions=packet[8]
            if len(positions)!=len(self.f):
                raise ValueError('registered pair clouds have different material sizes')
            record=full_chord_and_registration(self.f[:,0],positions,self.label)
            self.registered_endpoint=record
            for part in record['components']:
                ids=np.asarray(part['support'],dtype=np.int64)
                w=np.asarray(part['weights'],dtype=float);w/=w.sum()
                _,_,residual=kabsch(self.f[ids,0],positions[ids],w,part['parity'])
                rms=float(np.sqrt(np.einsum('n,nd,nd->',w,residual,residual)))
                derivative=np.einsum('n,nj,nd->jd',w,self.b[ids,0],residual)/max(rms,1.e-12)
                self.registration_jets.append((part['parity'],rms,derivative))
            lower=record['binary_lower_millionths']/1.e6
            row['registered_trial_lower']=lower
            row['strongest_half_chord_over_all_material_pairs']=record['largest_labelled_half_chord_change']
            row['finite_material_lower_all_witnesses']=max(row['genuine_material_pair_lower'],record['largest_labelled_half_chord_change'][0],record['lower'])
            row['binary_material_lower_millionths']=record['binary_lower_millionths']
            row['registered_trial_parity_lowers']=[item['binary_lower_millionths'] for item in record['components']]
            # Replace the donor's named two-chord penalty with the original all-rigid-motions comparison.
            row['merit']+=35.*(max(0.,.299-lower)-max(0.,.299-row['genuine_material_pair_lower']))
        self.registered_key=key;self.registered_value=(row,packet)
        return self.registered_value

    def parity(self,packet):
        if self.phase==1. and getattr(self,'registered_value',(None,None))[1] is packet:
            return self.registered_endpoint
        return super().parity(packet)

def endpoint_recovery(mesh,q,tau,trust):
    """Three physical goals and both fitted probability measures, all in the actual world basis."""
    row,packet=mesh.sample(q,1.,tau)
    Y=packet[0]
    J=[];rhs=[]
    for (i,j),want in zip((mesh.ids[:2],mesh.ids[2:4]),(.515,.350),strict=True):
        d=Y[j,0]-Y[i,0];ll=np.linalg.norm(d)
        if 0.<ll<want:
            J.append(((mesh.b[j,0]-mesh.b[i,0])[:,None]*(d/ll)).ravel())
            rhs.append(want-ll)
    if mesh.phase==1.:
        for parity,rms,derivative in mesh.registration_jets:
            J.append(derivative.ravel()*3.)
            rhs.append(3.*max(0.,.309-rms))
    if not J or not any(rhs):return None
    A=np.array(J);b=np.array(rhs)
    z=A.T@np.linalg.solve(A@A.T+.009*np.eye(len(J)),b)
    z=z.reshape(mesh.nvar,3)
    return z*min(1.,trust/max(np.linalg.norm(z,axis=1).max(),1.e-12))
