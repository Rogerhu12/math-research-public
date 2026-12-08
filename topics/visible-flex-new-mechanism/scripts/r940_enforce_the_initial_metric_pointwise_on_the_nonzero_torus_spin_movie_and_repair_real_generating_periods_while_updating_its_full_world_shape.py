"""Normalize the genuine material spin path and repair its periods on the unit-frame manifold."""
import json
import pathlib
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import r940_rotate_a_nonzero_material_spin_field_at_unit_norm_and_differentiate_its_true_periods_curl_and_integrated_world_jets as s

spin,movie,lift=s.spin,s.movie,s.lift
R=s.R


def load(name):
    return np.load(next(pathlib.Path('.').rglob(name)))


class TimeCoordinates:
    def __init__(self,d):
        self.A=d['controls'].astype(float)*2.**-int(d['den_bits'])
        self.clock=d['knot_numerators']/47
    def __call__(self,h):
        i=np.clip(np.searchsorted(self.clock,h,side='right')-1,0,len(self.A)-1)
        a=(h-self.clock[i])/(self.clock[i+1]-self.clock[i])
        b=np.array([(1-a)**3,3*a*(1-a)**2,3*a*a*(1-a),a**3])
        return b@self.A[i]


def source(P,x,U,basis,waves,der=False):
    return s.Data(P,x,U,basis,waves,der)


def angular_fields(P0,J,U,clock,coords,basis,waves):
    shape=(49,29);x=lift.grid(*shape);work=source(P0,x,U,basis,waves,True)
    orb=lift.Orbit(work.W,shape,x);q,z=s.integration(3)
    ints=source(P0,q,U,basis,waves)
    stage=np.zeros((4,len(clock),waves.size,3))
    mark0=lift.rational_six(P0,movie.MARKS);history=[];fd=[]
    freq=np.r_[0.,np.linalg.norm(waves.freq,axis=1),np.linalg.norm(waves.freq,axis=1)]/(2*np.pi)
    reg=np.repeat(.003*(1+freq**4),3)
    for j,h in enumerate(clock[1:],1):
        P=lift.body.control(J[round(h*47)])
        target=lift.rational_six(P,x)[:,1:3];dm=movie.tar(mark0,lift.rational_six(P,movie.MARKS))
        S=work.initial(coords(h));Z=ints.initial(coords(h))
        for i,weight in enumerate((4.,14.,37.,90.)):
            r,A=s.active_rows(work,orb,S,target,dm,shape,weight)
            p,L=ints.period(Z,z)
            move=s.solve_direction(r,A,p,L,reg)
            c=move.reshape(-1,3);nu=np.linalg.norm(c,axis=1).sum()
            c/=max(1.,nu/.60)
            if j in (1,len(clock)-1) and i==0:
                ang=np.cos(np.arange(len(move))*.67+.52).reshape(-1,3);ang/=np.linalg.norm(ang)
                truth=A@ang.ravel();pl=L@ang.ravel()
                for e in (1e-4,1e-5,1e-6):
                    rr=[];pp=[]
                    for sg in (-1.,1.):
                        aa=work.rotate(S,sg*e*ang);bb=ints.rotate(Z,sg*e*ang)
                        rr.append(s.active_rows(work,orb,aa,target,dm,shape,weight,False)[0])
                        pp.append(ints.period(bb,z,False)[0])
                    d=(rr[1]-rr[0])/(2*e)-truth
                    cutoff=9*len(x)+3
                    fd.append([j,e,float(np.max(abs(d[:cutoff]))),float(np.max(abs(d))),float(np.max(abs((pp[1]-pp[0])/(2*e)-pl)))])
            old=float(r@r+16*p@p);accepted=False
            for al in (1.,.5,.25,.125,.0625,.03125):
                aa=work.rotate(S,al*c);bb=ints.rotate(Z,al*c)
                rr=s.active_rows(work,orb,aa,target,dm,shape,weight,False)[0]
                pp=ints.period(bb,z,False)[0]
                merit=float(rr@rr+16*pp@pp)
                if merit<old-1e-10:
                    S,Z=aa,bb;stage[i,j]=al*c;accepted=True
                    history.append(dict(anchor=j,stage=i,alpha=al,before=old,after=merit))
                    break
            if not accepted:history.append(dict(anchor=j,stage=i,alpha=0.,before=old))
    return stage,history,fd


def whole(P0,U,clock,coords,basis,waves,stage,with_motion):
    t=np.linspace(0,1,49);angle=CubicSpline(clock,stage,axis=1)
    x,z=s.integration(3);ints=source(P0,x,U,basis,waves)
    checks=[]
    for order in (5,7):
        y,zz=s.integration(order);checks.append((source(P0,y,U,basis,waves),zz))
    size=(73,45);p=lift.grid(*size)
    data=source(P0,p,U,basis,waves,True);orb=lift.Orbit(data.W,size,p)
    hshape=(103,63);shift=np.array([.213/103,.381/63])
    fine=(lift.grid(*hshape)+shift)%1
    F0=lift.rational_six(P0,fine);Z=lift.geom(F0)[3]
    mark0=lift.rational_six(P0,movie.MARKS)[:,0]
    freq=np.r_[0.,np.linalg.norm(waves.freq,axis=1),np.linalg.norm(waves.freq,axis=1)]/(2*np.pi)
    reg=np.repeat(1.+freq**4,3);records=[];world=[];ccall=[]
    for j,h in enumerate(t):
        a=coords(h);angles=angle(h)
        def start(data):
            S=data.initial(a)
            if with_motion:
                for c in angles:S=data.rotate(S,c)
            return S
        S=start(ints)
        prior=ints.period(S,z,False)[0]
        cc,final,steps,r=s.close_periods(ints,z,S,reg,7)
        A=start(data)
        for c in cc:A=data.rotate(A,c)
        T,C=A;f=s.position_coeff(T-orb.T,size)
        coframe=orb.Z@T;err=coframe@coframe.swapaxes(1,2)-np.eye(2)
        W=F0+movie.dense(orb,f,hshape,shift)
        n,_,_,_,k=lift.geom(W);ss=Z@W[:,1:3];spec=np.linalg.eigvalsh(ss@ss.swapaxes(1,2))
        pos=W[:,0];plus=pos+R*n;minus=pos-R*n;tree=cKDTree(pos)
        deficits=[tree.query(plus)[0].min()-R,tree.query(minus)[0].min()-R,
            cKDTree(plus).query(minus)[0].min()-2*R]
        mk=mark0+movie.direct_coefs(orb,f,movie.MARKS)
        measured=[]
        if j%6==0:
            for D,zz in checks:
                S=start(D)
                for c in cc:S=D.rotate(S,c)
                measured.append(D.period(S,zz,False)[0].tolist())
        rec=dict(h=float(h),base_period_max=float(np.max(abs(prior))),polished_period_max=r,
            high_quadrature=measured,least_period_kernel=float(min(hh[1] for hh in steps)),
            largest_raw_repair=float(max(hh[2] for hh in steps)),frame_gram_error=float(abs(err).max()),
            physical_relative=float(abs(spec-1).max()),physical_log=float(abs(np.log(spec)).max()),
            focal=float(1/abs(k).max()),balls=[float(v) for v in deficits],
            curl_rms=float(np.sqrt(np.mean((C/data.area[:,None])**2))),
            chord=float(np.linalg.norm(mk[0]-mk[1])),diameter=None)
        if j in (0,len(t)-1):rec['diameter']=float(np.max(pdist(pos[ConvexHull(pos).vertices])))
        records.append(rec);world.append(f);ccall.append(cc)
    qvals=np.array([a['high_quadrature'] for a in records if a['high_quadrature']])
    report=dict(physical_motion=with_motion,terminal_mark_half_difference=abs(records[-1]['chord']-records[0]['chord'])/2,
        diameters=[records[j]['diameter'] for j in (0,-1)],
        worst_actual_relative=max(a['physical_relative'] for a in records),
        worst_actual_log=max(a['physical_log'] for a in records),minimum_focal=min(a['focal'] for a in records),
        normal_ball_slacks=np.min([a['balls'] for a in records],axis=0).tolist(),
        max_unit_coframe_roundoff=max(a['frame_gram_error'] for a in records),
        curl_rms=max(a['curl_rms'] for a in records),period_before=max(a['base_period_max'] for a in records),
        working_period_after=max(a['polished_period_max'] for a in records),
        independent_period_after=np.max(abs(qvals),axis=(0,2)).tolist(),
        independent_quadrature_difference=float(abs(qvals[:,1]-qvals[:,0]).max()),
        least_measured_kernel=min(a['least_period_kernel'] for a in records))
    return report,records,np.asarray(world),np.asarray(ccall)


def main():
    start=time.monotonic()
    J=load('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz')['J']
    P0=lift.body.control(J[0]);U=load('one-all-time-period-neutral-spin-space-and-two-full-physical-torus-motions.npz')['space']
    a=TimeCoordinates(load('exact-dyadic-cubic-time-controls-in-the-period-neutral-space.npz'))
    basis=spin.Waves(6,4);waves=spin.Waves(3,2)
    step,history,fd=angular_fields(P0,J,U,a.clock,a,basis,waves)
    results=[];details=[];world=[];repairs=[]
    for change in (False,True):
        r,d,f,c=whole(P0,U,a.clock,a,basis,waves,step,change)
        print('UNIT MOVIE '+json.dumps(r,separators=(',',':')),flush=True)
        results.append(r);details.append(d);world.append(f);repairs.append(c)
    report=dict(results=results,actual_shape_steps=sum(v['alpha']!=0 for v in history),differential=fd,seconds=time.monotonic()-start)
    np.savez_compressed('all-three-material-rotations-and-true-unit-metric-closed-world-fields.npz',
           stage=step,clock=a.clock,work_phases=np.linspace(0,1,49),world=np.asarray(world),repairs=np.asarray(repairs))
    with open('unit-metric-and-true-period-curl-geometry-continuation.json','w') as f:
        json.dump(dict(summary=report,shape_updates=history,worlds=details),f)
    print('RESULT '+json.dumps(report,separators=(',',':')),flush=True)


if __name__=='__main__':main()
