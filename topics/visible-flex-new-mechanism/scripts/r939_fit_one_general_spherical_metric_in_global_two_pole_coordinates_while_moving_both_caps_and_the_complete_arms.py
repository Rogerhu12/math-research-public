"""One common, generally nonrotational metric and actual changes of all nine complete spatial shapes."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist

import r939_certify_every_time_and_both_poles_of_the_complete_spherical_material_chart_from_its_finite_spline_controls as orientation
import r939_read_the_two_physical_polar_jets_and_all_cartesian_material_derivatives_in_the_same_global_sphere_chart as fields
import r939_optimize_the_complete_two_spindle_cap_sphere_with_a_single_metric_and_two_fully_registered_angular_coordinates as physical

g=fields.green;world=g.world;b=world.b;TAU=g.TAU


class Grid:
    def __init__(self,cylinder,p,n,m,angle_phase,radial_phase,angular_order):
        S=cylinder.S
        low=-b.POLE+.065*S;high=-low
        cuts=np.r_[world.center.edges(p),-.85*b.CUT,.85*b.CUT,
                   b.POLE-S*np.array([.6,.71,.76,1.56]),-b.POLE+S*np.array([.6,.71,.76,1.56])]
        sample=low+(high-low)*(np.arange(n)+radial_phase)/n
        ss=np.unique(np.r_[cuts,sample,low,high]);ss=ss[(ss>=low)&(ss<=high)]
        self.x=np.unique(np.r_[cylinder.forward(ss),[-cylinder.end-5.,cylinder.end+5.]])
        self.s=cylinder.inverse(self.x);self.r=b.shape(self.s)[1]
        self.u=TAU*(np.arange(m)+angle_phase)/m
        self.native=TAU*np.arange(angular_order)/angular_order
        self.weights=world.interpolation_weights(self.u,angular_order)
        self.X,self.U=np.broadcast_arrays(self.x[:,None],self.u)
        self.cyl=cylinder;self.p=p

    def metric(self,z,t,factors):
        j=world.change(z,t,self.s,self.native,self.p,factors)[0]
        coords=np.stack([self.r[:,None,None]*j[1],j[2]],axis=-1)
        c=np.einsum('uv,svda->suda',self.weights,coords,optimize=True)
        return c.swapaxes(-1,-2)@c


def logs(H,pos,cylinder):
    physical_s=cylinder.inverse(pos[...,0]);radii=b.shape(physical_s.ravel())[1].reshape(physical_s.shape)
    mu,V=np.linalg.eigh(H)
    if np.min(mu)<=0 or np.min(radii)<=0:raise ValueError('A reference or physical metric lost positivity')
    return np.log(mu/radii[...,None]**2),V


def evaluation(y,base,gr,ts,charts,scalar,coeff,design=False):
    z,cap,_=physical.parameters(y,base)
    samples=[];stats=[]
    for t,ch in zip(ts,charts):
        I=gr.metric(z,t,cap);pos,H,det=g.forward_metric(ch,I,gr.X,gr.U)
        logmu,V=logs(H,pos,gr.cyl)
        B=scalar.matrix(pos[...,0],pos[...,1])
        ref=B@coeff
        val=logmu-ref[...,None]
        err=np.abs(np.expm1(val))
        idx=np.unravel_index(np.argmax(err),err.shape)
        stats.append(dict(t=float(t),max_error=float(err[idx]),log_error=float(np.max(abs(val))),
                          min_relative_metric=float(np.exp(val.min())),max_relative_metric=float(np.exp(val.max())),
                          min_chart_jacobian=float(det.min()),curvilinear_source=[float(gr.x[idx[0]]),float(gr.u[idx[1]])],
                          common_point=pos[idx[:2]].tolist(),quasiconformal_log=float(np.max(logmu[...,1]-logmu[...,0]))))
        if design:samples.append((B.reshape(-1,B.shape[-1]),logmu.reshape(-1,2)))
    return stats,samples


def spread_ids(v,num):
    return np.unique(np.r_[np.argsort(v)[-min(num,len(v)):],np.arange(0,len(v),max(1,len(v)//(num//4+1)))])


def fit_scalar(samples,coef,rounds=5):
    # A single finite positive tensor is used at every time. Both eigenvalues constrain that same field.
    rows,targets=zip(*samples);B=np.concatenate(rows);V=np.concatenate(targets)
    mu=V.mean(axis=1);gap=.5*(V[:,1]-V[:,0]);history=[]
    ix=spread_ids(abs(mu-B@coef)+gap,650)
    for _ in range(rounds):
        A=B[ix];one=-np.ones(len(A))
        M=np.r_[np.column_stack([A,one]),np.column_stack([-A,one])]
        sol=linprog(np.r_[np.zeros(B.shape[1]),1.],A_ub=M,b_ub=np.r_[mu[ix]-gap[ix],-mu[ix]-gap[ix]],
                    bounds=[(-1.,1.)]*B.shape[1]+[(0,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        coef=sol.x[:-1];v=abs(mu-B@coef)+gap
        histogram=[float(v.max()),float(sol.x[-1]),len(ix)];history.append(histogram)
        if v.max()<=sol.x[-1]+1e-8:break
        ix=np.unique(np.r_[ix,spread_ids(v,450)])
    return coef,history


def solve_charts(y,base,ts,quad,p):
    z,fac,_=physical.parameters(y,base);charts=[];res=[]
    for t in ts:
        chart,r=quad.solve(z,t,p,fac);charts.append(chart);res.append(r.tolist())
    return charts,res


def interpolate_charts(ts,charts,new_times):
    coef=CubicSpline(ts,np.stack([ch.coeff for ch in charts]),axis=0)(new_times)
    shift=CubicSpline(ts,np.stack([ch.constant for ch in charts]),axis=0)(new_times)
    out=[]
    for c,a in zip(coef,shift):
        item=g.Chart(charts[0].basis,c);item.constant=a;out.append(item)
    return out


def geometric_step(y,base,grid,ts,charts,scalar,coef,selected_columns,quad):
    z,fac,_=physical.parameters(y,base);stats,raw=evaluation(y,base,grid,ts,charts,scalar,coef,True)
    cols=np.array(selected_columns)
    physical_part=[];field_part=[];chart_part=[];values=[]
    Bslots=np.eye(len(y))[cols]
    perturb=[physical.parameters(y+2e-5*q,base)[:2] for q in Bslots]
    global_responses=[]
    for t,ch,(basis,eiglog) in zip(ts,charts,raw):
        residual=eiglog-(basis@coef)[:,None];ix=spread_ids(abs(residual).max(axis=1),85)
        ij=np.unravel_index(ix,grid.X.shape);sx,bu=grid.X[ij],grid.U[ij]
        I=grid.metric(z,t,fac)[ij]
        q,J=ch.get(sx,bu);inv=np.linalg.inv(J);H=inv.swapaxes(-1,-2)@I@inv;mu,vec=np.linalg.eigh(H)
        D=scalar.matrix(q[:,0],q[:,1],1,0)@coef+2*b.shape(grid.cyl.inverse(q[:,0]))[3]
        E=scalar.matrix(q[:,0],q[:,1],0,1)@coef
        delta=quad.response(ch,z,t,grid.p,fac,perturb,2e-5)
        global_responses.append(delta)
        bases=[ch.basis.matrix(sx,bu,i,j) for i,j in [(0,0),(1,0),(0,1)]]
        d=[]
        for column,(zz,ff) in enumerate(perturb):
            coefficients=delta[...,column]
            dx=bases[0]@coefficients
            dJ=np.stack([bases[1]@coefficients,bases[2]@coefficients],axis=-1)
            T=dJ@inv
            target=(D*dx[:,0]+E*dx[:,1])[:,None]
            di=(grid.metric(zz,t,ff)[ij]-I)/2e-5
            dh=inv.swapaxes(-1,-2)@di@inv
            d.append(np.einsum('nik,nij,njk->nk',vec,dh,vec,optimize=True)/mu-2*np.einsum('nik,nij,njk->nk',vec,T,vec,optimize=True)-target)
        time=np.array([t,t*(1-t)])
        physical_part.append(np.stack(d,axis=-1).reshape(-1,len(d)))
        field_part.append(np.repeat(-basis[ix],2,axis=0))
        chart_part.append(np.repeat(np.column_stack([-D[:,None]*time,-E[:,None]*time]),2,axis=0))
        values.append(residual[ix].ravel())
    A=np.column_stack([np.concatenate(physical_part),np.concatenate(chart_part),np.concatenate(field_part)])
    v=np.concatenate(values);one=-np.ones(len(v))
    M=np.r_[np.column_stack([A,one]),np.column_stack([-A,one])]
    limits=[.006 if i in (0,1,3,4) else .024 for i in cols]+[.065,.09,.11,.18]+[.035]*len(coef)
    sol=linprog(np.r_[np.zeros(A.shape[1]),1.],A_ub=M,b_ub=np.r_[-v,v],
                bounds=[(-v,v) for v in limits]+[(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    dy=np.zeros(len(y));dy[cols]=sol.x[:len(cols)];j=len(cols)
    chart_changes=np.stack(global_responses)@sol.x[:j]
    return dy,sol.x[j:j+4].reshape(2,2),sol.x[j+4:-1],chart_changes,float(sol.x[-1])


def shifted(charts,ts,delta,shape_derivative):
    out=[]
    for t,ch,dcoeff in zip(ts,charts,shape_derivative):
        item=g.Chart(ch.basis,ch.coeff+dcoeff);item.constant=ch.constant+delta@np.array([t,t*(1-t)]);out.append(item)
    return out


def worst(stats):return max(v['max_error'] for v in stats)


def run(cfg,out):
    archive=np.load('previous/recover.npz')
    base=archive['reference'];y=archive['shape'].copy()
    physical.f.wide.setup(cfg['front']);physical.f.pr=physical.c.velocity
    p=b.Phase(4.72,np.pi);cyl=g.Cylinder();ts=np.linspace(0,1,9)
    spaces=g.Functions(cyl.end,*cfg['chart_basis']);scalar=g.Functions(cyl.end,*cfg['scalar_basis'],scalar=True)
    quad=g.Quadrature(cyl,spaces,p,*cfg['quadrature'])
    work=Grid(cyl,p,*cfg['work']);guard=Grid(cyl,p,*cfg['guard'])
    charts,err=solve_charts(y,base,ts,quad,p)
    np.savez_compressed(out/'initial_coordinate_solutions.npz',chart=np.stack([c.coeff for c in charts]),times=ts,
                        residual=np.array(err),source_chart_basis=cfg['chart_basis'],cut=cyl.end)
    coef=np.zeros(scalar.size)
    first,pairs=evaluation(y,base,work,ts,charts,scalar,coef,True)
    coef,fit=fit_scalar(pairs,coef)
    prev,_=evaluation(y,base,guard,ts,charts,scalar,coef);score=worst(prev)
    start=dict(raw_polar_chart=first,common_scalar=prev,fit=fit,energy_linear_residual=err)
    stages=[];held=[];tip_error=[];geometry=[];chart_certificate={}
    def save():
        (out/'summary.json').write_text(json.dumps(dict(initial=start,steps=stages,held=held,geometry=geometry,
             six_derivative_closure=tip_error,chart_basis=cfg['chart_basis'],scalar_basis=cfg['scalar_basis'],
             cut=cyl.end,orientation_certificate=chart_certificate,statistic='physical I relative to one general positive spherical tensor'),indent=2)+'\n')
        np.savez_compressed(out/'recover.npz',shape=y,reference=base,chart=np.stack([ch.coeff for ch in charts]),
                            shift=np.stack([ch.constant for ch in charts]),scalar=coef,times=ts)
    save();print('GLOBAL_SPHERE_INITIAL',worst(first),score,flush=True)
    for stage,columns in enumerate(cfg['columns']):
        dy,da,dc,dreg,minimum=geometric_step(y,base,work,ts,charts,scalar,coef,columns,quad)
        trials=[];keep=None
        for scale in [1.,.48,.21,.08]:
            candidate=y+scale*dy
            if not physical.physical_ok(candidate):continue
            test_ch=shifted(charts,ts,scale*da,scale*dreg);test_c=coef+scale*dc
            stats,_=evaluation(candidate,base,guard,ts,test_ch,scalar,test_c)
            s=worst(stats);trials.append(dict(scale=scale,max_error=s,min_chart=min(v['min_chart_jacobian'] for v in stats)))
            if s<score and min(v['min_chart_jacobian'] for v in stats)>.12:
                score=s;keep=(candidate,test_ch,test_c)
        if keep is not None:y,charts,coef=keep
        stages.append(dict(directions=columns,linear_minimum=minimum,physical_step_norm=float(np.linalg.norm(dy)),
                           accepted=keep is not None,trials=trials,kept_error=score))
        save();print('GLOBAL_SPHERE_REAL_STEP',stage,stages[-1],flush=True)
    chart_certificate=orientation.certify(charts,spaces,cfg['orientation_sectors'])
    save();print('GLOBAL_SPHERE_DETERMINANT',json.dumps(chart_certificate),flush=True)
    for n,m,phase,roff,ang in cfg['held']:
        grid=Grid(cyl,p,n,m,phase,roff,ang)
        tset=np.linspace(0,1,17);test_ch=interpolate_charts(ts,charts,tset)
        report,_=evaluation(y,base,grid,tset,test_ch,scalar,coef);held.append(report)
        save();print('GLOBAL_SPHERE_FULL',n,m,worst(report),min(v['min_chart_jacobian'] for v in report),flush=True)
    z,fac,_=physical.parameters(y,base)
    # Record naked world invariants with the same final shape. Its separate angular arclength label is immaterial here.
    I_core=[];J_core=[];M_core=[];PA_core=[]
    QX,QA=np.broadcast_arrays(quad.x[:,None],quad.a)
    for t,ch in zip(ts,charts):
        raw=world.change(z,t,quad.s,quad.a,p,fac)
        C=np.stack([raw[-1][:,None,None]*raw[0][1],raw[0][2]],axis=-1)
        I=C.swapaxes(-1,-2)@C
        normalized=(np.sqrt(np.linalg.det(I))[...,None,None]*np.linalg.inv(I)).reshape(-1,2,2)
        PA,J=ch.get(QX,QA);I_core.append(I);J_core.append(J);PA_core.append(PA)
        D=quad.dx;E=quad.du;wq=quad.weights[:,None]
        F=normalized[:,0,0,None]*D+normalized[:,0,1,None]*E
        G=normalized[:,1,0,None]*D+normalized[:,1,1,None]*E
        M_core.append(D.T@(wq*F)+E.T@(wq*G)+quad.edge_energy)
    np.savez_compressed(out/'final_galerkin_operators.npz',times=ts,x=quad.x,u=quad.a,s=quad.s,weights=quad.weights,
                        physical_metric=np.stack(I_core),coordinates=np.stack(PA_core),coordinate_jacobian=np.stack(J_core),
                        complete_matrix=np.stack(M_core),basis_x=quad.dx,basis_u=quad.du,edge_energy=quad.edge_energy)
    check=physical.Mesh(91,61,.33,79,p)
    diagnostic=physical.verify(y,base,check,ts,.02,7.36)
    geometry.append({k:v for k,v in diagnostic.items() if k in ('curvature','ordered_balls','D0_sample','D_ball_test','pole_chords','areas','signed_volumes','area_span','factors')})
    T=cyl.forward(np.linspace(-b.POLE+.06*cyl.S,b.POLE-.06*cyl.S,61))
    angle=TAU*np.arange(47)/47
    full=[];poles=[]
    for t,ch in zip(ts,charts):
        J,err=fields.regular_jets(z,t,p,fac,ch,cyl,T[:,None],angle,65,.019)
        poles.append(fields.pole_jets(z,t,p,fac,ch,cyl))
        P,V,U,A,B,D=J
        # Independently compare the Gram obtained from developed world columns with the same scalar field.
        I=np.stack([V,U],axis=-1);G=I.swapaxes(-1,-2)@I
        ref=b.shape(cyl.inverse(T))[1][:,None]**2*np.exp(scalar.matrix(T[:,None],angle)@coef)
        e=np.linalg.eigvalsh(G)/ref[...,None]
        tip_error.append(dict(t=float(t),inverse_residual=err,developed_metric=float(np.max(abs(e-1)))))
        full.append(J)
    initial=np.vstack([full[0][0].reshape(-1,3),poles[0][0]])
    final=np.vstack([full[-1][0].reshape(-1,3),poles[-1][0]])
    da=pdist(initial);db=pdist(final)
    P=initial-initial.mean(axis=0);Q=final-final.mean(axis=0)
    singular=np.linalg.svd(P.T@Q,compute_uv=False)
    rms=np.sqrt(max(0.,(np.sum(P**2)+np.sum(Q**2)-2*singular.sum())/len(P)))
    geometry[0].update(common_coordinate_chord_witness=float(np.max(abs(da-db))/2),
                       common_coordinate_orthogonal_rms_lower_bound=float(rms),
                       polar_marked_witness=float(abs(da[-1]-db[-1])/2),
                       same_label_diameter_samples=[float(da.max()),float(db.max())])
    np.savez_compressed(out/'complete_worlds_and_jets.npz',T=T,angle=angle,worlds=np.stack(full),poles=np.stack(poles),
                        times=ts,reference_log_scale=scalar.matrix(T[:,None],angle)@coef)
    save();print('GLOBAL_SPHERE_WORLD',json.dumps(geometry),json.dumps(tip_error),flush=True)


if __name__=='__main__':
    run(json.load(open(sys.argv[1])),Path(sys.argv[2]))
