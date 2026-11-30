"""A finite registered two-jet repair preserving the selected Cartesian position and its oriented normal."""
import numpy as np
from fractions import Fraction as Q
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,variable
from r938_postregistered_cartesian_fields_on_both_complete_bridges import Candidate as Parent,limits,SIX
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN,EXTENSION,RING_END


def choose_repair(target,mark,floor,max_stretch,K,tilt):
    Y=np.asarray(mark['raw_six'],float);_,T,C,X00,X01,X11=Y
    metric_time=Q.from_float(float(mark['material_time']))
    m,D=[(a.lo+a.hi)/(2*DEN) for a in target.bound(metric_time,metric_time)]
    A=np.column_stack((T/m,C/D));U,S,Vh=np.linalg.svd(A,full_matrices=False)
    if S[-1]<=0 or np.linalg.norm(np.cross(T,C))<=1.e-13:raise ArithmeticError('singular starting two-jet')
    s=np.clip(S,floor,max_stretch)
    A1=(U*s[None,:])@Vh;T1,C1=(A1*np.array([m,D])).T
    tang=np.column_stack((T,C));axis=C1/np.linalg.norm(C1)
    rotate=lambda x:np.cos(tilt)*x+np.sin(tilt)*np.cross(axis,x)+(1.-np.cos(tilt))*axis*(axis@x)
    T1=rotate(T1);new_tang=np.column_stack((T1,C1))
    n=np.cross(T,C);n/=np.linalg.norm(n)
    H=np.array([[X00,X01],[X01,X11]])
    old_ii=np.einsum('k,ijk->ij',n,H)
    g,frame=np.linalg.eigh(new_tang.T@new_tang)
    root=(frame*np.sqrt(g)[None,:])@frame.T
    inv=(frame/np.sqrt(g)[None,:])@frame.T
    k,V=np.linalg.eigh(inv@old_ii@inv)
    k1=np.clip(k,-K,K);II=root@((V*k1[None,:])@V.T)@root
    contravariant=np.linalg.lstsq(tang,H.reshape(4,3).T,rcond=None)[0]
    n1=rotate(n)
    new=(new_tang@contravariant).T.reshape(2,2,3)+II[:,:,None]*n1
    delta=np.stack((T1-T,C1-C,new[0,0]-X00,new[0,1]-X01,new[1,1]-X11))
    return delta,dict(original_normal=n.tolist(),desired_oriented_normal=n1.tolist(),tilt_about_new_angular_tangent=float(tilt),original_position=Y[0].tolist(),original_stretches=S.tolist(),
                      desired_stretches=s.tolist(),signed_old_II_in_new_metric=k.tolist(),
                      desired_principal_curvatures=k1.tolist(),target_radial_speed=m,target_radius=D)


def in_support(x,p,patch):
    return abs(x-patch['s'])<patch['hs'] and abs(2*np.sin((p-patch['p'])/2))<patch['hp']


def prepare(port,rows,width_s,width_p,sigma_floor,upper,K,limit,tilt):
    candidates=sorted((m for row in rows for m in row['curvatures'] if m['piece']==1),key=lambda m:-m['tau_abs_k'])
    patches=[]
    for m in candidates:
        t=m['material_time'];p=m['material_phi'];clock=port.clock.at(variable(float(t),(1,0,0)))
        s=float(clock.value);st=float(clock.at(1,0));stt=float(clock.at(2,0))
        l=r=None
        for j,origin in enumerate((EXTENSION,RING_END)):
            a,b=limits(j);a+=float(origin);b+=float(origin)
            if a<s<b:l,r=a,b;break
        if l is None:continue
        hs=min(width_s,.90*(s-l),.90*(r-s));hp=width_p
        if hs<=5.e-5:continue
        # Reject simultaneous targets with overlapping supports. The skipped actual
        # labels remain in the independent physical check and may be targeted separately.
        if any(abs(s-h['s'])<hs+h['hs'] and
               abs(np.arctan2(np.sin(p-h['p']),np.cos(p-h['p'])))<2*np.arcsin(hp/2)+2*np.arcsin(h['hp']/2)
               for h in patches):continue
        dv,record=choose_repair(port.world.law.law,m,sigma_floor,upper,K,tilt)
        ds=dv[0]/st
        coeff=np.stack((ds,dv[1],(dv[2]-stt*ds)/st**2,dv[3]/st,dv[4]))
        patches.append(dict(t=t,p=p,s=s,hs=hs,hp=hp,coeff=coeff.tolist(),target=record,
                            original_six=m['raw_six'],original_material_tag=m['native_address']))
        if len(patches)==limit:break
    return patches


def positive_fourth(x):
    power=x**4
    return Jet(coefficients={k:np.where(x.value>0,v,0.) for k,v in power.c.items()})


def patch_six(local,angle,rec,shape):
    x=local-rec['s'];sn,cs=(angle-rec['p']).sincos();w=positive_fourth(1-(x/rec['hs'])**2)
    w=w*positive_fourth(1-2*(1-cs)/rec['hp']**2)
    phi=sn
    monomials=(x,phi,.5*x*x,x*phi,.5*phi*phi)
    coeff=np.asarray(rec['coeff']);v=[]
    for i in range(3):v.append(w*sum((coef*g for coef,g in zip(coeff[:,i],monomials,strict=True)),Jet(0.)))
    return np.stack([np.stack([np.broadcast_to(g.at(k,j),shape) for g in v],axis=-1) for k,j in SIX])


class Candidate(Parent):
    def set_correction(self,c):
        super().set_correction(c)
        if hasattr(self,'jet_repairs'):self.set_patches(self.jet_repairs)

    def set_patches(self,records):
        self.jet_repairs=records;self.port_id=['R938-compact-postregistered-pose-and-two-jet-repairs',
                                            self.uncorrected_port_id,aid(self.c),records]

    def meridians(self,t,p,a,values,parameter=None,certification=None):
        base=super().meridians(t,p,a,values,parameter,certification)
        pieces=getattr(self,'jet_repairs',())
        if not pieces:return base
        s=self.clock.at(variable(np.asarray(t,float)[:,None],(1,0,0)));p=np.asarray(p,float)
        phi=variable(p[None,:],(0,1,0));six=base['six'].copy()
        for patch in pieces:
            ids=np.flatnonzero(abs(s.value[:,0]-patch['s'])<patch['hs'])
            if not len(ids):continue
            # Recompute complete radial jets at the selected t values, rather than
            # slicing just the clock values and losing its derivatives.
            si=self.clock.at(variable(np.asarray(t,float)[ids,None],(1,0,0)))
            six[:,ids]+=patch['alpha']*patch_six(si,phi,patch,(len(ids),len(p)))
        return dict(base,six=six)
