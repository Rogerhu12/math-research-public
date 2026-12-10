"""Transport the actual whole pressure density through each certified root switch."""
import gzip
import json
import math
import struct
import sys
import zipfile
from pathlib import Path

import numpy as np

import r634_near_trace_pressure_grams as near
from r623_actual_body_transfer import compression
from r633_new_meridian_native_actions import FULL

head = near.head
critical = head.critical
UP = 1.00001
STRIP = .005


def segments(base, work):
    path = head.read(work/'geo', 'full-material-coefficient-budgets.json.gz', FULL)
    with gzip.open(path, 'rt') as stream:
        geo = json.load(stream)
    edges = np.asarray(geo['nodes'])
    assert len(geo['rows']) == 4119 and len(edges) == 4120
    ends = [[float(v) for v in row] for row in critical.ROOTS]
    bounds = [(ends[0][0]-1e-13, ends[0][1]+.060000001),
              (ends[1][0]-.060000001, ends[1][1]+1e-13)]
    output = [[], []]
    path = base/'banks.zip'
    assert critical.native_hit(path) == near.forms.BANK
    with zipfile.ZipFile(path) as archive:
        members = [n for n in archive.namelist() if n.endswith('rows.bin')]
        assert len(members) == 24
        for name in sorted(members):
            raw = archive.read(name)
            assert raw[:10] == b'MTERM001\x08\x04'
            pos = 10
            while pos < len(raw):
                header = struct.unpack_from('<10d', raw, pos)
                pos += 80
                left, right = header[:2]
                sides = [s for s,(l,r) in enumerate(bounds) if left<r and l<right]
                mags = np.zeros((2,4))
                for k in range(32):
                    count, = struct.unpack_from('<H', raw, pos)
                    pos += 2
                    if sides and k<8 and count:
                        a = abs(np.frombuffer(raw, '<f8', count, pos))
                        nu = 3*np.arange(count, dtype=float)
                        a[1:] *= 2
                        # Orders 0,1,2 cover the physical real derivatives.
                        # The fourth column is the literal polynomial on the full strip.
                        mags[k//4] += (a.sum(), a@nu, a@(nu*nu), a@np.exp(STRIP*nu))
                    pos += 8*count
                if not sides:
                    continue
                mags = mags*UP + 1e-80
                comp = compression(header)[0][:2]
                for s in sides:
                    l,r = max(left,bounds[s][0]),min(right,bounds[s][1])
                    i = max(0, int(np.searchsorted(edges,l,side='right'))-1)
                    while i<len(edges)-1 and edges[i]<r:
                        p,q = max(l,edges[i]),min(r,edges[i+1])
                        g = geo['rows'][i]['G']
                        eps = (np.array([g['dA'],g['dE']])+comp)*UP+1e-75
                        # R607--R497 and the R497 named head have the original
                        # .005 strip bounds (5e9 and 2e9); add the literal cubic.
                        logratio = np.maximum(2.,np.log((1e10+mags[:,3])/eps)+1e-5)
                        d1 = (mags[:,1]+eps*math.e*logratio/STRIP)*UP
                        d2 = (mags[:,2]+2*eps*(math.e*logratio/(2*STRIP))**2)*UP
                        a = UP/g['amin']
                        drift = min(3., a*(mags[1,0]+eps[1]))
                        c1 = UP*a*(d1[1]+drift*d1[0])
                        c2 = UP*a*(d2[1]+drift*d2[0]+2*c1*d1[0])
                        at = UP*a*a*d1[0]
                        dt = UP*a*(g['iw']/g['W'])**2
                        inv = UP*g['Amax']*(g['w']*4.426)**2
                        if q>p:
                            output[s].append([p,q,a,dt,inv,at,c1,c2])
                        i += 1
            assert pos == len(raw)
    for s,rows in enumerate(output):
        rows.sort()
        assert rows[0][0]==bounds[s][0] and rows[-1][1]==bounds[s][1]
        assert all(x[1]==y[0] for x,y in zip(rows,rows[1:]))
    return [np.array(rows) for rows in output]


def switch_geometry(pieces, e, ell):
    data = np.tile([19.7,4.7,52.,np.inf],(len(ell),1))
    data[ell<.000298999999999,3] = 69000.
    if e:
        l0,r0 = map(float,critical.ROOTS[1])
    else:
        l0,r0 = map(float,critical.ROOTS[0])
    left,right,a,d,di,aa,c1,c2 = pieces.T
    for k,h in enumerate(ell):
        if h>.06:
            continue
        # Contain every prefix of the true switch, including both root pads.
        l,r = (l0-h-2e-14,r0+2e-14) if e else (l0-2e-14,r0+h+2e-14)
        length = np.maximum(0.,np.minimum(right,r)-np.maximum(left,l))
        hit = length>0
        assert hit.any() and abs(length.sum()-(r-l))<1e-12
        width = np.where(hit,length+3e-14,0.)
        logj = UP*(width@c1)+1e-14
        if logj>100:
            continue
        jac = UP*math.exp(logj)
        upper_a = min(19.7,UP*jac*max(a[hit]))
        ax = UP*(max(aa[hit])+upper_a*jac*(width@c2))
        data[k] = np.minimum(data[k],[upper_a,UP*jac*max(d[hit]),UP*jac*max(di[hit]),ax])
    return data


def waves(e, sw, field):
    ell,kappa = np.asarray(sw[critical.SIDES[e]]['sw']).T
    a,dp,di,ax = field.T
    w,s = [],[]
    for lo,hi in zip(critical.FREQ,critical.ENDS):
        u = 1+21*ell if lo==0 else np.sqrt(di)/(3*lo)
        w.append(UP*float(critical.G0[e])*(ell*np.sqrt(a)+u/np.sqrt(kappa)))
        s.append(UP*float(critical.G1[e])*(ell*(np.sqrt(dp)*(ax+3*hi*a)+2*np.sqrt(a))+np.sqrt(a/kappa)))
    return np.asarray(w),np.asarray(s)


def run(base,work,out):
    sw = json.loads(head.read(work,'critical-switches.json',
        'be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20').read_text())
    pieces = segments(base,work)
    field = [switch_geometry(pieces[e],e,np.array(sw[s]['sw'])[:,0])
             for e,s in enumerate(critical.SIDES)]
    ws = [waves(e,sw,g) for e,g in enumerate(field)]
    old_prepare = critical.prepare
    def prepare(switches,cap,free):
        w0,t0,fn = old_prepare(switches,cap,free)
        weak,strong = zip(*[(w.min(axis=1),s.min(axis=1)) for w,s in ws])
        trans = UP*.3951*np.minimum(np.outer(strong[0],weak[1]),np.outer(weak[0],strong[1]))
        return w0,np.minimum(np.array(t0,float),trans),fn
    critical.prepare = prepare

    # Use the original 3933-cell, two-sided pressure/volume pairing and
    # both complete boundary ellipsoids. Only the individual switch prices change.
    import inspect
    source = inspect.getsource(head.price.costs)
    line = "        s[ell>=.000298999999999]=np.inf"
    assert source.count(line)==1
    replacement = line+"\n        band=critical.FREQ.index(lo)\n        w=np.minimum(w,ws[e][0][band]);s=np.minimum(s,ws[e][1][band])"
    scope = dict(vars(head.price),ws=ws)
    def apply(*args):
        # Resolve the dual for the current frequency table; near.main installs it.
        scope['min_pressure'] = head.price.min_pressure
        return scope['costs'](*args)
    exec(compile(source.replace(line,replacement),'<transported pressure switches>','exec'),scope)
    head.price.costs = apply
    near.main(base,work,out,reuse_trace=True)

    path=out/'resolved-cap-pressure-heads.json'
    result=json.loads(path.read_text())
    before=json.loads(head.read(work/'local','resolved-cap-pressure-heads.json').read_text())
    for key in ('lo','hi'):
        operation = np.maximum if key=='lo' else np.minimum
        result[key] = operation(before[key],result[key]).tolist()
    assert np.all(np.array(result['lo'])<=result['hi'])
    outfield=[[[float(x) if np.isfinite(x) else None for x in row] for row in g] for g in field]
    result['trueSwitchGeometry']=outfield
    result['truePressureSwitchPrices']=[[v.min(axis=1).tolist() for v in pair] for pair in ws]
    path.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('TRUE_SWITCH_PRESSURE_ACTIONS',json.dumps({k:result[k] for k in
        ('physicalOrders','lo','hi','truePressureSwitchPrices')},separators=(',',':')),flush=True)
    print('TRUE_SWITCH_GEOMETRY',json.dumps(outfield,separators=(',',':')),flush=True)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
