"""Construct two true-geometry shallow J12 spherical bridges. Keep one normalized disk and all physical candidates."""
import argparse
import json
import time
from pathlib import Path
from fractions import Fraction as Q

import numpy as np
from numpy.polynomial import Chebyshev,Polynomial
from scipy.interpolate import BPoly
from scipy.optimize import least_squares

import r938_select_continuous_whole_disk_placements_and_construct_regular_spherical_annular_bridges as prev
old=prev.old
r=.30
U=np.arange(512)*np.pi/256
DSTAR=1.47
dot=prev.dot;norm=prev.norm

def read(o,c):
    if old.digest(o.xyz)!=c['rim_xyz_sha256'] or old.digest(o.rim_summary)!=c['rim_summary_sha256'] or old.digest(o.shoulder)!=c['shoulder_sha256']:
        raise ValueError('wrong genuine physical shoulder input')
    summary=json.loads(o.rim_summary.read_bytes())
    if summary['registered_sixjet_file']['sha256']!=old.digest(o.xyz):raise ValueError('wrong material-rim schema')
    with np.load(o.xyz,allow_pickle=False) as f:
        if (not np.array_equal(f['original_material_pi_numerator'],np.arange(256)) or int(f['original_material_pi_denominator'])!=256
            or list(f['quantity_order'])!=['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']):raise ValueError('wrong angle or sixjet order')
        lo,hi=f['lower'],f['upper']
        if lo.shape!=(256,8,3) or (lo>hi).any():raise ValueError('wrong terminal enclosure')
        y=(lo.astype(float)+hi.astype(float))/2
    return np.r_[y,y*np.array([-1,-1,1])],old.archive_prefix(o.shoulder)

def Fangle(rad):
    x=rad.x
    if np.min(x)<=r:raise ValueError('origin meets a retained boundary')
    b=np.sqrt(x*x-r*r);p=r/(x*b);h=-p*(1/x+x/(b*b))
    return rad.apply(np.arccos(r/x),p,h)

class Shape:
    def __init__(self,Y,d,P,height,c):
        self.Y=Y;self.d=d;self.P=P;self.h=height;self.a=P/float(d['p'][-1])
        self.xr=self.a*d['position'][-1]+np.array([0,0,height])
        self.tr=d['frame'][-1,:,:,1];self.nr=d['frame'][-1,:,:,2]
        self.tt=d['n'][-1,:,None]*self.nr/self.a
        ends=[prev.spherical(Y[:,0],Y[:,1],Y[:,3],0),prev.spherical(self.xr,self.tr,self.tt,0)]
        ends[1][0].x+=2*np.pi*np.rint(np.mean(ends[0][0].x-ends[1][0].x)/(2*np.pi))
        self.edges=[prev.periodic(ph.x,e.x) for ph,e,z in ends]
        self.ends=ends;self.qends=[];self.endphi=[];self.traces=[]
        self.normal_data_error=[]
        for ph,e,rad in ends:
            a=prev.spline(self.edges[0],ph);b=prev.spline(self.edges[1],ph)
            q=(e-a)/(b-a)
            if min(q.d)<=0:raise ValueError('nominal true endpoint has a nonpositive transverse derivative')
            self.qends.append(q);fv=prev.liftq(Fangle(rad),q);pv=prev.liftq(ph,q);self.endphi.append(pv)
            val=prev.periodic(ph.x,fv.x)
            sq=prev.periodic(ph.x,fv.d-val(ph.x,1)*pv.d)
            sqq=prev.periodic(ph.x,fv.h-2*sq(ph.x,1)*pv.d-val(ph.x,2)*pv.d**2-val(ph.x,1)*pv.h)
            self.traces.extend([val,sq,sqq])
        self.hh=BPoly.from_derivatives([0.,1.],[np.eye(6)[:3],np.eye(6)[3:]])
        self.modes=np.arange(0,c['angular_max']+1,2)
        one=Polynomial([0,1]);hump=64*one**3*(1-one)**3
        self.polys=[hump*Chebyshev.basis(j).convert(kind=Polynomial)(2*one-1) for j in range(c['radial_degree']+1)]
        self.controls=len(self.modes)*len(self.polys)
        self.rim_omega=np.concatenate([z.x[:,None]*np.array([0,0,1])+
            np.sqrt(1-z.x**2)[:,None]*np.c_[np.cos(ph.x),np.sin(ph.x),np.zeros(len(z.x))]
            for ph,z,rad in ends])
        self.rim_f=np.concatenate([Fangle(rad).x for ph,z,rad in ends])

    def material(self,L,n,nt,nu):
        x=np.linspace(0,1,nt);q,degree,lower=prev.quantile(x,L,self.qends)
        phi=prev.interp(q,*self.endphi,n)
        def du(a,angle=False):
            if angle:return 1+old.angular((a-U)[:,:,None],1)[:,:,0]
            return old.angular(a[:,:,None],1)[:,:,0]
        # Test the required angular lift at fixed q independently of the physical-time derivative.
        checkpts=np.unique(np.clip(np.r_[x,np.arange(1,17)/(2*n),1-np.arange(1,17)/(2*n)],0,1))
        qp=prev.Jet(np.broadcast_to(checkpts[:,None],(len(checkpts),len(U))))
        fixed=du(prev.interp(qp,*self.endphi,n).x,True)
        full=[q.x,phi.x,q.d,phi.d,du(q.x),du(phi.x,True),q.h,phi.h]
        idx=np.arange(0,512,512//nu)
        return [v[:,idx] for v in full],dict(L=L,order=n,density_degree=degree,q_t_lower=lower,
             min_longitude_at_fixed_q=float(fixed.min()),max_longitude_at_fixed_q=float(fixed.max()))

    def coordinates(self,q,phi):
        lo,up=self.edges
        gap=up(phi)-lo(phi);eta=lo(phi)+gap*q
        c=lo(phi,1)+q*(up(phi,1)-lo(phi,1));d=lo(phi,2)+q*(up(phi,2)-lo(phi,2))
        return eta,gap,c,d,up(phi,1)-lo(phi,1)

    def basis(self,q,phi,order=2):
        out={}
        for i in range(order+1):
            hs=self.hh(q,i);ps=np.stack([p.deriv(i)(q) for p in self.polys],axis=-1)
            for j in range(order+1-i):
                vals=np.stack([g(phi,j) for g in self.traces],axis=-1)
                base=np.sum(hs*vals,axis=-1)
                ang=self.modes**j*np.cos(phi[...,None]*self.modes+j*np.pi/2)
                mat=(ps[...,None]*ang[...,None,:]).reshape(q.shape+(self.controls,))
                out[i,j]=(base,mat)
        return out

def evalrow(z,v):return v[0]+v[1]@z

class Curvature:
    def __init__(self,shape,q,phi):
        self.q=q;self.phi=phi;eta,g,c,d,gp=shape.coordinates(q,phi);sq=np.sqrt(1-eta**2);bc=shape.basis(q,phi)
        # Multiply the augmented linear basis once to obtain the physical spherical jets.
        a={k:np.concatenate([x[...,None],m],axis=-1) for k,(x,m) in bc.items()}
        ie=lambda x:x[...,None]
        b=-c/g;bb=-(d+2*gp*b)/g
        ve=a[1,0]/ie(g);vp=a[0,1]+ie(b)*a[1,0]
        vee=a[2,0]/ie(g*g)
        vep=(a[1,1]+ie(b)*a[2,0])/ie(g)-ie(gp/g**2)*a[1,0]
        vpp=a[0,2]+2*ie(b)*a[1,1]+ie(b*b)*a[2,0]+ie(bb)*a[1,0]
        self.a=np.stack([a[0,0],ie(sq)*ve,vp/ie(sq),ie(sq**2)*vee-ie(eta)*ve,
              vep+ie(eta/sq**2)*vp,vpp/ie(sq**2)-ie(eta)*ve],axis=-2)
        self.shape=shape

    def jets(self,z):return self.a@np.r_[1.,z]

    @staticmethod
    def read(v):
        f,g,h,aa,ab,bb=np.moveaxis(v,-1,0)
        # If a trial leaves the radial coordinate, use a finite smooth-domain
        # surrogate for its geometry plus a separate value penalty; it is never accepted.
        fst=np.clip(f,.05,1.545);R=r/np.cos(fst);T=np.tan(fst);w=np.sqrt(1+T*T*(g*g+h*h))
        A=1+T*T*g*g;B=T*T*g*h;C=1+T*T*h*h
        x=(1-g*g-T*aa)/(R*w);y=(-g*h-T*ab)/(R*w);zz=(1-h*h-T*bb)/(R*w)
        det=A*C-B*B
        H=(C*x+A*zz-2*B*y)/(2*det);K=(x*zz-y*y)/det
        delta=np.sqrt(np.maximum(0,H*H-K))
        kl=H-delta;kh=H+delta;support=R/w
        return R,support,kl,kh

    def loss(self,v):
        R,S,k0,k1=self.read(v);f=v[...,0]
        return np.stack([np.maximum(0,1.012-S/r),np.maximum(0,-r*k0+.012-1),
              np.maximum(0,r*k1+.012-1),2*np.maximum(0,(R-DSTAR+.005)),
              np.maximum(0,.60-f),np.maximum(0,f-1.465)],axis=-1)

    def residual(self,z,jac=False):
        v=self.jets(z);loss=self.loss(v)
        if not jac:return loss.ravel()
        h=2e-6;rows=0
        for j in range(6):
            t=np.zeros_like(v);t[...,j]=h
            local=(self.loss(v+t)-self.loss(v-t))/(2*h)
            rows=rows+local[...,None]*self.a[...,j,1:][...,None,:]
        return rows.reshape(-1,len(z))

    def summary(self,z):
        v=self.jets(z);R,S,kl,kh=self.read(v);k=np.maximum(abs(kl),abs(kh))
        idx=np.unravel_index(np.argmax(k),k.shape);sidx=np.unravel_index(np.argmin(S),S.shape)
        return dict(world_radius_range=prev.extrema(R),f_range=prev.extrema(v[...,0]),minimum_origin_support=S.min(),
         max_spherical_gradient=np.max(np.hypot(v[...,1],v[...,2])),principal_curvature_peak=k[idx],
         principal_range=[kl.min(),kh.max()],worst_curvature_chart=[self.q[idx],self.phi[idx]],
         worst_support_chart=[self.q[sidx],self.phi[sidx]],height_domain_valid=bool(np.min(v[...,0])>0 and np.max(v[...,0])<np.pi/2),
         sampled_geometry_used_unclipped_height=bool(np.min(v[...,0])>.05 and np.max(v[...,0])<1.545),
         strict_sampled_shape_gates=bool(np.max(R)<DSTAR and np.min(S)>r and k.max()<1/r and np.max(v[...,0])<1.545 and np.min(v[...,0])>.05))

class Metric:
    def __init__(self,shape,clock):
        q,phi,qt,pt,qu,pu,qtt,ptt=clock
        eta,gap,c,_,_=shape.coordinates(q,phi)
        fur=shape.basis(q,phi,1)
        self.BF=np.concatenate([fur[0,0][0][...,None],fur[0,0][1]],axis=-1)
        fq=np.concatenate([fur[1,0][0][...,None],fur[1,0][1]],axis=-1)
        fp=np.concatenate([fur[0,1][0][...,None],fur[0,1][1]],axis=-1)
        self.bt=qt[...,None]*fq+pt[...,None]*fp;self.bu=qu[...,None]*fq+pu[...,None]*fp
        et=gap*qt+c*pt;eu=gap*qu+c*pu;l=1-eta**2
        self.sphere=(et*et/l+l*pt*pt,et*eu/l+l*pt*pu,eu*eu/l+l*pu*pu)
    def forms(self,z,want=False):
        par=np.r_[1,z];ff=self.BF@par;f=np.clip(ff,.05,1.545);a=self.bt@par;b=self.bu@par
        ta=np.tan(f);R2=(r/np.cos(f))**2;out=[];dout=[]
        for h,one,t,z1,z2 in zip(self.sphere,(a,a,b),(a,b,b),(self.bt,self.bt,self.bu),
                        (self.bt,self.bu,self.bu),strict=True):
            g=R2*(h+ta*ta*one*t);out.append(g)
            if want:
                cf=(2*ta*g+2*R2*ta*(1+ta*ta)*one*t)*((ff>.05)&(ff<1.545))
                dout.append(cf[...,None]*self.BF[...,1:]+(R2*ta*ta)[...,None]*(t[...,None]*z1[...,1:]+one[...,None]*z2[...,1:]))
        return out,dout
    def residual(self,z,jac=False):
        mats,der=self.forms(z,jac);A,B,C=[x.mean(axis=1,keepdims=True) for x in mats]
        scales=(A,np.sqrt(A*C),C);rows=[]
        if jac:
            dA,dB,dC=[x.mean(axis=1,keepdims=True) for x in der]
            ls=(dA/A[...,None],.5*(dA/A[...,None]+dC/C[...,None]),dC/C[...,None])
        for i,(x,m,scale) in enumerate(zip(mats,(A,B,C),scales,strict=True)):
            v=(x-m)/scale
            if jac: rows.append(((der[i]-der[i].mean(axis=1,keepdims=True))/scale[...,None]-v[...,None]*ls[i]).reshape(-1,len(z)))
            else:rows.append(v.ravel())
        return np.concatenate(rows)
    def summary(self,z):
        (a,b,c),_=self.forms(z);A,B,C=[x.mean(axis=1,keepdims=True) for x in (a,b,c)]
        n=A*C-B*B;u=(a*C+c*A-2*b*B)/n;v=(a*c-b*b)/n
        d=np.sqrt(np.maximum(0,.25*u*u-v));rel=np.maximum(abs(.5*u-d-1),abs(.5*u+d-1));lower=0.
        for ang in np.arange(41)*np.pi/41:
            ca=np.cos(ang);sa=np.sin(ang);val=a*ca**2+2*b*ca*sa+c*sa**2
            ep=(val.max(1)-val.min(1))/np.maximum(1e-30,val.max(1)+val.min(1))
            lower=max(lower,float(ep.max()))
        return dict(common_mean_gram_max=rel.max(),common_mean_gram_rms=np.sqrt(np.mean(rel**2)),
                    all_phase_common_necessary_lower=lower,sampled_min_gram_determinant_ratio_to_ring_mean=v.min(),
                    sampled_min_absolute_gram_determinant=np.min(a*c-b*b),
                    sampled_metric_used_unclipped_height=bool(np.all((self.BF@np.r_[1,z]>.05)&(self.BF@np.r_[1,z]<1.545))),
                    mean_metric_components=[A[:,0],B[:,0],C[:,0]])

def evaluated(shape,z,clock):
    q,ph,qt,pt,qu,pu,qtt,ptt=clock
    eta,g,c,d,gp=shape.coordinates(q,ph)
    et=g*qt+c*pt;ett=g*qtt+c*ptt+d*pt**2+2*gp*qt*pt
    e=prev.Jet(eta,et,ett)
    vals=shape.basis(q,ph,2);f,fq,fp,fqq,fqp,fpp=[evalrow(z,vals[k]) for k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    ft=fq*qt+fp*pt;ftt=fqq*qt**2+2*fqp*qt*pt+fpp*pt**2+fq*qtt+fp*ptt
    F=prev.Jet(f,ft,ftt);rad=r/prev.cos(F);p=prev.Jet(ph,pt,ptt);h=rad*(1-e*e)**.5
    X=[h*prev.cos(p),h*prev.sin(p),rad*e]
    return [np.stack([getattr(y,c) for y in X],axis=-1) for c in ('x','d','h')]

def seal(shape,z,L,n,nt,pre,path,c):
    # Spatial world field is one graph; calculate physical t-jets directly and
    # u-jets independently on the complete material circle, in small radial blocks.
    clock,gauge=shape.material(L,n,nt,512);xx=[];xt=[];xtt=[]
    for i in range(0,nt,8):
        x,t,tt=evaluated(shape,z,[v[i:i+8] for v in clock]);xx.append(x);xt.append(t);xtt.append(tt)
    x,t,tt=map(np.concatenate,(xx,xt,xtt));u=old.angular(x,1);tu=old.angular(t,1);uu=old.angular(x,2)
    times=np.linspace(0,L,nt)
    NJ,rr=old.readings((times,x,t,u,tt,tu,uu))
    data=[x,t,u,tt,tu,uu];d=shape.d;E=d['frame'][-1,:,:,0];T=shape.tr;N=shape.nr
    right=[shape.xr,T,shape.P*E,shape.tt,
           d['v'][-1]*E+d['p'][-1]*d['m'][-1,:,None]*N,
           shape.P*(-d['v'][-1]*T+d['p'][-1]*d['ell'][-1,:,None]*N)]
    errors=[[norm(v[0]-shape.Y[:,j]).max(),norm(v[-1]-right[j]).max()] for j,v in enumerate(data)]
    model=type('PhysicalDonor',(),dict(P=float(d['p'][-1]),d=d))()
    sel=dict(params=[shape.P,L,shape.h/shape.a,0,0,2*DSTAR],pole_height=shape.h)
    cloud=prev.assembly(model,pre,sel,(times,*data),NJ)
    save=path/'physical-bridge-and-material-metric.npz'
    np.savez_compressed(save,xyz=x,Xt=t,Xu=u,Xtt=tt,Xtu=tu,Xuu=uu,t=times,u=U,
                        gtt=rr['mean_common_radial'],gtu=rr['mean_common_cross'],guu=rr['mean_common_p_squared'],
                        controls=z,endpoint_errors=errors,normalized_disk_sha256=d['source_sha256'],P=shape.P,pole_height=shape.h,
                        meridian_length=L,longitude_correction_order=n,angular_modes=shape.modes,
                        radial_degree=len(shape.polys)-1)
    return dict(material_chart=gauge,world=old.trim(rr),endpoint_sixjet_errors=errors,whole_point_read=cloud,
                min_shoulder_disk_vertical_gap=np.min(shape.a*d['position'][:,:,2]+shape.h)-.365,
                physical_state=old.prev.prior.meta(save),point_bank_scope='Archived original shoulder to t*, both clamp ends, new bridge and donor; not all of the last genuine .028 shoulder interior or the central waist cylinder. Separate analytic retained-piece estimates apply to those materials.')

def grid(nr,nu,offset=False):
    y=np.linspace(0,1,nr)
    if offset:y=np.unique(np.r_[0,(np.arange(nr-1)+.37)/(nr-1),1])
    phi=(np.arange(nu)+(.37 if offset else 0))*2*np.pi/nu
    return np.meshgrid(y,phi,indexing='ij')

def linear_seed(shape,curv):
    q=curv.q;phi=curv.phi;e=shape.coordinates(q,phi)[0];hz=np.sqrt(1-e**2)
    om=np.stack([hz*np.cos(phi),hz*np.sin(phi),e],axis=-1).reshape(-1,3)
    centers=shape.rim_omega;vf=shape.rim_f;goals=[];gap_min=10.
    for start in range(0,len(om),96):
        dist=np.arccos(np.clip(om[start:start+96]@centers.T,-1,1))
        lo=np.max(vf-.999*dist,axis=1);hi=np.min(vf+.999*dist,axis=1)
        goals.extend(.5*(lo+hi));gap_min=min(gap_min,float(np.min(hi-lo)))
    aa=curv.a[...,0,:].reshape(-1,shape.controls+1)
    # Fixed true cap/shoulder two-jets are built into the base, never fit.
    z=np.linalg.lstsq(np.r_[aa[:,1:],.002*np.eye(shape.controls)],
                  np.r_[np.asarray(goals)-aa[:,0],np.zeros(shape.controls)],rcond=1e-10)[0]
    return z,gap_min

def trim_metric(x):return {k:v for k,v in x.items() if k!='mean_metric_components'}
def run_shape(shape,pre,path,c,checkpoint):
    q,ph=grid(c['shape_rings'],c['shape_angles']);cur=Curvature(shape,q,ph)
    qh,phh=grid(c['held_rings'],c['held_angles'],True);held=Curvature(shape,qh,phh)
    initial,gap=linear_seed(shape,cur);zero=initial*0
    doc=dict(scale=shape.P,pole_height=shape.h,boundary_cone_interval_minimum=gap,
             inner_physical_reach_lower=.84*shape.P,outer_genuine_shoulder_normal_radius=.30,
             sampled_designs=[],gauges=[],accepted_designs=[])
    fitbest=min([zero,initial],key=lambda z:np.linalg.norm(cur.residual(z)))
    choices=[]
    for L in c['physical_lengths']:
        for n in c['material_cutoffs']:
            cl,note=shape.material(L,n,c['metric_rings'],c['metric_angles'])
            if note['min_longitude_at_fixed_q']<=0:
                doc['gauges'].append(dict(chart=note,use='held longitude not positive'));continue
            m=Metric(shape,cl);v=m.summary(fitbest)
            doc['gauges'].append(dict(chart=note,physical_metric=trim_metric(v)))
            choices.append((v['common_mean_gram_max'],L,n))
    if not choices:raise ValueError('new exact disk exists but sampled meridian longitudes still reverse for all cutoff orders')
    _,L,n=min(choices)
    cl,_=shape.material(L,n,c['metric_rings'],c['metric_angles'])
    metric=Metric(shape,cl)
    def capture(tag,z):
        old.dump(path/(tag+'.json'),dict(controls=z,held=held.summary(z),metric=trim_metric(metric.summary(z))))
        row=dict(tag=tag,controls=z.copy(),held=held.summary(z),metric=trim_metric(metric.summary(z)))
        doc['sampled_designs'].append(row)
        checkpoint(tag,row)
    capture('true-two-jet-quintic',zero);capture('boundary-cone-projection',initial)
    start=fitbest;allz=[('true-two-jet-quintic',zero),('boundary-cone-projection',initial)]
    direction=np.sin(np.arange(shape.controls)+.6);direction/=norm(direction);eps=2e-6
    doc['jacobian_direction_checks']={}
    for tag,op in [('physical_curvature',cur),('all_material_components',metric)]:
        fd=(op.residual(start+eps*direction)-op.residual(start-eps*direction))/(2*eps)
        av=op.residual(start,True)@direction
        doc['jacobian_direction_checks'][tag]=norm(fd-av)/max(1e-10,norm(fd),norm(av))
    for j,mw in enumerate(c['stage_metric_weights']):
        # Enforce shape/support over every geometry node and register the whole
        # phase tensor at each material node; final assessments use fresh geometry.
        weight=float(mw)*np.sqrt(q.size/(cl[0].size))
        def residual(z):return np.r_[cur.residual(z),weight*metric.residual(z),.012*(z-start)]
        def jac(z):return np.r_[cur.residual(z,True),weight*metric.residual(z,True),.012*np.eye(len(z))]
        lo=start-c['step_box'];hi=start+c['step_box']
        sol=least_squares(residual,start,jac=jac,bounds=(lo,hi),max_nfev=c['eval_per_stage'],
                   method='trf',xtol=1e-9,ftol=1e-9,gtol=1e-9)
        name='new-whole-shape-'+str(j)
        candidate=sol.x;capture(name,candidate)
        doc['accepted_designs'].append(dict(tag=name,samples='frozen working collocation objective',
                                          weight=mw,nfev=sol.nfev,initial_cost=dot(residual(start),residual(start))/2,
                                          cost=sol.cost,max_control_change=np.max(abs(candidate-start))))
        allz.append((name,candidate.copy()));start=candidate
    def rank(zz):
        tag,z=zz;me=held.summary(z);gm=metric.summary(z)
        if not (me['sampled_geometry_used_unclipped_height'] and gm['sampled_metric_used_unclipped_height']):return np.inf
        return (max(0,r*me['principal_curvature_peak']-1)+4*max(0,(r-me['minimum_origin_support'])/r)
              +4*max(0,np.max(me['world_radius_range'])-DSTAR)+.25*gm['all_phase_common_necessary_lower'])
    ranked=[(rank(entry),entry) for entry in allz]
    finite=[row for row in ranked if np.isfinite(row[0])]
    if not finite:
        doc.update(selected_by_held_geometry=None,physical_levels=[],status='partial; all stored candidates require clipped heights on held geometry or material nodes')
        checkpoint('no unclipped physical candidate',doc['status'])
        return doc
    _,(tag,z)=min(finite,key=lambda item:item[0]);doc['selected_by_held_geometry']=tag
    doc['physical_levels']=[]
    for label,nt in [('level-one',c['physical_rings']),('level-two',c['physical_fine_rings'])]:
        loc=path/label;loc.mkdir(exist_ok=True)
        out=seal(shape,z,L,n,nt,pre,loc,c);doc['physical_levels'].append(out)
        checkpoint(label,out)
    return doc

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','rim-summary','xyz','shoulder','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();c=json.loads(o.config.read_bytes());o.out.mkdir(exist_ok=True,parents=True)
    t0=time.perf_counter_ns();rep=dict(status='started',source_sha256=old.digest(Path(__file__)),
        config_sha256=old.digest(o.config),new_normalized_disks=0,repeated_old_disks=0,repeated_old_pose_solves=0,
        repeated_old_shoulder_steps=0,actual_steps=[],branches=[],scope='Two predetermined strict geometric placements of one new normalized shallow disk. Finite closed-position, support, shape, and phase diagnostics. The certified existence of another strictly supported bridge does not transfer that bound to a fitted field; true nonzero metric defect and all curvature readings remain independent.')
    def save(key,data):
        rep['science_ns']=time.perf_counter_ns()-t0;old.dump(o.out/'summary.json',rep)
        print('TRUE_SHALLOW_STAGE',key,json.dumps(old.clean(data),allow_nan=False,separators=(',',':')),flush=True)
    try:
        Y,pre=read(o,c);tau=Q(c['tau']);V=Q(c['V'])
        if tau!=Q(7,50) or V!=-Q(19,20): raise ValueError('different exact shallow disk')
        diskpath=o.out/'complete-normalized-shallow-disk';diskpath.mkdir(exist_ok=True)
        disk,dn=old.shallow(1.,float(V),float(tau),1,diskpath)
        rep['normalized_disk']=dn;rep['new_normalized_disks']=1
        rep['binary_evaluation_differences_from_exact_parameters']=[str(Q.from_float(float(v))-v) for v in (V,tau)]
        save('real new normalized independent pole donor',dn)
        for i,(p0,h0) in enumerate(c['two_placements']):
            P,h=map(lambda x:float(Q(x)),(p0,h0));shape=Shape(Y,disk,P,h,c)
            out=o.out/('placement-'+str(i));out.mkdir(exist_ok=True)
            def checkpoint(tag,raw):
                desc=dict(branch=i,tag=tag,data=raw);rep['actual_steps'].append(desc);save(tag,desc)
            row=run_shape(shape,pre,out,c,checkpoint);rep['branches'].append(row);save('complete physical branch',
                  dict(branch=i,selected=row['selected_by_held_geometry']))
        rep['status']=('completed both actual shallow-disk placements and independent spatial material checks'
                       if all(row['physical_levels'] for row in rep['branches']) else
                       'partial; at least one placement has no unclipped sampled physical candidate')
        save('complete',rep['status'])
        print('TRUE_SHALLOW_RETURN',json.dumps(old.clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as exc:
        rep.update(status='partial; completed actual fields kept',error=repr(exc));save('error',repr(exc));raise

if __name__=='__main__':main()
