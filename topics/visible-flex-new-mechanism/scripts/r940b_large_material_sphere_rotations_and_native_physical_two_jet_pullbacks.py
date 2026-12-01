"""An explicit material sphere atlas covering every B11 patch, with large rotations and true pulled-back physical two-jets."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import (
    A,B,CAP,R,L,reference,radial_rule)
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import sphere
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

LENGTH=2*(A+CAP+R)+L
TUBE0=A+CAP+R
TUBE1=TUBE0+L
PARTS=('lower-flat','lower','tube','upper','upper-flat','upper-disk')
SECOND=((0,0),(0,1),(1,1))


def bend_s(t,rc):
    c0=CAP;c1=B-rc;span=A-rc+CAP+R
    k=30*(span-(c0+c1)/2)
    if min(c0,c1,k)<=0:raise ValueError('invalid positive angular chart at a true shoulder')
    u=t*(1-t)
    val=c0*t+(c1-c0)*t**3*(1.-.5*t)+k*t**3*(1./3.-.5*t+.2*t*t)
    rate=c0+(c1-c0)*t*t*(3.-2*t)+k*u*u
    accel=6*(c1-c0)*u+2*k*u*(1.-2*t)
    return val,rate,accel


def meridian(k,t):
    one=np.ones_like(t);zero=np.zeros_like(t)
    if k=='lower-flat':return t,one,zero
    if k=='tube':return TUBE1-t,-one,zero
    if k in ('upper-flat','upper-disk'):return LENGTH-t,-one,zero
    if k not in ('upper','lower'):raise ValueError('unregistered B11 material piece '+str(k))
    sign=-1 if k=='lower' else 1
    s,ds,dds=bend_s(t,.32 if sign<0 else 1.16)
    return (TUBE0 if sign<0 else TUBE1)+sign*s,sign*ds,sign*dds


def native_sphere(k,t,p,origin):
    if k in ('upper-flat','upper-disk'):
        # Complementary latitude keeps the Cartesian derivatives regular right up to the top pole.
        a=sphere(np.pi*t/LENGTH,p,np.full_like(t,np.pi/LENGTH),np.zeros_like(t),origin)
        a[:,:,2]*=-1.;return a
    s,ds,dds=meridian(k,t)
    return sphere(s*np.pi/LENGTH,p,ds*np.pi/LENGTH,dds*np.pi/LENGTH,origin)


def sphere_rows(names,t,p):
    result=np.empty((len(t),6,3))
    for k in np.unique(names):
        ix=np.flatnonzero(names==k)
        pole=(t[ix]==0.)&(k in ('lower-flat','upper-disk'))
        result[ix]=native_sphere(k,t[ix],p[ix],pole)
    return result


def split(s):
    cuts=np.array((.32,TUBE0,TUBE1,LENGTH-1.16,LENGTH-1.13))
    regions=np.searchsorted(cuts,s,side='right')
    for i,k in enumerate(PARTS):
        ix=np.flatnonzero(regions==i)
        if not len(ix):continue
        ss=s[ix]
        if k in ('lower','upper'):
            val=TUBE0-ss if k=='lower' else ss-TUBE1
            rc=.32 if k=='lower' else 1.16
            # The quintic map has strictly positive speed on the closed interval, including its two ends.
            lo=np.zeros_like(ss);hi=np.ones_like(ss)
            for _ in range(43):
                mid=.5*(lo+hi);left=bend_s(mid,rc)[0]<=val
                lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
            t=.5*(lo+hi);a,der,_=bend_s(t,rc)
            t=np.clip(t+(val-a)/der,0.,1.)
        elif k=='lower-flat':t=ss
        elif k=='tube':t=TUBE1-ss
        else:t=LENGTH-ss
        yield k,ix,t


def unfold(S,K):
    # The scaled frame avoids explicitly inverting the square of a near-pole angular length.
    T=K[:,1:3];scale=np.linalg.norm(T,axis=2)
    if not np.isfinite(scale).all() or np.any(scale<=0.):raise ArithmeticError('zero tangent in the native sphere atlas')
    E=T/scale[:,:,None];H=E@E.swapaxes(1,2)
    L=np.linalg.solve(H,E)/scale[:,:,None]
    J=S[:,1:3]@L.swapaxes(1,2)
    quad=np.empty((len(S),3,3))
    for k,(i,j) in enumerate(SECOND):
        a,b=J[:,i],J[:,j]
        quad[:,k]=np.column_stack((a[:,0]*b[:,0],a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,1]*b[:,1]))
    B=(S[:,3:]-quad@K[:,3:])@L.swapaxes(1,2)
    return J,quad,B


def compose(Y,J,quad,B):
    out=np.empty_like(Y);out[:,0]=Y[:,0];out[:,1:3]=J@Y[:,1:3]
    out[:,3:]=quad@Y[:,3:]+B@Y[:,1:3]
    return out


def exact_coefficients(path,t):
    z=path.model.clock(t);q,frame,dc=path.geometric(z);a=path.scale(z)
    coeff=a*(q@frame+path.model.lift@dc)
    if getattr(path,'wave',None) is not None:coeff+=path.wave_gain*path.wave.at(path.wave.C,z)
    return a*frame,coeff


class DeformedSurface:
    """Evaluate the saved physical F_t itself at new material positions, including coordinates on the marked disk."""
    def __init__(self,world,fields,data):
        self.world=world;self.fields=fields;self.data=data
    def native(self,k,t,p,frame,co):
        d=self.data;y=reference(self.world,k,t,p)
        if not np.any(co):return y@frame
        b=self.fields.basis(k,t,p);n=b[0].shape[1]
        c=scalar_columns(y,d['ambient_centres'],d['ambient_widths'],d['coordinate_origin'],float(d['scale']))
        return y@frame+np.stack([U@co[:n]+V@co[n:] for U,V in zip(b,c,strict=True)],axis=1)

    def regular_native(self,k,t,p,pole,frame,co):
        y=self.native(k,t,p,frame,co)
        if np.any(pole):
            i=np.flatnonzero(pole);v=self.native(k,t[i],p[i]+np.pi/2,frame,co)
            w=self.native(k,t[i],p[i]+np.pi/4,frame,co)
            y[i,2]=v[:,1];y[i,5]=v[:,3];y[i,4]=w[:,3]-.5*(y[i,3]+y[i,5])
        return y

    @measured('B11_actual_six_physical_derivatives_under_a_large_global_material_sphere_rotation')
    def pull(self,names,material,path,t,axis,angle):
        radius,p=material.T
        if angle==0.:
            frame,co=exact_coefficients(path,t);result=np.empty((len(material),6,3))
            for k in np.unique(names):
                ix=np.flatnonzero(names==k);r,azimuth=radius[ix],p[ix]
                pole=(r==0.)&(k in ('lower-flat','upper-disk'))
                result[ix]=self.regular_native(k,r,azimuth,pole,frame,co)
            return result,dict(position_and_two_jet_inverse_chart_errors=[0.,0.,0.],rotation_rate_parameter=0.)
        S=sphere_rows(names,radius,p)
        axis=np.asarray(axis,float);axis=axis/np.linalg.norm(axis)
        Q=Rotation.from_rotvec(np.asarray(axis)*angle).as_matrix()
        moved=S@Q.T;h=moved[:,0];rho=np.hypot(h[:,0],h[:,1])
        s=(LENGTH/np.pi)*np.arctan2(rho,h[:,2]);azimuth=np.arctan2(h[:,1],h[:,0])
        # Subtracting two nearby polar angles loses relative precision on the upper flat disk.
        top=(s>=LENGTH-1.16)
        top_r=(LENGTH/np.pi)*np.arctan2(rho,-h[:,2])
        frame,co=exact_coefficients(path,t)
        result=np.empty_like(S);err=[0.,0.,0.]
        for k,ix,r in split(s):
            if k in ('upper-flat','upper-disk'):r=np.where(top[ix],top_r[ix],r)
            pole=(rho[ix]==0.)&(k in ('lower-flat','upper-disk'))
            K=native_sphere(k,r,azimuth[ix],pole)
            Y=self.regular_native(k,r,azimuth[ix],pole,frame,co)
            J,quad,T=unfold(moved[ix],K)
            result[ix]=compose(Y,J,quad,T)
            replay=compose(K,J,quad,T)
            for n,sl in enumerate((slice(0,1),slice(1,3),slice(3,6))):
                err[n]=max(err[n],float(np.max(abs(replay[:,sl]-moved[ix,sl]))))
        if not np.isfinite(result).all() or not np.isfinite(err).all():raise ArithmeticError('non-finite material atlas replay')
        return result,dict(position_and_two_jet_inverse_chart_errors=err,rotation_rate_parameter=float(angle))

def native_labels(points):
    h=np.asarray(points,float)
    if not np.isfinite(h).all() or np.max(abs(np.linalg.norm(h,axis=1)-1.))>3.e-12:
        raise ValueError('material labels require unit sphere coordinates')
    r=np.hypot(h[:,0],h[:,1]);p=np.arctan2(h[:,1],h[:,0])
    arc=(LENGTH/np.pi)*np.arctan2(r,h[:,2]);cap_r=(LENGTH/np.pi)*np.arctan2(r,-h[:,2])
    names=np.empty(len(h),dtype='U12');native=np.empty((len(h),2))
    for k,ix,t in split(arc):
        names[ix]=k;native[ix,0]=cap_r[ix] if k in ('upper-flat','upper-disk') else t
    native[:,1]=p;return names,native


def sphere_positions(surface,points,path,t):
    names,coords=native_labels(points);M,c=exact_coefficients(path,t);out=np.empty((len(points),3))
    for k in np.unique(names):
        ix=np.flatnonzero(names==k);r,p=coords[ix].T
        out[ix]=surface.native(k,r,p,M,c)[:,0]
    return out


def equal_mass_bound(X,Y):
    x=X-X.mean(axis=0);y=Y-Y.mean(axis=0);n=len(X)
    c=(y.T@x)/n;s=float(np.sum(x*x+y*y)/n)
    U,sv,V=np.linalg.svd(c);sg=np.sign(np.linalg.det(U@V))
    return [float(np.sqrt(max(0.,s-2*(sv[0]+sv[1]+p*sg*sv[2])))) for p in (1,-1)]


@measured('B11_large_material_rotations_selected_by_true_congruent_spherical_label_sets_and_both_rigid_components')
def witnessed_material_rotations(surface,path):
    v=np.vstack((np.eye(3),-np.eye(3),
        np.array(np.meshgrid([-1.,1.],[-1.,1.],[-1.,1.])).reshape(3,-1).T/np.sqrt(3.)))
    # Use a fixed orientation of the constellation away from the geographic poles.
    # Native exact poles are still present in both original whole-body rules.
    v=v@Rotation.from_rotvec([.249,.287,-.143]).as_matrix().T
    rots=[np.eye(3)]
    for j in range(27):
        z=1-2*(j+.5)/27;p=2*np.pi*((j+.5)*.6180339887498949%1)
        n=np.array([np.sqrt(1-z*z)*np.cos(p),np.sqrt(1-z*z)*np.sin(p),z])
        u=np.cross(n,[0.,0.,1.]);u/=np.linalg.norm(u)
        O=np.column_stack((u,np.cross(n,u),n))
        rots.append(O@Rotation.from_rotvec(np.array([0.,0.,2*np.pi*(j*.414213562373095%1)])).as_matrix())
    rots=np.array(rots);cloud=v@rots.swapaxes(1,2)
    x=sphere_positions(surface,cloud.reshape(-1,3),path,0.).reshape(cloud.shape)
    y=sphere_positions(surface,cloud.reshape(-1,3),path,1.).reshape(cloud.shape)
    lengths=lambda xyz:np.linalg.norm(xyz[:,:,None,:]-xyz[:,None,:,:],axis=3)
    X=lengths(x);Y=lengths(y);pairs=[]
    for i in range(len(rots)):
        for j in range(len(rots)):
            if i==j:continue
            b=equal_mass_bound(x[i],y[j]);d=abs(Y[j]-X[i])/2
            ii,jj=np.unravel_index(np.argmax(d),d.shape)
            pairs.append((i,j,min(b),float(d[ii,jj]),int(ii),int(jj),b))
    selected=[];seen=[]
    for order in (lambda r:-r[2],lambda r:-r[3],lambda r:-max(r[2],r[3])):
        for i,j,lb,lc,a,b,mass in sorted(pairs,key=order):
            R0=rots[j]@rots[i].T
            if any(np.linalg.norm(R0-Q)<.6 for Q in seen):continue
            v=Rotation.from_matrix(R0).as_rotvec();angle=np.linalg.norm(v)
            if angle<.03:continue
            names,coords=native_labels(cloud[i])
            labels=[(str(k),float(r),float(p)) for k,(r,p) in zip(names,coords,strict=True)]
            selected.append(dict(axis=v/angle,angle=float(angle),equal_mass_both_parities=mass,
                signed_pair_indices=(a,b),half_absolute_actual_chord_difference=lc,
                source_material=labels,source_sphere=cloud[i],target_sphere=cloud[j],
                round_matching_error=float(np.max(abs(cloud[i]@R0.T-cloud[j])))))
            seen.append(R0);break
    return selected


def key(q):
    k,t,p=str(q[0]),float(q[1]),float(q[2])%(2*np.pi)
    if k in ('lower-flat','upper-disk') and t==0.:p=0.
    if k=='lower' and t==1.:k,t='lower-flat',.32
    elif k=='lower' and t==0.:k,t='tube',6.5
    elif k=='upper' and t==0.:k,t='tube',0.
    elif k=='upper' and t==1.:k,t='upper-flat',1.16
    elif k=='upper-flat' and t==1.13:k='upper-disk'
    return (k,t,p)


def gather(before,after,meta):
    mandatory=set();pairs=set();aliases=[]
    def pair(a,b,s):
        x=key(a);y=key(b);mandatory.update((x,y))
        if x==y:aliases.append(dict(source=a,target=b,sign=s,one_material_point=x))
        else:pairs.add((x,y,int(s)))
    for grid in before['retained_ordered_contact_labels']:
        for _,a,b,s in grid:pair(a,b,s)
    recs=[before['held_out'],after['held_out']]
    recs+=after.get('final',[]);recs+=[r for k,r in after.get('final_at_the_new_pooled_D',[])]
    for r in recs:
        mandatory.add(key(r['curvature_site'][1]));mandatory.add(key(r['point_metric_peak'][1]))
        v=r['ball_site'][1];pair(v['source'],v['target'],v['sign'])
    for _,p in meta['initial_D_witness']['sites']:mandatory.add(key(p))
    return sorted(mandatory),sorted(pairs),aliases


class Labels:
    def __init__(self,body,fields,rule,extra,pairs,witnesses,budget=None):
        n,k,offset=rule;p=2*np.pi*(np.arange(k)+offset)/k
        items=[]
        for name,ts in radial_rule(n):
            for t in ts:
                # Each physical pole needs one regular Cartesian chart and one probability label.
                pp=p[:1] if name in ('upper-disk','lower-flat') and t==0 else p
                items.extend((name,float(t),float(a)) for a in pp)
        if budget is not None:items=[items[i] for i in np.unique(np.linspace(0,len(items)-1,budget,dtype=int))]
        tags=list(dict.fromkeys([key(v) for v in items]+extra));self.n=len(tags);self.rule=rule
        self.names=np.array([u[0] for u in tags]);self.material=np.array([u[1:] for u in tags])
        self.moving=self.names!='upper-disk';self.orientation=np.where(np.isin(self.names,['upper','lower-flat']),-1.,1.)
        self.sphere=sphere_rows(self.names,*self.material.T)
        self.Y=np.empty((self.n,6,3));off=np.zeros((fields.count+4+len(body.data['ambient_widths']),3))
        for name in np.unique(self.names):
            ix=np.flatnonzero(self.names==name);t,p=self.material[ix].T
            pole=(t==0.)&(name in ('upper-disk','lower-flat'))
            self.Y[ix]=body.regular_native(name,t,p,pole,np.eye(3),off)
        T=self.Y[:,1:3];self.h=T@T.swapaxes(1,2)
        pos={v:i for i,v in enumerate(tags)};self.index=pos
        self.carry=[(pos[a],pos[b],s) for a,b,s in pairs]
        self.witnesses=[np.array([pos[key(v)] for v in w['source_material']],int) for w in witnesses]
        self.keep=np.unique(np.r_[np.linspace(0,self.n-1,min(635,self.n),dtype=int),[pos[v] for v in extra]]).astype(int)


def reading(g,y,D,time):
    E,K,_,_,N=spectra(y,g.h);e=np.max(abs(E),axis=1);c=.1*D*np.max(abs(K),axis=1)
    radii=np.linalg.svd(np.linalg.solve(np.linalg.cholesky(g.h),y[:,1:3]),compute_uv=False)
    slab=np.clip(radii,np.sqrt(1.-1.e-6),np.sqrt(1.+1.e-6))
    necessary=np.max(abs(radii-slab),axis=1);i_req=int(np.argmax(necessary))
    worst,ordered=geometry(g,y,D);old=max((float(2*.1*D*sg*g.orientation[i]*(N[i]@(y[j,0]-y[i,0]))
        -np.linalg.norm(y[j,0]-y[i,0])**2),label(g,i),label(g,j),sg) for i,j,sg in g.carry) if g.carry else None
    reg=registration(g.Y[g.keep,0],y[g.keep,0],14);imax=int(np.argmax(e));ic=int(np.argmax(c))
    groups=[];chords=[]
    for labels in g.witnesses:
        x,z=g.Y[labels,0],y[labels,0]
        groups.append(equal_mass_bound(x,z))
        d=.5*abs(np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)-np.linalg.norm(z[:,None,:]-z[None,:,:],axis=2))
        a,b=np.unravel_index(np.argmax(d),d.shape)
        chords.append(dict(lower=float(d[a,b]),source_labels=[label(g,int(labels[a])),label(g,int(labels[b]))]))
    for ia,ib in getattr(g,'large_pairs',[]):
        x=g.Y[[ia,ib],0];z=y[[ia,ib],0]
        length0=float(np.linalg.norm(x[0]-x[1]));length=float(np.linalg.norm(z[0]-z[1]))
        chords.append(dict(lower=.5*abs(length-length0),source_labels=[label(g,ia),label(g,ib)],
                           initial_length=length0,current_length=length))
    lo=max([reg['lower'],*[min(vals) for vals in groups],*[r['lower'] for r in chords]])
    return dict(time=time,eta=float(e[imax]),metric_label=label(g,imax),
        required_g_normalized_spatial_derivative_to_enter_target_band=float(necessary[i_req]),
        required_derivative_label=label(g,i_req),current_tangent_singular_values=radii[i_req],
        curvature=float(c[ic]),curvature_label=label(g,ic),
        ball=max(worst['defect'],old[0] if old is not None else -np.inf),free_ball=worst,all_eight_ordered_and_signed_contact_extrema=ordered,original_ordered_contact=old,
        material_lower=float(lo),targeted_equal_mass_lower_by_parity=groups,single_chord_certificates=chords,material_finite_upper=float(reg['finite_upper']),finite_upper_alignment_label_count=len(g.keep),total_true_rule_labels=g.n,
        material_by_parity=[(v['parity'],float(v['lower_squared']),float(v['upper_squared'])) for v in reg['components']])


def combined(rows,D):
    return dict(eta=max(r['eta'] for r in rows),curvature=max(r['curvature'] for r in rows),
                ball=max(r['ball'] for r in rows),material_lower_over_sampled_D=max(r['material_lower'] for r in rows)/D)


def merit(z,D):
    return z['eta']+3.*max(0.,z['curvature']-1.)+60.*max(0.,z['ball'])/D**2+2.*max(0.,.3-z['material_lower_over_sampled_D'])


def endpoint_shape(body,g,path,t,axis,turn):
    if t==0.:return g.Y,dict(position_and_two_jet_inverse_chart_errors=[0.,0.,0.])
    return body.pull(g.names,g.material,path,t,axis,turn*(t**3*(10.+t*(-15.+6.*t))))


