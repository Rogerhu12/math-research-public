"""Exact rational postprocessing of the measured original material tests.

This only prices the first projected-source term on the two stated patches.
It does not replace either angular return, the other compensated terms, or
the uniform nonlinear estimate. All numerical input belongs to the same
R628 response; no new response or discretized substitute is solved here.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

INPUT = 'e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528'
CLOCK = '9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e'
R = F('7.158933e-10')
EPS = F('1.220e-15')
ETA = F('6.177084e-15')
KAPPA = F('1.155323e-15')
OMEGA = F(100)
FREQ = F(1062)
G0 = F('1.236')
V0 = F('2.23')
GEOMETRY = [
    ['1.532128','.670087','.387472','.283736486','.666800829',
     '.813438931','1.147581116','.015745872','1.222809','.404366'],
    ['1.573121','.652693','.388912','.267821525','.614889930',
     '.820368438','1.141109708','.018610249','1.190755','.304287'],
]
POINTS = [
    ['2.2235144e-10','2.8448169e-7','6.5433806e-8','1.4185602e-4',
     '1.1667680e-4','2.8514906e-5','1.9062747e-7','4.3846339e-8'],
    ['2.2520025e-10','2.8132653e-7','6.5182765e-8','1.6435243e-4',
     '1.0862449e-4','2.7555896e-5','1.8361973e-7','4.2544304e-8'],
]
SMOOTH = [
    ['34.676617','3.566904e-6','579.713','86.842'],
    ['33.172161','3.550075e-6','63.341','77.108'],
]
JUMPS = [
    [['1.394641e-8','5.524912e-5','1.481109e-5'],
     ['1.387631e-8','5.497144e-5','1.473665e-5']],
    [['2.214842e-10','8.774164e-7','2.352163e-7'],
     ['1.952658e-10','7.735513e-7','2.073724e-7']],
]


def rat(x):
    # The original endpoints and bounds are emitted binary64 values.
    return F(x) if isinstance(x, (int, float)) else F(str(x))


def root(x):
    if x < 0:
        raise ValueError('negative squared bound')
    d = 10**40
    n = math.isqrt(x.numerator*d*d//x.denominator)
    if n*n*x.denominator < x.numerator*d*d:
        n += 1
    return F(n, d)


def norm(values):
    return root(sum((x*x for x in values), F(0)))


def price(x):
    # Output conversion has its own explicit outward allowance.
    return float(x*F('1.000000000001'))


def cubic(s):
    return 3*s*s-2*s*s*s


def cutoff(nodes, l, r):
    a, b, c, d = nodes[0], nodes[3], nodes[6], nodes[9]
    assert a <= l < r <= d
    if r <= b:
        s, t = (l-a)/(b-a), (r-a)/(b-a)
        m = min(t, max(s, F(1, 2)))
        return cubic(t), 6*m*(1-m)/(b-a)
    if l >= c:
        s, t = (d-r)/(d-c), (d-l)/(d-c)
        m = min(t, max(s, F(1, 2)))
        return cubic(t), 6*m*(1-m)/(d-c)
    assert b <= l < r <= c
    return F(1), F(0)


def main(source, clock):
    assert hashlib.sha256(source.read_bytes()).hexdigest() == INPUT
    assert hashlib.sha256(clock.read_bytes()).hexdigest() == CLOCK
    rows = [json.loads(s) for s in source.read_text().splitlines()]
    table = {r['cell']: r for r in rows}
    assert sorted(table) == list(range(3031, 3040))+list(range(3076, 3085))
    clocks = json.loads(clock.read_text())
    patches = []
    for side, first in enumerate((3031, 3076)):
        part = [table[i] for i in range(first, first+9)]
        nodes = [rat(min(p['l'] for p in part[0]['physicalPieces']))]
        for r in part:
            assert rat(min(p['l'] for p in r['physicalPieces'])) == nodes[-1]
            nodes.append(rat(max(p['r'] for p in r['physicalPieces'])))
        length = nodes[-1]-nodes[0]
        assert F('4.54') < nodes[0] < nodes[-1] < F('6.86')
        # In this whole interval the original type cutoff is exactly one.
        used = [(i, r) for i, r in enumerate(clocks)
                if rat(r['l']) < nodes[-1] and rat(r['r']) > nodes[0]]
        assert used and rat(used[0][1]['l']) <= nodes[0]
        assert rat(used[-1][1]['r']) >= nodes[-1]
        assert all(rat(x[1]['r']) == rat(y[1]['l']) for x, y in zip(used, used[1:]))
        gp = max(abs(rat(v)) for _, r in used for v in r['eta'][0])
        gpp = max(abs(rat(v)) for _, r in used for v in r['eta'][1])
        w, iw, u, amin, amax, J, W, K, logt, loga = map(F, GEOMETRY[side])
        hp = [F(v)*F('1.00001') for v in POINTS[side]]
        U, alphad, Ut, Ua = map(F, SMOOTH[side]); U *= 1+alphad
        gam, gamt, gamtt = ETA*G0, ETA*gp, ETA*gpp
        pc, zc = F('1.54')*iw, F('.72')*iw
        pmax, zmax = F('1.54')*w, F('.72')*w
        Cinv = min(1/F('.242'), J/amin)
        Cit = Cinv*Cinv*(F('1.476')/F('.005')+u*(F('8.217')+F('12.252'))+K*pmax)
        Cia = Cinv*Cinv*(F('12.252')/F('.005'))
        lam = hp[7]*Cinv
        lamt = (hp[4]+u*hp[7])*Cinv+hp[7]*Cit
        lama = (hp[5]+u*hp[6])*Cinv+hp[7]*Cia
        # beta_N = gamma*(1-6v/W), plus the exact metric type source.
        Wt = 2*(pmax*F('8.217')+zmax*F('8.217'))
        Wa = 2*(pmax*F('8.217')+zmax*F('12.252'))
        betaN = gam*(1+6*V0/W)
        betaNt = gamt*(1+6*V0/W)+6*gam*(pmax/W+V0*Wt/(W*W))
        betaNa = 6*gam*(zmax/W+V0*Wa/(W*W))
        betaT = 2*gam*(1+Cinv)+gamt*pc*Cinv
        betaTt = 2*gamt*(1+Cinv)+2*gam*Cit+gamtt*pc*Cinv
        betaTt += gamt*((F('8.217')+1+u*pc)*Cinv+pc*Cit)
        betaTa = 2*gam*Cia+gamt*((F('8.217')+u*zc)*Cinv+pc*Cia)
        beta, betat, betaa = betaN+betaT, betaNt+betaTt, betaNa+betaTa
        multiplier = norm([beta, OMEGA*lam, betat/OMEGA,
                           FREQ*lam+beta, lamt, betaa/OMEGA,
                           FREQ*lam+lama+beta])
        cutder = max(F(3, 2)/(nodes[3]-nodes[0]), F(3, 2)/(nodes[9]-nodes[6]))
        grad = w*norm(hp[1:3])
        htt = w*w*hp[3]+u*w*hp[1]
        hta = w*w*hp[4]+u*w*hp[2]
        haa = w*w*hp[5]+u*w*hp[1]
        P = U*grad
        Pt = (cutder*U+Ut)*grad+U*norm([htt, hta])
        Pa = Ua*grad+U*norm([hta, haa])
        records = []
        for k, row in enumerate(part):
            pieces = row['physicalPieces']
            m = lambda name: max(rat(p[name]) for p in pieces)
            x, dx = cutoff(nodes, nodes[k], nodes[k+1])
            length_i = nodes[k+1]-nodes[k]
            N2 = rat(row['gaussBodySquared'])
            Fmax, aw, bw, cw, Jw2 = m('force'), m('a'), m('b'), m('cRaw'), m('Jw2')
            potential = Jw2*(2*K+3*Fmax/W)
            G = J*J*Fmax/amin
            At = m('aTau')+2*FREQ*bw
            Aa = m('bTau')+FREQ*(cw+G)
            # The exact fixed-metric derivative from the original R608 column.
            # root(W) is an upper bound, so reciprocation must use a lower.
            sqrtWlo = root(W)-F(1, 10**40)
            assert sqrtWlo > 0
            metric = gamtt/sqrtWlo+gamt*(pmax*(aw+cw)+2*bw*zmax)
            metric += 2*gam*w*w*(aw+cw)+4*gam*Jw2*K*V0
            fixed = (1+beta)*root(N2)+(metric+66*KAPPA)*root(length_i)
            volume = (potential*hp[0]+metric+66*KAPPA)*root(length_i)
            ffull = (1+beta+FREQ*lam)*root(N2)+volume
            qdata = []
            for q in range(2):
                v1, v2 = map(rat, row['component'][q])
                vt1, vt2 = map(rat, row['componentTau'][q])
                va1, va2 = map(rat, row['componentTheta'][q])
                M = [OMEGA*x*v1, OMEGA*x*v2,
                     x*v1*potential/amin,
                     x*v1*At/amin+x*FREQ*v2+x*vt1+dx*v1,
                     x*v1*Aa/amin+x*vt2+dx*v2,
                     x*(FREQ*v1+va1), x*(FREQ*v2+va2)]
                qdata.append(dict(operator=norm(M), fixed=x*v1*fixed/amin,
                                  L2=x*norm([v1, v2])))
            records.append(dict(cell=row['cell'], N2=N2, volume=volume,
                                ffull=ffull, tests=qdata))
        jumps = []
        for q in range(2):
            r0, r1, ra = map(F, JUMPS[side][q])
            jumps.append(dict(L2=P*r0,
                H1=norm([OMEGA*P*r0, Pt*r0+P*r1, Pa*r0+P*ra])))
        patches.append(dict(records=records, jumps=jumps, kappa=amax/amin,
            logderivative=norm([logt, loga]), multiplier=multiplier,
            nodes=nodes, gp=gp, gpp=gpp, clockRange=[used[0][0], used[-1][0]+1]))
    output=[]
    for q in range(2):
        rec = [v for patch in patches for v in patch['records']]
        broken = max(v['tests'][q]['operator'] for v in rec)*R
        broken += norm([v['tests'][q]['fixed'] for v in rec])
        rawL2 = max(v['tests'][q]['L2'] for v in rec)*R
        repairH1 = norm([p['jumps'][q]['H1'] for p in patches])
        repairL2 = norm([p['jumps'][q]['L2'] for p in patches])
        psiH1, psiL2 = broken+repairH1, rawL2+repairL2
        kappa = max(p['kappa'] for p in patches)
        logderivative = max(p['logderivative'] for p in patches)
        phiH1 = root(kappa)*(psiH1+logderivative*psiL2)
        phiL2 = root(kappa)*psiL2
        multiplier = max(p['multiplier'] for p in patches)
        volume = norm([v['volume'] for v in rec])
        main = EPS*(1+multiplier)*phiH1+volume*phiL2
        repair = root(kappa)*sum((p['jumps'][q]['L2']*
            norm([v['ffull'] for v in p['records']]) for p in patches), F(0))
        output.append({k:price(v) for k,v in dict(brokenH1=broken,
            repairH1=repairH1, psiL2=psiL2, phiH1=phiH1, phiL2=phiL2,
            sourceMultiplier=multiplier, fixedVolumeL2=volume,
            projectedSource=main, repairVolume=repair,
            sum=main+repair).items()})
    out=dict(input=INPUT, clock=CLOCK, omega=int(OMEGA), scope='two fixed nine-cell patches only',
        patches=[dict(start=float(p['nodes'][0]),end=float(p['nodes'][-1]),
                      clockRange=p['clockRange'],gp=price(p['gp']),gpp=price(p['gpp']),
                      gaussL2=price(root(sum((v['N2'] for v in p['records']),F(0)))))
                 for p in patches], tests=output)
    print(json.dumps(out,sort_keys=True,indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    p.add_argument('clock',type=Path)
    a = p.parse_args()
    main(a.source,a.clock)
