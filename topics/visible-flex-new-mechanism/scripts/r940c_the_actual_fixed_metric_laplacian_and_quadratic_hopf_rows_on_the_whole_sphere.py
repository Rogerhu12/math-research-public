"""Quadratic trace and strong tangential force of one physical C sphere in its fixed metric."""
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference as axis_reference
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import reference as disk_reference
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940c_one_normal_force_and_the_full_cartesian_poisson_potential import augmented_basis
from r940c_replay_the_bipolar_parent_and_integrate_each_actual_normal_force_time import Position
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def metric_reference(names,material):
    y=np.empty((len(names),6,3))
    def ref(name,t,p):
        return disk_reference(None,name,t,p) if name=='upper-disk' else axis_reference(name,t,p)
    for name in np.unique(names):
        ix=np.flatnonzero(names==name);t,p=material[ix].T
        u=ref(name,t,p)
        if name in ('upper-disk','lower-flat'):
            k=np.flatnonzero(t==0)
            if len(k):
                v=ref(name,t[k],p[k]+np.pi/2);v45=ref(name,t[k],p[k]+np.pi/4)
                u[k,2]=v[:,1];u[k,5]=v[:,3];u[k,4]=v45[:,3]-(u[k,3]+u[k,5])/2
        y[ix]=u
    return y


def connection(y,h):
    T=y[:,1:3];g=np.linalg.inv(h)
    g3=np.column_stack((g[:,0,0],2*g[:,0,1],g[:,1,1]))
    trace=np.einsum('nj,njd->nd',g3,y[:,3:]);drift=np.einsum('nij,njd,nd->ni',g,T,trace)
    return np.column_stack((np.zeros(len(h)),-drift,g3)),np.linalg.inv(np.linalg.cholesky(h))


@measured('R940C_both_true_target_and_whole_round_chart_strong_connections_with_the_same_Cartesian_reference')
def operators(names,material,metric,sphere):
    y=metric_reference(names,material);T=y[:,1:3]
    h=T@T.swapaxes(1,2);difference=float(np.max(abs(h-metric)/(1+abs(metric))))
    if difference>2.e-8:raise ArithmeticError('material reference disagrees with the registered metric: '+str(difference))
    lap,L=connection(y,metric)
    b=sphere[:,1:3]@sphere[:,1:3].swapaxes(1,2);blap,LB=connection(sphere,b)
    base=curvature_force(y,blap,LB)
    ell=np.linalg.eigvalsh(LB@metric@LB.swapaxes(1,2))[:,0]
    if not np.isfinite(ell).all() or np.min(ell)<=0:raise ArithmeticError('invalid registered background sphere metric')
    return lap,L,blap,LB,base,ell,difference


def curvature_force(y,full_lap,L,z=None):
    T=L@y[:,1:3];f=np.einsum('nj,njd->nd',full_lap,y)
    m=np.sum(T*T,axis=(1,2))/2-1;force=T@f[:,:,None]
    vals=np.column_stack((m,force[:,:,0]))
    if z is None:return vals
    dT=np.einsum('nij,njdk->nidk',L,z[:,1:3]);df=np.einsum('nj,njdk->ndk',full_lap,z)
    matrix=np.concatenate((np.einsum('nid,nidk->nk',T,dT)[:,None],
                  np.einsum('nid,ndk->nik',T,df)+np.einsum('nd,nidk->nik',f,dT)),axis=1)
    return vals,matrix


class ForceParent:
    def __init__(self,green,mer,degree,profile,gain):
        self.green=green;self.position=Position(green,mer,degree) if profile is not None else None
        if self.position is not None:self.position.set_profile(profile)
        elif gain!=0:raise ValueError('missing the accepted Cartesian Poisson positions')
        self.gain=gain
        for key in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,key,getattr(green,key))
    def shift(self,idx,j):return self.green.shift(idx,j)
    def target(self,idx,j,new):return self.green.target(idx,j,new)
    def current(self,idx,j):
        if self.position is None:return self.green.current(idx,j)
        return self.position.value(self.gain,idx,j,False)


def time_basis(j,count):
    t=2*np.pi*j/count
    return np.array([1.,np.sin(t),1.-np.cos(t),np.sin(2*t)])


class Strong:
    @measured('R940C_full_global_and_returned_local_scalar_loads_with_genuine_Cartesian_two_jets')
    def __init__(self,old,mer,anchors):
        self.old=old
        for key in ('angles','n','moving','orientation','names','material','metric'):
            setattr(self,key,getattr(old,key))
        sphere=chart(mer,self.names,self.material)
        (self.lap,self.L,self.blap,self.LB,self.btarget,self.ell,self.fixed_metric_difference)=operators(self.names,self.material,self.metric,sphere)
        self.anchors=anchors
        # The global low modes and the two true upper-shoulder bands retain the scalar force basis.
        Y=augmented_basis(mer,sphere,3)[:,:,1:];extra=[]
        for name,t,p,width in anchors:
            center=chart(mer,np.array([name]),np.array([[t,p]]))[0,0];z=sphere@center;z[:,0]-=1
            extra.append(chain(z/(width*width),np.exp,np.exp,np.exp))
        self.B=np.concatenate((Y,np.stack(extra,axis=-1)),axis=2) if extra else Y
        self.count=self.B.shape[2]*4*3;self.regional_count=self.B.shape[2]
    def shift(self,idx,j):return self.old.shift(idx,j)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def parts(self,q):return np.asarray(q).reshape(-1,4,3)
    def value(self,parts,idx,j,new):
        y=self.old.current(idx,j)
        if np.any(parts):
            y=y+self.B[self.shift(idx,j)]@np.einsum('ptd,t->pd',parts,time_basis(j,self.angles))
        return y
    def columns(self,idx,j):
        B=self.B[self.shift(idx,j)]
        return np.einsum('njp,de,t->njdpte',B,np.eye(3),time_basis(j,self.angles)).reshape(len(idx),6,3,self.count)
    def parts_on_chart(self,indices,background):
        if background:return self.blap[indices],self.LB[indices],self.btarget[indices]
        return self.lap[indices],self.L[indices],0.
    def read(self,idx,j,q,derivatives=False,background=False):
        i=self.shift(idx,j);y=self.value(self.parts(q),idx,j,False)
        z=self.columns(idx,j) if derivatives else None
        lap,L,base=self.parts_on_chart(i,background);r=curvature_force(y,lap,L,z)
        return (r[0]-base,r[1]) if derivatives else r-base


@measured('R940C_signed_central_differences_and_full_quadratic_remainder_of_the_actual_force')
def check(d,indices):
    v=np.sin(.31+np.arange(d.count)*1.143);v/=np.linalg.norm(v);q=np.zeros(d.count);ans=[]
    for j in (0,d.angles//4,d.angles//2):
        y=d.value(d.parts(q),indices,j,False);z=np.einsum('njdk,k->njd',d.columns(indices,j),v)
        i=d.shift(indices,j)
        for bg in (False,True):
            lap,L,base=d.parts_on_chart(i,bg)
            value,J=curvature_force(y,lap,L,d.columns(indices,j));value-=base
            remainder=curvature_force(z,lap,L);remainder[:,0]+=1.
            for h in (.0004,.0001):
                p=d.read(indices,j,q+h*v,background=bg);m=d.read(indices,j,q-h*v,background=bg)
                fd=(p-m)/(2*h);pred=np.einsum('nrk,k->nr',J,v)
                err=float(np.max(abs(fd-pred)/(1+abs(pred))))
                finite=float(np.max(abs(p-value-h*pred-h*h*remainder)/(1+abs(p))))
                ans.append(dict(j=j,h=h,round_background=bg,relative_FD=err,finite_quadratic_error=finite))
    return ans
