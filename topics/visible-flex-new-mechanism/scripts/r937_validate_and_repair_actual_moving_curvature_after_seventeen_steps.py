"""Pointwise directed moving-pair tests and spatial repair of the seventeen-step public R937 shape."""
import argparse,io,json
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,interval,wave
from r937_transport_all_twelve_accepted_steps_on_the_actual_spatial_cells import Controls,read_levels
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import SEVEN,BRANCH,checked,member
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import (
    Field,TAU2,ORDERS,bernstein_value,replay_curvature,replay_pair)
from r937_restore_the_seventeen_actual_cartesian_updates import actual,stages
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import FROZEN,LEFT,RIGHT
from r937_directed_two_open_collars_and_frozen_target import T,tensor_data,norm2,cross
from r937_repair_the_actual_bvp_contact_and_curvature import read_current
from r937_continue_real_contact_and_fold_with_time_eliminated import recover
from r937_entire_spatial_pairs_for_six_accepted_full_rotation_steps import six
from r937_terminal_strip_as_six_physical_boundary_values import EndCap
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense,correct
from r937_actual_fixed_target_and_whole_shell_principal_steps import target


class PointField(Controls):
    def __init__(self,st,fourier=None):
        super().__init__(st);self.harm=fourier

    @lru_cache(None)
    def radial_jet(self,t):
        if t<=self.x[0] or t>=self.x[-1]:return {}
        j=bisect_right(self.x,t)-1;h=self.x[j+1]-self.x[j];u=(t-self.x[j])/h
        A=self.bern[j];V=[4*(b-a)/h for a,b in zip(A[:-1],A[1:],strict=True)]
        W=[3*(b-a)/h for a,b in zip(V[:-1],V[1:],strict=True)]
        du=bernstein_value(V,u)/self.mass[-1];ddu=bernstein_value(W,u)/self.mass[-1]
        k=self.k;x=self.coord(t)
        @lru_cache(None)
        def basis(i,n,d):
            if d>n:return Q(0)
            if n==0:return Q(int(k[i]<=x<k[i+1]))
            z=Q(0)
            if k[i+n]>k[i]:
                z+=(n if d else x-k[i])*basis(i,n-1,max(0,d-1))/(k[i+n]-k[i])
            if k[i+n+1]>k[i+1]:
                z+=(-n if d else k[i+n+1]-x)*basis(i+1,n-1,max(0,d-1))/(k[i+n+1]-k[i+1])
            return z
        res={}
        for i in range(len(self.q)):
            if k[i+3]<=x<=k[i+7]:
                v,a,b=(basis(i+3,3,d) for d in range(3))
                res[i]=(v,a*du,b*du*du+a*ddu)
        return res

    @lru_cache(None)
    def angle_jet(self,p):
        if self.harm is not None:
            vals={}
            for i,j in enumerate(self.harm):
                if j==0:vals[i]=(interval(1),interval(0),interval(0))
                else:
                    c,s=wave(p,p,abs(j));f,d=(s,-j*c) if j<0 else (c,-j*s)
                    vals[i]=(f,d,-j*j*f)
            return vals
        v,d=self.azimuth(p);vals={}
        for j in range(self.n):
            a=abs((p*self.n-j+Q(self.n,2))%self.n-Q(self.n,2))
            if a>=2:continue
            dd=(-2+3*a if a<=1 else 2-a)*self.n**2
            vals[j]=(interval(v[j]),interval(d[j])/(2*PI),interval(dd)/(4*PI.sq()))
        return vals

    def add(self,y,t,p):
        if t<=self.x[0] or t>=self.x[-1]:return
        rad=self.radial_jet(t);ang=self.angle_jet(p)
        for n,(i,j) in enumerate(ORDERS):
            for d in range(3):
                y[n][d]+=sum((ang[h][j]*sum((rr[i]*self.q[k][h][d] for k,rr in rad.items()),Q(0))
                               for h in ang),interval(0))


def seven_fields(path):
    result=[]
    with checked(path,SEVEN) as z:
        with np.load(io.BytesIO(member(z,BRANCH+'/final-swept-physical.npz')),allow_pickle=False) as f:
            q=f['q'].copy();modes=tuple(map(int,f['angular_modes']))
        start=0
        with np.load(io.BytesIO(member(z,'physical-clocks.npz')),allow_pickle=False) as s:
            for i in (3,1,2):
                k=s['knots_'+str(i)];n=len(k)-10;count=n*len(modes)
                data=dict(q=q[start:start+count],nodes=s['nodes_'+str(i)],knots=k,
                    speed_hermite=s['positive_speed_poly_'+str(i)],angular_count=len(modes))
                result.append(PointField(data,modes));start+=count
        if start!=len(q):raise ValueError('uncovered angular controls')
    return result


class Seventeen:
    def __init__(self,a):
        st,_=read_current(a.original);_,kn,mo,_,_=recover(a.accepted_contact);extra,_=six(a.six,kn,mo)
        self.base=Field(st,extra,kn,mo);self.end=self.base.end
        self.registered,self.receipt=actual(a,self.end)
        self.splines=seven_fields(a.arclength)+[PointField(z) for z,_ in read_levels(a.twelve)+stages(a.seventeen)]

    @lru_cache(maxsize=128)
    def directed(self,t,p):
        # The older canonical six-jet is cached, so fresh coordinates are essential.
        y=[list(row) for row in self.base.directed(t,p)]
        for f in self.splines:f.add(y,t,p)
        return y

    def survey(self,orders,na):
        labels,*_=self.base.survey(orders,na);Y=np.concatenate(self.base.full_surface)
        a=self.registered;layers=[a,a.cap,a.cap.cap,a.cap.cap.cap];seven=layers[-1].cap
        ut=np.array([float(t) for t,p in labels]);up=2*np.pi*np.array([float(p) for t,p in labels])
        for i in range(0,len(Y),128):
            t=ut[i:i+128];p=up[i:i+128]
            Y[i:i+128]+=seven.basis(t,p)@seven.q
            for layer in reversed(layers):Y[i:i+128]+=layer.apply(t,p)
        indices=np.unique(np.linspace(0,len(Y)-1,7,dtype=int))
        err=float(np.max(abs(Y[indices]-a.field(ut[indices],up[indices]))/(1+abs(Y[indices]))))
        if not np.isfinite(err) or err>2.e-7:raise ArithmeticError('seventeen-step registered replay differs')
        return labels,Y,ut,up,err


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);F=Seventeen(a);labels,Y,t,p,err=F.survey(12,128)
    vals,ix=np.unique(t,return_inverse=True);mapping=tuple(z[ix] for z in target(vals,np.zeros(3)))
    dense=Dense((t,p),Y,mapping,float(TAU2)**.5);out=dict(source_steps=17,true_controls=F.receipt,
         hard_radius_squared=str(TAU2),finite=dense.stats,sampled=len(t),registered_gap=err,curvature=[],ball=[],
         complete=False,whole_moving_reach_proved=False,whole_metric_proved=False)
    def save():
        (a.out/'directed-witnesses.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    save()
    def sites(score,n):
        seen=set()
        for i in np.argsort(score)[::-1]:
            if not np.isfinite(score[i]):break
            key=(F.base.slab(labels[i][0]),int(labels[i][1]*16))
            if key in seen:continue
            seen.add(key);yield i
            if len(seen)>=n:return
    U,V=Y[:,1],Y[:,2];cross_float=np.cross(U,V)
    ratios=(cross_float*cross_float).sum(axis=1)/((V*V).sum(axis=1)*mapping[1]**2)
    out['angular_registration_schur']=[]
    for i in sites(np.where((t>float(LEFT))&(t<float(RIGHT)),abs(ratios-1.),-np.inf),8):
        ti,phi=labels[i]
        try:
            y=F.directed(ti,phi)
            *_,m=tensor_data(FROZEN,'bridge' if ti<T else 'return',ti,ti)
            d=norm2(cross(y[1],y[2]))/(norm2(y[2])*m.sq())-1
            lower=max(Q(0),d.lo,-d.hi)
            out['angular_registration_schur'].append(dict(label=[str(ti),str(phi)],relative_error=list(map(str,(d.lo,d.hi))),
                 necessary_eta_lower=str(lower),all_angular_registrations_of_this_shape_excluded_at_1e_minus_6=lower>Q(1,10**6)))
        except ArithmeticError as ex:
            out['angular_registration_schur'].append(dict(label=[str(ti),str(phi)],unresolved=str(ex)))
        save()
    branch=np.argmax(abs(dense.k),axis=1);score=np.max(abs(dense.k),axis=1)
    for i in sites(score,20):
        try:out['curvature'].append(replay_curvature(F,labels[i],dense.v[i,:,branch[i]]))
        except ArithmeticError as ex:out['curvature'].append(dict(label=list(map(str,labels[i])),unresolved=str(ex),reject=False))
        save()
    for side,sign,js,score in dense.contacts:
        for i in sites(score,6):
            if i==js[i] and side==1:continue
            try:out['ball'].append(replay_pair(F,labels[i],labels[js[i]],side))
            except ArithmeticError as ex:out['ball'].append(dict(label=list(map(str,labels[i])),unresolved=str(ex),reject=False))
        save()
    out['complete']=True;out['seventeen_step_state_reach_rejected']=any(z['reject'] for z in out['curvature']+out['ball']);save()
    print(json.dumps({k:v for k,v in out.items() if k not in ('curvature','ball')},separators=(',',':')),flush=True)
    correct(F,labels,Y,a.out,anchor='seventeen accepted controls at run 46337777503',grids=((8,37),(10,47)),
            phases=11,allow_curvature_repair=True)


if __name__=='__main__':main()
