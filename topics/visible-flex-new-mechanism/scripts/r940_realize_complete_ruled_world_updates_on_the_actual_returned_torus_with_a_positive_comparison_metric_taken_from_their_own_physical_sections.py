"""Reprice complete changed tori against their own fixed mean of physical time sections."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from affine_conformal_rows import Periods
from integrable_rotating_cylinder_world import physical_jets
from finite_cylindrical_world_cones import shape,shape_derivative,period_data
from actual_integrable_bent_cylinder_torus_step import (
    parent, designs, support_table, apply, safe_motion, context_at, points, Basis,
    SH, digest, period_record, distances, report)
from common_ruled_auxiliary import RuledWorld
from exact_mean_gram_window import SectionAverage, whitening, differential

DEN=2**26


class PhysicalParent:
    def __init__(self,p):
        self.K,self.ts,self.g,self.older,self.layers,self.oldref,self.patches,self.proof,stored,self.gn=parent(p)
        prec=json.loads((p/'full_world_shape_and_tensor_window_for_rotating_integrable_material_cylinders_on_the_registered_torus.json').read_text())
        data=np.load(p/'compact_bent_cylinder_world_and_its_one_per_gain_time_independent_material_tensor.npz')
        if prec['parent']!=digest(self.K) or str(data['parent'])!=digest(self.K):
            raise ArithmeticError('incorrect underlying torus for integrated disks')
        self.index=prec['physical_selection']
        extra=p/'previously_unchecked_true_cylindrical_geometry_at_every_eligible_metric_peak_gain.json'
        if extra.exists():
            extra=json.loads(extra.read_text())
            if extra['raw_parent']!=str(data['parent']) or extra['origin']!=48465574886 or self.index is not None:
                raise ArithmeticError('wrong physical parent of the independent metric-peak pricing')
            self.index=extra['physical_selection']
            if self.index is not None and self.index not in extra['qualified']:
                raise ArithmeticError('unqualified local physical gain')
        index=0 if self.index is None else self.index
        self.c=data['coefficients'][index]/int(data['denominator'])
        self.endpoint=prec['endpoint_bounds'][index]
        from integrable_rotating_cylinder_world import quaternion_matrix
        if int(data['quaternion_denominator'])!=2**40 or float(data['radius'])!=3/64:
            raise ArithmeticError('different saved cylindrical geometry convention')
        for i,patch in enumerate(self.patches):
            if not np.array_equal(patch.center,data['centers'][i]):
                raise ArithmeticError('material centers of the actual disk parent')
            patch.axis_ticks=data['integer_material_axes'][i].copy()
            axis=patch.axis_ticks.astype(float);axis/=np.linalg.norm(axis)
            orient=int(data['material_orientation'][i])
            if orient not in (-1,1):raise ArithmeticError('actual material-axis orientation')
            patch.v=np.stack((axis,orient*np.array([-axis[1],axis[0]])))
            patch.S=quaternion_matrix(data['integer_base_quaternions'][i])
            patch.curve.t=data['rotation_times'];patch.curve.q=data['integer_rotation_quaternions'][i].copy()
        self.area_basis=Basis(points((97,109),.437),*SH,1)
        self.qh=stored['held_material']
        self.axes=data['integer_rotation_quaternions']
        self.times=data['rotation_times']
        self.bound=json.loads((p/'bound_complete_physical_parent.json').read_text())

    def jets(self,t,q):
        W=physical_jets(self.K,self.ts,t,context_at(self.g,self.ts,t,self.layers),q,self.area_basis)
        if self.index is not None:
            local=support_table(self.patches,q)
            W=apply(W,designs(self.patches,t,local),self.c)
        return W


def mean_reference(B,rule,q,indices):
    loc=rule.material(q);sections=[]
    for j in indices:
        t=B.ts[j]
        sections.append((B.jets(t,q)[:,1:3],rule.design(t,loc)[:,1:3]))
    H=np.mean([T@T.swapaxes(-1,-2) for T,_ in sections],axis=0)
    L=whitening(H)
    dH=np.mean([differential(T,E,L) for T,E in sections],axis=0)
    return H,dH,loc,sections


def metric_for(sections,c):
    res=None
    for T,E in sections:
        S=T+E@c
        G=S@S.swapaxes(-1,-2)
        if res is None:res=G
        else:res+=G
    return res/len(sections)


def marked_bounds(B,rule,tick):
    # The rational upper constants for the derivative-normalized Fourier
    # modes use pi>3 and |wave|>=max(|i|,|j|). This remains valid even
    # if the preceding floating point screening used the actual irrational pi.
    bound=arb(0);S=arb(61)/100
    for i,x in enumerate(tick):
        if i<3:m=S
        elif i<6:m=S*S/2
        else:m=arb(1)/(6*int(np.max(abs(rule.waves[(i-6)//2]))))
        bound+=m*abs(arb(int(x)))/DEN
    b=bound.upper();p=B.endpoint;D=arb(p['initial_diameter']);upper=(D+2*b).upper()
    sign=[((arb(x)*D.lower()-2*b)/upper).lower() for x in p['signed']]
    return dict(displacement=str(b),diameter=str(upper),signed=list(map(str,sign)),image=str((arb(p['image'])-2*b).lower()))


def H_and_area(T,grid,classes,B=None):
    if B is None:
        P=Periods(T.reshape(*grid,2,3))
        return P.H,float(P.density.mean())
    allidx=np.arange(len(T));D=np.zeros((len(T),6,3,B.shape[-1]));D[:,1:3]=B
    H,h,J=period_data(T,grid,classes,[(allidx,D)])
    raw=T@T.swapaxes(-1,-2)
    density=np.sqrt(np.linalg.det(raw));inv=np.linalg.inv(raw)
    grad=(density[:,None,None]*(inv@T))/(len(T)*density.mean())
    darea=np.einsum('pia,piaw->w',grad,B)
    return H,np.r_[h,np.log(density.mean())],np.vstack((J,darea))


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=165
    B=PhysicalParent(p);ts=B.ts
    from integrable_rotating_cylinder_world import quaternion_matrix
    rotations=np.stack([quaternion_matrix(q) for q in B.axes[0]])
    k=.25+.92*np.sin(np.pi*B.times)-.52*np.cos(2*np.pi*B.times)
    waves=np.array([[1,0],[0,1],[1,1],[1,-1],[2,1],[1,2],[2,-1],[1,-2]])
    rule=RuledWorld(B.times,rotations,waves,[.43,-.73],k)
    test=rule.audit(points((7,9),.523),.673)
    ids=[0,77,140,164,244,len(ts)-1]
    times=np.unique(np.r_[ts[::17],ts[ids],ts[[1,2,3,191,192,193,194,292]],(np.arange(21)+.531)/21])
    q=points((29,35),.317);H,dH,loc,sections=mean_reference(B,rule,q,ids)
    program=SectionAverage(H,dH,rule.sup_weights(),ids)
    mass=np.sqrt(np.linalg.det(H));mass/=mass.sum()*len(times)
    geo=points((39,45),.427);lg=rule.material(geo)
    hh=(31,37);ph=points(hh);lh=rule.material(ph)
    angle=np.arange(9)*np.pi/9
    vec=np.stack((np.cos(angle),np.sin(angle)),axis=1)
    radius=float(arb(B.endpoint['initial_diameter']).upper())/10
    responses=[];focal=[]
    for t in times:
        W=B.jets(t,q);load=rule.design(t,loc);program.add(W[:,1:3],load[:,1:3],mass)
        Y=B.jets(t,geo);ag=rule.design(t,lg)
        vals,aux=shape(Y,B.g['fun'],radius)
        indices=np.argsort(vals.ravel())[-36:]
        grad=shape_derivative(Y,aux,np.arange(len(Y)),ag,radius).reshape(-1,rule.count)[indices]
        v=vals.ravel()[indices];tol=np.maximum(.9993,v+4e-6)
        pad=2*v[:,None]*rule.sup_weights()/(10*radius)
        program.add_upper(tol-v,grad,pad)
        focal.append(vals.max(0))
        Wh=B.jets(t,ph)[:,1:3];force=rule.design(t,lh)[:,1:3]
        responses.append(H_and_area(Wh,hh,vec,force)[1:])
    values=np.stack([r for r,J in responses]);J=np.stack([J for r,J in responses])
    for col in range(values.shape[1]):
        high=np.argmax(values[:,col]);low=np.argmin(values[:,col])
        gap=values[high,col]-values[low,col]
        derivative=J[high,col]-J[low,col]
        if col==values.shape[1]-1:
            # The previous physical return may already be exceptionally close
            # in area. Preserve this actual row rather than dividing by its gap.
            program.add_upper([max(.00015,.08*gap)],derivative[None])
            program.add_upper([max(.00015,2*gap)],-derivative[None])
        else:
            program.add_period(np.array([gap]),derivative[None],.14)
    direction,solver=program.optimise(.009,control_limit=.27,rounds=18)
    gains=[0.,1.,.5,.25,.125,.0625];ticks=np.rint(np.array(gains)[:,None]*direction*DEN).astype(np.int64);Cs=ticks/DEN
    marks=[marked_bounds(B,rule,v) for v in ticks]
    print('actual ruled common-mean three-Gram fit',solver,test,flush=True)
    held=points((53,61),.629);qx=np.vstack((held,B.qh));H0,cross,local,ss=mean_reference(B,rule,qx,ids)
    reference=[metric_for(ss,c) for c in Cs]
    L=[whitening(v) for v in reference]
    mass=np.stack([np.sqrt(np.linalg.det(v[:len(held)])) for v in reference]);mass/=mass.sum(1)[:,None]
    heldtime=np.unique(np.r_[ts,B.older,(np.arange(109)+.661)/109])
    wt=np.diff(np.r_[0.,.5*(heldtime[1:]+heldtime[:-1]),1.])
    peak=np.zeros((len(Cs),2));rms=np.zeros(len(Cs))
    for t,w in zip(heldtime,wt):
        T=B.jets(t,qx)[:,1:3];E=rule.design(t,local)[:,1:3]
        for i,c in enumerate(Cs):
            U=L[i]@(T+E@c);V=U@U.swapaxes(-1,-2)-np.eye(2);ev=np.linalg.eigvalsh(V)
            peak[i]=np.maximum(peak[i],[-ev[:,0].min(),ev[:,1].max()])
            rms[i]+=w*(mass[i]@np.sum(V[:len(held)]**2,axis=(1,2)))
    rms=np.sqrt(rms)
    hh=(49,55);qh=points(hh);loc=rule.material(qh);hh0,_,_,hs=mean_reference(B,rule,qh,ids);href=[]
    for c in Cs:
        G=metric_for(hs,c);T=np.zeros((len(G),2,3));T[:,:,:2]=np.linalg.cholesky(G)
        href.append(Periods(T.reshape(*hh,2,3)).H)
    jt=np.unique(np.r_[times,ts[::6],(np.arange(49)+.677)/49]);period=[[] for c in Cs];areas=[[] for c in Cs];bad={}
    for t in jt:
        T=B.jets(t,qh)[:,1:3];E=rule.design(t,loc)[:,1:3]
        for i,c in enumerate(Cs):
            if i in bad:continue
            try:h,a=H_and_area(T+E@c,hh,vec)
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                if not i:raise
                bad[i]=[float(t),str(exc)];continue
            period[i].append(h);areas[i].append(a)
    scores=[]
    for i,hs in enumerate(period):
        if i in bad:scores.append(None);continue
        U=np.array(hs);a=np.array(areas[i])
        scores.append([float(distances(U,href[i]).max()),*period_record(U,jt,ts),
                       float(np.log(a.max()/a.min())),float(distances(U[-1:],U[0])[0])])
    candidates=[i for i in range(1,len(Cs)) if np.max(abs(Cs[i]))>0 and peak[i].max()<peak[0].max()-1e-7 and rms[i]<rms[0]-1e-7
        and scores[i] is not None and scores[i][1]<scores[0][1] and scores[i][0]<=scores[0][0]+.0001
        and scores[i][-2]<scores[0][-2]+.0003 and min(map(arb,marks[i]['signed']))>arb(3)/10 and arb(marks[i]['image'])>0]
    geometry={};chosen=None
    if candidates:
        geo=np.vstack((geo,points((53,61),.713)));lg=rule.material(geo)
        gt=np.unique(np.r_[jt,ts[::2],ts[190:197],(np.arange(71)+.873)/71])
        for i in [0,*candidates]:geometry[i]=np.zeros(4)
        for t in gt:
            Y=B.jets(t,geo);E=rule.design(t,lg)
            for i in geometry:
                r=float(arb(marks[i]['diameter']).upper())/10
                try:geometry[i]=np.maximum(geometry[i],shape(Y+E@Cs[i],B.g['fun'],r)[0].max(0))
                except (ArithmeticError,np.linalg.LinAlgError):
                    if not i:raise
                    geometry[i][:]=1e10
        accepted=[i for i in candidates if geometry[i].max()<1]
        if accepted:chosen=min(accepted,key=lambda i:(peak[i].max(),rms[i]))
    result=dict(input_run=B.bound,parent=digest(B.K),incoming_integrated_disk_index=B.index,
                controls=rule.count,reference_knots=ids,geometry_radius_denominator=10,audit=test,
                quadratic_solver=solver,gains=gains,physical_selection=chosen,fixed_mean_spectrum=peak.tolist(),
                rms=rms.tolist(),harmonic_area_prices=scores,endpoint_bounds=marks,phase_count=len(heldtime),
                material_count=len(qx),geometry={str(k):v.tolist() for k,v in geometry.items()},period_failures=bad)
    np.savez_compressed(o/'genuine_ruled_world_and_its_frozen_physical_section_mean_metric.npz',
                        ticks=ticks,denominator=DEN,old_world=digest(B.K),incoming_disk=B.index if B.index is not None else -1,
                        rotation_time=rule.times,rotation_quaternions=rule.rotation.q,curvature=rule.curvature,
                        waves=waves,phase_shift=rule.shift,reference_knots=ids,held_time=heldtime,held_material=qx,
                        harmonic_times=jt,area_table=np.array([a if len(a)==len(jt) else list(np.full(len(jt),np.nan)) for a in areas]))
    report(o,'the_new_ruled_worlds_and_their_actual_positive_mean_section_metrics_on_the_registered_torus.json',result)
    print('actual full ruled fields and two-sided spectrum, area, marked period and geometry',result,flush=True)

if __name__=='__main__':main()
