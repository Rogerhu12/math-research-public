"""Evaluate the globally specified two-mark material atlas away from its marked cores.

Each queried world-lattice coefficient comes from the nearest point of the actual
raw compact surface. The flow integrates all spatial variations through order two.
The terminal event uses signed distance and its native shape operator.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import time

import numpy as np
from flint import ctx
from scipy.interpolate import BSpline

import r940_evaluate_the_true_C2_transverse_material_flow_on_both_sides_of_an_actual_rational_torus_knot as seam

chart = seam.chart
par = seam.par
base = par.base
D = seam.d
GRID = 1 / 4096
CARDINAL = BSpline.basis_element(np.arange(7.), extrapolate=False)
OFFSETS = np.asarray(list(product(range(-2, 4), repeat=3)))
ORDERS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
          (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
PAIRS = [(0, 0), (0, 1), (1, 1)]


class RawPhase:
    def __init__(self, scene, t):
        m = scene.m
        self.sign = scene.gauge
        self.mp = base.h.dom.Map(m.world, m.repair['controls'], m.repair['labels'], t)
        self.parts = base.h.pieces(self.mp)
        self.anchors = base.physical(self.mp, self.parts, base.cent)
        self.weights = np.array([np.interp(float(t), m.parent['time'], row)
                                 for row in m.parent['coef'].T])
        self.contact = []
        l = min(15, int(16*t))
        f = float(16*t-l)
        for j, w in ((l, 1-f), (l+1, f)):
            coeff = m.new['coef'][j]
            if w and np.any(coeff):
                n = m.new['normals'][j]
                n = n / np.linalg.norm(n, axis=1)[:, None]
                self.contact.append((m.new['centers'][j], n, w*coeff))

    def __call__(self, p):
        W = base.physical(self.mp, self.parts, p % 1)
        W += np.einsum('pijk,k->pij', base.bank(W, self.anchors), self.weights)
        result = W.copy()
        for centers, normals, weights in self.contact:
            columns = par.restore.physical_columns(W, centers, normals)
            result += np.einsum('pijk,k->pij', columns, weights)
        return result

    def foot(self, x, seed):
        p = np.array(seed, copy=True)
        for _ in range(9):
            W = self(p)
            diff = W[:, 0] - x
            T = W[:, 1:3]
            residual = np.einsum('pij,pj->pi', T, diff)
            G = T @ T.swapaxes(1,2)
            H = np.einsum('pij,pj->pi',W[:,3:],diff)[:, [0,1,1,2]].reshape(G.shape)
            step = np.linalg.solve(G+H, residual[...,None])[...,0]
            if np.max(abs(step)) < 1.8e-14:
                break
            p -= step
        else:
            raise ArithmeticError(('foot Newton', float(abs(step).max())))
        T, n, B, S = seam.tensor(W,self.sign)
        u = -np.einsum('pi,pi->p',diff,n)
        err = np.linalg.norm(diff+u[:,None]*n,axis=1).max()
        if err > 2e-11 or np.max(abs(u)) >= .04:
            raise ArithmeticError(('unverified collar evaluation', float(err), float(abs(u).max())))
        return p, u, n, S


def smooth_transition(t):
    if t <= 0:
        return 0., 0., 0.
    if t >= 1:
        return 1., 0., 0.
    # The compact smooth exponential transition used in the fixed chart.
    a = -1/t + 1/(1-t)
    if abs(a)>650:
        return float(a>0), 0., 0.
    v = 1/(1+np.exp(-a))
    ap = 1/t**2 + 1/(1-t)**2
    app = -2/t**3 + 2/(1-t)**3
    return v, v*(1-v)*ap, v*(1-v)*((1-2*v)*ap**2+app)


def scalar_cutoff(q, grad, hessian):
    v, vp, vpp = smooth_transition(q)
    return v, vp*grad, vp*hessian + vpp*np.outer(grad,grad)


def scalar_product(a,b):
    u, du, hu = a
    v, dv, hv = b
    return u*v, u*dv+v*du, u*hv+v*hu+np.outer(du,dv)+np.outer(dv,du)


def segment_distance(p,n,q,m):
    v = q-p
    options = [np.linalg.norm(p+i*n-q-np.clip((p+i*n-q)@m,0,D)*m)
               for i in (0.,D)]
    options.extend(np.linalg.norm(q+i*m-p-np.clip((q+i*m-p)@n,0,D)*n)
                   for i in (0.,D))
    A=np.column_stack((n,-m))
    if np.linalg.det(A.T@A)>1.e-14:
        pair=np.linalg.solve(A.T@A,A.T@v)
        if np.all((pair>=0)&(pair<=D)):
            options.append(np.linalg.norm(A@pair-v))
    return min(options)


class WorldField:
    def __init__(self,raw,pins):
        self.raw = raw
        self.samples = {}
        W = raw(pins)
        T,n,B,S=seam.tensor(W,raw.sign)
        self.marks=list(zip(W[:,0],n,S))
        self.eta = min(.0005, segment_distance(W[0,0],n[0],W[1,0],n[1])/12)
        self.min_dot=1.

    def coefficients(self, nodes, original):
        keys=[tuple(a) for a in nodes.reshape(-1,3)]
        need={}
        for j,key in enumerate(keys):
            if key not in self.samples:
                need.setdefault(key, original[j//len(OFFSETS)])
        items=list(need.items())
        for start in range(0,len(items),1200):
            group=items[start:start+1200]
            k0=[i[0] for i in group]
            x=np.asarray(k0)*GRID
            seeds=np.asarray([i[1] for i in group])
            _,u,normal,_=self.raw.foot(x,seeds)
            if np.max(abs(u))>=.04:
                raise ArithmeticError('world-grid coefficient outside unit cut-off')
            self.samples.update(zip(k0,normal))
        return np.array([self.samples[k] for k in keys]).reshape(len(nodes),len(OFFSETS),3)

    def jet(self,x,original):
        ij=np.floor(x/GRID).astype(np.int64)
        nodes=ij[:,None,:]+OFFSETS[None,:,:]
        c=self.coefficients(nodes,original)
        u=x[:,None,:]/GRID-nodes+3
        weights=[np.nan_to_num(CARDINAL(u,nu=j), nan=0.)/GRID**j for j in range(3)]
        z=[]
        base_c=c[:,0]
        for o in ORDERS:
            w=weights[o[0]][:,:,0]*weights[o[1]][:,:,1]*weights[o[2]][:,:,2]
            out=np.einsum('pk,pkj->pj',w,c-base_c[:,None,:])
            z.append(out if sum(o) else out+base_c)
        V=z[0]
        J=np.stack(z[1:4],axis=-1)
        H=np.stack([z[i] for i in (4,5,6,5,7,8,6,8,9)],axis=-1).reshape(-1,3,3,3)
        eta=self.eta
        for P,n,S in self.marks:
            part=np.eye(3)-np.outer(n,n)
            for j,y in enumerate(x-P):
                s=y@n
                a=part@y
                aa=a@a
                if s<=-eta or s>=D+eta or aa>=eta**2:
                    continue
                cutoff=scalar_cutoff((eta**2-aa)/(8*eta**2/9),-2*a/(8*eta**2/9),-2*part/(8*eta**2/9))
                zero=np.zeros((3,3))
                cutoff=scalar_product(cutoff,scalar_cutoff((s+eta)/(2*eta/3),n/(2*eta/3),zero))
                cutoff=scalar_product(cutoff,scalar_cutoff((D+eta-s)/(2*eta/3),-n/(2*eta/3),zero))
                b,db,bb=cutoff
                L=-S@np.linalg.inv(np.eye(3)-s*S)
                L1=-L@L
                L2=2*L@L@L
                W=n+L@a
                DW=L@part+np.outer(L1@a,n)
                DD=(np.einsum('i,j,k->ijk',L2@a,n,n)
                    +np.einsum('ij,k->ijk',L1@part,n)
                    +np.einsum('ik,j->ijk',L1@part,n))
                delta=W-V[j]
                ddelta=DW-J[j]
                H[j]+=b*(DD-H[j])+np.einsum('i,jk->ijk',delta,bb)+np.einsum('ij,k->ijk',ddelta,db)+np.einsum('ik,j->ijk',ddelta,db)
                J[j]+=b*ddelta+np.outer(delta,db)
                V[j]+=b*delta
        return V,J,H

def varying_jet(state, field, original):
    V,J,H=field.jet(state[:,0],original)
    out=np.empty_like(state)
    out[:,0]=V
    out[:,1:]=np.einsum('pab,pib->pia',J,state[:,1:])
    for k,(i,j) in enumerate(PAIRS,3):
        out[:,k]+=np.einsum('pabc,pb,pc->pa',H,state[:,1+i],state[:,1+j])
    return out


def integrate(W, times, count, field, original):
    step=times[:,None,None]/count
    state=W.copy()
    for _ in range(count):
        k1=varying_jet(state,field,original)
        k2=varying_jet(state+step*k1/2,field,original)
        k3=varying_jet(state+step*k2/2,field,original)
        k4=varying_jet(state+step*k3,field,original)
        state+=step*(k1+2*k2+2*k3+k4)/6
    return state


def stop(field, W, original, nstep):
    l=np.full(len(W),D)
    for _ in range(6):
        w=integrate(W,l,nstep,field,original)
        p,u,n,S=field.raw.foot(w[:,0],original)
        V,J,_=field.jet(w[:,0],original)
        speed=np.einsum('pi,pi->p',n,V)
        if np.min(speed)<=.96:
            raise ArithmeticError(('transversality',np.min(speed)))
        if np.max(abs(u-D)) < 8e-14:
            break
        l-=(u-D)/speed
    else:
        raise ArithmeticError('stopped-flow event Newton did not converge')
    sd=S@np.linalg.inv(np.eye(3)-D*S)
    T0=w[:,1:3]
    ell=-np.einsum('pi,pai->pa',n,T0)/speed[:,None]
    T=T0+ell[:,:,None]*V[:,None,:]
    Jp=np.einsum('pab,pib->pia',J,T0)
    Jv=np.einsum('pij,pj->pi',J,V)
    for k,(i,j) in enumerate(PAIRS,3):
        q=w[:,k]+ell[:,j,None]*Jp[:,i]+ell[:,i,None]*Jp[:,j]+(ell[:,i]*ell[:,j])[:,None]*Jv
        normal_II=np.einsum('pi,pij,pj->p',T[:,i],sd,T[:,j])
        ellij=(normal_II-np.einsum('pi,pi->p',q,n))/speed
        w[:,k]=q+ellij[:,None]*V
    w[:,1:3]=T
    end=field.raw(p)
    foot_gap=np.linalg.norm(w[:,0]-end[:,0]-D*n,axis=1).max()
    return w, dict(foot_gap=float(foot_gap),minimum_speed=float(speed.min()),
                   maximum_event_error=float(np.max(abs(u-D))), grid_samples=len(field.samples))


def second_inverse(c,z):
    p,J,res=chart.invert(c,z)
    # J rows are labeled by the output coordinate z and columns by the raw p.
    shapes=np.array([chart.NX,chart.NY])
    local=p*shapes
    idx=np.floor(local).astype(int)
    h=local-idx
    off=np.arange(-2,4)
    coeffs=c.reshape(chart.NX,chart.NY,2)[(idx[:,0,None,None]+off[None,:,None])%chart.NX,
                                        (idx[:,1,None,None]+off[None,None,:])%chart.NY]
    H=np.empty((len(p),2,2,2))
    for i,j in PAIRS:
        orders=[int(i==k)+int(j==k) for k in range(2)]
        terms=[np.nan_to_num(CARDINAL(h[:,k,None]-off+3,nu=orders[k]),nan=0.)*shapes[k]**orders[k]
               for k in range(2)]
        H[:,i,j]=H[:,j,i]=np.einsum('pi,pj,pijc->pc',*terms,coeffs)
    inv_H=-np.einsum('pia,pjb,pabk,pkl->pijl',J,J,H,J)
    return p,J,inv_H,res


def compose(w,J,H):
    out=w.copy()
    T=w[:,1:3]
    h=w[:,[3,4,4,5]].reshape(-1,2,2,3)
    out[:,1:3]=J@T
    hj=np.einsum('pia,pjb,pabc->pijc',J,J,h)+np.einsum('pija,pac->pijc',H,T)
    out[:,3:]=hj[:,[0,0,1],[0,1,1]]
    return out


def main():
    tic=time.monotonic()
    ctx.prec=120
    scene=chart.Scene()
    arr=np.load(next(Path('positive-charts').rglob('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')))
    marks=chart.grid(64,40)[[969,2249]]
    z=np.vstack((marks, np.array([[.41927,.71431],[.19673,.50813]])))
    ss=[];saved={'fixed_registered_labels':z,'marks':marks}
    # The same two world segments define the material chart for all phases and
    # all refinements. Both test labels away from the segments are never pinned.
    for j,t in enumerate((Fraction(0),Fraction(7,8),Fraction(1))):
        raw=RawPhase(scene,t)
        c=arr['coefficients'][int(24*t)]/int(arr['Q'])
        beta=arr['origins'][int(48*t)]
        original,J,H,res=second_inverse(c,z+beta)
        W=raw(original)
        native=scene.m.six(t,original)
        check=float(abs(W-native).max())
        if check>3e-8:
            raise ArithmeticError(('cached world differs from original',check))
        field=WorldField(raw,original[:2])
        T,n,B,S=seam.tensor(W,raw.sign)
        raw_tangents=T@(np.eye(3)-D*S)
        prev=None
        phase=[]
        for count in (2,4,8):
            y,stats=stop(field,W,original,count)
            zr=compose(y,J,H)
            exact_mark=seam.local_hit(scene.m,t,original[:1],native[:1],raw.sign)[0]
            stats.update(steps=count,chart_inverse=float(res),raw_six_error=check,
                    first_mark_six_error=float(abs(y[0]-exact_mark[0]).max()),
                    both_mark_first_error=float(abs(y[:2,1:3]-raw_tangents[:2]).max()),
                    unpinned_first_change=float(abs(y[2:,1:3]-raw_tangents[2:]).max()),
                    unpinned_position_change=float(abs(y[2:,0]-(W[2:,0]+D*n[2:])).max()))
            if prev is not None:
                stats['actual_registered_refinement_by_order']=[float(abs(zr[2:,a:b]-prev[2:,a:b]).max()) for a,b in ((0,1),(1,3),(3,6))]
            prev=zr
            saved['phase_%i_steps_%i'%(j,count)]=zr
            phase.append(stats)
            print('TRUE TWO MARK FLOW', str(t), stats,flush=True)
        ss.append(dict(t=str(t),rows=phase,eta=field.eta))
    # Only the unscaled parallel is integrated; the spatially constant
    # equal-area scalar multiplies every stored six-jet by the very same q(t).
    np.savez_compressed('actual-fixed-world-grid-material-flow-and-two-variations.npz',**saved)
    out=dict(phases=ss,grid=GRID,fixed_extra_marks=0,quantity='unscaled signed parallel in registered coordinates',
             elapsed_seconds=time.monotonic()-tic)
    Path('complete-fixed-mark-atlas-world-grid-refinement.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
