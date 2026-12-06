"""Measure phase dependence of Dirichlet energy on the actual five-piece lobe."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.sparse import bmat, csc_matrix
from scipy.sparse.linalg import splu

from small_model import configuration, model


def modes(angles, n):
    k = np.arange(1, n + 1)
    phase = np.outer(angles, k)
    sine, cosine = np.sin(phase), np.cos(phase)
    value = np.column_stack((np.ones(len(angles)), cosine, sine))
    derivative = np.column_stack((np.zeros(len(angles)), -sine*k, cosine*k))
    return value, derivative


def known_breaks(world, i):
    w, d, h, near = world.W[i], world.delta[i], world.hr[i], world.near[i]
    nodes = [0, d, 1.5*d, 4*d, near, 2*near, 3*near, h,
             world.tail[i]/2, world.tail[i], .12*w, .28*w, w]
    if i == 5:
        length = world.end
        ramp = world.c['ramp']
        for knot in (ramp, length-ramp, length):
            nodes.extend((knot-world.cut, 2*length-world.cut-knot))
    return np.unique(np.clip(nodes, 0, w))


def field(world, i, x, angles):
    out, jets = [], []
    for first in range(0, len(x), 14):
        xx, uu = np.meshgrid(x[first:first+14], angles, indexing='ij')
        jet = world.local(i, xx.ravel(), uu.ravel())
        jets.append(jet.reshape(len(xx),len(angles),6,3))
        p, v = jet[:,1], jet[:,2]
        area = np.linalg.norm(np.cross(p, v), axis=1)
        if not np.all(np.isfinite(area)) or np.min(area) <= 0:
            raise ValueError(('invalid nondegenerate spatial derivatives', i, first))
        out.append(np.stack(((v*v).sum(axis=1)/area,
                             -(p*v).sum(axis=1)/area,
                             (p*p).sum(axis=1)/area), axis=-1)
                   .reshape(len(xx),len(angles),3))
    return np.concatenate(out, axis=0),np.concatenate(jets,axis=0)


def mesh(world, i, subdivisions):
    # Endpoint clustering resolves the high distortion near the neck;
    # extremely thin sewing clocks subdivide the integration, not the trial basis.
    w = world.W[i]
    t = np.linspace(0, 1, subdivisions+1)
    row = np.r_[w*(1-np.cos(np.pi*t))/2, world.hr[i], .02*w, .12*w, .28*w]
    if i == 5:
        row = np.r_[row, world.end-world.cut]
    return np.unique(np.clip(row, 0, w))


def local_form(x, weights, left, right, angular_basis, angular_derivative, cond, du):
    gxx, gxu, guu = cond.transpose(2,0,1)
    w = weights[:,None]*du
    f = (x-left)[:,None]/(right-left)
    shape = (1-f, f)
    deriv = (-1/(right-left), 1/(right-left))
    def op(z, first, second):
        return (first.T*z.sum(axis=0))@second
    blocks = []
    cross = []
    for i in range(2):
        cross.append((angular_basis.T@(w*gxu*deriv[i]).sum(axis=0)
                      +angular_derivative.T@(w*guu*shape[i]).sum(axis=0)))
        line = []
        for j in range(2):
            line.append(op(w*gxx*deriv[i]*deriv[j],angular_basis,angular_basis)
                       +op(w*gxu*deriv[i]*shape[j],angular_basis,angular_derivative)
                       +op(w*gxu*shape[i]*deriv[j],angular_derivative,angular_basis)
                       +op(w*guu*shape[i]*shape[j],angular_derivative,angular_derivative))
        blocks.append(line)
    return blocks, cross, (w*guu).sum()


def collect(world, n, subdivisions, nang, order, phase, out, tag):
    angles = 2*np.pi*(np.arange(nang)+phase)/nang
    basis, angular_derivative = modes(angles,n)
    nodes, weights = leggauss(order)
    dim = 2*n+1
    diagonal, off, cut, measurements = [], [], [], []
    cenergy = 0.
    def append_node():
        diagonal.append(np.zeros((dim,dim)))
        cut.append(np.zeros(dim))
    append_node()
    locations = [0.]
    for i in range(1,6):
        grid = mesh(world, i, subdivisions)
        subgrid = known_breaks(world,i)
        requests = []
        for a,b in zip(grid[:-1],grid[1:]):
            chunks = np.r_[a, subgrid[(a<subgrid)&(subgrid<b)], b]
            mid = (chunks[1:]+chunks[:-1])/2
            half = np.diff(chunks)/2
            requests.append(((mid[:,None]+half[:,None]*nodes).ravel(),
                             (half[:,None]*weights).ravel()))
        xq=np.concatenate([q[0] for q in requests]); wq=np.concatenate([q[1] for q in requests])
        cond,jets=field(world,i,xq,angles)
        np.savez_compressed(out/(tag+'-actual-piece-'+str(i)+'.npz'),x=xq,angle=angles,
                            weights=wq,cell_grid=grid,nodes_per_cell=[len(q[0]) for q in requests],
                            conductivity=cond,jets=jets)
        del jets
        offset = 0
        for a,b,(x,w) in zip(grid[:-1],grid[1:],requests):
            v = cond[offset:offset+len(x)]
            offset += len(x)
            loc, cross, cc = local_form(x,w,a,b,basis,angular_derivative,v,2*np.pi/nang)
            row = len(diagonal)-1
            append_node()
            diagonal[row] += loc[0][0]
            diagonal[row+1] += loc[1][1]
            off.append(loc[0][1])
            cut[row] += cross[0]
            cut[row+1] += cross[1]
            cenergy += cc
            locations.append(world.X[i-1]+b)
            measurements.append([i,len(x),float(v[:,:,0].min()),float(v[:,:,2].max())])
    # Only neighboring radial levels couple.
    k = len(diagonal)
    blocks = [[None]*k for _ in range(k)]
    for i in range(k):
        blocks[i][i] = csc_matrix(diagonal[i])
        if i+1<k:
            blocks[i][i+1] = csc_matrix(off[i])
            blocks[i+1][i] = blocks[i][i+1].T
    Q = bmat(blocks, format='csc')
    return Q, np.concatenate(cut), cenergy, np.array(locations), np.array(measurements)


def dirichlet_pair(Q, cross, cu_sq, n):
    dim = 2*n+1
    rows = Q.shape[0]
    unknown = np.arange(dim,rows-dim)
    boundary = np.arange(dim)
    field_pr = np.zeros((rows,dim))
    field_pr[:dim] = np.eye(dim)
    field_pr[unknown] = -splu(Q[unknown,:][:,unknown].tocsc()).solve(Q[unknown,:][:,boundary].toarray())
    upper = field_pr.T@(Q@field_pr)
    Qstar = bmat([[Q,csc_matrix(cross[:,None])],[csc_matrix(cross[None,:]),csc_matrix([[cu_sq]])]],format='csc')
    # Every periodic psi plus c*u gives a globally divergence-free trial
    # flux (psi_u+c,-psi_x), including both annular flux periods.
    load = np.zeros((rows+1,dim))
    load[-1,0] = -2*np.pi
    for k in range(1,n+1):
        load[n+k,k] = -np.pi*k
        load[k,n+k] = np.pi*k
    stream = np.zeros_like(load)
    stream[1:] = splu(Qstar[1:,1:]).solve(load[1:])
    lower = load.T@stream
    up_defect = np.max(np.abs((Q@field_pr)[unknown]))
    low_defect = np.max(np.abs((Qstar@stream-load)[1:]))
    if not np.isfinite(upper).all() or not np.isfinite(lower).all():
        raise ArithmeticError('nonfinite energies')
    return (upper+upper.T)/2, (lower+lower.T)/2, field_pr, stream, up_defect, low_defect


def rotation(n, t):
    S = np.eye(2*n+1)
    for k in range(1,n+1):
        p = k*t; pair = [k,n+k]
        S[np.ix_(pair,pair)] = [[np.cos(p),np.sin(p)],[-np.sin(p),np.cos(p)]]
    return S


def run(world,out,tag,n,radial,angles,order,shift):
    Q, cross, cc, locations, audit = collect(world,n,radial,angles,order,shift,out,tag)
    high,low,pr,du,ep,ed = dirichlet_pair(Q,cross,cc,n)
    tested = []
    for t in np.linspace(0,np.pi/2,17):
        S = rotation(n,t)
        eig,vec = eigh(S.T@low@S,high)
        ratio = float(eig[-1])
        tested.append([float(t),ratio,(ratio-1)/(ratio+1)])
    best = max(tested, key=lambda v:v[1])
    S = rotation(n,best[0])
    _,vectors = eigh(S.T@low@S,high)
    f = vectors[:,-1]
    f /= np.max(np.abs(f))
    np.savez_compressed(out/(tag+'.npz'), upper=high,lower=low,radial=locations,
                        primal=pr,dual=du,witness=f,measurements=audit)
    print('DIRICHLET_RESPONSE',tag,'cells',len(locations)-1,'angular',angles,
          'quadrature_points',int(angles*audit[:,1].sum()),
          'upper_lower_gap',float(np.max(eigh(high,low,eigvals_only=True))-1),
          'linear_residual',ep,ed,'best',best,'quarter',tested[-1],flush=True)
    return dict(n=n,angles=angles,order=order,radial=radial,tests=tested,best=best)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('parent',type=Path)
    p.add_argument('geometry',type=Path)
    p.add_argument('receipt',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    world=model(configuration(json.loads(args.parent.read_text()),json.loads(args.geometry.read_text())))
    rec=json.loads(args.receipt.read_text())
    for i in range(1,6):
        row=next(r for r in reversed(rec) if r['piece']==i and r['order']==5)
        world.delta[i]=row['thin'];world.tail[i]=row['tail']
    args.out.mkdir(exist_ok=True,parents=True)
    results={}
    for name,n,nr,nt,ng,shift in [('coarse',5,10,57,3,.179),('fine',8,18,91,4,.621)]:
        results[name]=run(world,args.out,name,n,nr,nt,ng,shift)
        (args.out/'two-rim-response.json').write_text(json.dumps(results,allow_nan=False))
    # Use the exact same coarse trigonometric witness in the independently
    # sampled finer pair; testing only separately optimized vectors misses this check.
    A=np.load(args.out/'coarse.npz'); B=np.load(args.out/'fine.npz')
    f0=A['witness']; n0=results['coarse']['n']; n=results['fine']['n']
    ix=np.r_[0,1+np.arange(n0),n+1+np.arange(n0)]
    f=np.zeros(2*n+1);f[ix]=f0
    S=rotation(n,results['coarse']['best'][0]);v=S@f
    ratio=float(v@B['lower']@v/(f@B['upper']@f))
    results['same_coarse_witness_on_fine']=[ratio,(ratio-1)/(ratio+1)]
    print('SAME_COARSE_FUNCTION_ON_FINE',results['same_coarse_witness_on_fine'],flush=True)
    (args.out/'two-rim-response.json').write_text(json.dumps(results,allow_nan=False))


if __name__=='__main__':
    main()
