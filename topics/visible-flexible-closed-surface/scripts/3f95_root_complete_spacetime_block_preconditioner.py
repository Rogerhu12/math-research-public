"""Exact meridian diagonal blocks of the actual complete metric normal operator.

This is a preconditioner only. All original training points, residual weights,
Jacobian and adjoint, physical variables, and material constraint are retained.
The small experiment uses real six-chart fields, not synthetic matrices.
"""
import gc
import hashlib
import importlib.util
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.sparse.linalg import LinearOperator, cg


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


S = module('3f95_root_rolled_streamed_spacetime')
R, B = S.R, S.R.B


def weights_and_scale(gs, obs, regularization, hot):
    weights = [(1+hot*(z[4]/z[0]['peak'])**4)/(g.npoints*len(gs))
               for g,z in zip(gs,obs,strict=True)]
    diagonal = sum(g._diagonal for g in gs)/len(gs)
    return weights, 1/np.sqrt(diagonal+regularization**2)


def normal_operator(gs, obs, weights, scale, regularization):
    s = gs[0].s
    def normal(x):
        d = x.reshape(s.shape)*scale[...,None]
        acc = regularization**2*d
        for g,z,w in zip(gs,obs,weights,strict=True):
            row = g.tangent(d,z[2],z[3])*w[...,None]
            acc += g.tangent_adjoint(row,z[2],z[3])
        return (acc*scale[...,None]).ravel()
    return normal


def exact_blocks(gs, obs, weights, scale, regularization):
    """Assemble all literal diagonal meridian blocks, including time/angle/XYZ."""
    s = gs[0].s
    nt,nr,na,nc = s.shape
    if nc != 3:
        raise ValueError('world Cartesian fields require three components')
    block_size = nt*na*nc
    blocks = np.zeros((nr,block_size,block_size))
    root2 = np.sqrt(2.)
    start = time.monotonic()
    for ig,(g,z,w) in enumerate(zip(gs,obs,weights,strict=True)):
        v,u = z[2],z[3]
        for x in range(len(g.labels)):
            vv,uu = v[:,x],u[:,x]
            ll,bb,mm = (a[x][None,:,None] for a in (g.l,g.b,g.m))
            # Three residual components, each with three Cartesian derivatives.
            Av = np.stack((ll*vv,(ll*uu+bb*vv)/root2,bb*uu),axis=2)
            Au = np.stack((np.zeros_like(vv),mm*vv/root2,mm*uu),axis=2)
            sw = np.sqrt(w[:,x])[:,:,None,None,None]
            JV = (np.einsum('ua,huqc->huqac',g.U[0],Av,optimize=True)*sw)
            JU = (np.einsum('ua,huqc->huqac',g.U[1],Au,optimize=True)*sw)
            JV = JV.reshape(len(g.h),-1,na*nc)
            JU = JU.reshape(len(g.h),-1,na*nc)
            Hvv = JV.transpose(0,2,1)@JV
            Hvu = JV.transpose(0,2,1)@JU
            Huu = JU.transpose(0,2,1)@JU
            components = [Hvv,Hvu+Hvu.transpose(0,2,1),Huu]
            temporal = np.stack([
                np.einsum('ht,hs,hab->tasb',g.T,g.T,H,optimize=True).reshape(block_size,block_size)
                for H in components])
            r0,r1 = g.R[0][x],g.R[1][x]
            active = np.flatnonzero((r0 != 0.) | (r1 != 0.))
            coefficients = np.stack((r1[active]**2,r1[active]*r0[active],r0[active]**2),axis=1)
            blocks[active] += np.einsum('rf,fab->rab',coefficients,temporal,optimize=True)
            if (x+1)%40 == 0 or x+1 == len(g.labels):
                R.emit('actual-complete-normal-block-progress',grid=ig+1,
                       radial_rows=x+1,total_radial_rows=len(g.labels),
                       block_size=block_size,blocks=nr,
                       elapsed_seconds=time.monotonic()-start,
                       max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    indices = np.arange(block_size)
    blocks[:,indices,indices] += regularization**2
    coordinate_scale = np.moveaxis(np.broadcast_to(scale[...,None],s.shape),1,0).reshape(nr,block_size)
    blocks *= coordinate_scale[:,:,None]
    blocks *= coordinate_scale[:,None,:]
    symmetry = max(float(np.max(abs(q-q.T)))/max(1.,float(np.max(abs(q)))) for q in blocks)
    if symmetry > 5e-12:
        raise ArithmeticError(('actual diagonal-block symmetry',symmetry))
    R.emit('actual-complete-normal-blocks',unknowns=s.size,block_size=block_size,
           blocks=nr,bytes=int(blocks.nbytes),training_points=sum(g.npoints for g in gs),
           symmetry=symmetry,elapsed_seconds=time.monotonic()-start,
           training_points_removed=False,normal_matrix_assembled=False)
    return blocks


class BlockInverse:
    def __init__(self,s,blocks):
        self.shape = s.shape
        self.nr = s.shape[1]
        self.block_size = s.size//self.nr
        start = time.monotonic()
        self.factors = [cho_factor(np.asfortranarray(q),lower=True,
                                   overwrite_a=True,check_finite=True) for q in blocks]
        R.emit('actual-complete-normal-block-factorization',blocks=self.nr,
               block_size=self.block_size,elapsed_seconds=time.monotonic()-start)

    def __call__(self,x):
        rhs = np.moveaxis(x.reshape(self.shape),1,0).reshape(self.nr,self.block_size)
        out = np.stack([cho_solve(f,b,check_finite=False)
                        for f,b in zip(self.factors,rhs,strict=True)])
        return np.moveaxis(out.reshape((self.nr,self.shape[0],self.shape[2],3)),0,1).ravel()


def solve_direction(gs,obs,c,regularization,hot,iterations):
    s = gs[0].s
    weights,scale = weights_and_scale(gs,obs,regularization,hot)
    blocks = exact_blocks(gs,obs,weights,scale,regularization)
    inverse = BlockInverse(s,blocks)
    del blocks
    gc.collect()
    ell = (s.registration(c,True)[1]*scale[...,None]).ravel()
    ell2 = float(ell@ell)
    if ell2 < 1e-25:
        raise ArithmeticError('degenerate material gradient in preconditioner')
    def project(x):
        return x-ell*float(ell@x)/ell2
    calls = [0]
    def preconditioned_cg(operator,rhs,**kwargs):
        constrained = calls[0] != 0
        calls[0] += 1
        action = (lambda v: project(inverse(project(v)))) if constrained else inverse
        preconditioner = LinearOperator(operator.shape,matvec=action,dtype=float)
        R.emit('actual-complete-block-preconditioned-cg',constrained=constrained,
               original_solver_tolerance=kwargs.get('rtol'),original_iteration_limit=kwargs.get('maxiter'))
        return cg(operator,rhs,M=preconditioner,**kwargs)
    original_cg = S.cg
    S.cg = preconditioned_cg
    try:
        return S.solve_direction(gs,obs,c,regularization,hot,iterations)
    finally:
        S.cg = original_cg


def fixture():
    # This is the actual old complete physical seed, with a nonzero position field.
    s = R.C.Space(12,5,2)
    s.material_floor,s.diameter_search,s.offset_search = .1855,3.70,.12
    rng = np.random.default_rng(4301201)
    c = rng.normal(size=s.shape)*.00001
    gs = [B.Grid(s,rad,angle,phase,off,label)
          for rad,angle,phase,off,label in ((8,29,4,.5,'block-check0'),
                                           (11,38,5,.231,'block-check1'),
                                           (15,47,6,.137,'block-check2'))]
    obs = [g.evaluate(c,True) for g in gs]
    regularization,hot = .001,24.
    weights,scale = weights_and_scale(gs,obs,regularization,hot)
    normal = normal_operator(gs,obs,weights,scale,regularization)
    blocks = exact_blocks(gs,obs,weights,scale,regularization)
    errors = []
    for r in (0,s.spans//2,s.spans-1):
        x = np.zeros(s.shape)
        x[:,r] = rng.normal(size=x[:,r].shape)
        expected = normal(x.ravel()).reshape(s.shape)[:,r].ravel()
        assembled = blocks[r]@x[:,r].ravel()
        error = float(np.linalg.norm(expected-assembled)/max(np.linalg.norm(expected),1e-300))
        errors.append(error)
        if error > 3e-11:
            raise ArithmeticError(('actual block versus original J and adjoint',r,error))
    inverse = BlockInverse(s,blocks)
    del blocks
    x,y = rng.normal(size=s.size),rng.normal(size=s.size)
    ax,ay = inverse(x),inverse(y)
    symmetry = abs(float(x@ay-y@ax))/max(abs(float(x@ay)),abs(float(y@ax)),1.)
    positive = float(x@ax)
    if symmetry > 2e-10 or positive <= 0:
        raise ArithmeticError(('actual inverse block positivity',symmetry,positive))
    b = np.zeros(s.shape)
    for g,z,w in zip(gs,obs,weights,strict=True):
        b -= g.tangent_adjoint(z[1]*w[...,None],z[2],z[3])
    b = (b*scale[...,None]).ravel()
    operator = LinearOperator((s.size,s.size),matvec=normal,dtype=float)
    preconditioner = LinearOperator(operator.shape,matvec=inverse,dtype=float)
    comparisons = []
    for name,M in (('original-diagonal',None),('exact-meridian-blocks',preconditioner)):
        count = [0]
        start = time.monotonic()
        def progress(x):
            count[0] += 1
            if count[0]%60 == 0:
                R.emit('actual-linear-preconditioner-iteration',method=name,iteration=count[0])
        solution,info = cg(operator,b,M=M,rtol=2e-9,atol=0,maxiter=360,callback=progress)
        defect = float(np.linalg.norm(normal(solution)-b)/np.linalg.norm(b))
        comparisons.append(dict(method=name,info=int(info),iterations=count[0],
                                true_normal_relative=defect,elapsed_seconds=time.monotonic()-start))
        R.emit('actual-linear-preconditioner-result',**comparisons[-1])
    R.emit('actual-complete-block-preconditioner-fixture',source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           physical_parent='original-complete-cooriented-13b',field=B.sha(c),
           unknowns=s.size,actual_points=sum(g.npoints for g in gs),
           block_action_relative_errors=errors,inverse_symmetry=symmetry,
           positive_quadratic=positive,linear_solves=comparisons,
           training_points_removed=False,whole_continuous_proof=False)


if __name__ == '__main__':
    if '--fixture' not in sys.argv:
        raise ValueError('Use this preconditioner through the complete solver, or --fixture --out PATH.')
    fixture()
