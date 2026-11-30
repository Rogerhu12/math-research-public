"""Regular Cartesian evaluation of a finite closed-sphere Green family and its actual parent."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site,Repair
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source
from r940c_timelike_lifts_and_global_spatial_boosts_of_the_true_material_sphere import Body
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import sphere,basis,physical,Elliptic
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def longitude_rule(mer,k):
    length=mer.total+1.13;seam=mer.total/length
    cuts=np.unique(np.r_[0.,mer.ends*seam,1.]);cuts=np.pi*cuts
    z,w=leggauss(10);ts=[];wt=[]
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        t=(a+b+(b-a)*z)/2;ts.extend(t);wt.extend((b-a)*w*np.sin(t)/2)
    t=np.asarray(ts);x=t/(np.pi*seam);free=np.flatnonzero(x<1.);last=np.flatnonzero(x>=1.)
    names=np.empty(len(t),dtype=object);val=np.empty_like(t);der=np.empty_like(t)
    for nm,i,v,ds,_ in mer.split(x[free]):
        ii=free[i];names[ii]=nm;val[ii]=v;der[ii]=ds/(np.pi*seam)
    names[last]='upper-disk';val[last]=length*(1-t[last]/np.pi);der[last]=-length/np.pi
    phase=.319*2*np.pi/k
    rings=[(str(n),float(r),phase) for n,r in zip(names,val,strict=True)]
    p=phase+np.arange(k)*2*np.pi/k
    return rings,np.repeat(t,k),np.tile(p,len(t)),np.repeat(der,k),np.repeat(wt,k)*(2*np.pi/k)


def chart(mer,names,coords):
    r,p=coords.T;length=mer.total+1.13;c=np.pi*mer.total/length
    th=np.empty(len(r));dt=np.empty_like(th);dtt=np.empty_like(th)
    for k in np.unique(names):
        ix=names==k
        if k=='upper-disk':
            th[ix]=np.pi*(1-r[ix]/length);dt[ix]=-np.pi/length;dtt[ix]=0.
        else:
            v,ds,dd=mer.chart(k,r[ix]);th[ix]=v*c;dt[ix]=ds*c;dtt[ix]=dd*c
    poles=(r==0)&np.isin(names,['upper-disk','lower-flat'])
    return sphere(th,p,dt,dtt,poles)


def old_grid(w,k,n,phase,hot,base,latest):
    old=Repair(source(w,n,k,phase,hot),k,base['specifications'],base['origin'])
    b=Body(old,latest['previous_shoulder'],latest['centres'],latest['ell'],latest['origin'])
    for q in latest.get('layers',[]):b.append(q)
    return b


def trig(table,beta):
    # Real periodic interpolant, with an even Nyquist mode represented by its cosine.
    N=len(table);a=np.fft.rfft(table,axis=0)/N;k=np.arange(len(a))
    v=np.exp(1j*k*beta);v[1:]*=2
    if N%2==0:v[-1]=np.cos(beta*(N//2))
    return np.tensordot(v,a,axes=(0,0)).real


class BipolarPath:
    @measured('C_whole_sphere_true_radial_measure_at_two_physical_poles_and_the_full_returned_parent')
    def __init__(self,old,mer,k,A,degree):
        rings,theta,p,dt,wt=longitude_rule(mer,k)
        sel=[]
        for a in rings:
            j=site(old.names,old.material,a)
            first=j-j%k
            sel.extend(first+(j%k+np.arange(k))%k)
        ix=np.array(sel);g=old.metric[ix].copy();g[:,0,:]*=dt[:,None];g[:,:,0]*=dt[:,None]
        self.rule=Elliptic(theta,p,g,wt,degree);self.W=wt;self.phases=A;self.physical=[];self.parent_tangents=[]
        for j in range(0,k,k//A):
            m=old.shift(ix,-j);y=old.current(m,j);self.physical.append(y[:,0]);self.parent_tangents.append(np.stack((y[:,1]*dt[:,None],y[:,2]),axis=1))
        self.physical=np.stack(self.physical);self.parent_tangents=np.stack(self.parent_tangents)
    @measured('C_closed_material_bipolar_positions_at_every_recorded_phase_and_true_three_dimensional_frame')
    def fit(self,gain,slope,reg):
        p=self.physical;W=self.W/self.W.sum();cc=np.einsum('n,tni->ti',W,p)
        rr=np.linalg.norm(p-cc[:,None,:],axis=2);rad=rr[0]+gain*(rr-rr[0])
        rc=[];f=[];v=[];b=[];detail=[]
        for x in rad:
            r0,u0,v0,b0,report=self.rule.fit(x,slope,reg)
            rc.append(r0);f.append(u0);v.append(v0);b.append(b0);detail.append(report)
        xyz=physical(self.rule.sphere,self.rule.S,rc[0],f[0],v[0],b[0])[:,0]
        m=W@xyz;U,_,Vt=np.linalg.svd(((p[0]-cc[0])*W[:,None]).T@(xyz-m));O=U@Vt
        xyz_c=[]
        for i in range(len(rc)):
            h=physical(self.rule.sphere,self.rule.S,rc[i],f[i],v[i],b[i])[:,0]
            xyz_c.append(cc[i]-O@(W@h))
        return dict(radius=np.stack(rc),u=np.stack(f),v=np.stack(v),boost=np.stack(b),centre=np.stack(xyz_c),rotation=O),detail

    @measured('C_actual_closed_solid_volume_centroid_and_inertia_from_the_same_fitted_two_jets_at_every_time')
    def moments(self,profile,mix):
        raw=[];W=self.W/self.rule.s
        for j,old in enumerate(self.physical):
            Z=physical(self.rule.sphere,self.rule.S,*[profile[k][j] for k in ('radius','u','v','boost')])@profile['rotation'].T
            Z[:,0]+=profile['centre'][j];Y=old+mix*(Z[:,0]-old)
            T=self.parent_tangents[j]+mix*(Z[:,1:3]-self.parent_tangents[j])
            o=Y.mean(axis=0);Y=Y-o;normal=np.cross(T[:,0],T[:,1]);w=W*np.einsum('ni,ni->n',Y,normal)
            volume=w.sum()/3
            if not np.isfinite(volume) or abs(volume)<1e-8:
                raw.append(dict(j=j,oriented_volume=float(volume),unresolved=True));continue
            centroid=(w@Y)/(4*volume)
            second=(Y*w[:,None]).T@Y/(5*volume)-centroid[:,None]*centroid[None,:]
            raw.append(dict(j=j,oriented_volume=float(volume),absolute_volume=float(abs(volume)),centroid=centroid+o,
                            centred_volume_covariance_spectrum=np.linalg.eigvalsh(second)))
        return dict(physical_solid_integrals_on_one_material_quadrature=raw,strict_image_noncongruence=False)


class Candidate:
    @measured('C_complete_spatial_spherical_harmonic_two_jets_on_the_measured_material_rule')
    def __init__(self,old,mer,degree):
        self.old=old
        for k in ('angles','n','moving','orientation','names','material','metric','locate' ):
            if hasattr(old,k):setattr(self,k,getattr(old,k))
        self.sphere=chart(mer,old.names,old.material);self.S=basis(self.sphere,degree)[0]
        self.cache={}
    def set_profile(self,profile):
        self.profile=profile;self.cache.clear()
    def shift(self,idx,j):return self.old.shift(idx,j)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def parts(self,q):return float(q[0])
    def value(self,gain,idx,j,new):
        y=self.old.current(idx,j)
        if gain==0.:return y
        if j not in self.cache:
            a=2*np.pi*j/self.angles;s=self.profile
            rc,f,v,b,c=[trig(s[k],a) for k in ('radius','u','v','boost','centre')]
            z=physical(self.sphere,self.S,rc,f,v,b)@s['rotation'].T
            z[:,0]+=c;self.cache[j]=z
        z=self.cache[j][self.shift(idx,j)]
        return y+gain*(z-y)
