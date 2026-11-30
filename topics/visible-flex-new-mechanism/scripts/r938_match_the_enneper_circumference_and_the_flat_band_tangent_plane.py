"""Matched-circumference Enneper layers, geometrically admissible tangent planes, and active extrema."""
import numpy as np
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
    RB,FLAT,ZTOP,EDGE,END,material,TAU,ROUNDING)
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import dot,stack_terms
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import (
    PatchGrid,product,unit,norm,window,hardcloud)
from r938_normalized_middle_curve_and_two_independent_meridian_bending_planes import MID
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate

DCAP=10*(TAU+ROUNDING*np.sqrt(2.))

def enneper(s,p):
    d,du,dd=material(s)
    r=2/np.sqrt(3.)*np.sinh(np.arcsinh(1.5*np.sqrt(3.)*d)/3)
    rs=du/(1+3*r*r);rss=(dd-6*r*rs**2)/(1+3*r*r)
    if np.max(np.abs(r+r**3-d))>3.e-14:raise ArithmeticError('failed circumference inversion')
    r,rs,rss=[v[:,None] for v in (r,rs,rss)]
    p=p[None,:];co=np.cos(p);si=np.sin(p);c3=np.cos(3*p);s3=np.sin(3*p);c2=np.cos(2*p);s2=np.sin(2*p)
    vec=lambda *v:np.stack(np.broadcast_arrays(*v),axis=-1)
    X=vec(r*co-r**3*c3/3,r*si+r**3*s3/3,r*r*c2)
    Er=vec(co-r*r*c3,si+r*r*s3,2*r*c2)
    Ep=vec(-r*si+r**3*s3,r*co+r**3*c3,-2*r*r*s2)
    Err=vec(-2*r*c3,2*r*s3,2*c2)
    Erp=vec(-si+3*r*r*s3,co+3*r*r*c3,-4*r*s2)
    Epp=vec(-r*co+3*r**3*c3,-r*si-3*r**3*s3,-4*r*r*c2)
    return np.stack((X,rs[...,None]*Er,Ep,rs[...,None]**2*Err+rss[...,None]*Er,
                     rs[...,None]*Erp,Epp),axis=2)

def pose_options(previous,available,region,reference,settings):
    hard,wall=hardcloud();options=[]
    choices=[previous]+[row['anchor'] for row in available if row.get('anchor') is not None]
    den=region['scale'];src=reference.old
    ai=int(np.flatnonzero(reference.s==EDGE)[0]);bi=int(np.flatnonzero(reference.s==END-FLAT)[0])
    for branch in region['branches']:
        if branch['branch']!='outside':continue
        for margin,box,tag in branch['examples_satisfying_selected_inequalities'][:4]:
            x,y,z,D=[int(v[0])/den for v in box];rad=.1*D
            for phase in (np.pi/4,np.pi/2,np.pi):
                for sign in (-1.,1.):
                    W=np.array((sign*x,y,z));P=rotate(W,-phase)
                    da,db=[norm(P-src[i,0,0]) for i in (ai,bi)]
                    if da>1.000001*(MID-EDGE) or db>1.000001*(END-FLAT-MID):continue
                    clear=min(norm(W-Q+rad*nn).min() for Q,nn in (hard,wall))-.4*D
                    if clear<=0:continue
                    choices.append(dict(branch='outside',anchor_phase0=P.tolist(),target_point=W.tolist(),
                       nominal_diameter=D,phase_radians=phase,source_normal=previous['source_normal'],
                       T=previous['T'],V=previous['V'],hard_sample_clearance=float(clear),
                       endpoint_chords_at_the_actual_phase=[float(da),float(db)],
                       directed_selected_margin_units=int(margin),source_box_limiting_label=tag))
    seen=set()
    for c in choices:
        P=np.array(c['anchor_phase0']);W=np.array(c['target_point']);key=tuple(P)
        if key in seen:continue
        seen.add(key);D=c['nominal_diameter'];radius=.1*D
        if c['branch']!='outside' or np.linalg.norm(P)<1.60:continue
        own=np.vstack((hard[0]-radius*hard[1],wall[0]-radius*wall[1]))
        er=unit(np.r_[P[:2],0.]);et=np.cross([0.,0.,1.],er)
        best=None
        for z in np.arange(-14,15)/20:
            for v in np.arange(-7,8)*np.pi/36:
                n=np.sqrt(1-z*z)*(np.cos(v)*er+np.sin(v)*et)+z*np.array([0.,0.,1.])
                plane=max(0.,abs((P-[0.,0.,ZTOP])@n)-(RB-FLAT)*norm(n[:2]))
                # At this actual interior material label, a full isometric flat component
                # requires a tangent plane reaching the unit-length right wing.
                if plane>settings['max_plane_distance']:continue
                inward=P-radius*n;outward=P+radius*n
                slack=min(norm(W-inward)-.4*D,D-2*radius-norm(own-inward).max(),
                          norm(own-outward).min()-2*radius)
                slack=min(slack,c['hard_sample_clearance'])
                if best is not None and slack<=best[0]:continue
                tangent=np.asarray(c['T'])+np.cross(np.asarray(c['V']),n)
                tangent=tangent-(tangent@n)*n
                if norm(tangent)<1e-9:continue
                T=unit(tangent);V=np.cross(n,T)
                best=(slack,{**c,'source_normal':n.tolist(),'T':T.tolist(),'V':V.tolist(),
                     'right_opening_plane_distance':float(plane),'new_source_margin':float(slack),
                     'previous_source_normal':c['source_normal']})
        if best is not None:options.append(best)
    if not options:raise ValueError('no nonvertical admissible source plane')
    options.sort(key=lambda z:-z[0])
    selected=[]
    for score,c in options:
        if any(norm(np.asarray(c['anchor_phase0'])-np.asarray(v['anchor_phase0']))<.06 for v in selected):continue
        selected.append(c)
        if len(selected)==settings['pose_count']:break
    return selected

class CollarGrid(PatchGrid):
    def reset(self,offer,old_q,inner,outer):
        self.set_patch(offer)
        base=self.retain+self.B@old_q.reshape(-1,3)
        values=enneper(self.s,self.phi)
        vals=window(self.s-EDGE,inner,outer);zeros=np.zeros((len(self.s),self.na))
        lift=lambda a:np.broadcast_to(a[:,None],zeros.shape)
        w=(lift(vals[0]),lift(vals[1]),zeros,lift(vals[2]),zeros,zeros)
        if EDGE+outer>=MID-offer['inner_radial']:raise ValueError('collar would touch the exact plane sector')
        self.retain=base+product(w,np.moveaxis(values-base,2,0))
        # The new repair still has all the original free XYZ modes on the collar.
        # Store the actual hard area and circumferential match, including at the join.
        self._added.cache_clear()

def top_rows(ob,buf,amount):
    b=ob.b;y=ob.Y;g=ob.g
    _,t,v,tt,tp,pp=np.moveaxis(y,1,0)
    s=np.repeat(g.s,g.na);d=np.repeat(g.d,g.na);act=(s>EDGE)&(s<g.s[-1]-FLAT)
    e=dot(t,t);f=dot(t,v)/d;h=dot(v,v)/d**2;diff=np.stack((e-1,f,h-1))
    # The maximum for each of the three actual Gram entries has its own active set.
    for part in range(3):
        score=np.where(act,abs(diff[part]),-np.inf)
        idx=np.argsort(score)[-min(amount,np.count_nonzero(act)):]
        T=t[idx];V=v[idx];D=d[idx,None]
        terms=({1:2*T},{1:V/D,2:T/D},{2:2*V/D**2})[part]
        buf.add('signed extremal '+('E','F','G')[part],stack_terms(b,idx,terms),diff[part,idx],1.3/np.sqrt(len(idx)))
    shortlist=(s>EDGE)&(s<.33)
    for k,(raw,terms) in enumerate(((2*dot(t,tt),{1:2*tt,3:2*t}),
                ((dot(tt,v)+dot(t,tp))/d,{1:tp/d[:,None],2:tt/d[:,None],3:v/d[:,None],4:t/d[:,None]}))):
        idx=np.argsort(np.where(shortlist,abs(raw),-np.inf))[-min(amount,np.count_nonzero(shortlist)):]
        jt={i:a[idx] for i,a in terms.items()}
        buf.add(('short-layer signed derivative of E','short-layer signed derivative of F numerator')[k],
                stack_terms(b,idx,jt),raw[idx],.12/np.sqrt(len(idx)))
    if ob.D>DCAP-.055:
        buf.add('true diameter under the unchanged curved shoulder',ob.jd,ob.D-(DCAP-.035),12.)
    # For this source's proven exterior-only branch keep the competing actual inward
    # centers on the opposing body, beyond the single nearest previously used center.
    row=max(ob.r['both_patch_orders'],key=lambda r:r['actual_ratio'])
    j=row['source_phase'];k=row['target_phase'];a=row['source']
    W=ob.states[j][0][a];Q,N=ob.states[k][:2];radius=.1*ob.D
    delta=W-Q+radius*N;dist=norm(delta);ids=np.argsort(dist)[:amount]
    for i in ids:
        if dist[i]>=.42*ob.D or dist[i]<1.e-13:continue
        vv=delta[i]/dist[i]
        J=ob.point(j,a,vv)-ob.point(k,int(i),vv,-radius*vv)+.1*(vv@N[i])*ob.jd
        buf.add('active outside witness to an actual inward center',J/ob.D-dist[i]*ob.jd/ob.D**2,
                dist[i]/ob.D-.4,2.4/np.sqrt(len(ids)))
