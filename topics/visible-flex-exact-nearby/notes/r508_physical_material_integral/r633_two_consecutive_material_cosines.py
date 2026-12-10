"""Reconstruct the first physical Fourier coefficient for two consecutive cosine fields."""
import argparse
import hashlib
import json
import struct
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r633_new_physical_harmonic_strong_change import dec, exp_sum, exp_upper
from r633_one_harmonic_material_bounds import BANK

SINGLE = 'a3904fc2759cf4cf3f0350bc3b5f5fa2ceaa0e7e3ee512320da4e900d5d1a6d7'
PAIR = '4f451b576965e06ee222df1d5fe6c3dd36e201ddcf6867aeddaffdc493ef5645'


def prepare(bank, single, output):
    if hashlib.sha256(bank.read_bytes()).hexdigest() != BANK:
        raise ValueError('original cubic bank changed')
    raw = single.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SINGLE:
        raise ValueError('original material comparison changed')
    rows = np.frombuffer(raw, dtype='<f8').reshape(13776, 15)
    records = []
    with ZipFile(bank) as archive:
        names = sorted(name for name in archive.namelist() if name.endswith('/rows.bin'))
        if len(names) != 24:
            raise ValueError('missing material bank')
        for name in names:
            data = archive.read(name)
            if data[:10] != b'MTERM001\x08\x04':
                raise ValueError(name)
            pos = 10
            while pos < len(data):
                header = struct.unpack_from('<10d', data, pos)
                pos += 80
                first = np.zeros((3, 4))
                for slot in range(32):
                    length, = struct.unpack_from('<H', data, pos)
                    pos += 2
                    if length > 709:
                        raise ValueError(name)
                    if slot < 12 and length > 1:
                        first[slot//4, slot%4] = struct.unpack_from('<d', data, pos+8)[0]
                    pos += length*8
                records.append((header, first))
            if pos != len(data):
                raise ValueError(name)
    records.sort(key=lambda r: r[0][0])
    headers = np.array([r[0] for r in records])
    first = np.array([r[1] for r in records])
    take = np.searchsorted(headers[:, 1], rows[:, 0], side='right')
    if len(records) != 9659 or not np.array_equal(headers[take, :2], rows[:, 2:4]):
        raise ValueError('first harmonic not on the original full clock')
    table = np.c_[rows, first[take, 0], first[take, 1], first[take, 2],
                  11*(abs(headers[take, 2])+abs(headers[take, 3])),
                  11*(abs(headers[take, 4])+abs(headers[take, 3]))]
    data = table.astype('<f8').tobytes()
    if hashlib.sha256(data).hexdigest() != PAIR:
        raise ValueError('two-cosine physical table differs')
    output.write_bytes(data)


def physical_slots(energy, source, eval_norm, n):
    # The original real a_tau, a>0, Codazzi, and both cap checks apply
    # separately to the full projected equation and to its high two-mode row.
    radial = 27000*energy + dec('.00014')*source
    q0 = dec('1.26')
    q1, q2 = (F(166), F(4600000)) if n <= 27312 else (F(246), F(14800000))
    assert dec('1.001')*n < q1*q1 and dec('1.001')*n**3 < q2*q2
    mixed = n*radial
    angular = q2*energy
    ss = ((2*n*dec('.421')+730)*radial
          +(dec('6.179')*q2+(326+n*dec('4.06'))*q1+67*q0)*energy
          +source)/dec('.05')
    raw = (q0*energy, radial, q1*energy, ss, mixed, angular)
    phys = (raw[0], 103*radial, 103*raw[2], 103**2*(ss+dec('1.003')*radial),
            103**2*(mixed+dec('1.003')*raw[2]),
            103**2*(angular+dec('1.003')*radial), 103**2*radial, 103**2*raw[2])
    return [eval_norm*x for x in phys], raw


def actual():
    pair = (9103, 9104)
    n = 3*max(pair)
    w = dec('1.014')
    def invexp(y):
        return 1/exp_sum(y,600)[0]
    eps = sum(F(10**14)/w**(j-354)+10000*invexp(dec('.015')*(j-354))
              +20000*invexp(dec('.015')*j)+1/w**j for j in pair)
    # l2 radial energy controls the sum with sqrt(2); 1.415 is outward.
    field = dec('1.415')*dec('6.353e9')
    phase = dec('1.415')*dec('1.826e11')
    gap = dec('1e-7')
    feedback = eps*(field+phase)/gap
    assert feedback < dec('1e-18')
    low0 = dec('1.77e-9')
    high = (sum(4*invexp(dec('.015')*j) for j in pair)+eps*low0)/(gap*(1-feedback))
    energy = high*(1+field+dec('.0036')*phase)
    extra = sum(2*10**6*invexp(dec('.012')*j) for j in pair)
    source = extra+(449*field+phase)*high
    low, raw = physical_slots(energy, source, F(32), n)
    # Project each L2 partial before evaluating the old 355 modes.
    assert max(raw)*27 < dec('1e-13') and max(low)<dec('1e-13')
    # Original physical Hessians <.002 give original material partials
    # <.002*(1.726**2+1.003*1.726), leaving slack well above 1e-13.
    assert dec('.002')*(dec('1.726')**2+dec('1.003')*dec('1.726'))+dec('1e-13')<dec('.01')
    assert F(27)*exp_upper(dec('.004')*1062,45)*dec('.01')<20
    # On the actual .004 contour the total low field and its parameters
    # consequently satisfy the same 10^6 scalar inequality as the original.
    k = exp_upper(dec('.0009')*n,140)
    highjet,_ = physical_slots(high, extra, k+1, n)
    eight = [x+y for x,y in zip(low, highjet)]
    assert max(eight) < dec('1e-13')
    return dict(indices=pair, gap=1e-7, pairedH1=float(high),
                heldMaterialDifference=float(energy), meridianToPair=float(eps),
                originalFeedback=float(feedback), enlargedStrongSource=float(source),
                isolatedStrongSource=float(extra), realMaterialPartialChange=float(27*max(raw)),
                lowEight=[float(x) for x in low], pairEight=[float(x) for x in highjet],
                fullEight=[float(x) for x in eight])



def joint_five():
    blocks = ((9103,9104),(12500,),(17001,),(20000,))
    norm = (10**7,10**6,10**6,10**6)
    w = dec('1.014')
    qgrid = 10**100
    def up(x):
        # Fixed rational upper endpoint, separately at every operation that
        # would otherwise accumulate the large exact denominator of W^20000.
        return F(-(-x.numerator*qgrid//x.denominator),qgrid)
    def ex(x):
        return up(1/exp_sum(x,600)[0])
    def native(j):
        return up(F(10**14)/w**(j-354)+10000*ex(dec('.015')*(j-354))
                  +20000*ex(dec('.015')*j)+1/w**j)
    def bridge(j,k):
        d=abs(j-k)
        return up(F(2*10**9)/w**d+500*ex(dec('.015')*d))
    eps = [sum(native(j) for j in group) for group in blocks]
    field,phase = dec('1.415')*dec('6.353e9'),dec('1.415')*dec('1.826e11')
    assert 2*10**9 > dec('1.26')**2*(1300*dec('.529')*60000**2+160*60000)/27309
    A = [[up(norm[i]*(eps[i]*(field+phase)+
              (sum(bridge(j,k) for j in group for k in other) if i!=l else 0)))
          for l,other in enumerate(blocks)] for i,group in enumerate(blocks)]
    common = max(sum(col) for col in zip(*A))
    assert common<dec('.001561')
    f = [up(norm[i]*(eps[i]*dec('1.77e-9')+sum(4*ex(dec('.015')*j) for j in group)))
         for i,group in enumerate(blocks)]
    h=[up(sum(f)/(1-common))]*len(blocks)
    for step in range(40):
        h=[up(f[i]+sum(a*v for a,v in zip(row,h))) for i,row in enumerate(A)]
    E=up(sum(h)*(1+field+dec('.0036')*phase))
    fbody=[up(sum(2*10**6*ex(dec('.012')*j) for j in group)) for group in blocks]
    S=up(sum(fbody)+(449*field+phase)*sum(h))
    oldjet,raw=physical_slots(E,S,F(32),60000)
    assert 27*max(raw)<dec('1e-13')
    # Each U_i bounds all six real material L2 partials on a closed cell.
    # Bootstrap from the full projection, then use the off-diagonal
    # .004 physical coefficient bounds in the actual four group equations.
    T=[[up(50000*sum(ex(dec('.012')*abs(j-k)) for j in group for k in other))
        if i!=l else F(0) for l,other in enumerate(blocks)] for i,group in enumerate(blocks)]
    U=[up(max(raw))]*len(blocks)
    for step in range(8):
        forces=[up(fbody[i]+sum(t*v for t,v in zip(row,U))) for i,row in enumerate(T)]
        jets=[physical_slots(h[i],forces[i],F(1),3*max(group)) for i,group in enumerate(blocks)]
        U=[up(max(partial)) for _,partial in jets]
    K=[(exp_upper(dec('.0027')*max(group),200)+1)*(F(1) if len(group)==2 else dec('.708'))
       for group in blocks]
    full=[up(v+sum(jets[i][0][k]*K[i] for i in range(len(blocks)))) for k,v in enumerate(oldjet)]
    assert len(full)==8 and max(full)<dec('6.00e-15')
    return dict(totalCosines=360,groups=blocks,maximumFeedback=float(common),
                actualGroupEnergies=[float(x) for x in h],actualHeldDifference=float(E),
                actualBodyDifference=float(S),bodyGroupSources=[float(x) for x in forces],
                projectedOldStrong=[float(x) for x in oldjet],fullEight=[float(x) for x in full])

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    for name in ('bank','single','output'):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    prepare(args.bank,args.single,args.output)
    print(json.dumps(dict(pair=actual(),five=joint_five()),sort_keys=True))
