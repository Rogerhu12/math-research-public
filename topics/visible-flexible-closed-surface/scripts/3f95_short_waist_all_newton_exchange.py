"""Price both nonlinear strain signs in every Cartesian coefficient of the current waist.

The banded metric is the Gram of the true current spatial Jacobian.
All proposed displacements go through the same four independent position consumers.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_solve_banded, cholesky_banded


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


Q = module('3f95_short_waist_moving_frame_quadratic')
G = Q.W.Green
L, N = Q.L, Q.N


class Sites:
    def __init__(self, grid, basis, current):
        self.g = grid
        self.basis = basis
        self.A = basis.angular(grid.u, 0)
        self.Au = basis.angular(grid.u, 1)
        self.R, self.Rs = [np.vstack([r.toarray() for r, _ in k.factors]) for k in grid.B[:2]]
        self.current = current
        self.peak = current[0]['peak']

    def cuts(self, probe, affine, count):
        _, _, V, U, _ = self.current
        _, _, Vp, Up, _ = probe
        covectors, values = [], []
        for i, sign, p, q in Q.prices(self.g, probe, count, affine):
            ir, ia = divmod(i, len(self.g.u))
            vel = p*V[i] + q*U[i]
            delta = p*Vp[i] + q*Up[i] - vel if sign > 0 else np.zeros(3)
            j = (p*self.g.l[i]*self.Rs[ir,:,None]*(self.A[ia] @ (vel+delta))[None,:]
                 + q*self.g.m[i]*self.R[ir,:,None]*(self.Au[ia] @ (vel+delta))[None,:])
            covectors.append((2*sign/self.peak*j).ravel())
            values.append((sign*(vel@vel-1)-delta@delta)/self.peak)
        return np.array(covectors), np.array(values)


def numerical_fixture(sites, basis, c, obs):
    rng = np.random.default_rng(14189674)
    v = rng.normal(size=(basis.S.nr,basis.n))*1e-6
    step = basis.pack(v)
    g = sites[0].g
    moved = g.evaluate(c+step, True)
    path = L.curve(g, obs[0], step)
    affine = path[0]+path[1]
    J, b = sites[0].cuts(moved, affine, 28)
    proposal = Q.prices(g,moved,28,affine)
    # The positive quadratic is touched exactly at the probe. The negative affine
    # upper model is the true negative value plus the squared tangent increment.
    upper = []
    for i, sign, p, q in proposal:
        a = p*moved[2][i]+q*moved[3][i]
        a0 = p*obs[0][2][i]+q*obs[0][3][i]
        upper.append((sign*(a@a-1)+(np.sum((a-a0)**2) if sign<0 else 0.))/sites[0].peak)
    error = float(np.max(abs(J@v.ravel()+b-upper)))
    if error>2e-8:
        raise ArithmeticError(('true quadratic support',error))
    return error


def main():
    ap=argparse.ArgumentParser()
    for name in ('warm','reference','out'):
        ap.add_argument(name,type=Path)
    ap.add_argument('--rad',type=int,default=81)
    ap.add_argument('--angles',type=int,default=180)
    ap.add_argument('--steps',type=int,default=8)
    ap.add_argument('--exchange',type=int,default=7)
    ap.add_argument('--active',type=int)
    arg=ap.parse_args()
    f=np.load(arg.warm)
    s=N.Eq.space(N.A,N.A.O.Outer(),int(f['spans']),f['ks'],int(f['equator_multiplicity']))
    if arg.angles<=2*max(s.ks):raise ValueError('undersampled initial reference')
    c,ref=[N.Eq.load(x,s) for x in (arg.warm,arg.reference)]
    B=L.Directions(s,arg.active or int(max(s.ks)))
    gs=[L.J2.replace(N.A.Grid(s,arg.rad+d,arg.angles+a,q)) for d,a,q in [(0,0,.23),(8,12,.79),(14,24,.018),(5,18,0.)]]
    for g in gs:N.D.install(g,ref)
    hist=[]
    parent=L.sha(c)
    def observe(y):return [g.evaluate(y,True) for g in gs]
    initial=[z[0] for z in observe(c)]
    arg.out.mkdir(parents=True,exist_ok=True)
    def save():
        np.savez(arg.out/'field.npz',c=c,spans=s.spans,ks=s.ks,eps=s.m.eps,roots=s.m.bs,equator_multiplicity=s.equator_mult)
        result=dict(parent=parent,reference=L.sha(np.load(arg.reference)['c']),field=L.sha(c),space=[s.spans,B.n],accepted=len(hist),initial=initial,
                    final=[z[0] for z in observe(c)],history=hist)
        (arg.out/'actual.json').write_text(json.dumps(result,default=float))
    for it in range(arg.steps):
        ob=observe(c);old=np.array([r[0]['peak'] for r in ob])
        key=it%3
        H,grad=B.equations(gs[key],ob[key],[],0.,10.)
        d=np.sqrt(np.maximum(H[0],1e-14))
        H[0]/=d*d
        for k in range(1,len(H)):H[k,:-k]/=d[k:]*d[:-k]
        SS=[Sites(g,B,o) for g,o in zip(gs,ob)]
        if it==0:print('true support identity',numerical_fixture(SS,B,c,ob),flush=True)
        winner=None
        for mu in (2e-5,5e-7,9e-4):
            hh=H.copy();hh[0]+=mu
            fac=(cholesky_banded(hh,lower=True,overwrite_ab=True),True)
            base=cho_solve_banded(fac,-grad/d)/d
            cuts=[];values=[];pre=[]
            trial=ob;affine=[None]*len(gs)
            for ex in range(arg.exchange):
                js=[];bs=[]
                for p,t,a in zip(SS,trial,affine):
                    j,b=p.cuts(t,a,36 if ex==0 else 9)
                    js.append(j);bs.append(b)
                J=np.concatenate(js);b=np.concatenate(bs)
                Z=cho_solve_banded(fac,(J/d).T).T/d
                cuts.append(J);values.append(b);pre.append(Z)
                J,Z,b=np.concatenate(cuts),np.concatenate(pre),np.concatenate(values)
                gram=J@Z.T
                scale=max(1e-20,np.median(gram.diagonal()[:len(gs)*36]))
                best_model=None
                for rho,center in ((1.,.35),(6.,.5),(28.,.6),(.5,0.),(6.,0.)):
                    b0=b+center*(J@base)
                    al,info=G.pairwise_simplex(gram/scale,b0,rho,max_iterations=2200)
                    x=center*base-(rho/scale)*(al@Z)
                    dx=B.pack(x.reshape(s.nr,B.n))
                    paths=[L.curve(g,z,dx) for g,z in zip(gs,ob)]
                    for a in (1.,.64,.36,.19,.09,.04,.018):
                        measured=np.array([L.peak(path,a) for path in paths])
                        ratio=max(measured/old)
                        if best_model is None or ratio<best_model[0]:best_model=(ratio,dx,a,paths)
                        if ratio>=1-1e-8 or (winner is not None and ratio>=winner[0]):continue
                        y=c+a*dx
                        rr=[z[0] for z in observe(y)]
                        if max(abs(rr[j]['peak']-measured[j]) for j in range(len(rr)))>3e-12:raise ArithmeticError('physical line mismatch')
                        if max(z['K'] for z in rr)>=2.697:continue
                        images=gs[1].compare(y)
                        if images['held_sample']<=.19 or images['D_sample']>=3.698:continue
                        winner=(ratio,y,dict(rows=rr,images=images,exchange=ex+1,damp=mu,scale=a,rho=rho,
                                             center=center,priced_rows=len(b),dual=info))
                _,dx,a,paths=best_model
                trial=observe(c+a*dx);affine=[pp[0]+a*pp[1] for pp in paths]
                if winner is not None and winner[0]<.80:break
            if winner is not None:break
        if winner is None:
            print('no physical successor',it,old,flush=True)
            break
        ratio,c,row=winner;hist.append(row)
        print('actual all-Cartesian normal-equation peak exchange',it+1,ratio,max(v['peak'] for v in row['rows']),row,flush=True)
        save()
    save()


if __name__=='__main__':main()
