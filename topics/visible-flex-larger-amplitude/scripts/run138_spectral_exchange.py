"""Proximal exchange for the upper true Gram and lower affine Gram walls.

The unit in both grids is one relative peak of the current true physical
parent. Every separation round reads all original nodes and both eigenvalues.
Each supporting affine cut acts on the actual shared Cartesian coefficients.
"""
import hashlib
from types import SimpleNamespace
import numpy as np
from scipy.sparse import csr_matrix
from run138_continuous_ray import contract, section, signed_peaks, search


def finite_hash(x):
    return hashlib.sha256(np.ascontiguousarray(x,dtype="<f8").tobytes()).hexdigest()


def actual_cuts(D, q, old, j, h, dv, du, per_grid):
    # Upper norm squared is convex in the position, lower bound substitutes
    # the smaller tangent Gram (h is positive semidefinite at every node).
    # A tangent taken at a nonzero upper trial must include that trial's
    # actual derivative and its negative quadratic intercept.
    upper = q if j is None else q+j+h
    affine = q if j is None else q+j
    picked = []
    extreme = -float("inf")
    for group,(lo,hi) in enumerate(zip(D.bounds[:-1],D.bounds[1:])):
        cap = old[0] if group == 0 else max(old)
        for sg,field in ((1,upper),(-1,affine)):
            part=field[lo:hi]
            wall=(sg*.5*(part[:,0]+part[:,2]) +
                  np.hypot(.5*(part[:,0]-part[:,2]),part[:,1]))/cap
            first=int(np.argmax(wall))
            extreme=max(extreme,float(wall[first]))
            # Use disjoint radial strips to cover near ties without masking
            # the global extremum; the exact maximum above never uses pins.
            count=min(per_grid,hi-lo)
            split=np.linspace(0,hi-lo,count+1,dtype=int)
            ids={first}
            if count>1:
                for left,right in zip(split[:-1],split[1:]):
                    ids.add(int(left+np.argmax(wall[left:right])))
            for k in sorted(ids):
                i=int(lo+k);c,s=section(part[k],sg)
                A=c*D.V[i]+s*D.U[i]
                intercept=sg*contract(q[i],c,s)
                if sg==1 and dv is not None:
                    extra=c*dv[i]+s*du[i]
                    A=A+extra
                    intercept-=float(extra@extra)
                score=float(wall[k])
                picked.append((score,i,sg,float(c),float(s),A.copy(),float(intercept),cap))
    return extreme,sorted(picked,key=lambda item:-item[0])


class Exchange:
    def __init__(self,D,old,modes,smoothing,limit,kernel):
        self.D=D; self.old=old; self.limit=limit; self.kernel=kernel
        self.columns=np.flatnonzero(np.asarray(D.F.desc,dtype=int)[:,1]<=3*modes)
        self.desc=[D.F.desc[int(i)] for i in self.columns]
        F=SimpleNamespace(nw=D.F.nw,W=D.F.W[:,self.columns],br=D.F.br,
                          desc=self.desc,L=D.F.L,cap=D.F.cap)
        self.shape=F.W.shape
        self.riesz=kernel.RadialRiesz(F,smoothing)
        self.records={}
        self.priority=set()

    def add(self, rows, maximum):
        D=self.D
        added=0
        for score,i,sg,c,s,A,offset,cap in rows:
            if added>=maximum:
                break
            # A new upper tangent at the same eigenvector is distinct when its
            # actual varied world vector changes. No decimal binning of angles.
            key=(i,sg,c.hex(),s.hex(),A.tobytes(),float(offset).hex())
            if key in self.records:
                continue
            ph=D.ph[i:i+1]
            er=np.asarray(D.F.br.angular(self.desc,ph,0))[0]
            et=np.asarray(D.F.br.angular(self.desc,ph,1))[0]
            J=D.J[i]
            gr=er.T@(2*sg*(c*J[0]+s*J[2])*A)
            gt=et.T@(2*sg*(c*J[1]+s*J[3])*A)
            local=(D.dr[i,:,None]*gr + D.r[i,:,None]*gt)/cap
            self.records[key]=(i,sg,score,offset/cap,local)
            if len(self.records)<=20:
                self.priority.add(key)
            added+=1
        if len(self.records)>self.limit:
            # Keep the original most-active rows and all newly added leading
            # rows. The next separator still scans every omitted marked site.
            removable=[k for k in self.records if k not in self.priority]
            for key in removable[:len(self.records)-self.limit]:
                del self.records[key]
        return added

    def direction(self,strength):
        D=self.D
        rr=list(self.records.values());n=len(rr);nr,nc=self.shape
        ii=np.asarray([x[0] for x in rr])
        rows=np.arange(n)[:,None,None]
        physical=(D.lo[ii,None,None].astype(np.int64)+np.arange(6)[None,:,None])*nc+np.arange(nc)
        weights=np.asarray([x[4] for x in rr])
        matrix=csr_matrix((weights.ravel(),(np.broadcast_to(rows,weights.shape).ravel(),
                                physical.ravel())),shape=(n,nr*nc))
        reps=self.riesz.inverse_rows(matrix.toarray().reshape(n,nr,nc))
        flat=reps.reshape(n,-1)
        K=matrix@flat.T
        K=.5*(K+K.T)
        diag=np.diag(K)
        positive=diag[diag>0.]
        if len(positive)==0:
            return None,dict(rows=n,active_rows_with_nonzero_gradient=0)
        scale=float(np.median(positive))
        offsets=np.asarray([x[3] for x in rr])
        lam,info=self.kernel.pairwise_simplex(K/scale,offsets,strength,max_iterations=18000)
        signal=-(strength/scale)*(lam@flat).reshape(nr,nc)
        peak=float(np.max(abs(signal)))
        cap=min(1.,2.e-4/max(peak,np.finfo(float).tiny))
        direction=np.zeros_like(D.F.W)
        direction[:,self.columns]=cap*signal
        pred=np.asarray(matrix@(cap*signal).ravel())+offsets
        info.update(rows=n,unscaled_peak=peak,coefficient_cap_multiplier=cap,
                    maximum_cut_at_returned_step=float(pred.max()),
                    unit="relative to each group's actual starting peak",
                    cut_signs=[sum(x[1]==s for x in rr) for s in (1,-1)],
                    active_rows_with_nonzero_gradient=len(positive))
        return direction,info


def proposals(D,q,old,modes,level,cfg,backend,emit):
    result=[]; options=[]
    _,initial=actual_cuts(D,q,old,None,None,None,None,cfg.initial_strips)
    # Store enough true opposing supports for the flat starting error. The
    # two original peak groups (common and whole) have identical priority.
    ex=Exchange(D,old,modes,cfg.smoothing,cfg.active,backend.kernel)
    ex.add(initial,min(cfg.active//2,len(initial)))
    seen=set()
    for turn in range(cfg.exchange_rounds):
        strength=cfg.prox_strength[turn%len(cfg.prox_strength)]
        direction,info=ex.direction(strength)
        if direction is None or not np.any(direction):
            emit("Run138-zero-prox-direction",level=level,round=turn,details=info)
            break
        identifier=finite_hash(direction)
        dv,du=D.delta(direction)
        _,j,h=backend.legacy.quadratics(D.V,D.U,dv,du)
        surrogate,viol=actual_cuts(D,q,old,j,h,dv,du,cfg.exchange_strips)
        real=signed_peaks(q+j+h,D.bounds,old)
        added=ex.add(viol,cfg.exchange_added)
        envelope_minus_model=surrogate-info["maximum_cut_at_returned_step"]
        mark=viol[0]
        entry=dict(method="true-upper-and-affine-lower-full-grid-proximal-exchange",
                   radial_spans=D.F.nw,free_frequency_index=modes,level=level,
                   exchange=turn+1,dimension=int(np.prod(ex.shape)),
                   stiffness=strength,smoothing=cfg.smoothing,actual_step_sha256=identifier,
                   all_grid_normalized_upper_model=surrogate,all_grid_normalized_true_value=real[0][0],
                   max_separation_above_model=envelope_minus_model,
                   full_separator_address=[mark[1],mark[2],float(D.t[mark[1]]),float(D.u[mark[1]])],
                   added=added,solver=info)
        emit("Run138-whole-grid-convex-separation",**entry)
        if identifier not in seen:
            index=len(result)
            result.append((entry,direction))
            seen.add(identifier)
            for peak,common,alpha,peaks,sites in search(D,q,j,h,old,cfg.ray_rounds,emit,index):
                key=max(peak/max(old), common/old[0])
                options.append((key,index,alpha,peaks,sites))
        if added==0 and turn+1>=len(cfg.prox_strength):
            break
        if cfg.exhausted():
            break
    options.sort(key=lambda row: (row[0],abs(row[2]),row[1]))
    return result,options
