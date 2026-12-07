"""Integrate the actual wide-entropy metric against the prescribed eight curves.

At every trial the midpoint strain operator acts on a whole material velocity.
Curvature and signed-ball working inequalities are differentiated at physical
world fields and checked nonlinearly on all 5008 registered points.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
from scipy.sparse import block_diag,diags,hstack,vstack
from scipy.spatial import cKDTree
from r940_design_a_complete_closed_reference_by_projecting_its_marker_velocity_before_moving_the_initial_shape import (
    ProjectedShape,inner_geometry,physical_geometry)
from r940_fit_the_reduced_first_and_second_isometry_equations_inside_the_actual_whole_reference_curvature_and_diameter_cone import Geometry
from r940_choose_the_whole_enneper_reference_metric_with_both_projected_time_derivatives_and_registered_marker_displacements import motion

R=.429
KM=1/R-.003
GOAL=.60
MU=.0006

class RateProjection:
    def __init__(self,model,mid,old,target,step):
        self.model=model
        train=model.ids
        T,W,orth=inner_geometry(mid[train])
        B1,B2=model.train.matrices[1:3]
        D1=diags(W[:,0,0])@B1
        D2=diags(W[:,1,0])@B1+diags(W[:,1,1])@B2
        cols=[]
        for j in range(3):
            x=diags(orth[:,0,j]);y=diags(orth[:,1,j])
            cols.append(vstack((2*x@D1,np.sqrt(2.)*(x@D2+y@D1),2*y@D2)))
        A=hstack(cols,format="csr")
        T0=model.W[train,1:3]
        To=old[train,1:3]
        delta=To@To.transpose(0,2,1)-T0@T0.transpose(0,2,1)
        wanted=-(1-np.exp(-22*step))/step*(W@delta@W.transpose(0,2,1))
        linear=np.r_[wanted[:,0,0],np.sqrt(2.)*wanted[:,0,1],wanted[:,1,1]]
        K=(A.T@A+MU*block_diag([model.reg]*3)).toarray()
        K.flat[::len(K)+1]+=1e-6*model.n
        self.K=cho_factor(K,check_finite=False)
        self.constraints=model.constraints
        self.M=cho_solve(self.K,self.constraints.T,check_finite=False)
        self.S=cho_factor(self.constraints@self.M,check_finite=False)
        unc=cho_solve(self.K,A.T@linear,check_finite=False)
        self.base=unc+self.M@cho_solve(self.S,target.T.ravel()-self.constraints@unc,check_finite=False)
        self.cond=None

    def tangent(self,J):
        q=cho_solve(self.K,J.T,check_finite=False)
        return q-self.M@cho_solve(self.S,self.constraints@q,check_finite=False)

    def solve(self,rows,prices):
        if not rows:
            return self.base.reshape(3,-1).T,dict(rows=0,active=0,dual_steps=0)
        J=np.stack([r.T.ravel() for r in rows])
        z=self.tangent(J);H=J@z
        nrm=np.sqrt(np.maximum(H.diagonal(),1e-18))
        gram=H/nrm/nrm[:,None];f=(J@self.base-np.asarray(prices))/nrm
        def cost(x):
            hx=gram@x
            return .5*x@hx-f@x,hx-f
        sol=minimize(cost,np.zeros(len(f)),jac=True,method="L-BFGS-B",bounds=[(0,2e5)]*len(f),
                options=dict(maxiter=650,ftol=4e-15,gtol=1e-9,maxcor=18))
        d=self.base-z@(sol.x/nrm)
        drift=self.constraints@(d-self.base)
        d-=self.M@cho_solve(self.S,drift,check_finite=False)
        return d.reshape(3,-1).T,dict(rows=len(f),active=int(sum(sol.x>1e-8)),
              dual_steps=int(sol.nit),linear_violation=float(max(0,np.max(J@d-prices))))


def active(model,Y,margin=.12):
    g=Geometry(model,Y)
    rows=[];vals=[];tags=[]
    order=np.argsort(abs(g.k).ravel())[::-1]
    chosen=[]
    for h in order:
        i,j=divmod(int(h),2);k=g.k[i,j];p=abs(k)
        if p<KM-margin or len(chosen)>=80:break
        if any(j==m and np.linalg.norm(g.p[i]-g.p[l])<.055 for l,m in chosen):
            continue
        a=g.bits[i,:,j];v=a@g.T[i]
        w=np.array([a[0]**2,2*a[0]*a[1],a[1]**2]);z=w@g.field[i,3:]
        d=np.zeros((6,3));d[1:3]=g.n_pull(i,z)-2*k*a[:,None]*v;d[3:]=w[:,None]*g.N[i]
        rows.append(np.sign(k)*g.add_rows(i,d));vals.append(KM-p);tags.append(("k",i,j));chosen.append((i,j))
    pairs=cKDTree(g.co).sparse_distance_matrix(cKDTree(g.ci),2*R+.010,output_type="coo_matrix")
    chosen=set()
    for ix in np.argsort(pairs.data):
        i,j,l=int(pairs.row[ix]),int(pairs.col[ix]),float(pairs.data[ix])
        if len(chosen)>=40:break
        # Short-chord diagonal pairs are covered by actual all-point nonlinear
        # repricing on each accepted step. Include close obstructing pairs.
        if i==j or (np.linalg.norm(g.p[i]-g.p[j])<.18 and l>=2*R-.000003):continue
        if i in chosen:continue
        w=(g.co[i]-g.ci[j])/max(l,1e-14)
        rows.append(g.center(j,-R,w)-g.center(i,R,w))
        vals.append(l-2*R);tags.append(("b",i,j));chosen.add(i)
    return rows,vals,tags


def state(model,Y):
    g=physical_geometry(Y,R)
    _,white,_=inner_geometry(model.W)
    v=white@Y[:,1:3]
    G=v@v.transpose(0,2,1)-np.eye(2)
    e=np.linalg.eigvalsh(G)
    g["true_metric_max"]=float(abs(e).max())
    g["true_metric_rms"]=float(np.sqrt(np.sum(G*G)/len(G)))
    return g


def safe(z):
    return (z["curvature"]<=KM+1e-8 and z["opposite_margin"]>=-1.5e-8 and z["minimum_area"]>=.27)


def step_trial(model,data,C,t,h):
    old=model.W+model.all.eval(C)
    target=(motion(data,[t+h])[0,0]-(model.space.reference+model.space.M@C))/h
    op=RateProjection(model,old,old,target,h)
    rows,margins,tags=active(model,old,margin=.18)
    prices=[.75*m/max(h,.027) for m in margins]
    best=None
    rounds=[]
    for it in range(7):
        vel,du=op.solve(rows,prices)
        dY=model.all.eval(vel)
        end=old+h*dY
        mid=old+h*dY/2
        # At half a step the exact material trajectory includes its known
        # marker-position correction, independent of the shape fit.
        liftmid=model.space.lift(model.space.reference+motion(data,[t+h/2])[0,0]-
            (model.space.reference+model.space.M@(C+h*vel/2)))
        mid+=model.all.eval(liftmid)
        e=state(model,end);m=state(model,mid)
        rounds.append(dict(round=it,endpoint=e,midpoint=m,qp=du))
        if safe(e) and safe(m):
            if best is None or e["true_metric_rms"]<best[0]:
                best=(e["true_metric_rms"],C+h*vel,e,m,vel,rounds[:])
            if it>=1:break
            op=RateProjection(model,mid,old,target,h)
            continue
        length=h if not safe(e) else h/2
        point=end if not safe(e) else mid
        nr,nm,nt=active(model,point,margin=.015)
        for row,gap,tag in zip(nr,nm,nt):
            if gap>.004:continue
            rows.append(row)
            # Recenter each cut at the evaluated world field; include a small
            # strict reserve for quadratic curvature or center displacement.
            reserve=.00015 if tag[0]=="k" else 2e-7
            prices.append(float((gap-reserve)/length+np.sum(row*vel)))
        if len(rows)>430:break
    return best,rounds


def main(inp,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    data=np.load(next(Path(inp).rglob("actual-analytic-broadened-Enneper-whole-reference.npz")))
    model=ProjectedShape(data,R,marker_motion=motion)
    C=model.initial.copy()
    assert abs(C).max()==0.
    h=.014;t=0.;hist=[];fails=[];coeff=[C.copy()];times=[0.]
    original=state(model,model.W)
    for it in range(150):
        h=min(h,GOAL-t)
        if h<1e-7:break
        trial,rr=step_trial(model,data,C,t,h)
        if trial is None:
            fails.append(dict(t=t,h=h,rounds=rr))
            print("PHYSICAL_STEP_REJECTED",t,h,rr[-1]["endpoint"]["curvature"],
                  rr[-1]["endpoint"]["opposite_margin"],flush=True)
            h/=2
            if h<.0005:break
            continue
        _,C,e,m,vc,rr=trial
        err=float(abs(model.space.reference+model.space.M@C-motion(data,[t+h])[0,0]).max())
        t+=h;times.append(t);coeff.append(C.copy())
        line=dict(t=t,h=h,true_endpoint=e,true_midpoint=m,marker_error=err,qp=rr[-1]["qp"])
        hist.append(line)
        print("WHOLE_GEOMETRY_FLOW",json.dumps(line),flush=True)
        if it%4==0 or t>=GOAL-1e-12:
            np.savez_compressed(out/"all-accepted-physical-time-coefficients.npz",times=times,
                coefficients=coeff,current_six=model.W+model.all.eval(C),reference_six=model.W)
        h=min(.018,h*1.27)
        if t>=GOAL-1e-12:break
    np.savez_compressed(out/"all-accepted-physical-time-coefficients.npz",times=times,
        coefficients=coeff,current_six=model.W+model.all.eval(C),reference_six=model.W)
    result=dict(final_phase=t,requested_phase=GOAL,original=original,history=hist,failures=fails,
             fixed_initial_metric=True,marked_trajectories=True,later_diameter_free=True,
             continuous_reach_certified=False,exact_common_metric_certified=False)
    (out/"fixed-initial-metric-and-geometry-guarded-flow.json").write_text(json.dumps(result,indent=2)+"\n")
    print("FINAL_ENNEPER_GEOMETRY_FLOW",json.dumps(dict(t=t,accepted=len(hist),rejected=len(fails),last=hist[-1] if hist else original)),flush=True)

if __name__=="__main__":main(*sys.argv[1:])
