"""Change a genuine closed torus against its own induced metric by a common, integrable null-curve load."""
import hashlib
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from actual_null_curve_torus_parent import Source,ID
from compact_torus_null_curve import MaterialNullMovie
from all_time_null_curve_cones import TensorRows,harmonic,near_chords,solve,invroot
from multiple_surface_chord_controls import centers
from joint_period_physical_torus_step import points,unique_rows,distances,report
from affine_conformal_rows import Periods
from physical_conormal_world import focal
from full_normal_chord_prices import chords
from finite_cylindrical_world_cones import spectrum

DEN=2**39
OUTPUT='the_global_null_curve_world_stress_and_full_changed_initial_torus_tensor.json'
COEFF='continuous_material_null_curves_on_the_actual_closed_torus.npz'


def price(W,times,q,feet,arrays,modes):
    zero={}
    for mode in set(modes):zero[mode]=W.field(0.,q,mode)
    targets=[]
    for a,mode in zip(arrays,modes):
        try:
            T=zero[mode].selected(a)[1]
            G=T@T.swapaxes(1,2)
            if not np.all(np.isfinite(G)) or np.min(np.linalg.eigvalsh(G))<=0:
                raise ArithmeticError('singular changed initial comparison')
            targets.append(G)
        except (ArithmeticError,np.linalg.LinAlgError):
            targets.append(None)
    v=np.zeros((len(arrays),5))
    where=np.zeros((len(arrays),5,3))
    invalid={j for j,g in enumerate(targets) if g is None}
    for j in invalid:v[j]=1e6
    for t in times:
        sections={mode:W.field(t,q,mode) for mode in set(modes)}
        geometry={mode:W.field(t,feet,mode) for mode in set(modes)} if feet is not None else {}
        for j,(a,mode,G) in enumerate(zip(arrays,modes,targets)):
            if j in invalid:continue
            try:
                X,T,n,N=sections[mode].selected(a)
                e=spectrum(T,G)[0]
                ev=e.max(0)
                ii=e.argmax(0)
                b,k=focal(T,N,limit=1)
                f=W.A.r*np.sqrt(b[0])
                pos=q[k[0]]
                if feet is not None:
                    X,T,n,N=geometry[mode].selected(a)
                    b,k=focal(T,N,limit=1)
                    if W.A.r*np.sqrt(b[0])>f:f=W.A.r*np.sqrt(b[0]);pos=feet[k[0]]
                    chord,ind=chords(X,n,W.A.r)
                    bp=feet[ind[:,0]]
                else:chord=np.zeros(2);bp=np.zeros((2,2))
                values=np.r_[ev,f,chord[:2]]
                sites=np.vstack((q[ii],pos,bp))
                if not np.isfinite(values).all():raise ArithmeticError('nonfinite material curve value')
            except (ArithmeticError,np.linalg.LinAlgError):
                invalid.add(j)
                v[j]=1e6
                where[j]=[t,*q[0]]
                continue
            for k in np.flatnonzero(values>v[j]):
                v[j,k]=values[k];where[j,k]=[t,*sites[k]]
    return v,where


def audit(W,a,mode):
    _,T,_,_=W.A.frame(0.,W.labels,True)
    offsets=[]
    for j,(c,R,d,frame,eps,polys) in enumerate(W.disks):
        offsets.append(.73*R*W.ori[j,0]@np.linalg.pinv(T[j]))
    offsets=np.stack(offsets)
    q=np.vstack((W.labels,(W.labels+offsets)%1.,(W.labels-offsets)%1.,(W.labels+.0007)%1.))
    h=2**-18
    out=[]
    T0=W.A.frame(0.,q,True)[1]
    V0=W.field(0.,q,mode).selected(a)[1]-T0
    for t in (0.,.357,1.):
        raw=W.A.frame(t,q,True)
        new=W.field(t,q,mode).selected(a)
        fine=W.field(t,q,mode,step=2**-15).selected(a)
        D=new[1]-raw[1]
        eq=np.max(abs(D@D.swapaxes(1,2)-V0@V0.swapaxes(1,2)))
        connection=np.max(abs(new[3]-fine[3]))
        tests=[]
        for j in range(2):
            d=h*np.eye(2)[j]
            l=W.field(t,(q-d)%1.,mode).selected(a)
            r=W.field(t,(q+d)%1.,mode).selected(a)
            tests.extend([np.max(abs((r[0]-l[0])/(2*h)-new[1][:,j])),
                          np.max(abs((r[2]-l[2])/(2*h)-new[3][:,j]))])
        if eq>5e-10 or connection>.0008 or max(tests)>.006:raise ArithmeticError(('null metric or conormal audit',t,eq,connection,tests))
        out.append([t,float(eq),float(connection),list(map(float,tests))])
    return out


def main():
    ctx.prec=192
    out=Path('world')
    out.mkdir(exist_ok=True)
    A=Source(Path('previous'))
    W=MaterialNullMovie(A,centers(A))
    work=unique_rows(np.vstack((W.labels,A.hot,A.required[::17],points((27,31),.179))))
    ts=np.unique(np.r_[0.,1.,A.hot_times,A.clock[::7],A.ts[::7],(np.arange(29)+.467)/29])
    qgeom=unique_rows(np.vstack((W.labels,A.hot,points((21,25),.407))))
    qr=points((21,23))
    Ti=A.frame(0.,work,True)[1]
    I=invroot(Ti@Ti.swapaxes(1,2))
    baseline,_=price(W,ts,work,None,[np.zeros(W.m)],[0])
    limit=min(.10,float(A.image/(3*arb(str(A.D))))*(1.-1e-10))
    if limit<=0:raise ArithmeticError('no endpoint image allowance')
    records=[]
    arrays=[np.zeros(W.m)]
    modes=[0]
    # The same coefficients are used at all times. Only the predetermined
    # rigid orientations and associated phases move through material time.
    from joint_null_phase_and_rotation import build
    orient_clock=np.unique(np.r_[0.,1.,A.hot_times,np.arange(1,25)/25])
    W.pressure=[build(W,orient_clock,work,multi) for multi in (False,True)]
    for mode in (0,1,3,4):
        moments=[]
        T=[]
        near=[]
        z=None
        for t in ts:
            f=W.field(t,work,mode)
            T.append(TensorRows(f,I,A.r))
            logs,j,z=harmonic(W.field(t,qr,mode),(21,23),z)
            moments.append((logs,j))
            near.append(near_chords(W.field(t,qgeom,mode),A.r))
        lo0=1-baseline[0,0]
        hi0=1+baseline[0,1]
        for lo,hi,with_period in ((1-max(baseline[0,:2])+.012,1+max(baseline[0,:2])-.012,False),
                                  (lo0+.008,hi0-.012,True)):
            a,rec=solve(T,moments,near,W.group,limit,lo,hi,with_period)
            records.append([mode,lo,hi,with_period,rec])
            if a is None:continue
            m=np.maximum(a,0.).reshape(-1,W.group)
            m=m/np.maximum(1.,m.sum(1)/limit)[:,None]
            for strength in (1.,.5,.25,.125):
                val=m.ravel()*strength
                if np.any(val):arrays.append(val);modes.append(mode)
        del T
    tick=np.floor(np.stack(arrays)*DEN).astype(np.int64)
    unique=np.unique(np.column_stack((modes,tick)),axis=0,return_index=True)[1]
    unique=np.sort(unique)
    tick=tick[unique]
    mode=np.array(modes,dtype=np.int64)[unique]
    if np.min(tick)<0 or np.any(tick.reshape(len(tick),-1,W.group).sum(2)>limit*DEN):raise ArithmeticError('initial hull simplex budget')
    def save(selection):
        np.savez_compressed(out/COEFF,controls=tick,mode=mode,labels=W.labels,apex=W.apex_choices,axes=W.axis_choices,
                            selected=selection,denominator=DEN,
                            orientation_clock=orient_clock,orientation_quaternions=np.stack([p[1] for p in W.pressure]),
                            associated_phases=np.stack([p[2] for p in W.pressure]))
    save(-1)
    partial=dict(stage='material coefficients saved before geometric exchange',parent=ID,source=A.world,
                 modes=mode.tolist(),center_disks=W.radii,models=records,work_baseline=baseline.tolist())
    report(out,OUTPUT,partial)
    print('saved complete material null curve fields',len(tick),len(ts),W.m,flush=True)
    q0=unique_rows(np.vstack((work,A.required[::6],points((35,41),.329))))
    wh,site=price(W,ts,q0,None,tick/DEN,mode)
    q=unique_rows(np.vstack((W.labels,A.hot,A.required,q0,site.reshape(-1,3)[:,1:],points((47,53),.617))))
    audit_sites=getattr(A,'audit_feet',None)
    if audit_sites is None:audit_sites=A.A.A.g['BG'].x[::4]
    fg=unique_rows(np.vstack((W.labels,A.hot,audit_sites,points((39,43),.343))))
    q=unique_rows(np.vstack((q,fg)))
    tt=np.unique(np.r_[ts,A.ts,A.clock,(A.clock[:-1]+A.clock[1:])/2,(np.arange(83)+.213)/83])
    base,bs=price(W,tt,q,fg,tick[:1]/DEN,mode[:1])
    def balanced(row):
        l=1-row[0]
        u=1+row[1]
        return (u-l)/(u+l)
    ids=[k for k in range(1,len(tick)) if wh[k,2]<1. and
           (max(wh[k,:2])<max(base[0,:2]) or balanced(wh[k])<balanced(base[0]))]
    partial.update(stage='coarse directions and independently repriced parent completed',
                   base=base.tolist(),sites=bs.tolist(),working=wh.tolist(),selected_for_independent=ids)
    report(out,OUTPUT,partial)
    val,where=price(W,tt,q,fg,tick[ids]/DEN,mode[ids]) if ids else (np.empty((0,5)),np.empty((0,5,3)))
    feasible=[(i,k) for i,k in enumerate(ids) if max(val[i,2:])<1.]
    better=[(i,k) for i,k in feasible if max(val[i,:2])<max(base[0,:2])]
    selected=min(better,key=lambda x:max(val[x[0],:2]))[1] if better else 0
    a=tick[selected]/DEN
    chosen_mode=int(mode[selected])
    signed=np.max(tick[selected].reshape(-1,W.group).sum(1))
    image=(A.image-2*A.D*arb(int(signed))/DEN).lower()
    alt=[(k,balanced(val[i]),float(1+(val[i,1]-val[i,0])/2)) for i,k in feasible if balanced(val[i])<balanced(base[0])]
    probe=a.copy()
    if not np.any(probe):probe[::W.group]=min(limit/4,.006)
    check=audit(W,probe,chosen_mode)
    hq=points((31,35))
    first=[]
    span=np.zeros((2,2))
    for k,t in enumerate(tt):
        f=W.field(t,hq,chosen_mode)
        for j,T in enumerate((f.raw[1],f.selected(a)[1])):
            p=Periods(T.reshape(31,35,2,3))
            H=p.H;area=p.density.mean()
            if not k:first.append((H.copy(),area))
            span[j]=np.maximum(span[j],[distances(H[None],first[j][0])[0],abs(np.log(area/first[j][1]))])
    orientation=b''.join(x.tobytes() for x in W.pressure[chosen_mode-3][:3]) if chosen_mode in (3,4) else b''
    world=hashlib.sha256(A.world.encode()+orientation+np.asarray(W.apex_choices+W.axis_choices,dtype=np.int64).tobytes()+W.labels.tobytes()+np.array([chosen_mode],dtype=np.int64).tobytes()+tick[selected].tobytes()).hexdigest() if selected else A.world
    raw_reference=None
    if hasattr(A,'ref'):
        Ti=A.frame(0.,q,True)[1]
        raw_reference=spectrum(Ti,A.ref.at(q))[0].max(0).tolist()
    data=dict(parent=ID,source=A.world,world=world,selected=selected,selected_mode=chosen_mode,
              inherited_reference_error_on_this_parent_at_zero=raw_reference,active_disk_pressure=[p[3] for p in W.pressure],
              grid=[len(tt),len(q),len(fg)],radii=W.radii,base=base.tolist(),base_sites=bs.tolist(),
              options=ids,values=val.tolist(),sites=where.tolist(),alternative_scalars=alt,
              center_jets=check,periods_and_area=span.tolist(),image=str(image),signed=list(map(str,A.mark)),
              diameter=str(A.D),models=records,working=wh.tolist())
    save(selected)
    report(out,OUTPUT,data)
    print('true changed initial metric of the common-quadratic material null curve',dict(selected=selected,mode=chosen_mode,
          base=data['base'],grid=data['grid'],options=ids,values=data['values'],area_periods=span.tolist(),image=str(image)),flush=True)


if __name__=='__main__':main()
