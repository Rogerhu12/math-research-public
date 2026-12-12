"""Enclose the three marked points on both changed surfaces, a true tube, and their diameters."""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from flint import arb, ctx

import r940_change_both_physical_spheres_and_their_competing_marked_routes_while_recomputing_the_initial_diameter as fit
import r940_certify_the_marked_endpoints_and_actual_normal_tube_after_two_global_normal_circulation_steps as certified

dy=certified.dy
tube=certified.tube


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def plus(x,y,factor=1):
    return [a+factor*b for a,b in zip(x,y)]


def cross(x,y):
    return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]


def length(x):
    return sum((a*a for a in x),arb(0)).sqrt()


def scaled(x,a):
    return [a*b for b in x]


def unit(x):
    norm=length(x)
    if not norm>0:raise ArithmeticError('indeterminate normal')
    return scaled(x,1/norm)


def vdy(x):
    return [dy(float(b)) for b in x]


class Gaussian:
    def __init__(self,centers,coef,width):
        self.z=[vdy(x) for x in centers]
        self.a=[vdy(x) for x in coef]
        self.var=dy(float(width))**2
        self.mass=sum(length(a).upper() for a in self.a)
        self.lip=(-arb(1)/2).exp()*self.mass/self.var.sqrt()
        self.hess=self.mass/self.var
        if not self.lip<1:raise ArithmeticError('ambient bi-Lipschitz test')
        self.radius=max(length([sum(s*a[j] for s,a in zip(bits,self.a)) for j in range(3)]).upper()
                        for bits in product((-1,1),repeat=len(self.a)))/2
        self.shift=scaled([sum(a[j] for a in self.a) for j in range(3)],arb(1)/2)

    def apply(self,x,n):
        J=[[arb(int(i==j)) for j in range(3)] for i in range(3)]
        y=list(x)
        for z,a in zip(self.z,self.a):
            delta=plus(x,z,-1)
            g=(-dot(delta,delta)/(2*self.var)).exp()
            y=plus(y,a,g)
            for i in range(3):
                for j in range(3):J[i][j]-=a[i]*g*delta[j]/self.var
        cols=list(zip(*J))
        cof=[cross(cols[(j+1)%3],cols[(j+2)%3]) for j in range(3)]
        N=unit([sum(n[j]*cof[j][i] for j in range(3)) for i in range(3)])
        return y,N

    def reach(self,r):
        return (1-self.lip)**2/((1+self.lip)/r+self.hess)


def endpoint(base,n,steps):
    u,grad=certified.parent.initial.e.sphere_field(n,base['axes'],base['field'])
    N=unit(plus(scaled(n,u),grad));scale,offset=base['normalization']
    x=plus(scaled(n,scale/u),N,offset)
    for step,s,q in steps:
        y,N=step.apply(x,N)
        x=scaled(plus(y,N,q),s)
    return x


def positive_weights(arr):
    a=vdy(arr);size=sum(a)
    if any(not w>0 for w in a):raise ValueError('positive probability weights required')
    return [w/size for w in a]


def three_labels(x,y,w):
    def mean(pts):return [sum(q*z[j] for q,z in zip(w,pts)) for j in range(3)]
    x=[plus(v,mean(x),-1) for v in x];y=[plus(v,mean(y),-1) for v in y]
    energy=sum(q*(dot(a,a)+dot(b,b)) for a,b,q in zip(x,y,w))
    C=[[sum(q*a[i]*b[j] for a,b,q in zip(x,y,w)) for j in range(3)] for i in range(3)]
    signed_cof=[cross(C[(i+1)%3],C[(i+2)%3]) for i in range(3)]
    # Three centered labels lie in a plane, so only two singular values can be nonzero.
    nuclear=(sum(dot(v,v) for v in C)+2*sum(dot(v,v) for v in signed_cof).sqrt()).sqrt()
    return (energy-2*nuclear).sqrt()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    def get(name):return np.load(next(root.rglob(name)))
    model=fit.bank.old.Actual(root,cfg)
    original=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    updated=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    first=get('physical-shortcut-and-chord-correction.npz')
    last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    P=updated['physical'];axes=original['axes']
    if not np.array_equal(model.P,P):raise ValueError('unexpected physical parent')
    exact_axes=[vdy(row) for row in axes]
    S=tube.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    F=np.moveaxis(S[:,:,:len(P)],2,0);(a0,m0),_,_=tube.initial.price.true_moments(S[:,:,-1])
    ref=m0*m0-4*arb.pi()*a0
    off=dy(float(bal['offset']))+dy(float(frozen['offset']))
    base=[]
    for i in range(2):
        (a,m),_,_=tube.initial.price.true_moments(F[i])
        sc=(ref/(m*m-4*arb.pi()*a)).sqrt();q=off+(m0-sc*m)/(4*arb.pi())
        base.append(dict(axes=exact_axes,field=vdy(P[i]),normalization=(sc,q)))
    empty=Gaussian([],[],1.)
    first_end=Gaussian(first['centers'],first['coeff'],float(first['width']))
    prior_scale,prior_offset=[dy(v) for v in first['audit'][:2]]
    # This specifies a continuous normalization literally using the restored binary endpoints.
    prior_steps=[(empty,arb(1),arb(0)),(first_end,prior_scale,prior_offset)]
    base_r=arb('0.70997645');D_upper=arb('7.09976457')
    prior_r=min(arb(1),prior_scale.lower())*(first_end.reach(base_r)-prior_offset.abs_upper())
    split=int(last['split']);cent=last['centers'];coeff=last['coeff'].copy()
    cut=[slice(None,split),slice(split,None)]
    last_profiles=last['curve']
    actions=[('nine_accepted',np.array([1.,1.]),last_profiles[:,4:6])]
    optional=list(root.rglob('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz'))
    if optional:
        nxt=np.load(optional[0]);actions.append(('repaired',nxt['scales'],nxt['profiles'][:,3:5]))
    reports={}
    fine=fit.bank.old.lat.loop.joint.sphere(cfg['diameter_sample_level'])[0]
    for name,amp,profiles in actions:
        gs=[];pairs=[];raw_rays=[];labels=[]
        ss=[dy(profiles[k,0]) for k in (0,-1)]
        qq=[dy(profiles[k,1]) for k in (0,-1)]
        for i in range(2):
            # Store the selected rounded vectors, thereby fixing new marked RAW radial directions.
            # Their positive exact normalization is independent of the old numerical latitude table.
            _,tag_ray,_=model.model.site(float(i),last['marks'].reshape(2,3,3)[i])
            raw_rays.append(tag_ray.copy())
            step=Gaussian(cent[cut[i]],amp[i]*coeff[cut[i]],float(last['width']))
            gs.append(step);steps=[prior_steps[i],(step,ss[i],qq[i])]
            labels.append([endpoint(base[i],unit(vdy(z)),steps) for z in tag_ray])
            sq=[float(prior_steps[i][1].mid()),float(prior_steps[i][2].mid())]
            x,n=fit.prior_points(model,first,float(i),fine,sq)
            field=fit.mover.WorldFields(x,cent[cut[i]],float(last['width']))
            y,_,N,_=field.raw(amp[i]*coeff[cut[i]],n)
            sample=float(ss[i].mid())*(y+float(qq[i].mid())*N)
            a,b=fit.farthest(sample);_,dirs,_=model.model.site(float(i),fine[[a,b]])
            xx=[endpoint(base[i],unit(vdy(z)),steps) for z in dirs]
            pairs.append(length(plus(xx[0],xx[1],-1)))
        weights=positive_weights(last['weights'])
        marked=three_labels(*labels,weights)
        # Along the whole movie the second ambient coefficient sum is a convex combination of
        # the two endpoint sums. Use one worst-case derivative budget before the final parallel.
        lip=max(g.lip.upper() for g in gs);hess=max(g.hess.upper() for g in gs)
        rawr=(1-lip)**2/((1+lip)/prior_r+hess)
        r=min(s.lower() for s in ss)*(rawr-max(q.abs_upper() for q in qq))
        D=ss[0]*(D_upper+2*gs[0].radius+2*qq[0].abs_upper())
        haus=(pairs[1]-D)/2
        row={'certified_initial_upper':str(D),'actual_initial_chord':str(pairs[0]),'actual_terminal_chord':str(pairs[1]),
             'physical_macroscopic_lower':str(marked),'margin_against_true_initial_upper':str(marked-3*D/10),
             'diameter_gap':str(haus),'certified_complete_tube':str(r),'first_global_radius':str(prior_r),
             'weights':[str(v) for v in weights],'centered_displacement_radii':[str(v.radius) for v in gs],
             'end_scales':[str(s) for s in ss],'end_parallel':[str(q) for q in qq],
             'raw_marks':np.asarray(raw_rays).tolist(),'world_marks':[[[str(v) for v in x] for x in t] for t in labels],
             'target_tube_closed':bool(r> D/10),'strict_marked_motion':bool(marked>3*D/10),'strict_changed_image':bool(haus>0)}
        reports[name]=row
        print('DIRECTED BOTH CHANGED ENDPOINTS',name,json.dumps(row),flush=True)
        (out/'two-changed-spherical-endpoints-directed-three-labels-and-tube.json').write_text(json.dumps(reports,indent=2)+'\n')
if __name__=='__main__':main()
