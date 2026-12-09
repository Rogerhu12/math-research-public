"""Correct the unaccepted larger joint world using true conformal-center controls. Every marked harmonic energy is unchanged by these controls."""
from pathlib import Path
import hashlib,json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flint import ctx,arb
from actual_joint_fixed_product_torus_world import ImmutableReference,fixed_front_at
from selected_embedded_reference import load_world,material
from joint_world_and_material_rows import material_ticks,det_margin
from registered_torus_changed_physical_proof import accepted
from large_periodic_world_loads import ND,Projector
from full_periodic_world_driver import ticks
from affine_conformal_rows import Basis,points,SH,DEN,mix,time_row
from continued_registered_periodic_world import unique_rows
from real_quadratic_world_trial import sample_H,period_record
from one_fixed_affine_metric_joint_world_and_shears import distances
from off_knot_physical_rows import preserved
from constant_area_parallel_repair import report

class Station:
    def __init__(self,K,t,ts,g,newchart,B,A,q,L,D):
        self.t=t;self.knots=g['maps']['knots'];self.k,self.a=time_row(self.knots,t)
        raw=mix(ts,t,K)/DEN
        v=A.jets(raw);self.ax=v[:,0];self.ad=np.linalg.norm(np.cross(v[:,1],v[:,2]),axis=-1)
        self.ax2=np.sum(self.ax*self.ax,axis=1);self.area=g['astar']
        z,J=material(q,t,fixed_front_at(g,t,ts,newchart))
        M=Basis(z,*SH,1).jets(raw);self.mx=M[:,0];self.mx2=np.sum(self.mx**2,axis=1)
        T=L@(J@M[:,1:3]);self.eigs=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
        Z=B.jets(raw);self.x=Z[:,0].copy();self.xx=np.sum(self.x**2,axis=1);T=Z[:,1:3]
        U=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];self.N=N;self.xn=np.sum(self.x*N,axis=1)
        Q=(Z[:,3:]@N[...,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        curv=np.linalg.eigvalsh(U@Q@U.swapaxes(-1,-2))
        ed=np.empty((len(N),2));feet=np.empty((len(N),2),np.int32)
        g['fun'](len(N),np.ascontiguousarray(self.x),np.ascontiguousarray(N),ed,feet)
        d=self.x[np.clip(feet,0,len(N)-1)]-self.x[:,None];ss=np.sum(d*d,axis=-1)
        valid=(ss>1e-22)&(feet>=0)&(feet<len(N))
        chord=2*np.sum(d*N[:,None],axis=-1)/np.maximum(ss,1e-22)
        chord=np.where(valid,chord,curv)
        self.curv=np.column_stack((curv,chord))
        self.sign=np.array([-1.,1.,-1.,1.]);self.r=D/10
    def values(self,centers,load=False):
        b=self.a@centers[self.k:self.k+2];bb=b@b
        wa=1-2*self.ax@b+bb*self.ax2;wm=1-2*self.mx@b+bb*self.mx2;wg=1-2*self.x@b+bb*self.xx
        if min(wa.min(),wm.min(),wg.min())<=.42:raise ArithmeticError('sampled conformal pole')
        density=self.ad/wa**2;scale=np.sqrt(self.area/density.mean())
        rat=self.eigs*(scale/wm[:,None])**2
        e=(rat-1)*np.array([-1.,1.])
        shift=2*(bb*self.xn-self.N@b);k=(wg[:,None]*self.curv+shift[:,None])/scale
        geo=self.r*k*self.sign
        if not load:return np.r_[e.max(0),geo.max(0)]
        iz=np.argsort(-e.ravel())[:50];ig=np.argsort(-geo.ravel())[:60]
        mean=np.average((self.ax-self.ax2[:,None]*b)/wa[:,None],axis=0,weights=density)
        ii=iz//2;jj=iz%2;vm=(self.mx[ii]-self.mx2[ii,None]*b)/wm[ii,None]
        dE=4*(2*jj-1)[:,None]*rat[ii,jj,None]*(vm-mean)
        ii=ig//4;jj=ig%4
        dW=2*(self.xx[ii,None]*b-self.x[ii]);dS=4*self.xn[ii,None]*b-2*self.N[ii]
        dK=(dW*self.curv[ii,jj,None]+dS)/scale+2*k[ii,jj,None]*mean
        dK*=self.r*self.sign[jj,None]
        return e.ravel()[iz],geo.ravel()[ig],dE,dK,iz,ig

def proposal(states,centers,trust):
    n=len(centers);m=3*n;ii=[];jj=[];vv=[];rhs=[]
    gm=max(s.values(centers)[2:].max() for s in states);bound=min(.9988,max(.9975,gm-.0012))
    for st in states:
        e,k,de,dk,_,_=st.values(centers,True)
        for val,der,dest,upper in [(e,de,m,0.),(k,dk,m+1,bound)]:
            begin=len(rhs);ids=np.arange(begin,begin+len(val))
            for j,weight in enumerate(st.a):
                for d in range(3):
                    ii.extend(ids);jj.extend([3*(st.k+j)+d]*len(ids));vv.extend(weight*der[:,d])
            ii.extend(ids);jj.extend([dest]*len(ids));vv.extend([-1.]*len(ids));rhs.extend(upper-val)
    limits=[(-trust,trust)]*m
    for j in (0,n-1):
        for d in range(3):limits[3*j+d]=(0.,0.)
    matrix=coo_matrix((vv,(ii,jj)),shape=(len(rhs),m+2)).tocsr()
    ans=linprog(np.r_[np.zeros(m),1.,32.],A_ub=matrix,b_ub=rhs,bounds=limits+[(0,None),(0,None)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:m].reshape(n,3),dict(geometry_target=bound,geometry_slack=ans.x[-1],predicted_spectrum=ans.x[-2])

def budget(states,center):
    a=np.stack([s.values(center) for s in states]);return [float(a[:,:2].max()),float(a[:,2:].max())]

def selection(v):
    return (max(0.,v[1]-.9994),v[0]) if v[1]>=1 else (0.,v[0])

def station_audit(st,centers):
    ee,gg,ds,dg,ie,ig=st.values(centers,True);rng=np.random.default_rng(940)
    d=rng.normal(size=centers.shape);v=st.a@d[st.k:st.k+2];h=5e-8
    costs=[st.values(centers+sg*h*d,True) for sg in (-1,1)]
    # Match rows by material and sign; an actual active row may exchange rank.
    err=[];tested=[]
    for k,ids,J in [(0,ie,ds),(1,ig,dg)]:
        a={int(i):x for i,x in zip(costs[0][4+k],costs[0][k])};b={int(i):x for i,x in zip(costs[1][4+k],costs[1][k])}
        dtest=[abs((b[int(i)]-a[int(i)])/(2*h)-J[j]@v) for j,i in enumerate(ids) if int(i) in a and int(i) in b]
        if len(dtest)<20:raise ArithmeticError('unstable selected audit cells')
        err.append(max(dtest));tested.append(len(dtest))
    if max(err)>2e-6:raise ArithmeticError(('conformal control differential',err))
    return [tested,err]

def eigen_geometry(stations,schedules):
    rows=[np.stack([st.values(b) for b in schedules]) for st in stations]
    table=np.stack(rows,axis=1)
    return table,[[float(u[:,:2].max()),float(u[:,2:].max())] for u in table]

def pole_certificate(K,ticks,den):
    x=[int(np.max(np.abs(K[...,i]))) for i in range(3)]
    b=[int(np.max(np.abs(ticks[:,i]))) for i in range(3)]
    numerator=sum(v*v for v in x)*sum(v*v for v in b);denominator=(int(DEN)*int(den))**2
    if numerator>=denominator:raise ArithmeticError('global hull does not exclude a conformal pole')
    return [str(numerator),str(denominator)]

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,g,oldtime=load_world();old,check,maps,proof,_=accepted()
    if not np.array_equal(check,ts):raise ArithmeticError('parent time order')
    ref=ImmutableReference(p,seed,old,ts,g)
    f=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
    dx=f['direction'];nodes=f['nodes'];project=Projector()
    C=ticks(ts,nodes,dx[:,:ND],1.);Y=project.world(old,C)
    mat=material_ticks(ts,nodes,dx[:,ND:],1.)
    half=project.world(old,f['selected_ticks']);halfmat=f['material_ticks']
    if np.array_equal(Y,half) or np.array_equal(mat,halfmat):raise ArithmeticError('full and accepted half must differ')
    halfrec=json.loads((p/'independent_physical_torus_step_with_one_frozen_affine_surface_metric_and_both_of_its_marked_harmonic_coordinates.json').read_text())
    halfproof=halfrec['physical_endpoint_proof'];halfD=float(arb(halfproof['initial_physical_diameter']).upper())
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    ep=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],maps['centers'][[0,-1]],weights,proof)
    D=float(arb(ep['initial_physical_diameter']).upper());marks=[float(arb(v['lower']).lower()) for v in ep['signed']]
    den=int(maps['denominator']);initial=maps['centers']/den
    bound=pole_certificate(Y,maps['centers'],den)
    hshape=(45,49);hh=Basis(points(hshape),*SH,1)
    ht=np.unique(np.r_[ts[::4],nodes,ts[[1,2,3,140,141,144,168,192,193,194,235,292,327]],(np.arange(65)+.431)/65])
    htarget=ref.period(hshape)
    def hscore(V):
        h=sample_H(V,ts,ht,hh,hshape)
        return [float(distances(h,htarget).max()),*period_record(h,ht,ts)]
    hp,hc=hscore(Y),hscore(half)
    extra=[]
    fn=p/'physical_point_checks_on_the_actual_remaining_successive_world_slabs.json'
    if fn.exists():extra.extend([r['coordinates'] for r in json.loads(fn.read_text())['points']])
    geo=unique_rows(np.vstack([g['BG'].x,points((39,45),.743)]+([np.asarray(extra)] if extra else [])))
    q=unique_rows(np.vstack((g['q'],points((41,45),.314))))
    A=Basis(points((83,97),.487),*SH,1)
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)));B=Basis(geo,*SH,2)
    t0=np.unique(np.r_[maps['knots'],nodes,ts[[0,1,2,3,23,24,139,140,141,168,191,192,193,194,195,227,230,235,292,327]],(np.arange(43)+.533)/43])
    states=[Station(Y,t,ts,g,mat,B,A,q,L,D) for t in t0]
    audit=[station_audit(states[i],initial) for i in [len(states)//4,3*len(states)//4]]
    current=initial.copy();history=[];schedules=[current.copy()];trust=.004
    start=budget(states,current);curr=start
    for step in range(15):
        d,lp=proposal(states,current,trust);trials=[];best=None
        for a in (1.,.5,.25,.125,.0625,.03125):
            b=np.rint((current+a*d)*den).astype(np.int64)/den
            z=budget(states,b);trials.append([a,*z])
            if z[0]<=start[0]+.018 and selection(z)<selection(curr) and (best is None or selection(z)<selection(best[1])):best=(b,z)
        history.append(dict(lp=lp,trials=trials,trust=trust))
        if best is None:
            trust*=.35
            if trust<.00009:break
            continue
        current,curr=best;schedules.append(current.copy());trust=min(.007,trust*1.3)
    del states
    testq=unique_rows(np.vstack((q,points((53,59),.821))))
    testg=unique_rows(np.vstack((geo,points((53,61),.237))))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(testq)));B=Basis(testg,*SH,2);A=Basis(points((105,115),.487),*SH,1)
    th=np.unique(np.r_[ts,t0,(np.arange(93)+.717)/93])
    def generate(V,chart,diam):
        for t in th:yield Station(V,t,ts,g,chart,B,A,testq,L,diam)
    eq,held=eigen_geometry(generate(Y,mat,D),schedules)
    half_table,baseline=eigen_geometry(generate(half,halfmat,halfD),[initial])
    candidates=[i for i,z in enumerate(held) if i>0 and z[1]<1 and z[0]<baseline[0][0]-1e-6]
    choose=min(candidates,key=lambda i:held[i][0]) if candidates and min(marks)>.3 and arb(ep['image_motion'])>0 and hp[1]<hc[1] else None
    select=choose if choose is not None else min(range(len(held)),key=lambda i:selection(held[i]))
    bint=np.rint(schedules[select]*den).astype(np.int64)
    if not np.array_equal(bint[[0,-1]],maps['centers'][[0,-1]]):raise ArithmeticError('fixed conformal endpoints changed')
    bound=pole_certificate(Y,bint,den)
    result=dict(original_selected_gain=.5,new_raw_gain=1.,full_signed=marks,full_image=ep['image_motion'],full_initial_diameter=D,
        fixed_target='normalized fourth product of the preceding 429 world',full_H=hp,half_H=hc,full_end=ep,
        work_times=len(t0),held_times=len(th),held_material=len(testq),held_two_foot_sites=len(testg),start_work=start,
        retained_work=curr,nonlinear_held=held,half_held=baseline[0],chosen=choose,best_observed=select,
        signed_chart_diagonals=det_margin(mat,g['locks'].radius),control_derivative_tests=audit,
        pole_product_squared=bound,history=history,raw_world_hash=hashlib.sha256(Y.astype('<i8').tobytes()).hexdigest())
    np.savez_compressed(o/'the_full_joint_raw_torus_and_the_new_conformal_supports_for_its_true_physical_geometry.npz',
       time=ts,raw_physical_ticks=C,material_ticks=mat,raw_world_hash=result['raw_world_hash'],knots=maps['knots'],
       centers=bint,denominator=den,selected=-1 if choose is None else choose,
       measured_time=th,new_full_budget=eq[select],old_half_budget=half_table[0])
    report(o,'real_conformal_center_motion_on_the_full_unaccepted_larger_raw_physical_torus.json',result)
    print('full world with equal-area conformal repair, true half and candidate',
          D,marks,ep['image_motion'],hc,hp,baseline,held,choose,select,audit,flush=True)
if __name__=='__main__':main()
