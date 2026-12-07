"""Change actual cap source centers using both active three-ball paths and active rolling cells."""
import ast
import itertools
import json
import time
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist
import solve
from solve import base, support, calc_d

R = .5
D_MAX = 4.347
TARGET_RADIUS = .447
MIN_MARGIN = .00070


def install_cell_engine():
    # Retain enough cells to see both sides of the remaining two angular sectors.
    source = Path('dual.py').read_text()
    node = next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='dual_envelope')
    src = ast.get_source_segment(source,node)
    src = src.replace('[:12]', '[:64]').replace('[:16]', '[:112]')
    exec(compile(src, 'entire-mixed-cells-with-more-critical-sites', 'exec'), base.__dict__)


def radius_data(A, seed=723893):
    return base.dual_envelope(A, R, seed, retain=True)


def topology_ok(record):
    t = record['finite_topology']
    return t['b0'] == 1 and t['b1'] == 0 and t['b2'] == 0


def circ(points):
    d = points[1:] - points[0]
    G = d @ d.T
    if np.linalg.cond(G) > 2e9:
        return None
    w = np.linalg.solve(G, .5 * np.diag(G))
    return points[0] + w @ d, np.r_[1-w.sum(), w]


def cell_rows(record, data):
    """Differentiate the active MEC or the actual nearest empty dual sphere."""
    A = data['A']
    tet = data['T']
    tree = cKDTree(A)
    built = set()
    rows = []
    for cell in record['top_cells']:
        ids = tuple(sorted(cell['ids']))
        v, mec, lo = cell['variance'], cell['mec2'], cell['alpha_min']
        if v < 2*(R*R - (TARGET_RADIUS+.006)**2):
            continue
        if mec <= 4*R*R-lo+1e-10:
            choices = [sub for n in range(2,len(ids)+1) for sub in itertools.combinations(ids,n)]
            sign, target = 1., mec
        else:
            common = np.flatnonzero((tet == ids[0]).any(axis=1))
            for idx in ids[1:]:
                common = common[(tet[common] == idx).any(axis=1)]
            choices = {ids}
            for t in tet[common]:
                ext = tuple(set(t)-set(ids))
                for n in range(1,len(ext)+1):
                    for s in itertools.combinations(ext,n):
                        choices.add(tuple(sorted(ids+s)))
            choices = sorted(choices,key=len)
            sign, target = -1., lo
        for sub in choices:
            ss = np.array(sub,int)
            if (sign,sub) in built:
                break
            pp = A[ss]
            out = circ(pp)
            if out is None:
                continue
            center, weights = out
            rs = float(np.sum((center-pp[0])**2))
            if abs(rs-target)>3e-7:
                continue
            if sign>0 and (weights.min() < -1e-7 or np.sum((A[list(ids)]-center)**2,axis=1).max()>rs+5e-8):
                continue
            if sign<0 and tree.query(center)[0]**2 < rs-3e-7:
                continue
            # Envelope differentiation of the circumradius squared. For MEC, the
            # barycentric weights are nonnegative. For a clipped Voronoi face,
            # the signed weights are the derivative of its circumsphere radius.
            dv = sign*2*weights[:,None]*(pp-center)
            rows.append((ss,dv,v))
            built.add((sign,sub))
            break
    return rows


def geometry_merit(J, info, radius, D):
    # The first term sees the two exact remaining clusters through shortest paths.
    # The second gives useful credit for a thicker source before a large route move.
    return J + .12*max(0.,info['largest_squared_excess'])**2 + 6*max(0.,TARGET_RADIUS-radius)**2


def move_joint(A, base_direction, rows, bank):
    mobile = np.arange(22529,len(A))
    if not len(rows) or not len(mobile):
        return base_direction
    dist, near = bank.query(A[mobile])
    safe = np.clip((dist-1.0154)/.047,0,1)
    ids = sorted({i for ss,_,_ in rows for i in ss if i>=22529})
    if not ids:
        return base_direction
    centers = support.distinct(A[ids],.15)
    W = np.exp(-cdist(A[mobile],centers,'sqeuclidean')/(2*.18**2))
    W *= safe[:,None]
    W /= np.maximum(1.,W.sum(axis=1))[:,None]
    P = np.zeros((len(A),len(centers)))
    P[mobile] = W
    factor = cho_factor(W.T@W + 3*np.eye(len(centers)))
    normals, budgets = [], []
    for ss,dv,v in rows:
        normals.append(P[ss].T@dv)
        budgets.append(2*(R*R-TARGET_RADIUS**2)-v-np.sum(dv*base_direction[ss]))
    Hids=ConvexHull(A).vertices
    H=A[Hids]
    for start in range(0,len(H),100):
        d=cdist(H[start:start+100],H)
        ii,jj=np.nonzero(d>D_MAX-2*R-.09)
        for i,j in zip(ii+start,jj):
            if i>=j:
                continue
            s,t=Hids[[i,j]]
            dd=H[i]-H[j];l=np.linalg.norm(dd);u=dd/l
            b=(D_MAX-2*R-l)-np.dot(u,base_direction[s]-base_direction[t])
            delta=P[s]-P[t]
            if np.linalg.norm(delta)>.005:
                normals.append(delta[:,None]*u)
                budgets.append(b)
    risk=np.flatnonzero((safe>.01)&(dist<1.11)&(W.max(axis=1)>.03))
    # Include the most exposed member of each local group. Full admission checks
    # below use every mobile center against the entire outer hard station bank.
    if len(risk)>120:
        z=np.argsort(dist[risk]);risk=risk[z[:120]]
    for k in risk:
        i=mobile[k];u=-(A[i]-bank.data[near[k]])/dist[k]
        normals.append(W[k,:,None]*u)
        budgets.append(dist[k]-1.01555-np.dot(u,base_direction[i]))
    N=np.array(normals);rhs=np.array(budgets)
    ni=cho_solve(factor,N.transpose(1,0,2).reshape(len(centers),-1)).reshape(len(centers),len(N),3).transpose(1,0,2)
    flat=N.reshape(len(N),-1)
    # Separate the violated rows before building the dual Gram.
    chosen=[]
    coeff=np.zeros((len(centers),3))
    for turn in range(8):
        violation=flat@coeff.ravel()-rhs
        if chosen:violation[chosen]=-np.inf
        ind=np.flatnonzero(violation>2e-6)
        if not len(ind): break
        chosen.extend(ind[np.argsort(violation[ind])[-min(14,len(ind)):]].tolist())
        G=flat[chosen]@ni[chosen].reshape(len(chosen),-1).T
        b=rhs[chosen]
        def obj(lam):
            return .5*lam@(G@lam)+lam@b, G@lam+b
        result=minimize(obj,np.zeros(len(chosen)),jac=True,method='L-BFGS-B',
                        bounds=[(0.,30.)]*len(chosen),options=dict(maxiter=300,ftol=1e-13))
        coeff=-(result.x@ni[chosen].reshape(len(chosen),-1)).reshape(len(centers),3)
    delta=W@coeff
    mx=np.linalg.norm(delta,axis=1).max()
    if mx>.12: delta*=.12/mx
    new=base_direction.copy()
    new[mobile]+=delta
    return new


def pad_critical(A,geo,data,bank,count):
    """Give the worst feasible zero cells additional actual interior sites."""
    H=A[ConvexHull(A).vertices]
    planned=[]
    dirs=np.r_[np.zeros((1,3)),np.eye(3),-np.eye(3)]
    for row in geo['top_cells'][:count]:
        ss=np.array(row['ids'])
        pts=data['A'][ss]
        keys=np.array([pts.mean(0),*((p+q)*.5 for p,q in itertools.combinations(pts,2))])
        for x in keys:
            # The projected points can lie close to the native donor. Move them
            # directly away from the true sampled outer hard centers, then recheck.
            sep,ix=bank.query(x)
            direction=(x-bank.data[ix])/max(1e-10,sep)
            for push in (0.,max(0.,1.025-sep),max(.036,1.075-sep)):
                c=x+push*direction
                planned.extend(c+.038*dirs)
    if not planned:return A
    P,_=support.admit(support.distinct(np.asarray(planned),.033),H,bank,A,D_MAX)
    if not len(P):return A
    # Insertion jitter is restricted to newly constructed free centers.
    P=P+np.random.default_rng(182+count).uniform(-1,1,P.shape)*1e-8
    picked=[]
    for p in P:
        if picked and np.linalg.norm(np.asarray(picked)-p,axis=1).max()>=D_MAX-2*R:continue
        picked.append(p)
    if not picked:return A
    return np.r_[A,np.array(picked)]


def refresh(m,A,edge):
    x,v=m.project(A)
    norm=v[:,1:4]
    m.x=x.copy()
    m.n0[m.n:]=norm/np.linalg.norm(norm,axis=1)[:,None]
    m.edges=cKDTree(x).query_pairs(edge,output_type='ndarray')
    return x


def main():
    tic=time.perf_counter();solve.setup();install_cell_engine()
    base.R=R;base.ROUTE_R=.42
    out=Path('out');out.mkdir(exist_ok=True)
    src=np.load(next(Path('prior').rglob('complete-all-angle-physical-cap.npz')))
    A=src['A'].copy()
    if len(A)!=35161:raise ValueError('wrong starting body')
    o=np.load(next(Path('original').rglob('whole-physical-world-and-short-route-refinements.npz')))
    make=lambda h,e,f:solve.material(o['Y'],o['oracle'][:,1:4],h,e,f)
    m=make(.069,.21,.13);held=make(.045,.19,.105)
    saved_hard=A[:22529].copy()
    h,n,_=base.hard(1.075,352,1024);bank=cKDTree(h+R*n)
    # Retain the material indices of both prior grids while rebuilding their charts
    # with the actual boundary and true normal of this 35,161-site initial body.
    refresh(m,A,.215);refresh(held,A,.191)
    history=[];trials=[]
    for step in range(15):
        g,data=radius_data(A);rad=g['global_gradient_radius'];D=calc_d(A,R)
        J,stat,x,me,du,spread,ch,grad=solve.current(m,A)
        merit=geometry_merit(J,stat,rad,D)
        rows=cell_rows(g,data)
        print('ACTUAL_CELL_AND_MATERIAL',step,len(A),D,rad,J,stat['largest_squared_excess'],stat['positive'],len(rows),flush=True)
        history.append(dict(step=step,sites=len(A),D=D,radius=rad,root_cells=g['top_cells'][:8],gradient_rows=len(rows),material=stat))
        if not stat['positive'] and rad>D/10+.002:break
        direct=solve.movement(A,grad,bank)
        joint=move_joint(A,direct,rows,bank)
        pure=move_joint(A,np.zeros_like(A),rows,bank)
        H=A[ConvexHull(A).vertices]
        P,price=support.admit(support.candidate_points(x,me,du,ch),H,bank,A,D_MAX)
        plan=support.select(A,P,price,(ch,me,du,spread),D,0.,number=12)
        def variants():
            # Route-driven candidates can gain new limiting cells elsewhere. Repair
            # those specific cells on the candidate geometry before assessing it.
            if plan:
                for nb,amount in ((12,.85),(6,.55)):
                    yield 'route-insert',support.padded_sources(A,plan[:nb],P,H,bank,D_MAX,amount),True
            for frac in (1.,.44,.18,.075):
                yield 'joint-move-'+str(frac),A+frac*joint,True
            for count in (28,9,3):
                yield 'active-cell-fill-'+str(count),pad_critical(A,g,data,bank,count),False
            yield 'active-cell-move',A+.65*pure,False
        accepted=False
        def check(name,B,repair_allowed):
            if len(B)==len(A) and np.max(abs(B-A))<1e-10:return None
            if np.max(abs(B[:22529]-saved_hard))>1e-11:raise ValueError('hard source changed')
            if bank.query(B[22529:])[0].min() < 1.0149:return None
            diam=calc_d(B,R)
            if diam>=D_MAX:return None
            try:j,info,_=solve.current(m,B,withgrad=False)
            except ValueError as ex:
                trials.append([step,name,str(ex)]);return None
            if j>J+max(.001,12*(TARGET_RADIUS-rad)**2):
                trials.append([step,name,'route',j]);return None
            rec,dat=radius_data(B); rr=rec['global_gradient_radius']
            merit2=geometry_merit(j,info,rr,diam)
            good=topology_ok(rec) and rr>=diam/10+MIN_MARGIN and merit2<merit-2e-6
            trials.append([step,name,'full',j,info['largest_squared_excess'],rr,diam,merit2,good])
            if good:return B
            if repair_allowed and j<J-4e-5 and rr<max(TARGET_RADIUS,diam/10+MIN_MARGIN):
                for nn in (16,4):
                    C=pad_critical(B,rec,dat,bank,nn)
                    if len(C)>len(B):
                        ans=check(name+'-actual-repair-'+str(nn),C,False)
                        if ans is not None:return ans
            return None
        for name,B,repair in variants():
            chosen=check(name,B,repair)
            if chosen is None:continue
            A=chosen;refresh(m,A,.215);refresh(held,A,.191)
            np.savez_compressed(out/'accepted-joint-source.npz',A=A,hard_source_count=22529,R=R)
            print('ACCEPTED_SIMULTANEOUS_SOURCE',step,name,len(A),trials[-1],flush=True)
            accepted=True;break
        (out/'joint-history.json').write_text(json.dumps(dict(history=history,trials=trials),indent=2))
        if not accepted:break
    J,info,world=solve.current(held,A,withgrad=False)
    g,data=radius_data(A);D=calc_d(A,R)
    np.savez_compressed(out/'complete-joint-geometry-material-cap.npz',A=A,R=R,D=D,hard_tags=held.uv,material_ids=held.ids,world=world)
    end=dict(sites=len(A),diameter=D,finite_radius=g['global_gradient_radius'],macro=solve.macro(.60),independent=info,
             time_seconds=time.perf_counter()-tic,history=history,trials=trials,top_cells=g['top_cells'][:30])
    (out/'final-joint-cap.json').write_text(json.dumps(end,indent=2))
    print('INDEPENDENT_REAL_JOINT_CAP',json.dumps({k:v for k,v in end.items() if k not in ('history','trials','top_cells')}),flush=True)

if __name__=='__main__':main()
