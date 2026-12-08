"""Literal coupled P6 adjoints for all high physical observations at each real cut."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from material_terminal_centered_scalar import cell
from material_terminal_moments import MomentMeridian
from material_two_turn_meridian_center import inputs, NODE_SHA

N = 355
FIRST = 97
M = np.where(np.arange(N), .5, 1.)
NTHETA = 3*np.arange(N)
EXP = 26
UP = 1.0000000001


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def positive_solve(a, b):
    # A center solve only. Its original, uncondensed weak action is measured later.
    return cho_solve(cho_factor((a+a.T)*.5, lower=True), b)


def operator(bank, rule, left, right):
    parts, source, _ = cell(bank, rule, left, right, 0, np.zeros(3),
                            np.zeros(3), None, None, None)
    array = np.block([[a+b for a,b in row] for row in parts])
    return array,np.concatenate([hi+lo for hi,lo in source])


def observations():
    j = np.arange(FIRST,N)
    # R618 uses n(n-u). The independently rounded positive factor below
    # exceeds n(n-u) times 1.01^j at BOTH cuts (u>.9997).
    value = (1.00000000001 * np.power(1.01,j)
             * NTHETA[j]*(NTHETA[j]-.9997))
    target = np.zeros((N,len(j)))
    target[j,np.arange(len(j))] = np.ldexp(value,-EXP)
    return target


def shape_coefficients(x):
    # Convert (left,right,b2,...,b6) to Legendre values. A columnwise
    # absolute forward error covers cancellation in the seven-term transform.
    c = np.zeros_like(x)
    c[0] = (x[0]+x[1])/2
    c[1] = (x[1]-x[0])/2
    for k in range(2,7):
        d = x[k]/(2*k-1)
        c[k] += d
        c[k-2] -= d
    rad = 16*np.finfo(float).eps*np.sum(abs(x),axis=0)
    return c,rad


def mode_mass(x, width):
    c,rad = shape_coefficients(x)
    # One shared real sign vector for the 258 tested output coefficients.
    # Summing the absolute Legendre coefficients before squaring covers
    # every sign pattern without an extra factor of sqrt(258).
    vmax = np.sum(abs(c)+rad,axis=2)
    val = width*M*np.sum(vmax**2/(2*np.arange(7)[:,None]+1),axis=0)
    slope = np.empty((6,N))
    slope[0] = (np.sum(abs(x[1]-x[0]),axis=1)
                + 2e-15*np.sum(abs(x[0])+abs(x[1]),axis=1))
    slope[1:] = 2*np.sum(abs(x[2:]),axis=2)
    kin = M/width*np.sum(slope**2/(2*np.arange(6)[:,None]+1),axis=0)
    scale = np.ldexp(UP,2*EXP)
    return scale*kin,scale*NTHETA**2*val,scale*val


def main(root, name, count, out):
    nodes,bank=inputs(root)
    rule=MomentMeridian(354,6)
    south=name=='south'
    if not 1<=count<=64:
        raise ValueError('collar support')
    cells=np.arange(count) if south else np.arange(4118,4118-count,-1)
    cap_coefficient=.225620999 if south else .143429934
    cap=np.diag(cap_coefficient*NTHETA*M)
    target=observations()
    graph=cap.copy()
    force=target.copy()
    out.mkdir(parents=True,exist_ok=True)
    work=Path(os.environ.get('RUNNER_TEMP','/tmp'))/('cut-work-'+name)
    work.mkdir(parents=True,exist_ok=True)
    for step,i in enumerate(cells):
        matrix,border=operator(bank,rule,*nodes[i:i+2])
        np.save(work/f'k-{i}.npy',matrix)
        np.save(work/f'columns-{i}.npy',border)
        back=positive_solve(matrix[2*N:,2*N:],matrix[2*N:,:2*N])
        schur=matrix[:2*N,:2*N]-matrix[:2*N,2*N:]@back
        ll,lr,rr=schur[:N,:N],schur[:N,N:],schur[N:,N:]
        if not south:
            ll,lr,rr=rr,lr.T,ll
        sol=positive_solve(graph+ll,np.column_stack((lr,force)))
        tr,load=sol[:,:N],sol[:,N:]
        graph=rr-lr.T@tr
        force=-lr.T@load
        np.savez(work/f'back-{i}.npz',inner=back,transfer=tr,local=load)
        print('ELIMINATED',step,int(i),flush=True)
    x_next=np.zeros_like(target)
    stresses=np.zeros((count+1,N,N-FIRST))
    errors=np.zeros_like(stresses)
    bulk,local_mass,borders,border_error=[],[],[],[]
    for step in range(count-1,-1,-1):
        i=int(cells[step])
        data=np.load(work/f'back-{i}.npz')
        x=data['local']-data['transfer']@x_next
        outer=np.vstack((x,x_next) if south else (x_next,x))
        trial=np.vstack((outer,-data['inner']@outer))
        if not np.all(np.isfinite(trial)):raise ArithmeticError('nonfinite recovered field')
        coef=trial.reshape(7,N,N-FIRST)
        np.save(out/f'physical-collar-{i}.npy',coef,allow_pickle=False)
        a=np.load(work/f'k-{i}.npy',mmap_mode='r')
        b=np.load(work/f'columns-{i}.npy',mmap_mode='r')
        az=(a@trial).reshape(coef.shape)
        # Evaluation radius for the frozen midpoint matrix. Exact signed
        # time-moment and actual physical model errors are separate prices.
        azr=(4e-13*(abs(a)@abs(trial))+1e-290).reshape(coef.shape)
        bord=b.T@trial
        br=4e-13*(abs(b.T)@abs(trial))+1e-290
        l,r=(0,1) if south else (1,0)
        stresses[step]+=az[l]
        stresses[step+1]+=az[r]
        errors[step]+=azr[l]+2e-15*abs(az[l])
        errors[step+1]+=azr[r]+2e-15*abs(az[r])
        bulk.append(np.sum(abs(az[2:])+azr[2:],axis=2))
        local_mass.append(mode_mass(coef,nodes[i+1]-nodes[i]))
        borders.append(bord)
        border_error.append(br)
        x_next=x
    stresses[0]+=cap@x_next-target
    errors[0]+=4e-15*(abs(cap)@abs(x_next)+abs(target))
    up=lambda a:np.ldexp(np.asarray(a)*UP,EXP)
    retained=up(np.sum(abs(stresses)+errors,axis=2))
    bubble=up(np.stack(bulk[::-1]))
    width=np.diff(nodes)[cells]
    trace_norm=np.sqrt(1/(M*np.sqrt(1+NTHETA**2)
                       *np.tanh(np.sqrt(1+NTHETA**2)*(nodes[-1]-nodes[0]))))
    trace_terms=retained*trace_norm
    bubble2=np.sum(bubble**2*width[:,None,None]*(2*np.arange(2,7)-1)[None,:,None]
                   /(4*M[None,None,:]))
    finite=np.linalg.norm(np.sum(trace_terms,axis=0))+np.sqrt(bubble2)
    mass=np.stack(local_mass[::-1])
    hhalf=np.sqrt(np.sum((up(np.sum(abs(x_next),axis=1)))**2*M*np.sqrt(1+NTHETA**2)))
    total_b=np.stack(borders).sum(axis=0)
    br=np.stack(border_error).sum(axis=0)+2e-14*np.stack([abs(v) for v in borders]).sum(axis=0)
    cost=up(np.sum(abs(total_b)+br,axis=1))
    dst=out/'signed-collar-test-prices.npz'
    np.savez_compressed(dst,order=np.arange(FIRST,N),cells=cells,nodes=nodes,
        retained=retained,bubble=bubble,fieldMass2=mass,port=np.ldexp(total_b,EXP),
        portRadius=up(br),cutCoefficients=np.ldexp(x_next,EXP),terminalJump=np.ldexp(stresses[-1],EXP))
    h1=float(np.sqrt(mass.sum())*UP)
    summary=dict(side=name,cells=cells.tolist(),scaleExponent=EXP,
        observation='1.00000000001 * 1.01^j (3j)(3j-.9997), j=97..354, unnormalized',
        envelope='all simultaneous real signs, (tau,theta,value) angular-mass energy',
        h1=h1,hHalfCut=float(hhalf*UP),finiteMidpointResidual=float(finite*UP),
        terminalJumpDual=float(np.linalg.norm(trace_terms[-1])*UP),
        signedPhysicalColumnRead=cost.tolist(),nodesSha=NODE_SHA,
        ordinaryRetainedSourceFee=1.644e-17*h1, scalarTestAttachments=[0,0],
        fieldSha={f.name:digest(f) for f in sorted(out.glob('*.npy'))},
        pricesSha=digest(dst))
    if not all(np.isfinite([finite,h1,hhalf,*cost])):raise ArithmeticError('invalid prices')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('PHYSICAL_CUT_COLLAR_TRIAL',json.dumps(summary),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('side',choices=['south','north'])
    parser.add_argument('out',type=Path)
    parser.add_argument('--cells',type=int,default=12)
    opt=parser.parse_args()
    main(opt.root,opt.side,opt.cells,opt.out)
