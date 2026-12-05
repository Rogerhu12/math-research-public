"""Recover the wide shoulder, move the actual two reflected caps, and verify the active cross-time witnesses."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from flint import arb,ctx
import r939_move_two_reflected_spherical_spindle_caps_through_a_full_pole_chord_gap_against_the_protected_waist_and_cross_time_shortcuts as path
import r939_join_every_registered_end_of_a_finitely_bending_cone_to_two_varying_spindle_caps_and_the_same_protected_wide_waist as join
from scipy.optimize import brentq
a=join.a
S=join.S


def dot(x,y):return sum((u*v for u,v in zip(x,y)),arb(0))
def plus(x,y):return [v+w for v,w in zip(x,y)]
def minus(x,y):return [v-w for v,w in zip(x,y)]
def norm(x):return dot(x,x).sqrt()
def cross(x,y):return [x[(j+1)%3]*y[(j+2)%3]-x[(j+2)%3]*y[(j+1)%3] for j in range(3)]
def mirror(x):return [x[0],x[1],-x[2]]


def ar_rotate(X,omega):
    theta=norm(omega)
    if theta.is_zero():return X
    axis=[x/theta for x in omega];s,c=theta.sin(),theta.cos();w=dot(axis,X)
    return [c*y+s*z+(1-c)*w*k for y,z,k in zip(X,cross(axis,X),axis)]


class ExactPose:
    def __init__(self,base,t,x,Plo,Phi):
        self.exact=S.donor.Exact(base);t=a(F(t))
        self.w=t**3*(10+t*(-15+6*t))
        x=[a(float(v)) for v in x];self.spin=[v*(1-self.w) for v in x[2:5]]
        self.yaw=[arb(0),arb(0),4*self.w*(1-self.w)*x[8]]
        c=self.exact.final
        self.pivot=[(1-self.w)*u+self.w*v+4*self.w*(1-self.w)*b for u,v,b in zip(
               [x[0],x[1],a(float(Plo))],[c[0],c[1],a(float(Phi))],x[5:8])]
    def twist(self,V):return ar_rotate(ar_rotate(V,self.spin),self.yaw)
    def sample(self,t,u):
        X=self.exact.point(t,u);N=join.old.balls.directed_normal(self.exact,t,u)
        return plus(self.twist(minus(X,self.exact.final)),self.pivot),self.twist(N)


def arc_gap(large,small,r,delta):
    # C0 movement by delta applies separately at all four endpoint positions and the diameter witness.
    lower=(large-2*delta).lower();upper=(small+2*delta).upper();rr=(r-delta/5).lower()
    if rr<=0 or upper>=2*rr:return None
    length=(2*rr*(upper/(2*rr)).asin()).upper()
    error=((lower**2-length**2)/(lower**2+length**2)).lower() if lower>0 else arb(0)
    return error,length


def directed_witness(motion,x,ports,waist_exact,rr,angles,theta,phi,high_z,low_z):
    ring=len(waist_exact);dhigh=motion.hard_high[:ring];capH=motion.cap_high;ref=motion.high[0]
    candidates=[];r=float(rr.lower())
    for j in range(len(motion.times)-1):
        Y,N,_=motion.arrays(x,j);current=cdist(motion.waist[:ring],Y);cp=cdist(Y,path.reflection(Y))
        for kind,before,after in [('shoulder_to_disk',dhigh,current),('disk_to_reflected_disk',capH,cp)]:
            for direct in (True,False):
                large,small=(before,after) if direct else (after,before)
                good=small<2*r-1e-10
                if not good.any():continue
                upper=2*r*np.arcsin(np.minimum(1,small/(2*r)))
                excess=np.where(good,(large**2-upper**2)/np.maximum(large**2+upper**2,1e-20),-2)
                q,v=np.unravel_index(excess.argmax(),excess.shape)
                candidates.append((float(excess[q,v]),j,kind,direct,int(q),int(v)))
    if not candidates:return dict(found=False)
    best=None;exact=[ExactPose(cp,t,x,low_z,high_z) for cp,t in zip(ports,motion.times)]
    def vals(st,i):
        cp=ports[st];t=a(float(cp.cut))*a(F(int(theta[i]),int(theta.max())))
        u=2*arb.pi()*int(phi[i])/angles
        return exact[st].sample(t,u)[0]
    for _,j,kind,sw,q,v in sorted(candidates,reverse=True)[:9]:
        def length(st):
            X=waist_exact[q][0] if kind=='shoulder_to_disk' else vals(st,q)
            Y=vals(st,v)
            if kind!='shoulder_to_disk':Y=mirror(Y)
            return norm(minus(X,Y))
        p,b=(length(-1),length(j)) if sw else (length(j),length(-1))
        got=arc_gap(p,b,rr,arb(0))
        if got is None:continue
        err,U=got
        if best is None or err>best[0]:
            best=(err,p,b,dict(found=True,kind=kind,larger_stage=(len(ports)-1 if sw else j),
                  smaller_stage=(j if sw else len(ports)-1),material_indices=[q,v],larger_chord_lower=str(p.lower()),
                  smaller_chord_upper=str(b.upper()),intrinsic_upper=str(U),epsilon_lower=str(err),
                  excludes_one_ppm=bool(err>arb(1)/1000000)))
    if best is None:return dict(found=False)
    _,p,b,info=best;lo,hi=F(0),F(1,4)
    for _ in range(22):
        m=(lo+hi)/2;got=arc_gap(p,b,rr,a(m))
        if got is not None and got[0]>arb(1)/1000000:lo=m
        else:hi=m
    info['robust_C0_neighborhood']=str(lo)
    return info


def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());plan=cfg['pole_motion'];ctx.prec=152
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='fitting true full polar shapes to one macroscopic displacement',trials=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];d=f.read_bytes()
        if len(d)!=pin['bytes'] or hashlib.sha256(d).hexdigest()!=pin['sha256']:raise ValueError('Frozen input changed')
        if f.suffix=='.json':return json.loads(d)
        with np.load(f,allow_pickle=False) as z:return dict(z)
    def save(name,**arrays):
        f=args.out/name;np.savez_compressed(f,**arrays);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    write()
    try:
        state=read('pose_return','0_state');n=read('native','samples')
        past=read('relocated_return','summary')['bodies'][0]['parents'][0];ind=past['parent']
        base=read('carry_return',f'0_{ind}_full0');cap=state['cap'].tolist();S0=cap[0]
        section=S.beam.Beam(base['beam'],base['speed'],cfg['section_beam'])
        ring=cfg['shifted']['ring'];src,_=S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        lo,hi=plan['pole_heights'];R=plan['compact_identity'];width=plan['radial_width']
        if not R>1.42724 or hi-lo<=.3*2*(R+width) or hi<=R+width:raise ValueError('Missing common macroscopic budget')
        doc['conditional_whole_endpoint_budgets']=dict(compact_D_upper=2*(R+width),
             pole_displacement_lower=hi-lo,unmarked_lower=hi-R-width,
             bounds_apply_if_the_true_compact_hard_pieces_lie_in_identity_ball=True)
        angles=plan['check_grid'][1]
        rims,_,_=S.donor.ends.lower_rims(n,ring,angles)
        ri=np.asarray([[float(p.mid()) for p in row[0]] for row in rims])
        i,j=np.unravel_index(cdist(ri,ri).argmax(),(angles,angles))
        rr=(norm(minus(rims[i][0],rims[j][0]))/10).lower();r=float(np.nextafter(float(rr),0.))
        if not a(r)<rr:raise ArithmeticError('The initial diameter witness lost its lower bound')
        doc['initial_radius_necessary']=dict(floor=str(rr),ring=ring,material_indices=[int(i),int(j)],angles=angles)
        def port(t):
            w=path.time_weight(t);c=list(cap);c[3]=.64+.18*w
            return S.donor.Cap(c,state['shift'],base['old_pose'],section,-.03+.25*w,*past['pose'][1:])
        def make(grid,times):
            nr,na,skip=grid
            phases=2*np.pi*np.arange(na)/na
            Wr=np.concatenate([src(np.full_like(phases[k:k+64],1/512),phases[k:k+64]) for k in range(0,na,64)],axis=1)
            rn=S.parent.diam.fit.W.geometry(Wr)[0]
            u0=n['jets'][:ring:skip,:,::max(1,len(n['u'])//na)]
            more=np.moveaxis(u0,1,0).reshape(6,-1,3)
            normals=S.parent.diam.fit.W.geometry(more)[0]
            X=np.vstack((Wr[0],more[0],path.reflection(more[0]),path.reflection(Wr[0])))
            N=np.vstack((rn,normals,path.reflection(normals),path.reflection(rn)))
            # A single copy represents the regular pole.
            theta=np.r_[0,np.repeat(np.arange(1,nr+1),na)];phi=np.r_[0,np.tile(np.arange(na),nr)]
            fields=[];ports=[]
            for t in times:
                cp=port(t);pts,nrm=cp.samples(cp.cut*theta/nr,2*np.pi*phi/na)
                ports.append(cp);fields.append((pts[0],nrm,cp.final))
            hard=path.Motion(fields,hi,lo,R,r,X,N,na,0,S0*cap[2]*theta/nr,times)
            return hard,ports,theta,phi
        work,_,_,_=make(plan['work_grid'],plan['work_times'])
        held,ports,theta,phi=make(plan['check_grid'],plan['check_times'])
        if np.max(np.linalg.norm(held.waist[:angles]-ri,axis=1))>1e-8:raise ValueError('Original material marks have changed')
        choices=[]
        for seed in plan['seeds']:
            x,fit=work.optimize(seed,plan['steps']);score=work.extremes(x,True)
            rec=dict(seed=seed,parameters=x.tolist(),fit=fit,work=score);doc['trials'].append(rec);write()
            choices.append((score['largest_physical_residual'],len(choices),x))
        # Evaluate the three genuinely different best paths at all independent time and angle stations.
        selected=[]
        for _,i,x in sorted(choices,key=lambda z:z[0]):
            if all(np.linalg.norm(x-y)>.02 for y in selected):
                rec=doc['trials'][i];rec['held']=held.extremes(x,True)
                rec['distance_witness']=directed_witness(held,x,ports,rims,rr,angles,theta,phi,hi,lo)
                selected.append(x);write()
            if len(selected)==3:break
        best=min((v['held']['largest_physical_residual'],i) for i,v in enumerate(doc['trials']) if 'held' in v)[1]
        rec=doc['trials'][best];parameters=np.asarray(rec['parameters']);doc['best_trial']=best
        cstore=[];Nstore=[]
        for j in range(len(held.times)):
            X,N,_=held.arrays(parameters,j);cstore.append(X);Nstore.append(N)
        doc['best_hard_family']=save('complete-moving-polar-cap-at-all-independent-times.npz',X=np.stack(cstore),N=np.stack(Nstore),
                           times=held.times,parameters=parameters,material_radial_index=theta,material_angular_index=phi)
        # Build two actual clamped joining maps at both endpoint poses even if the hard windows exclude this trajectory.
        # These maps explicitly retain literal hard neighborhoods and the genuine common-metric conical middle.
        host=join.old.short.restore(past['tests'][3]['central']);L=float(state['L']);beta=float(base['beta'])
        opts=dict(seam=min(.0023,.42*float(n['t'][ring+1]-n['t'][ring])/host.s0))
        ug=np.arange(480)*2*np.pi/480
        def lowerfun(s,u):
            z=s.ravel();v=u.ravel()
            return np.concatenate([src(1/512+z[i:i+80],v[i:i+80]) for i in range(0,len(z),80)],axis=1).reshape((6,)+s.shape+(3,))
        wl=lowerfun(np.zeros_like(ug),ug);doc['two_real_ends']=[]
        for j,e in ((0,.30),(-1,0.)):
            cp=ports[j];tj=held.times[j];w=path.time_weight(tj)
            def truecap(s,u):
                Z=cp.collar(s,u,L,beta,cfg['offset_caps']['sample'])
                A=Z.copy();A[0]-=cp.final
                A=path.rotate(path.rotate(A,(1-w)*parameters[2:5]),np.array([0.,0.,4*w*(1-w)*parameters[8]]))
                A[0]+=held.arrays(parameters,j)[2];return A
            theta_g=2*np.pi*(np.arange(640)+.5)/640
            c0=brentq(lambda z:np.hypot(np.sin(z+e*np.cos(2*theta_g)),2*e*np.sin(2*theta_g)).mean()-.9,.75,1.25)
            c=join.geom.Cone(host.center,host.matrix,host.Q,[.98,1.22,c0,e,0.,0.],host.s0,host.s1)
            world=join.Cartesian(c,L,ug,wl,truecap(np.full_like(ug,L),ug),opts)
            ss,uu=np.meshgrid(L*(np.arange(43)/42),2*np.pi*np.arange(109)/109,indexing='ij')
            b=np.zeros((6,)+ss.shape+(3,));l=ss<=2.001*opts['seam']*c.s0;t=ss>=L-2.001*opts['seam']*(L-c.s1)
            if l.any():b[:,l]=lowerfun(ss[l],uu[l])
            if t.any():b[:,t]=truecap(ss[t],uu[t])
            raw,_=world.field(ss,uu,b)
            if j==0:W,ambient=join.radial_image(raw,np.zeros(3),R,width)
            else:W,ambient=raw,dict(moved=0)
            X,NN,_=held.arrays(parameters,j)
            hard=(np.vstack((held.waist,X)),np.vstack((held.normals,NN)))
            observed=S.parent.actual(W,hard,0.)
            doc['two_real_ends'].append(dict(time=tj,ambient=ambient,sampled=observed,
                hard_jets=[np.max(abs(W[:,0]-lowerfun(ss[0],uu[0])),axis=(1,2)).tolist(),
                           np.max(abs(W[:,-1]-truecap(ss[-1],uu[-1])),axis=(1,2)).tolist()],
                field=save(f'actual-two-leg-macroscopic-end-{j}.npz',s=ss,u=uu,W=W,preimage=raw)))
            write()
        doc['status']='complete';doc['scope']='The pole chord is material. A closed compact carrier contained in the prescribed larger ball would have the stated unmarked diameter gap. The sampled hard inequalities and computed body do not certify that containment for its hard pieces, global injectivity, a common metric or the continuous-time tube. Only the interval arithmetic cross-time witness is used for rigorous exclusion.';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise


if __name__=='__main__':main()
