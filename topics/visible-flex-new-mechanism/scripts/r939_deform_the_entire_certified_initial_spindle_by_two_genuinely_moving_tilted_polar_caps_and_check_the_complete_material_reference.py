"""A whole-time ambient deformation of the certified shared-jet spindle with moving registered poles."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx

import r939_recover_the_exactly_shared_initial_spindle_with_both_open_material_donors_and_its_full_free_orbit_two_jet as reference
import r939_release_both_true_polar_cap_poses_independently_and_price_the_remaining_fractional_native_advances_on_the_certified_initial_body as both
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap
v=both.v;I=v.I
SIG=np.array([1.,1.,-1.])


class Expanding(cap.Replacement):
    def lower_jacobian(self,h):
        if not self.h0<=h<=1.:raise ValueError('Expected increased spindle parameter')
        # cos(theta)+theta sin(theta)>=1 on |theta|<pi/2. The lower bound
        # of d_h(dz) is therefore -S(1-cos(vmax)), valid on all of space.
        return 1-35*self.S*(1-np.cos(self.vmax))*(h-self.h0)/(16*(self.hi-self.lo))


def rising(t):
    s=np.clip(t,0.,1.)
    return s**3*(10+s*(-15+6*s)),30*s*s*(1-s)**2,s**4*(2.5+s*(-3+s))+np.maximum(t-1,0.)


def increasing_gate(z,l,h,frac):
    span=h-l;t=(z.a[0]-l)/span
    a,da,ia=rising(t/frac)
    b,db,ib=rising((t-1+frac)/frac)
    val=np.clip(frac*(ia-ib)/(1-frac),0.,1.)
    val=np.where(t<=0,0.,np.where(t>=1,1.,val))
    return z.chain(val,(a-b)/(span*(1-frac)),(da-db)/(frac*span*span*(1-frac)))


def rotate_pair(x,y,angle):
    co,si=angle.cos(),angle.sin();return co*x-si*y,si*x+co*y


def fields(W):
    return dict(X=W[0],T=W[1:3].transpose(1,0,2),
                acc=W[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3),
                N=np.cross(W[2],W[1])/np.linalg.norm(np.cross(W[2],W[1]),axis=1)[:,None])


class Motion:
    def __init__(self,source,phase,pose):
        self.s=source;self.phase=phase;self.pose=np.asarray(pose)
        self.lo=.234;self.hi=.706;self.ramp=.022
        self.old=np.array([0.,0.,source.H]);self.delta=self.pose[:3]-self.old
        self.model=Expanding(source.S,source.h,source.cut,source.H,0.,[source.h,1.],[.234,.919],.002)
        self.min_det=1+min(0.,self.delta[2])/((1-self.ramp)*(self.hi-self.lo))
        if self.min_det<=0:raise ArithmeticError('The vertical rank-one shear is not globally injective')

    def apply(self,F,t):
        h=self.s.h+(1-self.s.h)*t
        if t==0:return cap.form(dict(X=F['X'],T=F['T'],acc=F['acc']),F)
        Y=self.model.bind(F).read(h)
        x,y,z=cap.coordinates(Y);z=z-self.s.H
        dist=x*x+y*y+z*z
        g=1-cap.gate(dist,.934**2,1.18**2)[0]
        x,y=rotate_pair(x,y,t*(self.pose[5]-self.phase)*g)
        # Extrinsic z-y-x convention, identical to the independent rigid fits.
        z,x=rotate_pair(z,x,t*self.pose[3]*g)
        y,z=rotate_pair(y,z,t*self.pose[4]*g)
        z=z+self.s.H;f=increasing_gate(z,self.lo,self.hi,self.ramp)
        return cap.form(cap.unpack(tuple(a+t*b*f for a,b in zip((x,y,z),self.delta))),F)

    def hard_bound(self):
        # Each interval covers all material radii up to the nonzero open
        # rim padding. The axis dot e_z is cos(theta_x)cos(theta_y).
        S=arb(self.s.S);q=arb(self.s.cut)+arb(.002);H=arb(self.s.H);h0=arb(self.s.h)
        L=arb(0);lo=None;cap_low=None
        for j in range(512):
            u=(arb(j)/512).union(arb(j+1)/512)
            h=h0+(1-h0)*u
            c=(u*arb(self.pose[3])).cos()*(u*arb(self.pose[4])).cos()
            # Use the horizontal axis components directly at t=0.
            a=u*arb(self.pose[3]);b=u*arb(self.pose[4])
            s=(a.sin()**2+(a.cos()*b.sin())**2).sqrt()
            d=S*h*(1-(q/h).cos())
            bottom=H-c*d-s*S*q
            low=H-d
            lo=bottom if lo is None else lo.min(bottom)
            cap_low=low if cap_low is None else cap_low.min(low)
        transform=1-arb(35)*S*(1-arb(float(self.model.vmax)).cos())*(1-h0)/(16*(arb(self.model.hi)-arb(self.model.lo)))
        shear=1+(arb(float(self.pose[2]))-H)/((1-arb(self.ramp))*(arb(self.hi)-arb(self.lo)))
        if not(lo>arb(self.hi) and cap_low>arb(self.model.hi) and transform>0 and shear>0 and S*q<arb(.934)):
            raise ArithmeticError('A true hard disk misses one of its open constant rigid cutoffs '+str(lo))
        return dict(cap_above_rigid_translation=float(v.ar.arbI(lo).l),cap_above_spindle_cut=float(v.ar.arbI(cap_low).l),
                    spindle_vertical_derivative=float(v.ar.arbI(transform).l),translation_vertical_derivative=float(v.ar.arbI(shear).l))


def bezier(values,d,axis):
    V=np.moveaxis(values.l,axis,0);T=np.moveaxis(values.h,axis,0)
    a=I(V,T);l,lp,lpp,r,rp,rpp=[a[i] for i in range(6)]
    seq=[l,l+d*lp/5,l+2*d*lp/5+d*d*lpp/20,r-2*d*rp/5+d*d*rpp/20,r-d*rp/5,r]
    return I(np.moveaxis(np.stack([x.l for x in seq]),0,axis),np.moveaxis(np.stack([x.h for x in seq]),0,axis))


def native_ceiling(wide,ring):
    # Tensor quintic Bernstein convex hull in z, directly from the true native endpoint jets.
    highest=-1e3
    du=v.ar.arbI(2*arb.pi()/wide.count)
    du=I(min(du.l,wide.du),max(du.h,wide.du))
    for i in range(ring+1):
        z=np.concatenate((wide.table[i,:,:,:,2],wide.table[i+1,:,:,:,2]),axis=1)
        z=np.concatenate((z,np.roll(z,-1,axis=0)),axis=2)
        q=bezier(I(z),I(wide.grid[i+1])-I(wide.grid[i]),1);q=bezier(q,du,2)
        highest=max(highest,float(q.h.max()))
    return highest


def contact(X,N,r):
    tree=cKDTree(X);out=[]
    for sign in (-1,1):
        d,j=tree.query(X+sign*r*N,k=3,workers=1);i=np.arange(len(X))
        pts=np.where(j!=i[:,None],d,np.inf)
        best=pts.min(axis=1);a=int(best.argmin());k=int(np.argmin(pts[a]))
        out.append(dict(sign=sign,gap=float(r-best[a]),pair=[a,int(j[a,k])]))
    return out


def run(args,cfg):
    tic=time.perf_counter();ctx.prec=160
    op=cfg['whole_tilted_body'];source=reference.Source(args,cfg)
    prev=json.loads((args.input/'pair_return'/cfg['pair_return']['field']['name']).read_bytes())
    can=prev['candidates'][op['candidate']];q=can['node'];phase=q*(2*np.pi/960)
    poses=np.asarray(can['pose']).reshape(2,6);motions=[Motion(source,phase,p) for p in poses]
    ceiling=native_ceiling(source.wide,source.ring)
    doc=dict(status='initial chart',node=q,poses=poses.tolist(),native_ceiling=ceiling,
             verified_full_time_hard_disks=[m.hard_bound() for m in motions],layouts=[])
    if not ceiling<.234:raise ArithmeticError('The preserved native waist and retained marked row enter the true cap cutoff')
    def save():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save()
    for idx,(nr,n,offset) in enumerate(op['layouts']):
        x,u,W=source.grid(nr,n,offset);nr=len(x)
        base=W.reshape(6,-1,3);R=fields(base);ref=cap.form(dict(X=R['X'],T=R['T'],acc=R['acc']),R)
        rec=dict(sites=len(R['X']),minimum_initial_material_jacobian=source.minimum_jac,frames=[])
        doc['layouts'].append(rec)
        def field(tag,**data):
            path=args.out/tag;np.savez_compressed(path,**data);return v.f.donor.digest(path)
        rec['source']=field(f'clean-reference-{idx}.npz',W=W,x=x,u=u)
        save()
        for step in op['scaled_time_numerators']:
            # q=170 was chosen so that the same exact native phase progression
            # can be read by a periodic permutation on both real angular nets.
            tau=step/op['scaled_time_denominator']
            kn=n*q*step/(960*op['scaled_time_denominator']);k=int(round(kn))
            if abs(kn-k)>1.e-12:raise ValueError('A stage fails to lie on the common native angular lattice')
            sampled=np.roll(W,-k,axis=2);F=fields(sampled.reshape(6,-1,3));parts=[m.apply(F,tau) for m in motions]
            X=np.concatenate([parts[0]['X'],parts[1]['X']*SIG]);N=np.concatenate([parts[0]['N'],parts[1]['N']*SIG])
            X0=np.concatenate([ref['X'],ref['X']*SIG]);clear=contact(X,N,.29628)
            vals=[np.linalg.eigvalsh(first_form(ref['I'],part['I'])) for part in parts]
            # The weighted rigid bound at free nodes is a numerical marked read;
            # the certified hard subset remains separately available.
            ss=np.arange(0,len(X),max(1,len(X)//1100));floor,_=both.rigid.rms_proposal(X0[ss],X[ss],180)
            a=np.linalg.norm(X,axis=1);far=X[np.argmax(a)];D=float(np.linalg.norm(X-far,axis=1).max())
            row=dict(progress=tau,material_eigen=[min(float(q.min()) for q in vals),max(float(q.max()) for q in vals)],
                     principal=[min(float(q['K'].min()) for q in parts),max(float(q['K'].max()) for q in parts)],
                     marked_rms_floor_numeric=float(np.sqrt(max(0,floor))),point_pair_diameter_floor=D,
                     maximum_origin_radius=float(a.max()),rolling=clear)
            rec['frames'].append(row);row['field']=field(f'actual-whole-tilted-{idx}-{step}.npz',
                 X=X,N=N,metrics=np.stack([z['I'] for z in parts]),curvatures=np.stack([z['K'] for z in parts]),x=x,u=u)
            save()
    doc['status']='complete';save()


def first_form(G,H):
    L=np.linalg.inv(np.linalg.cholesky(G));A=L@H@L.transpose(0,2,1)
    return (A+A.transpose(0,2,1))/2


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);run(args,json.loads(args.config.read_bytes()))
