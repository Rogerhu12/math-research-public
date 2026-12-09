"""Retain the two physical turning loads in both directed material comparisons."""
import argparse
from fractions import Fraction as Q
import hashlib
import io
import json
import math
from pathlib import Path
from types import SimpleNamespace
import zipfile

import numpy as np

from material_terminal_load_budget import radial_file
from material_terminal_matched_segment import run as segment
from material_terminal_matched_source_merge import conditional, physical_budgets
from material_terminal_merge_backward import close, inertia
from material_terminal_selected_interface_gram import HIGH, LOW, SOURCE
from r607_south_physical_dtn import digest
from r623_negative_material_loads import MESH_SHA
from r623_two_material_responses import TURN

N = 355
NE = 4119
ROOTS = (1216, 3159)
WINDOWS = {(-1, 'south'): (1211, 1298), (-1, 'north'): (3094, 3179),
           (1, 'south'): (1196, 1281), (1, 'north'): (3082, 3168)}
VERIFIED = ('e5f68a866442b081f29af9bfefe2548fc904ca0d1988079b104aeb3b761f4221',
            '646b90d740e7c9e0cfdf3b58aec72effe4c71e3b3dade4d0b43d7452d1fd8ce9')
COLUMNS = ('forward pressure', 'reverse pressure',
           'forward pressure minus reference correction', 'reverse pressure minus reference correction')
PILOT = 48015302543
UPPER_RUN = 48015664718
LOWER_RUN = 48016861506
INTERFACE_RUN = 48150744730


def only(folder, name):
    files = list(folder.rglob(name))
    if len(files) != 1:
        raise ValueError(('unexpected file count', name, len(files)))
    return files[0]


def basis(l, t, r):
    x = (2*t-l-r)/(r-l)
    pol = [Q(1), x]
    for j in range(2, 7):
        pol.append(((2*j-1)*x*pol[-1]-(j-1)*pol[-2])/j)
    return [(1-x)/2, (1+x)/2]+[(pol[j]-pol[j-2])/(2*j-1) for j in range(2, 7)]


def write_source(root, radial, folder):
    data = radial_file(radial)
    nodes = np.r_[data[:, 0], data[-1, 1]]
    proof = io.BytesIO()
    np.save(proof, nodes, allow_pickle=False)
    if hashlib.sha256(proof.getvalue()).hexdigest() != MESH_SHA:
        raise ValueError('different original meridian grid')
    folder.mkdir(parents=True, exist_ok=True)
    path = folder/'four-turn-loads.npy'
    rows = np.lib.format.open_memmap(path, mode='w+', dtype='<f8', shape=(NE, 7, N, 4))
    lo = Q(math.nextafter(math.sqrt(.5), 0.))
    hi = Q(math.nextafter(math.sqrt(.5), 1.))
    if not lo*lo < Q(1, 2) < hi*hi:
        raise ArithmeticError('cosine normalization')
    fees = []
    for k, side in enumerate(('south', 'north')):
        source = only(root, side+'-continuous-turn-residuals.npz')
        if digest(source) != VERIFIED[k]:
            raise ValueError(('different root residue', side))
        with np.load(source, allow_pickle=False) as z:
            e = int(z['element'])
            p = z['ports']
            change = z['weakMomentChange']
            cost = z['weakMomentArithmetic']
        if e != ROOTS[k] or p.shape != (N, 2) or change.shape != (7, N, 2) or cost.shape != change.shape:
            raise ValueError(('incomplete source element', side))
        if not np.isfinite(cost).all() or np.any(cost < 0):
            raise ValueError('nonfinite reference correction charge')
        a, b = map(Q, nodes[e:e+2])
        bracket = tuple(map(Q, TURN[k]))
        if not a < bracket[0] <= bracket[1] < b:
            raise ValueError('source outside its original cell')
        phi = basis(a, bracket[1-k], b)
        price = np.zeros((7, N, 4))
        for i in range(7):
            for j in range(N):
                scale = (Q(1), Q(1)) if j == 0 else (lo, hi)
                for col in range(4):
                    h = col % 2
                    v = phi[i]*Q(float(p[j,h]))
                    delta = Q(float(change[i,j,h])) if col >= 2 else Q(0)
                    low, high = sorted(delta+v*s for s in scale)
                    center = float((low+high)/2)
                    eps = max(Q(center)-low, high-Q(center))
                    if col >= 2:
                        eps += Q(float(cost[i,j,h]))
                    rows[e,i,j,col] = center
                    price[i,j,col] = math.nextafter(float(eps), math.inf)
        fees.append(price)
    del rows
    cuts = folder/'zero-cut.npy'
    gauges = folder/'zero-border.npy'
    np.save(cuts, np.zeros((2,N,4)), allow_pickle=False)
    np.save(gauges, np.zeros((2,4)), allow_pickle=False)
    np.savez_compressed(folder/'signed-turn-row-errors.npz', elements=ROOTS,
                        columns=COLUMNS, rowRadius=np.stack(fees))
    files = [path,cuts,gauges]
    checks = [digest(f) for f in files]
    return files, checks


def original_inputs(root, side):
    bank = []
    low = []
    high = []
    for i in range(24):
        bank.append(root/'banks'/f'material-eight-shard-{i}-47927124421'/'rows.bin')
        low.append(root/'spline'/f'spline-low-border-{i}-47937527657'/'border.bin')
        high.append((root/'spline'/'spline-high-border-0-47937527657' if i == 0 else
                     root/'high'/f'spline-border-{i}-47935367082')/'border.bin')
    for filename in bank+low+high:
        matches = [line.split()[0] for line in (filename.parent/'hashes.txt').read_text().splitlines()
                   if line.split() and Path(line.split()[-1].lstrip('*')).name == filename.name]
        if matches != [digest(filename)]:
            raise ValueError(('different physical input', filename))
    return dict(bank=bank, low_border=low, high_border=high,
                head=root/'banks'/'directional-head.json', clock=root/'banks'/'ritz-clock.json',
                local=root/'selected-table.ndjson', radial=root/'radial'/'penalties.bin',
                midpoint=only(root/'features','midpoint.bin'),
                trace=root/'trace' if side < 0 else None,
                inside=[root/'interior'/f'real-meridian-trial-interiors-{i}-47962796091'
                        for i in range(8)] if side < 0 else [],
                zero=only(root/'matched-radial','signed-radial.bin') if side < 0 else None)


def make_panels(root, side, wing, out):
    options = original_inputs(root, side)
    source, checks = write_source(root/'correctors', options['radial'], root/'encoded')
    first,end = WINDOWS[side,wing]
    e = ROOTS[wing == 'north']
    if not first < e < e+1 < end:
        raise ValueError('invalid original local split')
    dest = out/f'panels-{side}-{wing}'
    dest.mkdir(parents=True, exist_ok=True)
    results = []
    # Retain both flanks as independently reusable graphs. Only the middle
    # cell has a nonzero passive load, in every one of its seven weak shapes.
    for a,b in ((first,e),(e,e+1),(e+1,end)):
        target = dest/f'part-{a}-{b}.npz'
        segment(SimpleNamespace(**options, which=side, scale=6, slices=5,
                                first=a, end=b, source_arrays=source,
                                source_hashes=checks, source_scale=1., out=target))
        results.append(dict(first=a,end=b,member=target.name,sha256=digest(target)))
    proof = root/'encoded'/'signed-turn-row-errors.npz'
    (dest/proof.name).write_bytes(proof.read_bytes())
    manifest = dict(side=side, wing=wing, columns=COLUMNS, arrays=checks,
                    radius=digest(proof), panels=results)
    (dest/'panel-manifest.json').write_text(json.dumps(manifest,sort_keys=True)+'\n')
    print('ORDERED_TRUE_TURN_PANELS',json.dumps(manifest,sort_keys=True),flush=True)


def zero_original(data, side, checks, target):
    with np.load(io.BytesIO(data), allow_pickle=False) as old:
        meta=json.loads(str(old['metadata']))
        if (meta['which'] != side or meta['scale'] != 6 or meta['table']!=(LOW if side<0 else HIGH)
                or meta['sourceHashes']!=SOURCE or meta['sourceScale']!=2.**-38):
            raise ValueError('different physical ordered panel')
        gram=8 if side<0 else 0
        oldp=4+gram+3
        newp=4+gram+4
        nbody=2*N
        if old['high'].shape != (nbody+oldp,)*2:
            raise ValueError('old physical or passive coordinates are missing')
        # Original coordinate order: two parameters, exceptional columns,
        # three old physical sources, two gauges. Delete only the old sources.
        oldi=np.r_[np.arange(nbody+2+gram),nbody+oldp-2,nbody+oldp-1]
        newi=np.r_[np.arange(nbody+2+gram),nbody+newp-2,nbody+newp-1]
        out={}
        for name in ('high','low'):
            a=np.zeros((nbody+newp,)*2)
            a[np.ix_(newi,newi)]=old[name][np.ix_(oldi,oldi)]
            out[name]=a
        pi=np.r_[np.arange(2+gram),oldp-2,oldp-1]
        ni=np.r_[np.arange(2+gram),newp-2,newp-1]
        prices=np.zeros(newp)
        prices[ni]=old['port'][pi]
        meta.update(sourceHashes=checks,sourceScale=1.)
        for name in ('left','right','inner','negative','first','end','gram'):
            out[name]=old[name]
        np.savez(target,**out,port=prices,metadata=json.dumps(meta,sort_keys=True))


def emit_side(root,side,out):
    manifests=[json.loads(p.read_text()) | {'base':p.parent}
               for p in (root/'new').rglob('panel-manifest.json')]
    new={m['wing']:m for m in manifests if m['side']==side}
    if set(new)!={'south','north'} or new['south']['arrays']!=new['north']['arrays']:
        raise ValueError('missing independently reproduced directed sources')
    checks=new['south']['arrays']
    if new['south']['radius']!=new['north']['radius']:
        raise ValueError('different independent source arithmetic')
    original=only(root/'old','manifest.json')
    records=json.loads(original.read_text())
    if len(records)!=(51 if side>0 else 53) or any(z['side']!=side for z in records):
        raise ValueError('different original ordered family')
    dest=root/f'working-{side}'
    dest.mkdir()
    paths=[]
    covered=[]
    for record in records:
        a,b=record['first'],record['end']
        if a<2032<b:
            continue
        replacement=next((wing for wing in ('south','north') if (a,b)==WINDOWS[side,wing]),None)
        if replacement is not None:
            m=new[replacement]
            e=ROOTS[replacement=='north']
            if [(z['first'],z['end']) for z in m['panels']]!=[(a,e),(e,e+1),(e+1,b)]:
                raise ValueError('wrong source panel replacement')
            for z in m['panels']:
                member=m['base']/z['member']
                if digest(member)!=z['sha256']:
                    raise ValueError('modified new signed panel')
                paths.append(member);covered.append((z['first'],z['end']))
            continue
        archive=original.parent/(str(record['artifact'])+'.zip')
        if digest(archive)!=record['zipSha256']:
            raise ValueError('changed original signed zip')
        with zipfile.ZipFile(archive) as z:
            names=[s for s in z.namelist() if Path(s).name=='segment.npz']
            if len(names)!=1:
                raise ValueError('changed original segment layout')
            data=z.read(names[0])
        if hashlib.sha256(data).hexdigest()!=record['members'][names[0]]['sha256']:
            raise ValueError('changed original numerical segment')
        target=dest/f'segment-{a}-{b}.npz'
        zero_original(data,side,checks,target)
        paths.append(target);covered.append((a,b))
    covered.sort()
    if (covered[0][0]!=0 or covered[-1][1]!=NE or
            any(a[1]!=b[0] for a,b in zip(covered,covered[1:]))):
        raise ValueError('incomplete whole physical meridian')
    nn=only(root/'radial','nodes-only.npy')
    if digest(nn)!=MESH_SHA:raise ValueError('different signed terminal grid')
    nodes=np.load(nn,allow_pickle=False)
    rd=np.column_stack((nodes[:-1],nodes[1:]))
    s=SimpleNamespace(cols=4,scale=1.,cut=np.zeros((2,N,4)),sha=checks)
    spec=dict(which=side,scale=6,table=LOW if side<0 else HIGH)
    matrix,gram,neg,field,port=close(side,paths,rd,5,matched=(spec,s))
    out.mkdir(exist_ok=True,parents=True)
    result=dict(side=side,columns=COLUMNS,arrays=checks,coverage=covered,negative=neg,
                fieldCharge=field,portCharges=port.tolist(),gram=gram.tolist(),
                matrix=[[str(x) for x in row] for row in matrix])
    (out/f'ordered-terminal-{side}.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('COMPLETE_ORDERED_TURN_TERMINAL',side,neg,field,port.tolist(),flush=True)


def upper_float(x):
    return math.nextafter(float(x), math.inf)


def lower_float(x):
    return math.nextafter(float(x), -math.inf)


def qform(m, v):
    return sum(x*m[i][j]*y for i,x in enumerate(v) for j,y in enumerate(v) if x and y)


def signed_entry(upper, left, right):
    # With v=x+y, u=x-y and both physical border pairs as in R606,
    # each physical source splits equally between the two scalar squares.
    # Returning to orthonormal coordinates gives 1/4 for this quadratic test.
    lo=[];hi=[]
    for power in range(-8,9):
        a=Q(2)**power; b=1/a
        for sign in (1,-1):
            x=[Q(0)]*4;y=x.copy()
            x[left]+=a;x[right]+=sign*b
            y[left]+=a;y[right]-=sign*b
            q=qform(upper,x+y)/4
            if sign==1:hi.append(q)
            else:lo.append(-q)
    l,h=max(lo),min(hi)
    if l>h:
        raise ArithmeticError(('inconsistent signed comparison',left,right))
    return [lower_float(l),upper_float(h)]


def join_terminals(root,out):
    inputs=[only(root,f'ordered-terminal-{s}.json') for s in (-1,1)]
    lower,higher=[json.loads(v.read_text()) for v in inputs]
    if lower['arrays']!=higher['arrays'] or lower['columns']!=higher['columns'] or lower['columns']!=list(COLUMNS):
        raise ValueError('different passive columns in the two comparisons')
    if lower['negative']!=50588 or higher['negative']!=50585:
        raise ArithmeticError(('changed scalar inertia',lower['negative'],higher['negative']))
    L,H=[[[Q(z) for z in row] for row in v['matrix']] for v in (lower,higher)]
    if len(L)!=16 or len(H)!=8:
        raise ValueError('missing original material or new independent passive ports')
    priceL,priceH=[[Q(float(p)) for p in v['portCharges']] for v in (lower,higher)]
    gram=lower['gram']
    # Use the original common four physical parameters, the two original
    # signed witnesses, then separate passive rows in EACH scalar sector.
    # The high sector is subtracted; flipping the sign of each passive
    # column restores a positive source off the diagonal in that sector.
    li=[0,1,14,15,3,5]+list(range(10,14))+[None]*4
    ui=[0,1,6,7,None,None]+[None]*4+list(range(2,6))
    sign=[1,1,-1,-1,0,0]+[0]*4+[-1]*4
    order=len(li)
    A=[[Q(0) for j in range(order)] for i in range(order)]
    for i in range(order):
        for j in range(order):
            if li[i] is not None and li[j] is not None:
                A[i][j]+=L[li[i]][li[j]]
            if ui[i] is not None and ui[j] is not None:
                A[i][j]-=sign[i]*sign[j]*H[ui[i]][ui[j]]
        if li[i] is not None:A[i][i]-=priceL[li[i]]
        if ui[i] is not None:A[i][i]-=priceH[ui[i]]
    for k,amount in enumerate(physical_budgets()):
        A[k][k]-=2*amount
    for i,wi in enumerate((1,3),4):
        A[i][i]-=Q('1e-10')+Q('1e-16')
        for j,wj in enumerate((1,3),4):
            A[i][j]-=Q(6,35)*Q(float(gram[wi][wj]))
    # The entire signed exceptional enclosure is dominated by this diagonal
    # row sum. It gives a single lower matrix for all eight passive loads.
    e11=(Q('5.73401e-7')+Q('1.648946e-8'))/35
    e13=(Q('5.60167e-7')+Q('1.601156e-8'))/35+Q('1e-16')
    e33=(Q('5.47765e-7')+Q('1.557460e-8'))/35
    A[4][4]-=e11+e13;A[5][5]-=e33+e13
    # The old Gram data are entrywise binary64 enclosures. The quadratic
    # form depends on their symmetric part, evaluated exactly as rationals.
    A=[[(A[i][j]+A[j][i])/2 for j in range(order)] for i in range(order)]
    P4,T=conditional(A,4)
    Q2,S=conditional(T,2)
    if inertia(P4)!=1 or inertia(Q2)!=0:
        raise ArithmeticError('original physical four-coordinate or two-witness inertia changed')
    if 8773825+lower['negative']-higher['negative']+inertia(P4)-2!=8773827:
        raise ArithmeticError('wrong material dilation inertia')
    room=min(Q('1.3e-9')-Q('3e-10')-Q(lower['fieldCharge']),
             Q('1.003e-7')-Q('9e-8')-Q(higher['fieldCharge']))-Q('3e-11')
    reserve=Q('4.79154174e-10')
    def shifted(rho):
        return Q(49,100)*(room-rho)-Q('2.253431e-10')-Q('4e-15')
    if shifted(reserve)<=0:
        reserve=Q('2.43e-10')
    if shifted(reserve)<=0:
        raise ArithmeticError('insufficient original continuous shift')
    U=[[-x for x in rr] for rr in S]
    matrix=[[signed_entry(U,i,j) for j in range(4)] for i in range(4)]
    rays=[]
    for pair in ((Q(33,64),Q(1)),(Q(1),Q(-5,8))):
        for corrected in (False,True):
            v=[Q(0)]*4
            base=2 if corrected else 0
            v[base:base+2]=pair
            size=sum(x*x for x in v)
            l=-qform(U,[Q(0)]*4+v)/size;h=qform(U,v+[Q(0)]*4)/size
            if l>h:raise ArithmeticError('inconsistent ordered real ray')
            rays.append(dict(direction=[float(x) for x in pair],corrected=corrected,
                             lower=lower_float(l),upper=upper_float(h)))
    out.mkdir(exist_ok=True,parents=True)
    reaction=out/'encoded-two-turn-ordered-reactions.json'
    document=dict(columns=COLUMNS,material='R607 complete P355 with both true cap maps and four physical ports',
        source='Encoded P6 weak functionals at the two declared dyadic representatives in their true-turn elements, with zero radial-complement action and zero external border loads.',
        matrices='Normal i,j reads load i on the inverse image of load j; R611 plus/minus dilation in the unscaled real pairing.',
        emittance=[digest(p) for p in inputs],inputArrays=lower['arrays'],fieldCharges=[lower['fieldCharge'],higher['fieldCharge']],
        reserve=str(reserve),shiftLower=lower_float(shifted(reserve)),physicalNegative=inertia(P4),
        witnessDetLower=lower_float(Q2[0][0]*Q2[1][1]-Q2[0][1]*Q2[1][0]),
        jacobianReaction=matrix,normalizedRays=rays,passiveInverseUpper=[[str(x) for x in r] for r in U],
        outstanding='Smooth forcing, measured coefficient and pressure radii, actual root offsets, radial complements, nonzero borders, and the independent phase/control row.')
    reaction.write_text(json.dumps(document,sort_keys=True)+'\n')
    print('SIGNED_TWO_TURN_MATERIAL_REACTION',digest(reaction),json.dumps(dict(
        reserve=str(reserve),minShift=document['shiftLower'],jacobianReaction=matrix,
        normalizedRays=rays,physicalNegative=inertia(P4),witnessDetLower=document['witnessDetLower'])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='mode',required=True)
    a=sub.add_parser('panels')
    a.add_argument('root',type=Path);a.add_argument('side',type=int,choices=(-1,1))
    a.add_argument('wing',choices=('south','north'));a.add_argument('out',type=Path)
    a=sub.add_parser('terminal')
    a.add_argument('root',type=Path);a.add_argument('side',type=int,choices=(-1,1))
    a.add_argument('out',type=Path)
    a=sub.add_parser('reactions')
    a.add_argument('root',type=Path);a.add_argument('out',type=Path)
    args=p.parse_args()
    if args.mode=='panels':
        make_panels(args.root,args.side,args.wing,args.out)
    elif args.mode=='terminal':
        emit_side(args.root,args.side,args.out)
    else:
        join_terminals(args.root,args.out)
