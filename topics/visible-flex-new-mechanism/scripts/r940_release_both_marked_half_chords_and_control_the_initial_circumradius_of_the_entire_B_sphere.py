"""Simultaneous sampled relative tensor and signed principal-rate equations on full B spheres."""

import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import bend
import full
import richer
import released
import focus


def unpack(tensor):
    x, y, z = tensor.T
    return np.stack([x, y / np.sqrt(2), y / np.sqrt(2), z], axis=1).reshape(-1, 2, 2)


def pack(m):
    return np.stack([m[:, 0, 0], np.sqrt(2) * m[:, 0, 1], m[:, 1, 1]], axis=1)


def log_tensor(G, derivative):
    """Frechet derivative of log in the self-adjoint Frobenius basis."""
    lam, V = np.linalg.eigh(unpack(G))
    if np.min(lam) < .15 or np.max(lam) > 4:
        raise ValueError('metric outside the admissible sampled range')
    logs = np.log(lam)
    Vt = V.transpose(0, 2, 1)
    values = pack((V * logs[:, None, :]) @ Vt)
    if not derivative:
        return values, None
    gap = lam[:, 1] - lam[:, 0]
    coeff = np.divide(logs[:, 1] - logs[:, 0], gap, out=2 / lam.sum(axis=1), where=gap > 1e-9)
    D = np.empty_like(V)
    D[:, 0, 0] = 1 / lam[:, 0]
    D[:, 1, 1] = 1 / lam[:, 1]
    D[:, 0, 1] = D[:, 1, 0] = coeff
    out = []
    for vec in np.eye(3):
        H = unpack(vec[None])
        out.append(pack(V @ (D * (Vt @ H @ V)) @ Vt))
    return values, np.stack(out, axis=2)


def optimize(nr, modes, count, seed):
    material = bend.source.load_inputs()
    mats = [(material, layers) for layers in bend.source.raw_layers()]
    times = [0., 1.] if count == 2 else [0., .5, 1.]
    D = released.datasets(nr + 34, modes * 4 + 5, mats, times)
    hold = released.datasets(nr * 3 + 67, modes * 8 + 7, mats, times)
    S = [richer.EnrichedSpace(nr, modes, False, material), bend.Space(nr, modes, True)]
    B = [full.basis(s, D[0]) for s in S]
    HB = [focus.second(D[0], b) for b in B]
    H0 = []
    for d in D:
        pair = np.stack([d[k].reshape(-1, 3).T for k in ('e', 'f')])
        H0.append(focus.second(d, pair[..., None])[..., 0])
    n0, n1 = [s.size for s in S]
    n = n0 + n1
    weight = D[0]['area'].ravel()
    mass = np.sqrt(weight)
    def position_rows(D):
        shape = D['nx'].shape
        rows = []
        for si,sp in enumerate(S):
            arr = np.zeros((3,*shape,sp.size))
            for h,m,nul,sl in sp.spec:
                trig = np.sin(m*D['q']) if h==1 else np.cos(m*D['q'])
                arr[h,:,:,sl] = (sp.B(D['d']) @ nul)[:,None,:] * trig[None,:,None]
            if si==0:
                nr0 = len(D['d'])//2
                vals = []
                for side,knots in enumerate((bend.source.xk,bend.source.yk)):
                    grid=(np.arange(nr0)+.5)*knots[-1]/nr0
                    if side: grid=grid[::-1]
                    vals.append(sp.evaluate(side,grid,shape[1])[0])
                arr[:,:,:,sp.local_size:] = np.concatenate(vals).transpose(2,0,1,3)
            rows.append(arr.reshape(3,-1,sp.size))
        return rows

    pos = position_rows(D[0])
    pos_val = position_rows(hold[0])
    baseline = [D[0]['P'].reshape(-1,3).T,hold[0]['P'].reshape(-1,3).T]
    initial_raw=bend.positions(0,np.array([0.]),3,*mats[0],0.)[0][0,0,0]
    final_raw=bend.positions(0,np.array([0.]),3,*mats[-1],1.)[0][0,0,0]
    xrow = S[0].clock(0, None, 0., 0.)
    L = np.zeros((3 * count - 1,count*n))
    for j in range(count):
        left=j*n
        L[2*j,left+n0:left+n] = S[1].clock(2,0,0.,0.)
        L[2*j+1,left+n0:left+n] = S[1].clock(2,None,0.,0.)-S[1].clock(2,None,0.,np.pi/2)
        if j:
            L[2*count+j-1,left:left+n0] = xrow
            L[2*count+j-1,:n0] = -xrow
    lift = L.T @ np.linalg.inv(L @ L.T)
    w = np.zeros((count,n))
    target0 = np.zeros(3*count-1)
    records = []

    def evaluate(w, derivative, penalty, anchor, wall):
        M = np.zeros((count*n,count*n)) if derivative else None
        f = np.zeros(count*n) if derivative else None
        val = 0.
        first = []
        for j, (d, z) in enumerate(zip(D,w)):
            si = slice(j*n, (j+1)*n)
            jets = full.jets(d, *B, z)
            hh = [(h.reshape(-1,u.size) @ u).reshape(h.shape[:-1]) for h,u in zip(HB,(z[:n0],z[n0:]))]
            logs = []
            for side, (jet, sign) in enumerate(zip(jets, (1., -1.))):
                G = released.grams([jet])[0]
                T, U = log_tensor(G, derivative)
                A = None
                if derivative:
                    J = np.concatenate([full.jacobian(B[0],jet), sign*full.jacobian(B[1],jet)], axis=2)
                    A = (U @ J * mass[:,None,None]).reshape(-1,n)
                T = (T*mass[:,None]).ravel()
                if j:
                    rr = T-first[0][side][0]
                    val += rr @ rr
                    if derivative:
                        A0 = first[0][side][1]
                        M[si,si] += A.T @ A
                        M[:n,:n] += A0.T @ A0
                        cross = A0.T @ A
                        M[:n,si] -= cross
                        M[si,:n] -= cross.T
                        f[si] -= A.T @ rr
                        f[:n] += A0.T @ rr
                else:
                    val += anchor * (T @ T)
                    if derivative:
                        M[si,si] += anchor * (A.T @ A)
                        f[si] -= anchor * (A.T @ T)
                idx, excess, jj, peak = focus.focal_rows(jet,H0[j]+hh[0]+sign*hh[1],B if derivative else None,HB,wall,wall)
                if len(idx):
                    wt = np.sqrt(penalty) * mass[idx]
                    residue = wt * excess
                    val += residue @ residue
                    if derivative:
                        AJ = np.concatenate([jj[0],sign*jj[1]],axis=1) * wt[:,None]
                        M[si,si] += AJ.T @ AJ
                        f[si] -= AJ.T @ residue
                logs.append((T,A) if not j else None)
            first.append(logs)
        for sign in (1.,-1.):
            P = baseline[0]+pos[0]@w[0,:n0]+sign*(pos[1]@w[0,n0:])
            size=np.linalg.norm(P,axis=0)
            ind=np.flatnonzero(size>1.642)
            if len(ind):
                wt=np.sqrt(25.*penalty)*mass[ind]
                rr=wt*(size[ind]-1.642)
                val+=rr@rr
                if derivative:
                    Cn=P[:,ind]/size[ind]
                    C0=np.einsum('hi,hij->ij',Cn,pos[0][:,ind,:],optimize=True)
                    C1=np.einsum('hi,hij->ij',Cn,pos[1][:,ind,:],optimize=True)
                    C=np.concatenate([C0,sign*C1],axis=1)*wt[:,None]
                    M[:n,:n]+=C.T@C
                    f[:n]-=C.T@rr
        return val,M,f

    for stage, shortening in enumerate((.0,.0002,.001,.004,.012,.025,.05,.08,.115,.155,.20,.245,.287,.33)):
        target = np.array([v for t in times for v in (0.,t*shortening*seed)] + [-t*shortening for t in times[1:]])
        # For the first step minimize the motion of the physical sheets in the
        # peak-curvature constraints, subject to the exact changes of the marks.
        dw = (lift @ (target-target0)).reshape(w.shape)
        proposal = w+dw
        try:
            evaluate(proposal,False,1.,.0004,3.015)
        except ValueError:
            print('JOINT_B_REJECTED_PREDICTOR',stage,shortening,flush=True)
            break
        w = proposal
        target0 = target
        damping = 2e-5
        for it in range(32):
            penalty = (.08,1.,8.)[min(2,it//9)]
            anchor = (.002,.0004,.0001)[min(2,it//9)]
            wall = 3.015
            val,M,f = evaluate(w,True,penalty,anchor,wall)
            cf = cho_factor(M+np.diag(damping*np.maximum(np.diag(M),1e-8)))
            step = cho_solve(cf,f)
            C = cho_solve(cf,L.T)
            step -= C @ np.linalg.solve(L@C,L@step)
            step = step.reshape(w.shape)
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                try:
                    price = evaluate(w+alpha*step,False,penalty,anchor,wall)[0]
                except ValueError:
                    continue
                if price < val*(1.-1.e-12):
                    w += alpha*step
                    damping = max(1e-10,damping*.4) if alpha>.4 else min(.2,2*damping)
                    break
            else:
                damping = min(.2,8*damping)
                if damping>=.2:
                    break
        assert np.max(abs(L@w.ravel()-target))<1e-6
        errors,drift,curves = released.metrics(hold,S,w)
        radii=[np.linalg.norm(baseline[1]+pos_val[0]@w[0,:n0]+sign*(pos_val[1]@w[0,n0:]),axis=0).max() for sign in (1.,-1.)]
        xx0=initial_raw+xrow@w[0,:n0]
        xx1=final_raw+xrow@w[-1,:n0]
        records.append(dict(extra_pair_amplitude=shortening,axial_half_chords=[xx0,xx1],phases=times,
                            held_out_tensor=errors,initial_gram_drift=drift,held_out_focal=curves,
                            sampled_initial_circumdiameter=2*max(radii),marked_ratio_sampled_radius=(xx0-xx1)/(2*max(radii))))
        print('BOTH_B_RADII',json.dumps(records[-1]),flush=True)
        np.savez_compressed('B-common-diameter-rails.npz',w=w,clock=times,shortening=shortening,nr=nr,modes=modes)
        Path('B-common-diameter-rails.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    optimize(int(os.environ['NR']),int(os.environ['M']),int(os.environ['COUNT']),float(os.environ['SEED']))
