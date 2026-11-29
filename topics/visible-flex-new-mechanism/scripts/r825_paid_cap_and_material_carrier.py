"""R825 true material data, fixed-angle predecessor transfer and pose-aligned initial surface."""
from fractions import Fraction as Q
import hashlib
import numpy as np
from r734_true_dyadic_tail import I,ZERO,profile,positive_power,monotone_trans
from r772_paid_true_ray import (StableRay,original_positive_rows,RATIOS,REFERENCE,BASE_LENGTH,
                                into_interval,radial_seams,slope_and_speed)
from r785_saved_bridge_rows import native_address
from r773_true_double_valley_height_space import mesh,fixed_rows,matter
from r785_actual_matched_pose_search import arrays
from r819_true_induced_metric_and_world_curl import combine,gram_jets
from r825_native_cartesian_caps_and_full_tail import cap_jets,whole_cap,homotopy_bounds,maximum,upper
from r825_complete_cartesian_material_surface import masked,smooth,target_metric


def token(*ar):
    h=hashlib.sha256()
    for x in ar:
        x=np.ascontiguousarray(x,dtype='<f8');h.update(repr(x.shape).encode());h.update(x.tobytes())
    return h.hexdigest()


def weights(v):
    a=np.asarray(v,float)
    return {j:tuple(a[i]) for i,j in enumerate((2,3))}


def center(z):return float((I(*z).lo+I(*z).hi)/2)


def rotation(axis,angle):
    x=np.zeros(3);x[axis]=1.;s=np.cross(x,np.eye(3)).T
    return np.eye(3)+np.sin(angle)*s+(1-np.cos(angle))*(s@s)


class Native:
    def __init__(self,book,source_dir,donor,old792):
        self.b=book;self.d=donor;self.truth,self.paid=original_positive_rows(source_dir)
        self.lines={};self.bound=old792['source']['real_ports']
        parent=old792['source']['original_501']
        self.eta=np.array(parent['fixed_material_parameters'][4:6])
        self.amps=np.array([[[center(parent['amplitudes'][str((s,j))]),0.] for j in (2,3)] for s in (-1,1)])
        self.labels={}
        for n,k in ((5,1),(6,2),(7,4)):
            for r in mesh(32,n,k):self.labels[float(r)]=r
        self.local={}

    def exact(self,r):return self.labels.get(float(r),Q.from_float(float(r)))

    def axial(self,s,x):
        """True signed integral, including all deeper dyadic cells. Constant plateaux integrate exactly."""
        q=into_interval
        def segment(n,a,b):
            key=f'r825_axial_s{s}_n{n}_{a}_{b}'
            def calc():
                L=BASE_LENGTH/2**n;li=q(L);delta=li/q(REFERENCE);pts=radial_seams(L)
                val=ZERO
                for i,(u,v) in enumerate(zip(pts,pts[1:])):
                    lo=max(a,u);hi=min(b,v)
                    if lo>=hi:continue
                    if i in (0,2,4,6):
                        power,constant={0:(4,I(1)/2),2:(5,I(1)/32),4:(3,I(8)),6:(4,I(1)/2)}[i]
                        val+=constant*li**(power+1)*(q(hi)**(power+1)-q(lo)**(power+1))/(power+1)
                    else:
                        for k in range(64):
                            p=lo+(hi-lo)*k/64;t=lo+(hi-lo)*(k+1)/64
                            box=I(q(p).lo,q(t).hi);d=li*box;H=profile(box,delta)
                            val+=li*q(t-p)*d**5/(32*positive_power(d**2/256,H))
                return val.bounds()
            return I(*self.b.once(key,calc))
        total=ZERO;length=BASE_LENGTH;n=0
        while x<=length/2:length/=2;n+=1
        t=x/length
        total+=segment(n,Q(1,2),t);n+=1;length/=2
        while n<13:
            total+=segment(n,Q(1,2),Q(1));n+=1;length/=2
        # W<=8d³ and the remaining true area <=2 L^4 at this side's actual radius.
        total+=I(0,(2*q(length)**4).hi)
        return (-s*q(RATIOS[s])*total).bounds()

    def at(self,s,r):
        rr=self.exact(r);ck=(s,rr)
        if ck in self.local:return self.local[ck]
        x=s*(REFERENCE-rr/RATIOS[s]);L=BASE_LENGTH
        if not 0<x<=L:raise ValueError('Requested actual native cap outside its positive physical interval.')
        while x<=L/2:L/=2
        def calc():
            wm,dwm=slope_and_speed(x/L,L,s);dwm/=into_interval(RATIOS[s])
            out=dict(radius=str(rr),slope=wm.bounds(),slope_prime=dwm.bounds(),z=self.axial(s,x),modes={},source={})
            for j in (2,3):
                label,key=native_address(s,j,rr)
                if self.d.has(key):
                    old=self.d.load(key)
                    if old['key']!=label:raise ValueError('Different material radius in the R773 original.')
                    values=old['value'][0];origin='R773:'+key
                else:
                    if (s,j) not in self.lines:self.lines[s,j]=StableRay(self.truth,self.paid,self.b.once,s,j)
                    record=self.lines[s,j].at(rr);values=record['f_0_1_2'];origin='R734:'+str(record['n'])
                    out.setdefault('new_truth',{})[str(j)]=record
                out['modes'][str(j)]=values;out['source'][str(j)]=origin
            return out
        rec=self.b.once(f'r825_signed_native_s{s}_r{rr}',calc)
        self.local[ck]=rec;return rec

    def cap(self,s,r,phi,v):
        z=self.at(s,r)
        return cap_jets(r,center(z['slope']),center(z['slope_prime']),center(z['z']),
                        {j:list(map(center,z['modes'][str(j)])) for j in (2,3)},weights(v),phi)['six']

    def target(self,r):
        w,wp=matter(fixed_rows([self.exact(t) for t in r]),self.eta)
        return 1+w*w,2*w*wp


def anchored(six,rot,shift):
    z=np.asarray(six)@rot.T
    z[0]+=shift
    return z


class MaterialBase:
    """Continuous analytic carrier. Floating native jets enclose/evaluate that carrier at exactly the stated radii.

    Previously exposed active geometry is copied as a full callable at all φ;
    only the overlap with the old ordinary domain may request a mother read.
    """
    def __init__(self,book,native,parent,theta,center0,spin,ordinary_ends,strict_stage=0,previous=None):
        self.b=book;self.native=native;self.parent=parent;self.theta=float(theta)
        self.C=np.asarray(center0,float);self.spin=float(spin);self.edges=tuple(ordinary_ends)
        self.previous=previous;self.strict=strict_stage;self.cache={}
        self.parentsig=('R809_original' if previous is None else token(previous.x,previous.r,previous.phi)+previous.base.parentsig)
        self.axis=rotation(1,self.theta);self.Qold=self.axis@rotation(2,self.spin)
        self.base_amp=native.amps if previous is None else previous.base.base_amp+previous.weights
        if previous is not None:
            self.C=previous.base.C+previous.center_delta;self.spin=0.;self.Qold=self.axis

    def native_basis(self,r,phi):
        key=token(r,phi)
        if key in self.cache:return self.cache[key]
        def compute():
            E,Ep=self.native.target(r);shape=(6,len(r),len(phi),3)
            out=dict(E=E,Ep=Ep,r=r,phi=phi);known=(r>=self.edges[0])&(r<=self.edges[1])
            old=np.zeros(shape)
            if np.any(known):
                source=self.parent.read(r[known],phi)
                old[:,known]=source['unscaled']
            out['original']=old;out['in_original_domain']=known
            for k,s in enumerate((-1,1)):
                dist=np.asarray([float(s*(REFERENCE-self.native.exact(v)/RATIOS[s])) for v in r])
                support=(dist>0)&(dist<=.8*float(BASE_LENGTH))
                out[f'indices{k}']=np.flatnonzero(support)
                selected=r[support];bs=np.zeros((5,6,len(selected),len(phi),3))
                for i,rad in enumerate(selected):
                    bs[0,:,i]=self.native.cap(s,rad,phi,np.zeros((2,2)))
                    for j in range(4):
                        coef=np.zeros(4);coef[j]=1.
                        bs[1+j,:,i]=self.native.cap(s,rad,phi,coef.reshape(2,2))-bs[0,:,i]
                out[f'basis{k}']=bs
            return out
        z=arrays(self.b,'r825_actual_carrier_'+str(self.strict)+'_'+self.parentsig+'_'+key,compute);self.cache[key]=z;return z

    def at(self,r,phi,c,amp,level):
        r=np.asarray(r,float);phi=np.asarray(phi,float);z=self.native_basis(r,phi);known=z['in_original_domain']
        f0=z['original'];e=z['E'];ep=z['Ep'];target=target_metric(r,e,ep,len(phi))
        if self.previous is not None:
            if level!=1.:raise ValueError('An expanded cap strip is already at the prescribed fixed target.')
            old=f0.copy()
            for k,s in enumerate((-1,1)):
                ids=z[f'indices{k}'];bs=z[f'basis{k}']
                native=bs[0]+np.einsum('q,qdrpc->drpc',self.base_amp[k].ravel(),bs[1:])
                if k==0:native=anchored(native,self.axis,self.C)
                new=~known[ids];old[:,ids[new]]=native[:,:,new]
            f0=old
        if np.any(~known) and self.previous is None:raise ValueError('Initial variable-metric band extends beyond the physical mother.')
        # Use the whole old proper motion only near the inner cap, tapering its displacement to the fixed exterior.
        gauged=self.axis@rotation(2,(1-level)*self.spin);turn=gauged@self.Qold.T
        mask=smooth(r,self.edges[0]+.02,self.edges[1]-.02,True)
        shift=self.C+c-turn@self.C
        delta=anchored(f0,turn-np.eye(3),shift)
        if (level==0. or self.spin==0.) and not np.any(c):delta[:]=0.
        predictor=f0+masked(delta,mask);collars=[]
        for k,s in enumerate((-1,1)):
            ids=z[f'indices{k}'];bs=z[f'basis{k}']
            if not len(ids):continue
            native=bs[0]+np.einsum('q,qdrpc->drpc',(self.base_amp[k]+amp[k]).ravel(),bs[1:])
            installed=anchored(native,gauged,self.C+c) if k==0 else native
            oldpose=anchored(native,self.Qold,self.C) if k==0 else native
            rho=float(RATIOS[s]);d=np.array([float(s*(REFERENCE-self.native.exact(v)/RATIOS[s])) for v in r[ids]])
            # Fixed first overlap stays available in the native positive interval; after expansion the
            # newly added controls act throughout the old cut seam. Their cap lift tapers at the NEW edge.
            end_dist=float(BASE_LENGTH)/(4*2**self.strict)
            left=end_dist;right=min(.76*float(BASE_LENGTH),1.9*end_dist)
            q=smooth(d,left,right,True);q[1]*=-s/rho;q[2]/=rho*rho
            w=np.zeros((3,len(r)));w[:,ids]=q
            dif=np.zeros_like(f0);dif[:,ids]=installed-predictor[:,ids]
            predictor+=level*masked(dif,w)
            dc=np.zeros_like(f0);dc[:,ids]=oldpose-f0[:,ids]
            collars.append((w[0],w[1],dc))
        design=target if level==1. else combine(gram_jets(f0),target,collars,level)[0]
        return predictor,design,e,ep

    def independent_cap_trace(self,r,phi,c,amp,level):
        """Actual traces of the two cap formulae, evaluated without the interior collar cutoff."""
        r=np.asarray(r,float)
        phi=np.asarray(phi,float)
        if len(r)!=2:raise ValueError('Both actual cuts are required.')
        z=self.native_basis(r,phi)
        required=[]
        new_pose=self.axis@rotation(2,(1-level)*self.spin)
        for k in range(2):
            ids=z['indices'+str(k)]
            where=np.flatnonzero(ids==k)
            if len(where)!=1:raise ValueError('The complete native carrier is missing at its cut.')
            basis=z['basis'+str(k)][:,:,where[0]]
            new=basis[0]+np.einsum('q,qdpc->dpc',(self.base_amp[k]+amp[k]).ravel(),basis[1:])
            if k==0:new=anchored(new,new_pose,self.C+c)
            if level==1.:
                required.append(new)
                continue
            if not z['in_original_domain'][k]:raise ValueError('No original material cap trace at an interpolated cut.')
            original=z['original'][:,k]
            if k==0:
                turn=new_pose@self.Qold.T
                original=anchored(original,turn,self.C+c-turn@self.C)
            required.append((1-level)*original+level*new)
        return np.stack(required,axis=1)
