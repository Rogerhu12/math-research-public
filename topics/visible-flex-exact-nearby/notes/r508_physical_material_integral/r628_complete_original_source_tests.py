"""Pair the revised R607 source with complete original P6 tests and their polar traces."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r628_stencil_field_response import SIGNED, core_forms, elevate
from r628_cap_height_segment import WEIGHTS

UP = 1.00000008
TINY = 1e-142
MASS = np.where(np.arange(355), .5, 1.)
N = 3*np.arange(355)
RHO = np.array([4.79154174e-10, 2.43e-10])
FIELD = ('q1', 'q3', 'phase', 'eta adjoint', 'pulse', 'south mean', 'north mean')
NODE = '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
PAIR = 'eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71'
RAW = '7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def one(root, name):
    files = list(root.rglob(name))
    if len(files) != 1:
        raise ValueError((str(root), name, len(files)))
    return files[0]


def arr(p, sha):
    if digest(p) != sha:
        raise ValueError(('input identity', str(p)))
    return np.load(p, mmap_mode='r', allow_pickle=False)


def parts(files, key, count):
    result = []
    for p in files:
        info = json.loads(p.read_text())
        path = p.with_name('interiors.npy')
        if key == 'files':
            checksum = info['files']['interiors.npy']
        else:
            checksum = info[key]
        result.append((info['first'], info['end'], arr(path, checksum)))
    result.sort(key=lambda r:r[0])
    if (len(result) != count or [p[0] for p in result] != [0]+[p[1] for p in result[:-1]]
            or result[-1][1] != 4119):
        raise ValueError(('incomplete meridian', key))
    return result


def trial_arrays(base, nodes):
    bk = one(base/'bk', 'summary.json').parent
    inf = json.loads((bk/'summary.json').read_text())
    if inf['mesh'] != NODE or inf['kind'][:3] != ['normal','normal','transpose']:
        raise ValueError('unidentified eight original solutions')
    bv = arr(bk/'values.npy', inf['files']['values.npy'])
    qpar = arr(bk/'parameters.npy', '6862c771f39d1bed238055b425a22dae9a2c46a7f0f03623d0bdc0a5d2230043')
    pv = arr(one(base/'phase', 'trace-pair.npy'), PAIR)
    wv = arr(one(base/'waves', 'values.npy'), RAW)
    for d in (bk,base/'phase',base/'waves'):
        if not np.array_equal(arr(one(d,'nodes.npy'), NODE), nodes):
            raise ValueError('different material mesh')
    bi = [(info['first'], info['end'], arr(one(base/'bi'/info['side'],'interiors.npy'),
           info['files']['interiors.npy'])) for info in inf['parts']]
    bi.sort(key=lambda t:t[0])
    if [(a,b) for a,b,_ in bi] != [(0,2032),(2032,4119)]:
        raise ValueError('uncovered BK half')
    pi = parts((base/'pi').rglob('part.json'), 'interiorSHA', 8)
    wi = parts((p for p in (base/'waves').rglob('summary.json') if p.with_name('interiors.npy').exists()),
               'interiorSha256', 8)
    meta = json.loads(one(base/'phase','two-sided.json').read_text())
    ports = np.column_stack((np.zeros((2,2)),meta['gaugeAdjoint'],qpar[:,2],
                             meta['directPhysicalCoordinates'],qpar[:,:2]))
    traces = np.concatenate((wv[:,:,[1,3]],pv[:,:,[0]],bv[:,:,[2]],pv[:,:,[1]],bv[:,:,:2]),axis=2)

    def field(i):
        def get(b):
            for l,r,v in b:
                if l <= i < r:
                    return v[i-l]
            raise IndexError(i)
        wa,ph,b = get(wi),get(pi),get(bi)
        rest = np.concatenate((wa[:,:,[1,3]],ph[:,:,[0]],b[:,:,[2]],ph[:,:,[1]],b[:,:,:2]),axis=2)
        return np.concatenate((traces[i:i+2],rest)).astype(np.longdouble)
    return traces, ports, field


def modal_energy(c, h):
    # Each shape k>=2 is (P_k-P_(k-2))/(2*k-1); its x derivative is P_(k-1).
    ld = np.longdouble
    v = np.zeros_like(c); d = np.zeros_like(c)
    v[0] = (c[0]+c[1])/2; v[1] = (c[1]-c[0])/2
    d[0] = (c[1]-c[0])/h
    for k in range(2,7):
        v[k] += c[k]/(2*k-1); v[k-2] -= c[k]/(2*k-1); d[k-1] = 2*c[k]/h
    scale = np.sum(np.abs(c),axis=0)
    vr = 3e-15*scale+TINY; dr = vr/h
    norm = np.arange(1,14,2,dtype=ld)[:,None,None]
    val = (np.sum((np.abs(v)+vr)**2/norm,axis=0)*MASS[:,None]*h*UP).astype(float)*UP
    der = (np.sum((np.abs(d)+dr)**2/norm,axis=0)*MASS[:,None]*h*UP).astype(float)*UP
    return der, val


def side_extension(nodes, W, i, direction):
    # Independent P1 extensions for each angular order. Each eligible endpoint is an original node.
    room = min(i if direction < 0 else len(nodes)-1-i, 1500)
    best = np.full(355, np.inf)
    for k in sorted({min(room,2**j) for j in range(12)}):
        j = i+direction*k; lo,hi=sorted((i,j)); h=np.diff(nodes[lo:hi+1])
        length=abs(nodes[i]-nodes[j])
        # Differences in these products can be small: endpoint subtraction on this mesh is exact
        # or obeys the usual relative error, and every following contribution is nonnegative.
        y=abs(nodes[lo:hi+1]-nodes[j])/length
        f=h*(y[:-1]**2+y[:-1]*y[1:]+y[1:]**2)/3
        ds=np.dot(h,W[lo:hi,0])/length**2
        a=np.dot(f,W[lo:hi,1]);v=np.dot(f,W[lo:hi,2])
        best=np.minimum(best,(ds+a*N*N+v)*UP+TINY)
    return best*MASS


def field_actions(base, field_names, load_fields):
    inc=one(base/'source','signed-seven-window-increment.npz')
    rk=one(base/'rank','retained-cell-squares.npz')
    if digest(inc)!=SIGNED or digest(rk)!=WEIGHTS:
        raise ValueError('different signed source or original weights')
    with np.load(inc) as f:
        ids=f['cells']; nodes=f['nodes']; center=f['center']; radius=f['radius']
        model=f['model2']; stencil=f['stencil2'][:,0]; frozen=f['frozen2']
    with np.load(rk) as f:
        if not np.array_equal(nodes,f['nodes']) or not np.array_equal(RHO,f['reserve']):
            raise ValueError('different reserve')
        principal, low, high, old_model=(f[k] for k in ('principal','originalQ2','high2','model2'))
    lookup={int(i):j for j,i in enumerate(ids)}; inside=np.isin(np.arange(4119),ids)
    traces, ports, field=load_fields(base,nodes)
    credit,_,_,keep,_=core_forms(base,nodes,ids)
    true_model=np.sqrt(model)*UP+np.sqrt(stencil)*keep[:,None,None]*UP+np.sqrt(credit[:,0].transpose(0,2,1))*UP
    z=len(field_names); e=np.zeros((4119,3,z)); modeval=np.zeros((4119,47,z)); hi=np.zeros_like(e)
    signed=np.zeros((len(ids),5,z)); arithmetic=np.zeros_like(signed)
    ld=np.longdouble
    if np.finfo(ld).eps > 2e-19:
        raise ArithmeticError('extended accumulation unavailable')
    for i in range(4119):
        c=field(i);der,v=modal_energy(c,ld(nodes[i+1])-ld(nodes[i]))
        for target,s in ((e,slice(None)),(hi,slice(47,None))):
            target[i]=np.stack((der[s].sum(axis=0), (N[s,None]**2*v[s]).sum(axis=0), v[s].sum(axis=0)))*UP
        modeval[i]=v[:47]/MASS[:47,None]*UP
        if i in lookup:
            j=lookup[i]
            for b in range(5):
                prod=c*center[j,:,:,b,None]
                value=prod.sum(axis=(0,1))
                err=(ld(2e-14)*abs(prod).sum(axis=(0,1))+
                     (abs(c)*radius[j,:,:,b,None]).sum(axis=(0,1))+abs(value-value.astype(float)))*UP
                signed[j,b]=value;arithmetic[j,b]=err+TINY
    signedSum=signed.astype(ld).sum(axis=0).astype(float)
    ar=(arithmetic+2e-13*abs(signed)).sum(axis=0)*UP+TINY
    H=np.sqrt(e.sum(axis=(0,1))*UP)*UP
    o=~inside
    traces_abs=abs(traces)
    results=[]
    for k,r in enumerate(RHO):
        W=(principal/34+r)*UP; scale=np.sqrt(RHO[0]/r)*UP
        Ew=np.sum(W[:,:,None]*e,axis=1)*UP; norm=np.sqrt(Ew.sum(axis=0))*UP
        true=np.einsum('ids,idq->isq',true_model,np.sqrt(e[inside])*UP)*UP
        F=np.sqrt(frozen[:,:,k,None]*Ew[inside,None,:])*UP
        ins=np.stack([elevate((true+F)[:,:,j]) for j in range(z)],axis=-1).sum(axis=0)*UP
        lf=(np.sqrt(low[o,:,None]*modeval[o])*UP).sum(axis=(0,1))*UP
        hf=(np.sqrt(high[o,k,None]*(W[o,:,None]*hi[o]).sum(axis=1))*UP).sum(axis=0)*UP
        om=np.stack([elevate(np.sqrt(old_model[o,k,:]*Ew[o,j,None])*UP).sum(axis=0) for j in range(z)],axis=1)*UP
        def ends(i,sign):
            return np.sum(side_extension(nodes,W,i,sign)[:,None]*traces_abs[i]**2,axis=0)*UP
        capnorm=np.minimum(norm,np.sqrt(ends(0,1)+ends(4119,-1))*UP)
        snorm=np.minimum(norm,np.sqrt(ends(3142,-1)+ends(3159,1)+Ew[3142:3159].sum(axis=0))*UP)
        polar=[8.316670e-15,1.076822e-14][k]*capnorm
        # Direct old positive sum before compact control: 5.124993e-16 + 3.372955e-16
        # + old and incremental retained residuals 2.758e-20 + 1.771e-21. Round upward.
        regular=scale*np.minimum(7.129300e-15*norm,8.51e-16*norm + 3.694098e-8*1.699864e-7*snorm)
        ordinary=.449667e-18*H
        envelope=(ar+ins+om+(lf+hf+polar+regular+ordinary+[3.143477e-18,4.107954e-18][k]*norm)[None,:])*UP
        gauge=2.241e-20*np.linalg.norm(ports,axis=0)*UP
        results.append(dict(reserve=r,inside=ins.tolist(),outsideLow=lf.tolist(),outsideHigh=hf.tolist(),
            outsideModel=om.tolist(),ordinary=ordinary.tolist(),regular=regular.tolist(),cap=polar.tolist(),
            fieldUpper=((np.abs(signedSum)+envelope).max(axis=0)*UP).tolist(), gauge=gauge.tolist(),
            halfWidth=envelope.tolist(),wholeWeighted=norm.tolist(),cutExtension=capnorm.tolist(),
            compactExtension=snorm.tolist()))
    return ids,nodes,signed,arithmetic,e,hi,modeval,ports,signedSum,ar,results

def run(base, out):
    ids,nodes,signed,arithmetic,e,hi,modeval,ports,signedSum,ar,results = field_actions(base, FIELD, trial_arrays)
    er=np.minimum(*[np.asarray(t['halfWidth']) for t in results])+np.asarray(results[0]['gauge'])[None,:]
    bound=(abs(signedSum)+er).max(axis=0)*UP
    q=bound[2]+.029194208*bound[3]
    p=bound[4]+3.358096e-11*bound[5]+1.002192e-11*bound[6]
    # The true phase adjoint includes its remaining physical/continuous residual.
    num=(4.420258e-21+600*(3.917e-17+4.059814e-18)+2.993548e-16+
        min(q,(6.754583+.029194208*532.702421)*(1.105e-17+2.241e-20))+
        345.951078*6.559012e-14+1.012397e-7*(7.455449e-9+4.395e-17)+112991000*2.241e-20)*UP
    np.savez_compressed(out/'original-test-actions.npz',cells=ids,nodes=nodes,fields=FIELD,center=signed,
        arithmetic=arithmetic,threeEnergies=e,highEnergies=hi,first47Value=modeval,ports=ports)
    record=dict(originalIncrement=SIGNED,weights=WEIGHTS,fields=FIELD,center=signedSum.tolist(),
        arithmetic=ar.tolist(),budgets=results,complete=bound.tolist(),calibratedPhaseTrial=q,
        calibratedPulseTrial=p,wholePhaseNumerator=num,postControl=num/.0047141229*UP,
        outputSHA256=digest(out/'original-test-actions.npz'))
    (out/'original-test-actions.json').write_text(json.dumps(record,indent=2)+'\n')
    print('R628_GENUINE_SOURCE_TESTS',json.dumps({key:record[key] for key in
          ('fields','center','complete','calibratedPhaseTrial','calibratedPulseTrial','wholePhaseNumerator','postControl','outputSHA256')}),flush=True)


if __name__ == '__main__':
    p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);run(a.inputs,a.output)
