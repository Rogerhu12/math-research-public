"""Place new four- and three-wave true minimal annuli using the closed-body opposed normal centers."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
import r940_test_both_material_orientations_against_the_actual_mandatory_convex_hull_and_opposite_rolling_centers_after_removing_the_remote_shell_support as paid
import r940_move_the_complete_lower_shell_and_fit_the_actual_minimal_return_against_all_asymmetric_support_centers as shell
import r940_place_a_real_complete_minimal_return_between_the_two_moving_hard_openings_and_measure_all_three_sets_of_signed_balls as marks


def true_minimal(m,waist,nq,nu,qhi):
    b=2*m-1;k=m-1
    q=np.linspace(.01,qhi,nq);u=2*np.pi*np.arange(nu)/nu
    t=((1-q)/(b+q))[:,None]
    rho=t**(1/(2*m));c=2*waist*(1/b)**(1/(2*m))/(1+1/b)
    A=c/(2*rho);h=-(A*np.exp(1j*u)+A*t/b*np.exp(1j*b*u))
    z=(c/k)*rho**k*np.cos(k*u)
    nh=2*np.sqrt(t)*np.exp(1j*m*u)/(1+t);nz=np.broadcast_to((t-1)/(1+t),z.shape)
    return np.stack((h.real,h.imag,z),axis=-1).reshape(-1,3),np.stack((nh.real,nh.imag,nz),axis=-1).reshape(-1,3)


def on_shell(O,b,d,L):
    older=np.array(O,float)/(2**20)
    return shell.extended(marks.wide_outer(older,b),b,d,L,.065)


def near(P,N,Q,d,H,dx,trees,r,orientation,grad=False,include_points=False):
    P=P@Q.T+d;N=N@Q.T
    allz=[];allg=[]
    for which in ('I','O'):
        orders=[(inner*orientation,-inner,2*r) for inner in (-1,1)]
        if include_points:orders+= [(a,b,r) for a,b in ((0,-1),(0,1),(-1,0),(1,0))]
        for ms,ts,rhs in orders:
            x=P+ms*r*N
            pr=paid.input_projection(x,which,H,dx)
            tree,cloud=trees[which,ts]
            ds,idx=tree.query(pr)
            allz.append(ds-rhs)
            if grad:
                dl=(pr-cloud[idx])/np.maximum(ds[:,None],1e-14)
                if which=='I':
                    rr=np.maximum(pr[:,1],1e-14)
                    vv=np.column_stack((dl[:,0],dl[:,1]*x[:,1]/rr,dl[:,1]*(x[:,2]-H)/rr))
                else:
                    rr=np.maximum(pr[:,0],1e-14)
                    vv=np.column_stack((dl[:,0]*x[:,0]/rr,dl[:,0]*x[:,1]/rr,dl[:,1]))
                allg.append(np.column_stack((vv,np.cross(x-d,vv))))
    return np.array(allz),allg


def solve_pose(P,N,H,dx,trees,r,ori,seed,steps,full):
    merit,Q,d=seed
    for k in range(steps):
        v,g=near(P,N,Q,d,H,dx,trees,r,ori,True,full)
        merit=float(v.min())
        active=v<merit+.45
        J=np.array(g)[active];b=v[active]
        model=linprog([0]*6+[-1],A_ub=np.column_stack((-J,np.ones(len(J)))),b_ub=b,
                      bounds=[(-.2,.2)]*3+[(-.09,.09)]*3+[(None,None)],method='highs')
        if not model.success:break
        a=model.x[:3];w=model.x[3:6]
        best=(merit,Q,d)
        for scale in (1.,.5,.25,.125,.0625):
            Q1=Rotation.from_rotvec(scale*w).as_matrix()@Q;d1=d+scale*a
            sc=float(near(P,N,Q1,d1,H,dx,trees,r,ori,False,full)[0].min())
            if sc>best[0]:best=(sc,Q1,d1)
        if best[0]<=merit+1e-6:break
        merit,Q,d=best
    return merit,Q,d


def hard_bounds(I,O,H,dx,r):
    q=I[:,::10];o=O[:,::7]
    XX=np.array([[0,0,0.]])
    cc=paid.diameter_lower(q,o,XX,XX,r,-1,H,dx,33,np.eye(3))
    D=max(cc[a][0] for a in ('handle_shell','handle_self','shell_self'))
    gg=paid.cross(q,o,XX,XX,r,-1,H,dx,33)
    return D,min(gg['hard1'][0],gg['hard-1'][0]),paid.mark_lower(q,o,H,dx)[0]


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    old=np.load(cfg['donor'])
    I0=np.array(old['inner'],float)/int(old['scale']);Raw=old['outer']
    r=cfg['r'];allhard=[]
    for b,depth,H,dx in cfg['hard']:
        I,_=paid.design(I0,None,H,dx,.32-dx)
        O=on_shell(Raw,b,.37,depth)
        D,g,m=hard_bounds(I,O,H,dx,r)
        record=[b,depth,H,dx,D,g,m]
        allhard.append(record)
    (out/'hard.json').write_text(json.dumps(allhard,indent=2))
    print('NEW_ACTUAL_CLOSED_HARD_BUDGETS',json.dumps(allhard),flush=True)
    pairs=[h for h in allhard if h[4]<10.025 and h[5]>-.035 and h[6]>2.98]
    raw=qmc.Sobol(6,scramble=False).random_base2(cfg['sobol_power'])
    params=cfg['middle'];short=[]
    for h in pairs:
        b,L,H,dx=h[:4];I,_=paid.design(I0,None,H,dx,.32-dx)
        O=on_shell(Raw,b,.37,L)
        Ip=I[:,::10];Op=O[:,::7]
        trees=paid.meridian_trees(Ip,Op,r)
        for m,R,qhi in params:
            P,N=true_minimal(m,R,3,48,qhi);ori=-1
            best=[]
            for u in np.vstack(([.5,.5,.5,.5,.5,0],raw)):
                d=np.array([(u[0]-.5)*1.15,(u[1]-.5)*1.0,-.48+1.02*u[2]])
                Q=Rotation.from_euler('xyz',[(u[3]-.5)*.75,(u[4]-.5)*.75,2*np.pi*u[5]/(m-1)]).as_matrix()
                z=near(P,N,Q,d,H,dx,trees,r,ori)[0]
                best.append((float(z.min()),Q,d))
            best.sort(key=lambda a:-a[0])
            short.append((best[0][0],h,m,R,qhi,best[:2]))
    short.sort(key=lambda a:-a[0]);sol=[]
    # Retain different radius/mode and both exactly original and changed hardware configurations if feasible.
    roster=short[:cfg['best']]
    for m,R,qhi in params:
        hit=next((a for a in short if a[2:5]==(m,R,qhi)),None)
        if hit is not None and not any(i is hit for i in roster):roster.append(hit)
    for rank,(_,h,m,R,qhi,seeds) in enumerate(roster):
        b,L,H,dx=h[:4];I,_=paid.design(I0,None,H,dx,.32-dx)
        O=on_shell(Raw,b,.37,L);trees=paid.meridian_trees(I[:,::5],O[:,::4],r)
        P,N=true_minimal(m,R,6,96,qhi)
        opts=[solve_pose(P,N,H,dx,trees,r,-1,seed,12,True) for seed in seeds]
        merit,Q,d=max(opts,key=lambda a:a[0])
        P,N=true_minimal(m,R,13,193,qhi)
        z,_=near(P,N,Q,d,H,dx,paid.meridian_trees(I,O,r),r,-1,False,True)
        p=P@Q.T+d;n=N@Q.T
        dirs=np.asarray([[np.cos(t)*np.sin(v),np.sin(t)*np.sin(v),np.cos(v)] for t in np.linspace(0,2*np.pi,24,endpoint=False) for v in np.linspace(0,np.pi,11)])
        hull=paid.diameter_lower(I[:,::3],O[:,::2],p,n,r,-1,H,dx,51,dirs)
        rec=dict(b=b,L=L,H=H,dx=dx,m=m,R0=R,qhi=qhi,Q=Q.tolist(),d=d.tolist(),
                 working_merit=merit,closed_held=z.min(axis=1).tolist(),minimum=float(z.min()),
                 required_hull_D=max(a[0] for a in hull.values()),all_hull_pairs=hull,
                 mark=paid.mark_lower(I,O,H,dx)[0],hard_opposed=h[5])
        sol.append(rec)
        np.savez_compressed(out/f'full-new-{rank}.npz',P=p,N=n,inner=I,outer=O,metric_radii=np.array([R,qhi]),
                            rotation=Q,translation=d,orders=z)
        print('REAL_NEW_OPPOSED_MINIMAL_SHAPE',json.dumps(rec),flush=True)
        (out/'continuation.json').write_text(json.dumps(sol,indent=2))
    if not roster:(out/'continuation.json').write_text('[]')
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
