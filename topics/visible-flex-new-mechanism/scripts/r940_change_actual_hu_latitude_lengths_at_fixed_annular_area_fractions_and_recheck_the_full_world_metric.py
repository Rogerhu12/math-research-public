"""Use the physical variations of latitude length at fixed cumulative area, along with both eigendirections of the full metric."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import linprog
import r940_release_both_the_radial_coordinate_and_the_latitude_phase_on_the_attained_double_hu_cap_by_exact_velocity_cones as reg

import r940_move_both_material_cap_sheets_using_the_two_directional_short_chord_windows_and_the_active_signed_rigid_witnesses as pair

ang=reg.angular
avg=ang.avg
peaks=ang.aligned.angular.peaks
tau=2*np.pi


def directions(r,z,nu):
    width=.16;Z=z.reshape(6,len(r),nu,3);fields=[]
    for center in np.linspace(.255,.875,9):
        x=(r-center)/width;y=np.maximum(1-x*x,0.)
        w=(y**4,-8*x*y**3/width,(48*x*x*y*y-8*y**3)/width**2)
        col=avg.multiply_weight(Z,w).reshape(z.shape)
        for axis in ([1.,1.,0.],[0.,0.,1.]):fields.append(col*np.array(axis)[None,None,:])
    return np.asarray(fields)


def area_leaf_response(z,D,r,nu):
    # Nearby material stations can represent the same integral abscissa after
    # normalization. Keep exact annular boundaries and distinct interior
    # stations for the area integral; the full spatial Gram still uses all tags.
    ids=np.flatnonzero((r>=reg.rad[0])&(r<=reg.rad[-1]));keep=[int(ids[0])]
    for i in ids[1:-1]:
        if r[i]-r[keep[-1]]>1e-9 and r[ids[-1]]-r[i]>1e-9:keep.append(int(i))
    keep.append(int(ids[-1]));ok=np.asarray(keep,int);p=r[ok]
    if len(p)<4:raise ArithmeticError('too few distinct material nodes for cumulative area')
    X=z.reshape(6,len(r),nu,3)[:,ok];V=D.reshape(len(D),6,len(r),nu,3)[:,:,ok]
    xr,xa=X[1:3]
    normal=np.cross(xr,xa);j=np.linalg.norm(normal,axis=-1);normal/=j[:,:,None]
    speed=np.linalg.norm(xa,axis=-1);T=xa/speed[:,:,None]
    dlen=np.einsum('ijk,dijk->di',T,V[:,2])*(tau/nu)
    dj=np.einsum('ijk,dijk->dij',normal,np.cross(V[:,1],xa)+np.cross(xr,V[:,2]))
    length=tau*speed.mean(axis=1);area=tau*j.mean(axis=1)
    darea=tau*dj.mean(axis=2);mass=cumulative_trapezoid(area,p,initial=0.)
    delta=cumulative_trapezoid(darea,p,axis=1,initial=0.);v=mass/mass[-1]
    dv=(delta-delta[:,-1:]*v)/mass[-1]
    dLdr=tau*np.mean(np.sum(T*X[4],axis=-1),axis=1)
    return v,length,dlen,dv,dLdr*mass[-1]/area


def restore(c,parent,make):
    bank,orbit,_=ang.construction(c,parent,make)
    ar=json.loads(next(parent.rglob('attained-hu-full-latitude-schur-windows-and-lifted-registered-worlds.json')).read_text())
    rr=json.loads(next(parent.rglob('true-radial-and-longitude-states-of-the-changed-complete-hu-caps.json')).read_text())
    tc=np.array(rr['time_knots']);states=np.array([np.zeros((len(reg.rad),2))]+[o['states'] for o in rr['lattice']])
    pc=(np.array([np.zeros(len(reg.rad))]+[o['phase'] for o in ar['lattice']]),rr['original_phase_gain'])
    complete=[b for b in rr['independent'] if b['sections'] and b['sections'][0]['t']==0.
              and b['sections'][-1]['t']==1. and b['radial_derivative_lower']>0.]
    best=min(complete,key=lambda b:max(k['gram'] for k in b['sections']))
    def world(r,nu,density,t):
        p=reg.original_phase(r,t,orbit,ar,pc);rs,d,dd,b,db,ddb,_=reg.profile(r,t,tc,states,best['gain'])
        sr=np.unique(np.r_[r,rs]);raw=bank(sr,nu,density,np.unique([0.,t]));zero=np.zeros_like(r)
        ref=ang.field(*reg.take(raw[0.],avg.true_indices(sr,r),nu),r,nu,zero,zero,zero)
        z=reg.pullback(reg.take(raw[t],avg.true_indices(sr,rs),nu),rs,nu,p[0]+b,p[1]+db,p[2]+ddb,d,dd)
        return z,ref
    return world,orbit,best


def design(bank,c,nu):
    m=len(avg.TIME);n=len(next(iter(bank.values()))[3]);C=np.zeros((m,n))
    metrics=[];laws=[];bias=[];lbias=[];edges=[];ebias=[]
    for t,(r,z,ref,D,Z) in bank.items():
        a,b=avg.rows_at(bank,C,t,c['tube'],c['flag']);metrics.append(a);bias.append(b)
        er,eb,_=pair.physical_edge_rows(ref,z,r,nu,D,c['tube'],avg.shared)
        edges.append((avg.fitted.clock(float(t))[None,:,None]*er[:,None,:]).reshape(len(eb),-1));ebias.append(eb)
        v,L,g,dv,_=area_leaf_response(z,D,r,nu)
        v0,L0,_,_,der=area_leaf_response(ref,D[:1]*0.,r,nu)
        target_law=CubicHermiteSpline(v0,L0,der);target=target_law(v);tar_der=target_law(v,1)
        # Hold the *present area fraction*, allowing the initial comparison
        # radius to move with the new curve's accumulated area.
        loads=(g-dv*(tar_der*L/target)[None,:]).T/target[:,None]
        err=L/target-1.
        if t==1.:
            probe=np.cos(np.arange(len(D),dtype=float)*1.631);probe/=np.linalg.norm(probe)
            dY=np.einsum('a,akpd->kpd',probe,D);eps=4e-6;vals=[]
            for sign in (1.,-1.):
                vcheck,lcheck,*_=area_leaf_response(z+sign*eps*dY,D[:1]*0.,r,nu)
                vals.append(lcheck/target_law(vcheck)-1.)
            errfd=float(np.max(abs((vals[0]-vals[1])/(2*eps)-loads@probe)))
            print('NONLOCAL AREA-COORDINATE LENGTH VARIATION GATE',errfd,flush=True)
            if errfd>2e-6:raise ArithmeticError(('physical length response',errfd))
        h=avg.fitted.clock(float(t));rows=(h[None,:,None]*loads[:,None,:]).reshape(len(v),-1)
        laws.extend([rows,-rows]);lbias.extend([err,-err])
    a=np.vstack(metrics);b=np.concatenate(bias);l=np.vstack(laws);lb=np.concatenate(lbias)
    er=np.vstack(edges);eb=np.concatenate(ebias)
    keep=pair.signed_loads(bank[1.][2],bank[1.][1],avg.shared);end_D=bank[1.][3]
    print('SIGNED FINITE HU WORLD LOAD GATES',[pair.signed_step_gate(k,end_D,avg.shared) for k in keep],flush=True)
    def with_slack(rows,index):
        tail=np.zeros((len(rows),4));tail[:,index]=-1.
        return np.c_[rows,tail]
    A=np.vstack([with_slack(a,0),with_slack(l,1),with_slack(er,2)])
    rhs=-np.r_[b,lb,eb]
    step=[]
    for weight,priority in ((.25,2.),(1.,12.),(4.,30.)):
        Ac=A.copy();bc=rhs.copy();trial=np.zeros((m,n))
        for cut in range(14):
            more=[];bounds=[]
            for mark in keep:
                f,g,_=pair.rigid_cut(mark,end_D,trial[-1])
                floor=min(.8113,float(mark[-1])+.025)**2
                row=np.zeros(m*n+4);row[(m-1)*n:m*n]=-g;row[-1]=-1.
                more.append(row);bounds.append(f-floor)
            da=np.array(more);db=np.array(bounds)
            if cut and max(da@sol.x-db)<2e-9:break
            Ac=np.vstack((Ac,da));bc=np.r_[bc,db]
            sol=linprog(np.r_[np.zeros(m*n),1.,weight,8.,priority],A_ub=Ac,b_ub=bc,
                        bounds=[(0.,0.)]*n+[(-.055,.055)]*((m-1)*n)+[(0.,None)]*4,method='highs')
            if not sol.success:break
            trial=sol.x[:-4].reshape(m,n)
        if sol.success:step.append((weight,trial))

    return step


def run(c,parent,make,geom,saved):
    world,orbit,previous=restore(c,parent,make);steps=3*abs(orbit[0])
    knots=np.arange(abs(orbit[0])+1)/abs(orbit[0]);hot=[max(previous['sections'],key=lambda q:q[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    def sites(n):
        a=np.unique(np.r_[saved,reg.rad,np.linspace(.0017,1.059,n),.5*(reg.rad[:-1]+reg.rad[1:]),np.asarray(c['Plate'].SPANS).ravel()])
        return a[(a>.001)&(a<1.05995)]
    coarse=sites(64);end,reference=world(coarse,64,111,1.)
    centers=pair.adaptive_fields(reference,end,coarse,64,c['tube'],avg)
    def sample(t,r,nu,resolution):
        z,ref=world(r,nu,resolution,float(t));D=np.concatenate((directions(r,z,nu),pair.fields(r,nu,centers,avg)),axis=0)
        return (r,z,ref,D,np.broadcast_to(0.,D.shape))
    clock=np.array([0.,1.]) if not len(knots) else knots
    r=sites(64);work={float(t):sample(t,r,64,111) for t in clock};stepsets=design(work,c,64);del work
    tests=[(0.,0.,np.zeros((len(avg.TIME),18+len(centers))))]
    for w,d in stepsets:
        for gain in (.25,.65,1.):
            v=gain*d
            if not any(np.max(abs(v-x[2]))<1e-9 for x in tests):tests.append((w,gain,v))
    out=c['out']/'physical-hu-shape-with-corrected-lengths-at-matched-cumulative-areas.json'
    obj=dict(chord_and_signed_world_disks=centers,parent_radial_gain=previous['gain'],radial_centers=np.linspace(.255,.875,9).tolist(),
             independent=[dict(pressure=w,gain=g,coefficients=v.tolist(),sections=[]) for w,g,v in tests])
    r=sites(106);n=192;times=np.unique(np.rint(steps*np.r_[clock,hot,np.linspace(0,1,9)]).astype(int))/steps
    for t in times:
        _,z,b,D,_=sample(t,r,n,171)
        for row,(_,_,co) in zip(obj['independent'],tests):
            w=avg.fitted.clock(float(t))@co
            if t==0. and np.any(w):raise ArithmeticError('the initial cap must remain the returned registered cap')
            Y=z+np.einsum('a,akpd->kpd',w,D)
            val=ang.aligned.inspect(Y,b,r,n,c['flag'],c['tube'],t==1.);val['t']=float(t)
            before=reg.leaf_observations(b,r,n);after=reg.leaf_observations(Y,r,n)
            val['length_error_at_matched_area']=float(np.max(abs(np.array(after['length'])/before['length']-1)))
            val['annular_area_ratio']=after['annular_area']/before['annular_area']
            val['opposed_material_chord_debts']=pair.edge_data(b,Y,r,n,c['tube'],avg.shared)[0]
            row['sections'].append(val)
        reg.save(out,obj)
    for row in obj['independent']:
        print('ACTUAL CHANGED HU CAP WITH LENGTH AT MATCHED AREA AND COMPLETE REGISTERED GRAM',row['gain'],
              max(q['length_error_at_matched_area'] for q in row['sections']),peaks(row['sections']),row['sections'][-1]['signed'],
              np.max([q['opposed_material_chord_debts'] for q in row['sections']],axis=0),flush=True)
    return obj


if __name__=='__main__':
    base=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return ang.aligned.disks.actual.run(c,base,continuation=run)
    ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
