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
from scipy.spatial.transform import Rotation
import r939_move_the_two_true_polar_disks_and_the_whole_conical_band_away_from_the_interior_and_exterior_balls_forced_by_the_reflection_plane as plane
import r939_relocate_the_full_bending_cone_against_both_components_of_the_actual_closed_normal_tube_and_both_curved_leg_lengths as coneopt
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



def compact_cap(ex,cp,ball):
    cut=a(float(cp.cut));S0=a(float(cp.S));peak=arb(0);count=0
    stack=[(i,j,0) for i in range(3) for j in range(8)]
    while stack:
        i,j,d=stack.pop();m=3*2**d;n=8*2**d
        q,_=ex.sample(cut*a(F(2*i+1,2*m)),arb.pi()*(2*j+1)/n)
        v=norm(q)
        if v.lower()>ball:return dict(certified=False,outside=str(v.lower()))
        cover=S0*cut/(2*m)+S0*(cut*a(F(i+1,m))).sin()*arb.pi()/n
        hu=(v+cover).upper()
        if hu<ball:
            peak=max(peak,hu);count+=1
        elif d==8:return dict(certified=False,unresolved=str(hu))
        else:stack.extend((2*i+h,2*j+k,d+1) for h in (0,1) for k in (0,1))
    return dict(certified=True,whole_radius_upper=str(peak),cells=count)


def plane_pole(ex,rr):
    point,normal=ex.sample(arb(0),arb(0));center=plus(point,[rr*z for z in normal])
    planar=(center[0]**2+center[1]**2).sqrt();avail=a(F(417,1000))-rr
    # Use a smaller fixed radius if necessary. Every planar point in the disk of radius .417-r
    # carries an interior ball. The exterior sphere's center must avoid their complete 2r-neighborhood.
    horizontal=max(arb(0),(planar-avail).upper());dist=(horizontal**2+center[2]**2).sqrt().upper()
    return dict(pole=[str(x) for x in point],normal=[str(x) for x in normal],radius=str(rr),
       exterior_center_distance_to_planar_core_upper=str(dist),exclusion=bool(dist<2*rr),
       margin_lower=str((2*rr-dist).lower()))


class Guided(join.CartesianLeg):
    def __init__(self,u,first,last,left,right,target,bend):
        super().__init__(u,first,last,left,right);self.target=target;self.bend=bend
    def evaluate(self,s,u):
        L=self.right-self.left;t=join.g.Jet((s-self.left)/L,1/L,0.);phi=join.g.Jet(u,0.,1.);result=[]
        # The central controls are convex combinations of the endpoint chords and a full free closed curve.
        for j in range(3):
            P,V,A=[f(phi) for f in self.hard[0][j]];Q,W,B=[f(phi) for f in self.hard[1][j]]
            ctrl=[P,P+L*V/9,P+2*L*V/9+L**2*A/72]
            anchor=self.target[j]+self.bend*(join.g.cos(phi) if j==0 else join.g.sin(phi) if j==1 else 0.)
            for k in range(3,7):
                x=k/9;guide=.38*np.sin(np.pi*(k-2)/5)
                ctrl.append((1-guide)*((1-x)*P+x*Q)+guide*anchor)
            ctrl.extend((Q-2*L*W/9+L**2*B/72,Q-L*W/9,Q))
            for k in range(9):ctrl=[(1-t)*l+t*h for l,h in zip(ctrl,ctrl[1:])]
            result.append(ctrl[0].a)
        return np.stack(result,axis=-1)


def spectrum(slices):
    metrics=[]
    for W in slices:
        V=np.moveaxis(W[1:3],0,-1);metrics.append(np.einsum('...ij,...ik->...jk',V,V))
    G=(metrics[0]+metrics[-1])/2
    det=np.linalg.det(G);mineig=np.linalg.eigvalsh(G)[...,0].min()
    if mineig<=0:return dict(regular=False,minimum_reference_eigenvalue=float(mineig))
    C=np.linalg.inv(np.linalg.cholesky(G));out=[]
    for h in metrics:
        vv=np.linalg.eigvalsh(C@h@np.swapaxes(C,-1,-2))
        out.append([float(vv[...,0].min()),float(vv[...,1].max()),float(np.max(abs(vv-1)))])
    return dict(regular=True,minimum_reference_eigenvalue=float(mineig),stretches=out,minimum_det=float(det.min()))


def main():
    ap=argparse.ArgumentParser()
    for item in ('config','input','out'):ap.add_argument('--'+item,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());plan=cfg['solid_motion']
    args.out.mkdir(exist_ok=True);ctx.prec=144;start=time.perf_counter_ns()
    doc=dict(status='reconstructing two hard polar components',polar=[],cone=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];d=f.read_bytes()
        if len(d)!=pin['bytes'] or hashlib.sha256(d).hexdigest()!=pin['sha256']:raise ValueError('Wrong input material')
        if f.suffix=='.json':return json.loads(d)
        with np.load(f,allow_pickle=False) as z:return dict(z)
    def save(name,**arrays):
        f=args.out/name;np.savez_compressed(f,**arrays);d=f.read_bytes()
        return dict(name=name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest())
    write()
    try:
        n=read('native','samples');state=read('pose_return','0_state')
        past=read('relocated_return','summary')['bodies'][0]['parents'][0]
        prior=read('pole_return','summary');oldcap=state['cap'].tolist()
        base=read('carry_return','0_'+str(past['parent'])+'_full0')
        section=S.beam.Beam(base['beam'],base['speed'],cfg['section_beam'])
        ring=cfg['shifted']['ring'];src,_=S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        host=join.old.short.restore(past['tests'][3]['central']);beta=float(base['beta'])
        def lower(s,u):
            z=s.ravel();v=u.ravel()
            return np.concatenate([src(1/512+z[i:i+64],v[i:i+64]) for i in range(0,len(z),64)],axis=1).reshape((6,)+s.shape+(3,))
        def cap(t,h):
            w=path.time_weight(t);c=list(oldcap);c[3]=(1-w)*h[0]+w*h[1]
            return S.donor.Cap(c,state['shift'],base['old_pose'],section,(1-w)*h[2]+w*h[3],*past['pose'][1:])
        # Independent of the polar placement, the original two ring-23 marks belong to the compact frame.
        rc=a(F(27644,100000));assert arb(prior['initial_radius_necessary']['floor'])>rc
        oldx=prior['trials'][prior['best_trial']]['parameters'];ex=ExactPose(cap(0,[.64,.82,-.03,.22]),0,oldx,.63,1.575)
        doc['earlier_compact_pole']=plane_pole(ex,rc);write()
        delta,R,dr=plan['pole_gain'],plan['compact_identity'],plan['radial_width']
        if delta<=.6*(R+dr):raise ValueError('Insufficient change of material pole separation')
        def model(h,ts,g,r):
            na,nr,nt=g;ug=2*np.pi*np.arange(na)/na
            Wr=lower(np.zeros(na),ug);rn=S.parent.diam.fit.W.geometry(Wr)[0]
            stride=max(1,len(n['u'])//na)
            H=np.moveaxis(n['jets'][:ring+1:nt,:,::stride],1,0).reshape(6,-1,3)
            hn=S.parent.diam.fit.W.geometry(H)[0]
            Y=np.vstack((Wr[0],H[0],path.reflection(H[0]),path.reflection(Wr[0])))
            Z=np.vstack((rn,hn,path.reflection(hn),path.reflection(rn)))
            E=n['jets'][0,:,::stride];P=plane.Plane(E[0],S.parent.diam.fit.W.geometry(E)[0],r)
            ii=np.r_[0,np.repeat(np.arange(1,nr+1),na)];jj=np.r_[0,np.tile(np.arange(na),nr)]
            fields=[];ports=[]
            for t in ts:
                cp=cap(t,h);W,N=cp.samples(cp.cut*ii/nr,2*np.pi*jj/na)
                ports.append(cp);fields.append((W[0],N,cp.final))
            return plane.Polar(fields,ts,Y,Z,Wr[0],P,r,delta,R),ports
        # Three pieces of evidence are separated: the earlier exact obstruction, new working poses,
        # and the displacement/containment and complete physical six-jets of the chosen body.
        best=None
        for hh in plan['cap_shapes']:
            work,_=model(hh,plan['work_times'],plan['work_grid'],plan['work_radius'])
            held,ports=model(hh,plan['held_times'],plan['held_grid'],plan['work_radius'])
            for seed in plan['polar_seeds']:
                x,fit=work.choose(seed,(plan['lower'],plan['upper']),plan['polar_steps'])
                stats=held.penalties(x,True);pose=x[1:].tolist()
                ep=ExactPose(ports[0],0,pose,x[0],x[0]+delta)
                capcert=compact_cap(ep,ports[0],a(R))
                score=stats['peak']+float(not capcert['certified'])*.1
                row=dict(shape=hh,parameters=x.tolist(),fit=fit,held=stats,compact=capcert,
                         compact_pole_plane=plane_pole(ep,rc),conditional_D_upper=2*(R+dr),
                         material_change_lower=delta,conditional_unmarked_lower=float(x[0]+delta-R-dr))
                doc['polar'].append(row);write()
                if best is None or score<best[0]:best=(score,x.copy(),hh, len(doc['polar'])-1)
        _,params,hh,ident=best;doc['chosen_polar']=ident
        tc=[0.,.5,1.];L,s0,s1=plan['material']
        def cones(grid,r,nn):
            m,ports=model(hh,tc,grid,r);coll=[];components=[]
            for j,t in enumerate(tc):
                e=.30*(1-t);gg=(np.arange(640)+.5)*2*np.pi/640
                ca=brentq(lambda z:np.hypot(np.sin(z+e*np.cos(2*gg)),2*e*np.sin(2*gg)).mean()-.9,.74,1.26)
                c=join.geom.Cone(host.center,host.matrix,host.Q,[.98,1.22,ca,e,0.,0.],s0,s1)
                X,N,P,O=m.material(params,j)
                # The lower hard points are supplied once; ConePose includes their reflection.
                positive=m.W[:,2]>=0
                comp=coneopt.ConePose(c,(X,N),(m.rim,X[-grid[0]:]),(m.W[positive],m.NW[positive]),r,
                                      R-.0006 if j==0 else None,np.zeros(3),nn)
                coll.append(comp);components.append(c)
            return plane.ThreeCones(coll,[m.plane]*3,params),components,m,ports
        low,_,_,_=cones(plan['cone_grid'],plan['work_radius'],plan['cone_angles'])
        high,components,ms,ports=cones(plan['cone_held'],plan['work_radius'],plan['cone_angles_held'])
        winner=None
        for seed in plan['cone_seeds']:
            z,fit=low.optimize(np.asarray(seed),plan['cone_steps']);stats=high.values(z,True)
            row=dict(seed=seed,parameters=z.tolist(),fitted=fit,held=stats);doc['cone'].append(row);write()
            if winner is None or stats['peak']<winner[0]:winner=(stats['peak'],z,len(doc['cone'])-1)
        _,z,ident=winner;doc['chosen_cone']=ident
        # The normal sign of these parametrized conical bands is Xu times Xs, consistent with the true cuffs.
        outputs=[];allFields=[[],[]];ug=np.arange(400)*2*np.pi/400;wl=lower(np.zeros_like(ug),ug)
        for j,t in enumerate(tc):
            origin=components[j];vp=high.models[j];rays,_,apex,rot=vp.position(z[j])
            # Use exactly one spatial rotation for both cone and all its attached boundary jets.
            mat=rot@origin.R;cen=apex-origin.depth*mat[:,2]
            cn=join.geom.Cone(cen,mat.tolist(),[],[origin.lo,origin.hi,origin.theta,origin.e,0.,0.],s0,s1)
            X,N,P,O=ms.material(params,j);cp=ports[j]
            def capjet(s,u):
                Z=cp.collar(s,u,L,beta,cfg['offset_caps']['sample']);Z[0]-=cp.final;Z=Z@O.T;Z[0]+=P
                return Z
            top=capjet(np.full_like(ug,L),ug)
            seam=min(.0021,.4*float(n['t'][ring+1]-n['t'][ring])/s0)
            world=join.Cartesian(cn,L,ug,wl,top,dict(seam=seam))
            A,B=(cn.jets(np.full_like(ug,sv),ug) for sv in (s0,s1))
            target0=(wl[0].mean(axis=0)+A[0].mean(axis=0))/2
            target1=(top[0].mean(axis=0)+B[0].mean(axis=0))/2
            world.legs=[Guided(ug,wl,A,0.,s0,target0,1.12),Guided(ug,B,top,s1,L,target1,.84)]
            part=[]
            for l,(nt,na) in enumerate(plan['whole_layouts']):
                v=np.unique(np.r_[np.linspace(0,L,nt),s0+np.arange(-12,13)*seam*s0/9,s1+np.arange(-12,13)*seam*(L-s1)/9])
                s,u=np.meshgrid(v,2*np.pi*(np.arange(na)+.32*l)/na,indexing='ij')
                b=np.zeros((6,)+s.shape+(3,));bot=s<=2.01*seam*s0;up=s>=L-2.01*seam*(L-s1)
                b[:,bot]=lower(s[bot],u[bot]);b[:,up]=capjet(s[up],u[up])
                W,_=world.field(s,u,b)
                if j==0:W,ambient=join.radial_image(W,np.zeros(3),R,dr)
                else:ambient=dict(moved=0)
                hard=(np.vstack((ms.W,X)),np.vstack((ms.NW,N)))
                observed=S.parent.actual(W,hard,0.)
                part.append(dict(geometry=observed,ambient=ambient,
                       jets=[np.max(abs(W[:,0]-lower(s[0],u[0])),axis=(1,2)).tolist(),
                             np.max(abs(W[:,-1]-capjet(s[-1],u[-1])),axis=(1,2)).tolist()],
                       field=save(f'full-polar-solid-world-{j}-{l}.npz',s=s,u=u,W=W)))
                allFields[l].append(W)
            outputs.append(dict(t=t,cone_apex=cn.apex.tolist(),layouts=part))
            doc['actual_worlds']=outputs;write()
        doc['common_metrics']=[spectrum(v) for v in allFields]
        doc['status']='complete';doc['scope']='The earlier pole/plane and the compact whole-cap enclosure are directed. All remaining samples, nonlinear placements, shared full tensor measurements and new joining surfaces are physical numerical candidates. The cone metric is exact for the implicitly normalized spherical curve. The actual numerical cone evaluation records an approximating constant angle.';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
