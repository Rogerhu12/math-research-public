"""Measure the two complete native material actions used in the signed error equation."""
import argparse
import ctypes
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import MASS, MODE, WEIGHTS, cell, gauss, momnorm, only
from r633_closed_scalar_response_posterior import AFILES
from r633_new_meridian_native_actions import FULL, full_rates

QTRACE = '7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'
UP = np.longdouble('1.000002')
TINY = np.longdouble('1e-95')
D = np.longdouble


def one(root, name):
    path, = root.rglob(name)
    return path


def run(root, out, group, library):
    if np.finfo(D).nmant < 63:
        raise ArithmeticError('extended precision required')
    directory = root/'waves'/'interior'/f'real-meridian-trial-interiors-{group}-47962796091'
    data = json.loads((directory/'summary.json').read_text())
    a, b = data['first'], data['end']
    with np.load(only(root/'weights','installed-weights.npz',WEIGHTS)) as grid:
        nodes = grid['nodes']
    traces = np.load(only(root/'waves'/'trace','values.npy',QTRACE), mmap_mode='r')
    bubbles = np.load(only(directory,'interiors.npy',data['interiorSha256']), mmap_mode='r')
    if bubbles.shape[:3] != (b-a,5,355) or traces.shape[:2] != (4120,355):
        raise ValueError('different original physical waves')
    rates = full_rates(only(root/'geo','full-material-coefficient-budgets.json.gz',FULL),nodes)
    rates[:,2] += D('2.09')/D('.242')*D('1.886e-9')
    rates[:,3] += 3*D('1.726')**2*D('2.09')/D('.612')*D('1.886e-9')
    bank = CollarBank(root/'model',float(nodes[a]),float(nodes[b]))
    if sorted(bank.files.values()) != sorted(BANK_SHA):
        raise ValueError('different original physical matrix')
    control = {}
    for side,lo,hi,sha in [('south',0,2032,AFILES[0]),('north',2032,4119,AFILES[1])]:
        if hi <= a or lo >= b:
            continue
        with np.load(only(root/'controls',side+'-two-active-native-rows.npz',sha)) as z:
            if (int(z['first']),int(z['end'])) != (lo,hi) or not np.array_equal(nodes,z['nodes']):
                raise ValueError('different physical control interval')
            control[lo] = (z['rows'],np.sqrt(z['activeMaterialSquared'].astype(D))+
                           np.sqrt(z['activeArithmeticSquared'].astype(D)))
    fft = Synthesis(ctypes.CDLL(str(library.resolve())),2048)
    gw = gauss()
    cache = {'j':-1}
    rows = np.empty((b-a,7,355,2))
    rounding = np.empty((b-a,7,2))
    native = np.empty((b-a,3,2))
    zdual = np.empty((b-a,4))
    energies = np.empty((b-a,3,2))
    active = np.zeros((2,2),dtype=D)
    arad = np.zeros_like(active)
    trace = np.zeros((2,2),dtype=D)
    for e in range(a,b):
        raw = np.concatenate((traces[e:e+2],bubbles[e-a])).astype(D)[:,:,[1,3]]
        q = raw.transpose(0,2,1)
        qa = abs(q)
        # The two extra columns measure signed sum and difference for the true zero-end fee.
        v = np.concatenate((q,(q[:,0]+q[:,1])[:,None],(q[:,0]-q[:,1])[:,None]),axis=1)
        mag = np.concatenate((qa,qa.sum(axis=1)[:,None],qa.sum(axis=1)[:,None]),axis=1)
        rr,er,dd,zz,en,bc,_,_ = cell(e,F(nodes[e]),F(nodes[e+1]),v,mag,bank,fft,gw,None,cache)
        i = e-a
        if e in (0,4118):
            ep = int(e==4118)
            cap = D((.225620999,.143429934)[ep])*MODE*MASS*v[ep]
            rr[ep] += cap
            er[ep] += np.asarray(D('5e-15')*(momnorm(cap)+momnorm(rr[ep]))+TINY,dtype=float)
            trace[ep] = np.sqrt((q[ep]**2*(MASS*np.sqrt(1+MODE**2))[None,:]).sum(axis=1))*UP+TINY
        rows[i] = rr[:,:2,:].transpose(0,2,1)
        rounding[i] = er[:,:2]+np.asarray(D('2e-15')*momnorm(rr[:,:2])+TINY,dtype=float)
        native[i] = np.asarray(np.sqrt(dd[:,:2].astype(D))*UP+TINY,dtype=float)
        H,T,A = np.sqrt(en.astype(D))*UP+TINY
        dv,dm,dg,dp = rates[e]
        change = np.array([dv*T+dm*A,dm*T+dg*A,dp*H])+np.sqrt(bc.astype(D))*UP
        h = D(nodes[e+1])-D(nodes[e])
        zdual[i] = (np.sqrt(zz[0].astype(D))+change[0]+D('.061151')*h*(1062*change[1]+change[2]))*UP+TINY
        energies[i] = en[[1,2,0],:2]
        lo = 2032 if e>=2032 else 0
        m,err = control[lo]
        cn = m[e-lo].astype(D)
        active += np.einsum('sja,sjb->ab',cn,raw)
        arad += D('5e-12')*np.einsum('sja,sjb->ab',abs(cn),abs(raw))
        arad += err[e-lo].T@np.stack((T[:2],H[:2]))
    arad[0] += D('.000034432437')*trace[1]
    out.mkdir(parents=True, exist_ok=True)
    p = out/f'native-two-wave-equations-{a:04d}-{b:04d}.npz'
    np.savez_compressed(p,group=group,first=a,end=b,rows=rows,rounding=rounding,native=native,
                       zdual=zdual,energy=energies,parameterCenter=active.astype(float),
                       parameterRadius=np.asarray(UP*(arad+D('1e-14')*abs(active))+TINY,dtype=float))
    rec = dict(group=group,first=a,end=b,interior=data['interiorSha256'],trace=QTRACE,
               geometry=FULL,output=digest(p))
    p.with_suffix('.json').write_text(json.dumps(rec,sort_keys=True)+'\n')
    print('NATIVE_TWO_WAVE_EQUATIONS',json.dumps(rec,sort_keys=True),flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path); p.add_argument('out',type=Path)
    p.add_argument('group',type=int); p.add_argument('library',type=Path)
    opt = p.parse_args()
    run(opt.root,opt.out,opt.group,opt.library)
