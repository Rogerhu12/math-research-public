"""Release the full spatial pose of the tilted two-wave-parameter minimal piece on saved hard windows."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
import r940_position_three_and_four_wave_complete_minimal_bands_by_the_closed_interior_and_exterior_ball_constraints as select
import r940_test_both_material_orientations_against_the_actual_mandatory_convex_hull_and_opposite_rolling_centers_after_removing_the_remote_shell_support as paid


def choose_hard(rows,cfg):
    rows=[row for row in rows if row[4]<10.17 and row[5]>-.04 and row[6]>.30*row[4]+.003]
    groups={}
    for row in rows:
        key=(row[0],row[2])
        if key not in groups or row[5]>groups[key][5]:groups[key]=row
    ans=list(groups.values())
    for row in rows:
        if row[2]==3.04 and row[3]==.32 and row not in ans:ans.append(row)
    return ans


def world_for(P,N,Q,d,r,ori):
    return (P-ori*r*N)@Q.T+d


def far_rows(P,N,Q,d,H,dx,trees,r,ori,limit,jac):
    U=world_for(P,N,Q,d,r,ori);vals=[];mats=[]
    for w in ('I','O'):
        z=paid.input_projection(U,w,H,dx);h=trees[w,-1][1]
        if w=='I':
            a=z[:,0,None]-h[:,0];b=z[:,1,None]+h[:,1]
        else:
            a=z[:,0,None]+h[:,0];b=z[:,1,None]-h[:,1]
        dd=a*a+b*b;ii=dd.argmax(axis=1);jj=np.arange(len(z))
        dis=np.sqrt(dd[jj,ii])
        vals.append(limit-2*r-dis)
        if jac:
            v0=-a[jj,ii]/np.maximum(dis,1e-12);v1=-b[jj,ii]/np.maximum(dis,1e-12)
            if w=='I':
                rr=np.maximum(z[:,1],1e-12)
                V=np.column_stack((v0,v1*U[:,1]/rr,v1*(U[:,2]-H)/rr))
            else:
                rr=np.maximum(z[:,0],1e-12)
                V=np.column_stack((v0*U[:,0]/rr,v0*U[:,1]/rr,v1))
            mats.append(np.column_stack((V,np.cross(U-d,V))))
    return vals,mats


def values(P,N,Q,d,h,T,r,ori,jac,full):
    H,dx=h[2:4]
    v,g=select.near(P,N,Q,d,H,dx,T,r,ori,jac,full)
    a,b=far_rows(P,N,Q,d,H,dx,T,r,ori,10*r,jac)
    return np.vstack((v,*a)),g+b


def fit(P,N,h,T,r,ori,seed,iters):
    val,Q,d=seed
    for _ in range(iters):
        v,g=values(P,N,Q,d,h,T,r,ori,True,True)
        base=float(v.min());use=v<=base+.7
        A=np.array(g)[use];rhs=v[use]
        mode=linprog([0]*6+[-1],A_ub=np.column_stack((-A,np.ones(len(A)))),b_ub=rhs,
                     bounds=[(-.35,.35)]*3+[(-.14,.14)]*3+[(None,None)],method='highs')
        if not mode.success:break
        best=(base,Q,d)
        for s in (1.,.5,.25,.125,.0625):
            q=Rotation.from_rotvec(s*mode.x[3:6]).as_matrix()@Q;dd=d+s*mode.x[:3]
            m=float(values(P,N,q,dd,h,T,r,ori,False,True)[0].min())
            if m>best[0]:best=(m,q,dd)
        if best[0]<=base+1e-6:break
        val,Q,d=best
    vv,_=values(P,N,Q,d,h,T,r,ori,False,True)
    return float(vv.min()),Q,d


def main(cfg,out):
    orig=np.load(cfg['donor'])
    initial=np.array(orig['inner'],float)/int(orig['scale']);O0=orig['outer']
    previous=json.loads(Path(cfg['hard']).read_text())
    chosen=choose_hard(previous,cfg)
    u=qmc.Sobol(6,scramble=True,seed=246021).random_base2(cfg['power'])
    qtab=np.stack((np.sqrt(1-u[:,0])*np.sin(2*np.pi*u[:,1]),np.sqrt(1-u[:,0])*np.cos(2*np.pi*u[:,1]),
                   np.sqrt(u[:,0])*np.sin(2*np.pi*u[:,2]),np.sqrt(u[:,0])*np.cos(2*np.pi*u[:,2])),axis=1)
    Qt=Rotation.from_quat(qtab).as_matrix()
    offset=np.column_stack((4.4*(u[:,3]-.5),3.8*(u[:,4]-.5),-.5+4.2*u[:,5]))
    ranked=[]
    for h in chosen:
        b,L,H,dx=h[:4];r=max(.94,min(1.02,(h[4]+.07)/10))
        I,_=paid.design(initial,None,H,dx,.32-dx);O=select.on_shell(O0,b,.37,L)
        T=paid.meridian_trees(I[:,::22],O[:,::16],r)
        for R,qhi in cfg['cuts']:
            P,N=select.true_minimal(2,R,3,40,qhi)
            for ori in (-1,1):
                seeds=[]
                for Q,d in zip(Qt,offset):
                    v,_=values(P,N,Q,d,h,T,r,ori,False,False)
                    seeds.append((float(v.min()),Q,d))
                seeds.sort(key=lambda a:-a[0])
                ranked.append((seeds[0][0],h,R,qhi,ori,r,seeds[:3]))
    ranked.sort(key=lambda a:-a[0])
    roster=ranked[:cfg['kept']]
    for R,qhi in cfg['cuts']:
        for ori in (-1,1):
            u0=next((v for v in ranked if v[2]==R and v[3]==qhi and v[4]==ori),None)
            if u0 is not None and not any(v is u0 for v in roster):roster.append(u0)
    rec=[]
    for rank,(_,h,R,qhi,ori,r,seed) in enumerate(roster):
        b,L,H,dx=h[:4];I,_=paid.design(initial,None,H,dx,.32-dx);O=select.on_shell(O0,b,.37,L)
        P,N=select.true_minimal(2,R,5,79,qhi)
        T=paid.meridian_trees(I[:,::7],O[:,::5],r)
        group=[fit(P,N,h,T,r,ori,s,15) for s in seed]
        mer,Q,d=max(group,key=lambda a:a[0])
        P,N=select.true_minimal(2,R,15,253,qhi)
        T=paid.meridian_trees(I,O,r)
        test,_=values(P,N,Q,d,h,T,r,ori,False,True)
        pp=P@Q.T+d;nn=N@Q.T
        hh=paid.cross(I,O,pp,nn,r,ori,H,dx,81)
        directions=np.vstack((np.eye(3),-np.eye(3)))
        DD=paid.diameter_lower(I[:,::3],O[:,::2],pp,nn,r,ori,H,dx,61,directions)
        row=dict(b=b,L=L,H=H,dx=dx,r=r,R0=R,qhi=qhi,orientation=ori,Q=Q.tolist(),d=d.tolist(),
                 min_held=float(test.min()),all_held=test.min(axis=1).tolist(),working=mer,
                 true_hard_orders=[hh['hard-1'][0],hh['hard1'][0]],required_D=max(x[0] for x in DD.values()),
                 marked=paid.mark_lower(I,O,H,dx)[0],hull_detail=DD)
        rec.append(row)
        np.savez_compressed(out/f'm2-new-{rank}.npz',middle=pp,middle_N=nn,I=I,O=O,material_test=test,
                            pose=Q,translation=d,material_orientation=ori)
        print('FULL_SO3_TWO_WAVE',json.dumps(row),flush=True)
        (out/'continuation.json').write_text(json.dumps(rec,indent=2))
    if not roster:(out/'continuation.json').write_text('[]')
    print('PAID_HARD_REUSE',len(previous),'new_physical_combinations',len(ranked),'held',len(roster),flush=True)
if __name__=='__main__':
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    main(json.loads(Path(sys.argv[1]).read_text()),out)
