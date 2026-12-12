"""Follow the same actual triangular barycenters through three physical changes of the sphere."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r940_lower_bound_the_true_marked_spherical_intrinsic_distance_by_a_global_calibration_on_a_projecting_triangle_sphere as cal

cert=cal.cert;fit=cert.fit;tube=cert.tube;dy=cert.dy
dot=cert.dot;plus=cert.plus;unit=cert.unit;length=cert.length


def make_base(root,model):
    def get(name):return np.load(next(root.rglob(name)))
    axes=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')['axes']
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    P=model.P
    S=tube.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    (area,mean),_,_=tube.initial.price.true_moments(S[:,:,-1]);ref=mean**2-4*arb.pi()*area
    off=dy(float(bal['offset']))+dy(float(frozen['offset']))
    out=[]
    for i in range(2):
        (A,M),_,_=tube.initial.price.true_moments(S[:,:,i])
        sc=(ref/(M**2-4*arb.pi()*A)).sqrt();q=off+(mean-sc*M)/(4*arb.pi())
        out.append(dict(axes=[cert.vdy(a) for a in axes],field=cert.vdy(P[i]),normalization=(sc,q)))
    return out


def exact_peak_field(peak,t):
    # The time kernel is evaluated as a true exponential of exact stored inputs.
    w=dy(float(peak['time_width']));self=cert.Gaussian([],[],float(peak['width']))
    self.z=[cert.vdy(a) for a in peak['centers']];self.a=[]
    for u,h,v in zip(peak['time_centers'],peak['scalars'],peak['directions']):
        factor=dy(float(h))*(-((t-dy(float(u)))/w)**2/2).exp()
        self.a.append(cert.scaled(cert.vdy(v),factor))
    self.mass=sum(length(a).upper() for a in self.a)
    self.lip=(-arb(1)/2).exp()*self.mass/self.var.sqrt();self.hess=self.mass/self.var
    return self


def current_stages(data):
    first,last,route,peak=data
    split=int(last['split']);cuts=[slice(None,split),slice(split,None)]
    profiles=peak['profiles'];scales=peak['field_scales']
    st=[]
    for i,j in [(0,0),(1,-1)]:
        r=profiles[j]
        stage0=cert.Gaussian(first['centers'],i*first['coeff'],float(first['width']))
        stage1=cert.Gaussian(last['centers'][cuts[i]],scales[i]*last['coeff'][cuts[i]],float(last['width']))
        st.append([(stage0,dy(r[6]),dy(r[7])),(stage1,dy(r[8]),dy(r[9])),
                   (exact_peak_field(peak,arb(i)),dy(r[4]),dy(r[5]))])
    return st


def propagate(e,z,stages,R):
    trace=[]
    for g,s,q in stages:
        Rraw=g.reach(R)
        if not Rraw>q.abs_upper():raise ArithmeticError(('parallel wider than certified stage',str(q),str(Rraw)))
        L=1+g.lip
        e=s*(L*e+g.hess*z*z/2+q.abs_upper()*L*z/Rraw)
        z=s*L*(1+q.abs_upper()/Rraw)*z
        R=s*(Rraw-q.abs_upper())
        trace.append((e,z,R))
    return trace


def all_time_radius(stages,peak,R):
    history=[]
    for j in range(3):
        two=[s[j] for s in stages];sig=two[0][0].var.sqrt()
        if j<2:mass=max(w[0].mass.upper() for w in two)
        else:mass=sum(dy(float(h)).abs_upper()*length(cert.vdy(v)).upper() for h,v in zip(peak['scalars'],peak['directions']))
        a=(-arb(1)/2).exp()*mass/sig;b=mass/(sig*sig)
        if not a<1:raise ArithmeticError('global ambient derivative crosses one')
        raw=(1-a)**2/((1+a)/R+b)
        s=min(w[1].lower() for w in two);q=max(w[2].abs_upper() for w in two)
        if not raw>q:raise ArithmeticError('no certified common tube for this normalization')
        R=s*(raw-q)
        history.append(str(R))
    return R,history


def exactly_cover(base,stages,level,net,R):
    raw=fit.bank.old.lat.loop.joint.sphere(level)[0]
    tri=cal.faces_at(raw);rays=[unit(cert.vdy(v)) for v in raw]
    cal.verify_oriented_sphere(tri,rays)
    old=[];final=[]
    for v in raw:
        z,N=cal.enclose_geometry(v,base,[])
        old.append(z)
        for g,s,q in stages:
            z,N=g.apply(z,N);z=cert.scaled(plus(z,N,q),s)
        final.append(z)
    Q=1<<26
    centers=np.asarray([[int(round(float(v.mid())*Q)) for v in z] for z in final],dtype=np.int64)
    center_error=0
    for z,p in zip(final,centers):
        eu=sum((v-arb(int(k))/Q).abs_upper()**2 for v,k in zip(z,p)).sqrt()
        center_error=max(center_error,math.ceil(cal.upper(eu)*Q)+1)
    radii=np.zeros(len(final),dtype=np.int64);maxe=0.;maxh=0.;minwind=1e3
    for ids in tri:
        pts=[old[i] for i in ids];edges=[plus(pts[(i+1)%3],pts[i],-1) for i in range(3)]
        h2=max(dot(edge,edge).upper() for edge in edges)
        if not h2<R*R:raise ArithmeticError('parent triangulation still too coarse')
        v=h2/3;e=v/(R+(R*R-v).sqrt());z=(v+e*e).sqrt()
        direction=unit([sum(rays[i][k] for i in ids) for k in range(3)])
        wind=min(dot(direction,vv).lower() for vv in pts)-e
        if not wind>0 or not all(dot(direction,rays[i])>0 for i in ids):raise ArithmeticError('source winding cannot be transferred')
        final_e=propagate(e,z,stages,R)[-1][0]
        rad=math.ceil(Q*cal.upper(final_e))+center_error
        radii[ids]=np.maximum(radii[ids],rad)
        maxe=max(maxe,cal.upper(final_e));maxh=max(maxh,cal.upper(h2.sqrt()));minwind=min(minwind,cal.lower(wind))
    # The integer net samples unit directions on six cube faces (opposite pairs coincide for width).
    # Angular covering radius <=sqrt(2)/net follows by differentiating normalized cube coordinates.
    dirs=set()
    for i in range(-net,net+1,2):
        for j in range(-net,net+1,2):
            dirs.update([(net,i,j),(i,net,j),(i,j,net)])
    biggest=arb(0)
    for d in sorted(dirs):
        n2=sum(int(x)**2 for x in d);ceilnorm=math.isqrt(n2)
        if ceilnorm**2<n2:ceilnorm+=1
        v=centers@np.asarray(d,dtype=np.int64);rr=ceilnorm*radii
        wd=arb(int(np.max(v+rr)-np.min(v-rr)))/(Q*arb(n2).sqrt())
        biggest=biggest.union(wd).upper()
    globalD=biggest/(1-arb(1)/net**2)
    return globalD,dict(level=level,triangles=len(tri),max_parent_edge=maxh,largest_propagated_error=maxe,
                        smallest_winding_margin=minwind,diameter_upper=cal.upper(globalD),
                        maximum_center_uncertainty=center_error/Q,direction_count=len(dirs))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=144
    get=lambda name:np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz');last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
    model=fit.bank.old.Actual(root,cfg);base=make_base(root,model);stages=current_stages((first,last,route,peak))
    R=arb('0.70997645');tubeR,history=all_time_radius(stages,peak,R)
    marks=[];chord=[]
    for i in (0,1):
        _,q,_=model.model.site(float(i),peak['marks'][i])
        marks.append([cal.enclose_geometry(v,base[i],stages[i])[0] for v in q])
        fine=fit.bank.old.lat.loop.joint.sphere(4)[0]
        # A sampled pair only selects two directions. Its final spatial length is enclosed afresh.
        q=fit.prior_points(model,first,float(i),fine,[1.,0.])[0]
        a,b=fit.farthest(q);_,v,_=model.model.site(float(i),fine[[a,b]])
        x=[cal.enclose_geometry(row,base[i],stages[i])[0] for row in v]
        chord.append(length(plus(x[0],x[1],-1)))
    amp=cert.three_labels(*marks,cert.positive_weights(peak['weights']))
    rep=dict(marked_lower=cal.lower(amp),terminal_chord_lower=cal.lower(chord[1]),whole_bridge_radius=cal.lower(tubeR),
             initial_chord_lower=cal.lower(chord[0]),stage_radii=history,diameter_audits=[])
    print('SIGNED TRIANGLE AND WHOLE PHYSICAL BRIDGE',rep,flush=True)
    for level in cfg['levels']:
        D,rec=exactly_cover(base[0],stages[0],level,cfg['direction_net'],R)
        rec['marked_margin']=cal.lower(amp-3*D/10)
        rec['unmarked_lower']=cal.lower((chord[1]-D)/2)
        rec['target_tube_proved']=bool(tubeR>D/10)
        rep['diameter_audits'].append(rec)
        print('DIRECTED TRANSFERRED ENTIRE INITIAL DIAMETER',json.dumps(rec),flush=True)
        (out/'directed-three-layer-sphere-diameter-marks-and-positive-tube.json').write_text(json.dumps(rep,indent=2)+'\n')
        if rec['marked_margin']>0 and rec['unmarked_lower']>0:break
if __name__=='__main__':main()
