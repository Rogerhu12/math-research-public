"""Bound seventeen complete opposite polar functionals on each physical wave endpoint."""
import argparse
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r623_endpoint_measurements import DATA, ROWS, decimal, dyad, file_sha, sqrt_up, support, weight
from r623_adaptive_terminal_readings import dyadic_up


ENDPOINT = {
    'north': '2b6fb61cb17d592cc0b36c8c91004f53b8ae9cc9022c8a152a7aa23123a8e46d',
    'south': 'be50f63f7960b9ee43b1cebfca7bf9b00b450d081dcc51d7f4a43753a653ecf3',
}
INCIDENT = {
    'north': '55af2e3ec22cac68466d490499d84b08d91aa8bce391bc6392e104340f5d5542',
    'south': 'a654ad3676d1959b9a854cfa47a22159d1f5bef00935e3c6b8653c443618ee02',
}


def tent_weight(j, side):
    D, J, c, robin = ((F('.813586444'), F('1.004634968'), 49, F('1.399'))
                      if side == 'north' else
                      (F('2.361861'), F('1.09360'), 58, F('1.719')))
    n = 3*j
    length = F('.00589998')
    if n:
        # Any admissible dyadic length gives an upper bound.
        length = min(length, dyad((float(6*D)/(c*n*n))**(1/3)))
    return dyadic_up(J*(D/length + 100*length + c*n*n*length**2/12) + robin)


def quadratic_dn(height,tent,gram,radius,rows,native,side):
    idx=list(map(int,ROWS))
    coeff=[height[i] for i in idx]
    robin=F('1.399') if side=='north' else F('1.719')
    sign=1 if side=='north' else -1
    measured=[(F(row['lower'])-sign*native[j],F(row['upper'])-sign*native[j])
              for row,j in zip(rows,idx)]
    g=np.asarray(gram,dtype=float)
    g=(g+g.T)/2
    center=np.array([float((a+b)/2) for a,b in measured])
    rho=float(robin);w=np.array([float(tent[j]) for j in idx]);h=np.array(list(map(float,coeff)))
    cand=[[F(0)]*len(idx),coeff]
    for mat,rhs in ((g+rho*np.eye(len(idx)),center+rho*h),(np.diag(w)-g,w*h-center)):
        trial=np.linalg.lstsq(mat,rhs,rcond=1e-12)[0]
        if np.all(np.isfinite(trial)):cand.append(list(map(dyad,trial)))
    rest={j for j in idx}
    lower_w=[-robin]*len(height)
    if side=='south':
        A,B=F('.01936668'),F('.15969433')
        for j in range(1,len(height)):
            n=3*j
            stop=min(F('.0059'),dyad((float(15*A/(2*B*n*n)))**(1/3)))
            lower_w[j]+=1/(8*stop/(15*A)+2/(B*n*n*stop**2))
    h2=sum(lower_w[j]*v*v for j,v in enumerate(height) if j not in rest)
    e2=sum(t*v*v for j,(t,v) in enumerate(zip(tent,height)) if j not in rest)
    results=[]
    for z in cand:
        crosslow=sum(q*(l if q>=0 else u) for q,(l,u) in zip(z,measured))
        crosshigh=sum(q*(u if q>=0 else l) for q,(l,u) in zip(z,measured))
        gmid=sum(zi*zj*dyad(gram[i,j]) for i,zi in enumerate(z) for j,zj in enumerate(z))
        gerr=sum(abs(zi*zj)*dyad(radius[i,j]) for i,zi in enumerate(z) for j,zj in enumerate(z))
        delta=[a-b for a,b in zip(coeff,z)]
        low=2*crosslow-gmid-gerr+h2+sum(lower_w[j]*x*x for j,x in zip(idx,delta))
        high=2*crosshigh-gmid+gerr+e2+sum(tent[j]*x*x for j,x in zip(idx,delta))
        results.append((low,high,[float(x).hex() for x in z]))
    lo=max(results,key=lambda t:t[0]);hi=min(results,key=lambda t:t[1])
    if lo[0]>hi[1]:raise ValueError('inconsistent quadratic cap price')
    return dict(lower=decimal(lo[0],-1),upper=decimal(hi[1],1),zLower=lo[2],zUpper=hi[2])


def evaluate(side, endpoint, checkpoint, pressure, physical_error, output):
    ck = json.loads(checkpoint.read_text())
    forward = side == 'north'
    orientation = 1 if forward else -1
    expected = 'south-to-north' if forward else 'north-to-south'
    if (ck['end'] != 3930 or ck['identity']['direction'] != expected
            or ck['identity']['cap'] != INCIDENT[side] or ck['endpointSHA256'] != ENDPOINT[side]
            or file_sha(endpoint) != ENDPOINT[side] or file_sha(pressure) != DATA[side][0]):
        raise ValueError('physical input identity')
    with np.load(endpoint) as data:
        wave, initial = data['terminal'], data['initial']
        if (wave.shape != (ck['K']+1,1,2) or not np.array_equal(data['order'],np.arange(len(wave)))
                or not np.isfinite(wave).all() or np.count_nonzero(initial[:,0,0]) != 1
                or initial[355,0,0] <= 0):
            raise ValueError('incomplete terminal')
        height = list(map(dyad, wave[:,0,0]))
        native = list(map(dyad, wave[:,0,1]))
        scale = dyad(initial[355,0,0])
        start_pressure = dyad(initial[355,0,1])
    with np.load(pressure) as data:
        tip, gram, radius = (data[k] for k in ('pressure','gram','formRadius'))
        all_r, all_f = (data[k] for k in ('allResidual','allWhole'))
        if (tip.shape != (1100,17) or gram.shape != (17,17) or radius.shape != gram.shape
                or all_r.shape != all_f.shape or all_r.shape != (len(data['cuts']),17)
                or not all(np.isfinite(v).all() for v in (tip,gram,radius,all_r,all_f))
                or np.min(radius)<0 or np.min(all_r)<0 or np.min(all_f)<0):
            raise ValueError('incomplete conormal matrix')
        # These are precisely the binary constants used when forming allWhole,
        # before its positive (1+1e-8) enlargement. Both factors equal one
        # at the level required by the unrounded free-trace bound.
        port = dyad(min(800., min(data['extensionChoices'][:,3]))) if forward else dyad(20.98694)

    indices = list(map(int,ROWS))
    chosen = [height[j] for j in indices]
    tent = [tent_weight(j,side) for j in range(len(height))]
    fourier = [weight(j) for j in range(len(height))]
    w, v = ([d[j] for j in indices] for d in (tent,fourier))
    def rest(ds):
        return sum(a*x*x for a,x in zip(ds,height))-sum(ds[j]*height[j]**2 for j in indices)
    et, ft, ht = rest(tent), rest(fourier), rest([1]*len(height))
    rows = []
    for column,m in enumerate(indices):
        p = list(map(dyad,tip[:,column]))
        center = orientation*native[m] + sum(x*y for x,y in zip(p,height))
        box = []
        for k,j in enumerate(indices):
            gm,gr = dyad(gram[k,column]),dyad(radius[k,column])
            low, high = gm-gr, gm+gr
            if m==355:
                l,u = map(F,DATA[side][2][k])
                low,high = max(low,l),min(high,u)
            elif j==355:
                l,u = map(F,DATA[side][2][column])
                low,high = max(low,l),min(high,u)
            if low>high: raise ValueError('inconsistent signed entries')
            box.append((low-p[j], high-p[j]))
        extremes = []
        for sign in (1,-1):
            g = [sign*x for x in chosen]
            best = None
            for t in range(len(all_r)):
                r,f = dyad(all_r[t,column]),dyad(all_f[t,column])
                # allWhole = up((port*r + trace + pmerr)*(1+1e-8)+1e-99).
                # The harmless round allowance also covers binary addition before up.
                z = max(F(0), f-port*r) + (f+1)*F('4e-15')
                analytic, certificate = support(g,v,ft,box,f)
                _, proposal = support(g,w,et,box,r)
                candidates = [[F(0)]*len(g),g,list(map(lambda s:dyad(float.fromhex(s)),
                                                         proposal['weightHex']))]
                if best is None or analytic<best[0]:
                    best = (analytic,t,'H-1/3',certificate['weightHex'])
                for chosen_z in candidates:
                    d = [a-b for a,b in zip(g,chosen_z)]
                    price = sum(q*(u if q>=0 else l) for q,(l,u) in zip(chosen_z,box))
                    price += r*sqrt_up(et+sum(a*x*x for a,x in zip(w,d)))
                    price += z*sqrt_up(ht+sum(x*x for x in d))
                    if price<best[0]:
                        best = (price,t,'physical tent',[float(x).hex() for x in chosen_z])
            extremes.append(best)
        lower,upper = center-extremes[1][0],center+extremes[0][0]
        rows.append(dict(mode=m,lower=decimal(lower,-1),upper=decimal(upper,1),
                         center=[decimal(center,-1),decimal(center,1)],
                         nativePort=decimal(orientation*native[m],1),
                         supports=[dict(price=decimal(b[0],1),cut=b[1],kind=b[2],z=b[3])
                                   for b in extremes]))
    native_pair=sum(a*b for a,b in zip(native,height))
    trial_trace=dict(completeOppositeQuadratic=quadratic_dn(height,tent,gram,radius,rows,native,side),
                     nativePressurePair=[decimal(native_pair,-1),decimal(native_pair,1)],
                     squaredHeightL2=decimal(sum(q*q for q in height),1),
                     squaredTentEnergy=decimal(sum(q*q*k for q,k in zip(height,tent)),1))
    qcap=trial_trace['completeOppositeQuadratic']
    launch_diagonal=(F('218.73695461'),F('218.73765663')) if forward else (F('58.29794785'),F('58.30012787'))
    physical=json.loads(physical_error.read_text())['correctedTrueSources']['sn' if forward else 'ns']
    self_bound=dyad(physical['weakSelfUpper'])
    if not self_bound>0:raise ValueError('missing complete weak self action')
    kin=orientation*(native_pair-scale*start_pressure)
    trial_trace['specifiedGalerkinDiagonal']=[
        decimal(kin+scale**2*launch_diagonal[0]+F(qcap['lower'])-self_bound,-1),
        decimal(kin+scale**2*launch_diagonal[1]+F(qcap['upper'])+self_bound,1)]
    result=dict(quadraticTrace=trial_trace,end=side,direction=expected,K=ck['K'],incidentScale=decimal(scale,1),
                trialEndpoint=ENDPOINT[side],incidentCap=INCIDENT[side],oppositeCap=DATA[side][0],
                scope='seventeen complete polar DtN tests on the literal terminal of the physical trial',
                signs=[v['mode'] for v in rows if F(v['lower'])*F(v['upper'])>0],
                rows=rows)
    output.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('PHYSICAL_TRACE_MATRIX',side,json.dumps([{k:v[k] for k in ('mode','lower','upper')}
                                                    for v in rows]),flush=True)


def assemble(folder):
    low,high=F('2.6802109e-6'),F('6.9692250e-6')
    cells=[]
    for side in ('north','south'):
        data=json.loads((folder/(side+'.json')).read_text())
        if data['trialEndpoint']!=ENDPOINT[side]:raise ValueError('different trial subspace')
        cells.append(list(map(F,data['quadraticTrace']['specifiedGalerkinDiagonal'])))
    products=[a*b for a in cells[0] for b in cells[1]]
    lo,hi=min(products)-high**2,max(products)-low**2
    inertia=None
    if hi<0:inertia=[1,1]
    elif lo>0 and (cells[0][0]>0 or cells[1][0]>0):inertia=[2,0]
    elif lo>0 and (cells[0][1]<0 or cells[1][1]<0):inertia=[0,2]
    result=dict(FF=[str(x) for x in cells[0]],RR=[str(x) for x in cells[1]],
                FR=[str(low),str(high)],det=[decimal(lo,-1),decimal(hi,1)],positiveNegative=inertia)
    (folder/'galerkin.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('TRUE_FULL_GALERKIN_SUBSPACE',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='assemble':
        assemble(Path(sys.argv[2]))
        sys.exit(0)
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('side',choices=tuple(ENDPOINT))
    for k in ('endpoint','checkpoint','pressure','physical_error','output'):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    evaluate(a.side,a.endpoint,a.checkpoint,a.pressure,a.physical_error,a.output)
