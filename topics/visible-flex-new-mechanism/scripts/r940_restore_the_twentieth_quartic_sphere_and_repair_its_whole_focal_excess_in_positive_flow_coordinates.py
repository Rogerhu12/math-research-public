"""Apply scalar transverse world deformations to the restored twentieth exterior.

Each retained jet differentiates one scalar field times A times the parent position.
The complete circular Gram and both true principal curvatures are recomputed on
each trial. Only a sampled result is reported.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from joined_material import member
from whole_ray_connector import Ring
from new_quartic_world import OldWorld, CompleteWorld
from outer_angular_physics import PositionShoulder, RingRow, aligned_vectors, grid
from free_quartic_world import Rich


class WorldRow:
    def __init__(self, raw, parent):
        self.t = raw.t
        self.B = raw.B
        self.F = raw.F + self.B @ parent
        self.ray = raw.ray
        self.Y = self.F * raw.ray
        self.ori = raw.ori
        self.r = raw.r

    def eval(self, coefficients):
        scalar = self.B @ coefficients
        a, au, av, auu, auv, avv = scalar
        Y, Yu, Yv, Yuu, Yuv, Yvv = self.Y
        lift = lambda value, vec: value[:, None] * vec
        def jet(value, *terms):
            return value + sum(lift(v, w) for v, w in terms)
        X, U, V, UU, UV, VV = self.F
        self.W = np.array([
            jet(X, (a, Y)),
            jet(U, (au, Y), (a, Yu)),
            jet(V, (av, Y), (a, Yv)),
            jet(UU, (auu, Y), (2*au, Yu), (a, Yuu)),
            jet(UV, (auv, Y), (au, Yv), (av, Yu), (a, Yuv)),
            jet(VV, (avv, Y), (2*av, Yv), (a, Yvv))])
        X, U, V, UU, UV, VV = self.W
        G = np.einsum('aij,bij->iab', self.W[1:3], self.W[1:3])
        cross = np.cross(U, V)
        area = np.linalg.norm(cross, axis=1)
        if area.min() < 1.e-10:
            raise ValueError('focal trial lost tangent rank')
        self.N = self.ori * cross / area[:, None]
        II = np.einsum('aij,ij->ia', self.W[[3,4,4,5]], self.N).reshape(-1,2,2)
        self.G, self.II = G, II
        self.k, self.kv = aligned_vectors(II, G)
        self.g, self.gv = aligned_vectors(G, G.mean(axis=0))
        self.diam = 2*np.linalg.norm(X, axis=1)
        self.support = ((self.N*(X-self.r*self.N)) @ self.ray)
        return np.array([abs(np.log(self.g)).max(), self.r*abs(self.k).max(),
                         self.diam.max(), self.support.min(), area.min(),
                         np.mean(np.log(self.g)**2)])

    def mean_metric_derivative(self):
        U, V = self.W[1:3]
        Y, Yu, Yv = self.Y[:3]
        B, Bu, Bv = self.B[:3]
        dot = lambda X, Z: np.sum(X*Z, axis=1)[:, None]
        return np.array([2*(dot(U,Y)*Bu+dot(U,Yu)*B).mean(axis=0),
                         (dot(U,Y)*Bv+dot(V,Y)*Bu+(dot(U,Yv)+dot(V,Yu))*B).mean(axis=0),
                         2*(dot(V,Y)*Bv+dot(V,Yv)*B).mean(axis=0)])

    def test(self, i, x, kind, dbar=None):
        p, q = x
        f, fu, fv, fuu, fuv, fvv = self.B[:,i]
        X, U, V, UU, UV, VV = self.W[:,i]
        Y, Yu, Yv, Yuu, Yuv, Yvv = self.Y[:,i]
        T = p*U+q*V
        Y1 = p*Yu+q*Yv
        f1 = p*fu+q*fv
        dG = 2*((T@Y)*f1+(T@Y1)*f)
        if kind == 'metric':
            eig = x @ self.G[i] @ x
            dg = (p*p*dbar[0]+2*p*q*dbar[1]+q*q*dbar[2])
            return abs(np.log(eig)), np.sign(np.log(eig))*(dG/eig-dg)
        k = x @ self.II[i] @ x
        X2 = p*p*UU+2*p*q*UV+q*q*VV
        gamma = np.linalg.solve(self.G[i], [U@X2, V@X2])
        f2 = p*p*fuu+2*p*q*fuv+q*q*fvv-gamma[0]*fu-gamma[1]*fv
        Y2 = p*p*Yuu+2*p*q*Yuv+q*q*Yvv-gamma[0]*Yu-gamma[1]*Yv
        N = self.N[i]
        dII = (N@Y)*f2+2*(N@Y1)*f1+(N@Y2)*f
        return self.r*abs(k), self.r*np.sign(k)*(dII-k*dG)

    def distance_derivative(self,i):
        X = self.W[0,i]
        return 2*(X @ self.Y[0,i])/np.linalg.norm(X)*self.B[0,i]


def report(rows, c):
    vals = np.array([row.eval(c) for row in rows])
    return np.array([*vals[:,:3].max(axis=0), *vals[:,3:5].min(axis=0), np.sqrt(vals[:,5].mean())])


def point_set(rows, kind, peak, angular_keep=12, total=140):
    entries = []
    for h, row in enumerate(rows):
        if kind == 'metric':
            v = abs(np.log(row.g))
        elif kind == 'focus':
            v = row.r*abs(row.k)
        else:
            v = row.diam[:,None]
        for j in range(v.shape[1]):
            nt = len(v)
            for index in np.array_split(np.arange(nt),angular_keep):
                i = index[int(np.argmax(v[index,j]))]
                if v[i,j] > peak - (.08 if kind=='focus' else .045 if kind=='metric' else .12):
                    entries.append((v[i,j],h,int(i),j))
    ordered = sorted(entries,reverse=True)
    # Neighboring angles and depths share a strain scale. Keep one first, then
    # fill the remaining quota with spatially distinct orbits.
    selected = []
    cells = set()
    for v,h,i,j in ordered:
        row=rows[h]
        key=(int(row.t/.044),int(16*i/len(row.G)),j)
        if key in cells:
            continue
        selected.append((h,i,j))
        cells.add(key)
        if len(selected)==total:
            break
    return selected


def solve(rows, c, baseline, scales, metric_cap, additional):
    n = len(c)
    A, b = [], []
    def add(gradient, rhs, objective=0):
        A.append(np.r_[gradient*scales, -gradient*scales, objective])
        b.append(rhs)
    for h,i,j in set(point_set(rows,'focus',baseline[1])+additional['focus']):
        row = rows[h]
        vec = row.kv[i]
        for angle in (0.,-.30,.30):
            x = np.cos(angle)*vec[:,j]+np.sin(angle)*vec[:,1-j]
            val, grad = row.test(i,x,'focus')
            add(grad,1-val,-1.)
    by_row = {}
    for h,i,j in set(point_set(rows,'metric',baseline[0])+additional['metric']):
        row = rows[h]
        if h not in by_row:
            by_row[h]=row.mean_metric_derivative()
        val,grad=row.test(i,row.gv[i,:,j],'metric',by_row[h])
        add(grad,metric_cap-val)
    for h,i,j in set(point_set(rows,'diam',baseline[2],total=65)+additional['diam']):
        row=rows[h]
        add(row.distance_derivative(i),9.5495-row.diam[i])
    cost=np.r_[np.full(2*n,.00010),1.]
    opt=linprog(cost,A_ub=np.asarray(A),b_ub=np.array(b),
                bounds=[(0,1)]*(2*n)+[(0,None)],method='highs')
    if not opt.success:
        return None
    return (opt.x[:n]-opt.x[n:2*n])*scales


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(inp/str(cfg['parent_archive']),cfg['parent_member'])) as f:
        z={k:f[k] for k in f}
    with np.load(member(inp/str(cfg['twenty_steps']),'actual-whole-quartic-polar-world-with-free-polar-jet-and-contact-coefficients.npz')) as f:
        oldc, sites, inherited_scales, oldheld = (f[k].copy() for k in ('coefficients','sites','scales','held_values'))
    base=Ring(z,inp,4096);base.initialize_chart(inp)
    old=OldWorld(base)
    S=CompleteWorld(old,PositionShoulder(inp/str(cfg['quartic_archive']),base),.43,.60,0.)
    design=Rich(old,sites)
    rows=[WorldRow(row,oldc) for row in grid(base,S,old,design,256,144)]
    c=np.zeros(len(oldc))
    init=report(rows,c)
    if np.max(abs(init-oldheld))>1e-9:raise ArithmeticError(('twentieth-parent',init,oldheld))
    ucheck=2*np.pi*(np.arange(128)+.25)/128.
    new_depths=np.r_[np.linspace(.655,2.07,96),old.coord(np.array([.0035,.002,.001,.0005,.00025,.00008]))]
    for depth in new_depths:
        raw=RingRow(depth,S.raw(depth,ucheck),design.evaluate(depth,ucheck),-base.ori,.955,rows[0].ray)
        rows.append(WorldRow(raw,oldc))
    # Normalize the transverse direction only once from the restored position,
    # and retain the actual physical support eigenvalues in every trial report.
    scales=inherited_scales/np.maximum(1.,np.max([np.linalg.norm(row.Y[0],axis=1).max() for row in rows]))
    rng=np.random.default_rng(616)
    vv=rng.normal(size=len(c))*scales;vv/=max(np.linalg.norm(vv),1.)
    probe=min(rows,key=lambda rr:abs(rr.t-1.05));eps=2e-6
    for kind in ('metric','focus'):
        probe.eval(c);arr=abs(np.log(probe.g)) if kind=='metric' else probe.r*abs(probe.k)
        i,j=np.unravel_index(arr.argmax(),arr.shape)
        x=(probe.gv if kind=='metric' else probe.kv)[i,:,j]
        baseval,gr=probe.test(i,x,kind,probe.mean_metric_derivative())
        probe.eval(c+eps*vv);up=(abs(np.log(probe.g)) if kind=='metric' else probe.r*abs(probe.k))[i,j]
        probe.eval(c-eps*vv);lo=(abs(np.log(probe.g)) if kind=='metric' else probe.r*abs(probe.k))[i,j]
        err=abs((up-lo)/(2*eps)-gr@vv)
        print('TRANSVERSE_FULL_DIRECTION_AUDIT',kind,float(baseval),float(err),flush=True)
        if err>2e-6:raise ArithmeticError(('shape derivative',kind,err))
    cur=report(rows,c);history=[]
    print('TRUE_TWENTIETH_WORLD_TRANSVERSE_FIELD',json.dumps(dict(restored=init.tolist(),expanded=cur.tolist(),stations=sum(len(row.F[0]) for row in rows),scalar_columns=len(c))),flush=True)
    add={k:[] for k in ('focus','metric','diam')}
    for attempt in range(24):
        if len(history)>=cfg['iterations'] or cur[1]<.9995:break
        cap=max(.24,min(.272,cur[0]+.016))
        dc=solve(rows,c,cur,scales,cap,add)
        if dc is None:
            print('NO_QUALIFIED_TRANSVERSE_LINEAR_PILOT',attempt,flush=True);break
        failed=None;accepted=False
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=report(rows,c+a*dc)
            if trial[1]<cur[1]-max(5e-7,.004*a*(cur[1]-1)) and trial[0]<=cap and trial[2]<9.55 and trial[3]>.03:
                c+=a*dc;cur=trial;history.append(dict(step=20+len(history)+1,alpha=a,values=trial.tolist()))
                print('ACCEPTED_ACTUAL_FULL_FOCAL_TRANSVERSE_WORLD',json.dumps(history[-1]),flush=True)
                np.savez_compressed(out/'actual-spd-transverse-coefficients-on-the-twentieth-whole-world.npz',
                       coefficients=c,parent_coefficients=oldc,sites=sites,scales=scales,held_values=trial)
                accepted=True;break
            if failed is None:
                failed={k:point_set(rows,k,trial[idx],total=55)
                        for idx,k in ((0,'metric'),(1,'focus'),(2,'diam'))}
        if not accepted:
            report(rows,c)
            changes=0
            for k in add:
                oldset=set(add[k]);oldset.update(failed[k]);changes+=len(oldset)-len(add[k]);add[k]=sorted(oldset)
            print('RETAINED_TRUE_FINITE_STEP_CONTACTS',attempt,changes,flush=True)
            if not changes:break
    (out/'actual-transverse-whole-comparison.json').write_text(json.dumps(dict(initial=init.tolist(),steps=history)))


if __name__=='__main__':
    main()
