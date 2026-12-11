"""Open the true developed curve, enlarge its return, then check the whole two-moment carrier."""
import json,sys
from pathlib import Path
import numpy as np
from r940_select_roll_material_marks_under_the_certified_continuous_steiner_control_boxes import filter_time,phase_data
from r940_select_signed_material_measures_inside_the_exposed_part_of_the_two_moment_rolling_closure import witnesses
from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import bank_material,rotate,ClosedCarrier,load_single,Price,normal_bank
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import Boundary


def arc(B):
    v=np.linspace(B.lo,B.hi,10001);P,T,k=B.base(v);ang=np.unwrap(np.arctan2(T[:,1],T[:,0]))
    # Smoothed returns cut the two corners by at most 4 delta.
    C=B.hi-B.lo-B.r*(ang[-1]-ang[0])+np.linalg.norm(P[-1]-P[0])-4*.00008
    return C,P,ang


def positions(m,sc,R,t,clock,v,V,ang,r):
    F=sc*V+R*np.column_stack((np.sin(ang),-np.cos(ang)))
    theta=.86*(1-t)+clock[0]*t;uv=rotate(m,theta)
    inv=np.interp(uv[:,0]-clock[1]*t,sc*v+(R-sc*r)*ang,v)
    return np.column_stack((np.interp(inv,v,F[:,0]),uv[:,1],np.interp(inv,v,F[:,1])))


def across(m,ids,world,series,theta,C):
    xy=m[ids];F=world[:,ids];gap=-1e9;ad=None;minP=100
    for k,(sc,R,_,_,_) in enumerate(series):
        uv=rotate(xy,theta[k]);P=sc*C+2*np.pi*R;minP=min(minP,P)
        dx=abs(uv[:,0,None]-uv[:,0]);dy=uv[:,1,None]-uv[:,1]
        # Only the nonzero winding matters. The homogeneous unwound developed segment
        # bounds the spatial chord at every phase as a consequence of the true front parametrization.
        back=np.hypot(P-dx,dy)
        for j,positions in enumerate(F):
            chord=np.linalg.norm(positions[:,None,:]-positions[None,:,:],axis=2)
            diff=chord-back
            at=np.unravel_index(np.argmax(diff),diff.shape)
            if diff[at]>gap:gap=float(diff[at]);ad=[k,j,int(ids[at[0]]),int(ids[at[1]])]
    return gap,ad,minP


def pick(q,m,world,series,theta,C):
    alive=np.ones(len(m),dtype=bool);best=None
    for iteration in range(q['exchange']):
        idx=np.flatnonzero(alive);sigs=[];sets=[]
        for sg in [1,-1]:
            w,tr=witnesses(world[0,idx],world[-1,idx],sg,q['iterations'])
            jj=np.flatnonzero(w>1e-10)
            sets.append(idx[jj])
            sigs.append(dict(sign=sg,mat=m[idx[jj]].tolist(),weights=w[jj].tolist(),fit=tr[-1]))
        ids=np.unique(np.concatenate(sets));gap,ad,period=across(m,ids,world,series,theta,C)
        score=min(v['fit'][0] for v in sigs)-q['shortcut_factor']*max(0.,gap+q['shortcut_reserve'])
        row=dict(score=score,gap=gap,which=ad,periodlow=period,signed=[v['fit'][0] for v in sigs],supports=sigs,iteration=iteration)
        if best is None or score>best['score']:best=row
        if gap < -q['shortcut_reserve']:break
        # Keep the more expensive of the endpoints and request a different physical witness at its partner.
        i,j=ad[2:];weights={int(k):0. for k in ids}
        for s,kk in zip(sigs,sets):
            for w,k in zip(s['weights'],kk):weights[int(k)]+=w
        center=m[i if weights[i]<weights[j] else j]
        alive&=np.linalg.norm(m-center,axis=1)>q['exclusion_radius']
    return best


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg0=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True);cloud,poly=bank_material(geo);control=np.array(q['knots'])
    tvals=np.linspace(0.,1.,q['phases']);knots=np.linspace(0.,1.,len(control))
    N=normal_bank(q['directions']).astype(float);N/=np.linalg.norm(N,axis=1)[:,None]
    x,y=np.meshgrid(np.arange(-4.65,4.52,.11),np.arange(-4.6,4.65,.11),indexing='ij')
    marks=np.unique(np.round(np.vstack((np.column_stack((x.ravel(),y.ravel())),poly,cloud[::4])),12),axis=0)
    raw=np.array(Boundary(ws[pg0['waist']],pg0).waist['k']);best=None;traces=[]
    for curve in q['physical_curves']:
        fa,left,right,delta=curve[:4]
        controls=control.copy()
        if len(curve)>4:
            controls[-3:]=curve[4:6]
        axes=np.stack([np.exp(np.interp(tvals,knots,np.log(controls[:,j]))) for j in range(2)],axis=1)
        r=q['base_radius'];R0=r+delta;pg=dict(pg0,r=r)
        pg['zero_based_curvature_changes']={str(i):k*fa for i,k in enumerate(raw)}
        pg['rolling_background']={'left':[left]*2,'right':[right]*2,'corner':[.00008]*2}
        B=ClosedCarrier(ws[pg['waist']],pg,0.);C,_,_=arc(B)
        sequence=[]
        for i,(t,(h,y)) in enumerate(zip(tvals,axes)):
            P=Price(B,cloud,N,.86*(1-t),q['initial_sphere']);a,m,E=P.moments(h,y)
            if i==0:E0=E;m0=m
            sc=np.sqrt(E0/E);R=R0+(m0-sc*m)/(4*np.pi);sequence.append([sc,R,a,m,E])
        seq=np.array(sequence)
        # Physical phase rows with an explicit numerical uncertainty cushion. Directed recertification is separate.
        ts=[];slabs=[];ns=1/len(tvals)
        for t,(sc,R,_,m,_) in zip(tvals,seq):
            ts.append((max(0,t-ns/2),min(1,t+ns/2)))
            slabs.append({'scale':[sc-.012,sc+.012],'R':[R-.05,R+.05],'M':[m-.05,m+.05]})
        quick=dict(q,m0=[m0-.05,m0+.05],parallel=delta,knots=controls.tolist())
        data=phase_data(quick,B,cloud,ts,slabs)
        for clock in q['clocks']:
            valids=filter_time(data,marks,clock,quick['m0'],r)
            mm=marks[valids];v,V,ang,_=data
            field=np.stack([positions(mm,sc,R,t,clock,v,V,ang,r) for t,(sc,R,_,_,_) in zip(tvals,seq)])
            th=.86*(1-tvals)+clock[0]*tvals
            row=pick(q,mm,field,seq,th,C)
            row.update(curve=list(curve),clock=clock,count=len(mm),initial_D=2*(q['initial_sphere']+R0),
                       R_min=float(seq[:,1].min()),terminal=seq[-1].tolist(),base_period=float(C),t=tvals.tolist(),controls=seq.tolist())
            row['score']-=.3*row['initial_D']
            traces.append(row)
            if best is None or best['score']<row['score']:best=row
            print('CHANGED REAL ROLL',json.dumps({k:v for k,v in row.items() if k not in ('controls','t','supports')}),flush=True)
            (out/'real-opened-curves-with-two-moment-controls-and-winding-safe-marks.json').write_text(json.dumps({'best':best,'all':traces},indent=2))
    print('BEST OPENED MATERIAL ROLL',json.dumps({k:v for k,v in best.items() if k not in ('controls','t')}),flush=True)
if __name__=='__main__':main()
