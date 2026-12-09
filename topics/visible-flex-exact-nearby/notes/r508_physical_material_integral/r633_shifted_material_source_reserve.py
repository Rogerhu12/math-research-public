"""Reprice the same higher-shift terminal at the two ends of its common witness error."""
from fractions import Fraction as F

R = F('2.1e-6')
E13 = (F('5.60167e-7') + F('1.601156e-8')) / 35 + F('1e-16')
C = F('1e-8')
G = [[F('64.62291186114655')+F('4e-9'), -F('5.585914324582497')],
     [-F('5.585914324582497'), F('61.39305524950136')+F('4e-9')]]

def price_ports(beta):
    rows = []
    for w_eta, w_k, z_eta, z_k, old in (
            ('.001839096','1.463023e-7','.00004815194','2.353897e-11','1e-9'),
            ('.002062864','1.442909e-7','.00004815199','2.353897e-11','1e-7')):
        w = F(w_eta)+F('1.6e-7')**2*(1/F('3e-10')-1/F(old))
        charges = [4*(1+beta)*wi + 18*(1+F('.065'))*zi/F('.0998') + F('1e-8')
                   for wi,zi in ((w,F(z_eta)),(F(w_k),F(z_k)))]
        if charges[0] >= F('.025') or charges[1] >= F('.000002'):
            raise ArithmeticError('physical port budget')
        rows.append([str(x) for x in charges])
    return rows

def isolate_witness(a):
    """Eliminate the fixed block, keeping the two actual witness coordinates last."""
    if len(a) not in (6,8): raise ValueError('unexpected terminal order')
    active = list(range(4)) + ([6,7] if len(a)==8 else [])
    order = active+[4,5]
    b = [[a[i][j] for j in order] for i in order]
    negative = 0
    for col in range(len(active)):
        pivot = b[col][col]
        if not pivot: raise ArithmeticError('zero rational pivot')
        negative += int(pivot<0)
        for i in range(col+1,len(b)):
            for j in range(col+1,len(b)):
                b[i][j] -= b[i][col]*b[col][j]/pivot
    return negative, b[-2][-2],b[-2][-1],b[-1][-1]

def witness_gate(data, alpha, projected, beta=F(1,8), strength=C, negative=False):
    a = [[F(t) for t in row] for row in data['commonTerminal']]
    if alpha is not None:
        paid=price_ports(F('.82'))
        for k,old in enumerate((F('.025'),F('.000002'))):
            a[k][k] += 2*old - sum(F(row[k]) for row in paid)
    rank_debit=0 if alpha is None else alpha*R/35
    for j in (4,5): a[j][j] += E13-F('1e-16')-rank_debit
    if projected:
        delta=F(1,1024)
        if negative:
            gain=strength*(1+beta)*(1+delta)/2
            for i in range(2):
                for j in range(2):
                    # G is the upper Gram. Subtract twice the common 4e-9 radius
                    # from its diagonal for the lower Gram of a negative square.
                    mat=G[i][j]-(F('8e-9') if i==j else 0)
                    a[i+6][j+6]+=mat/(4096**2*gain)
        else:
            gain = strength*(1-beta)*(1-delta)/2
            for i in range(2):
                for j in range(2):
                    a[i+6][j+6] -= G[i][j]/(4096**2*gain)
    else:
        a = [row[:6] for row in a[:6]]
    neg,u,v,w = isolate_witness(a)
    # Only the signed off-diagonal varies. Its exact determinant is concave.
    eps = [-E13,E13,max(-E13,min(E13,-v))]
    det = [u*w-(v+e)**2 for e in eps]
    if min(det)>0 and u:
        neg += 2*int(u<0)
    elif max(det)<0:
        neg += 1
    else:
        return dict(certified=False,determinants=[str(x) for x in det])
    nl = int(data['result']['physicalLowerInertia'])
    count = 8773825+nl-50585+neg-(4 if projected and not negative else 2)
    return dict(certified=count==8773827, negative=count,
                diagonalWitness=[str(u),str(w)], determinants=[str(x) for x in det])

def source_gate(data,alpha,rho):
    from math import sqrt
    beta_f=F('.82')
    price_ports(beta_f)
    r=data['result']
    room=[F(v)-F('.49')*rho for v in r['lowerRooms']]
    ordinary=witness_gate(data,alpha,False)
    restricted=witness_gate(data,alpha,True)
    full=min(room)>C+F('2.253431e-10')+F('1e-14') and ordinary['certified']
    projected=all(x>F(y) for x,y in zip(room,r['required'])) and restricted['certified']
    valid=(full or projected) and F(r['radialCoercivity'])>F('.0998')
    scale=min(alpha, (1+1/F('.90'))/(1+1/beta_f))
    return dict(ordinary=ordinary,restricted=restricted,valid=valid,
                physicalPorts=price_ports(beta_f),fullWeightFraction=str(scale),
                negativeRayScaleDiagnostic=(1/sqrt(float(scale)) if scale>0 else None))

def soft_state_gate(data,alpha,nu,beta):
    """Charge a true negative shift on the field-state projection, with the full original source."""
    if not 0<nu or not 0<beta:raise ValueError('projection parameters')
    z=data['result'];rho=F('4.79154174e-10');delta=F(1,1024)
    extra=nu*(1+beta)*(1+1/delta)
    left=C+F('2.253431e-10')+F('1e-14')+extra*F(z['cappedRieszRadiusSquared'])/57
    right=C+F('2.253431e-10')+F('1e-14')+nu*(1+1/beta)/2
    room=[F(x)-F('.49')*rho for x in z['lowerRooms']]
    zero=F('8.473978e-16')
    orig_extra=C*(1-F(1,8))*(1/delta-1)
    # Recover the original exact 1+(1+1062^2)*(hmax/11)^2 from its rational certificate.
    j2=(F('.09989084022195')-F(z['radialCoercivity'])-orig_extra*zero)/(2*max(map(F,z['required'])))
    coerc=F('.09989084022195')-2*max(left,right)*j2-extra*zero
    if left>=room[0] or right>=room[1] or coerc<=F('.0998'): return dict(certified=False)
    measure=witness_gate(data,alpha,True,beta=beta,strength=nu,negative=True)
    return dict(leftRoom=str(room[0]-left),rightRoom=str(room[1]-right),
                radialCoercivity=str(coerc),**measure)

def main(archive, output):
    import hashlib, json, math
    from pathlib import Path
    import zipfile
    baseline_zip = 'acc25c83aa1295d8abd28f4cbe45c66a3edbf0ffc457bf2eb686d3ea2dbb9532'
    with open(archive,'rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=baseline_zip:
            raise ValueError('different original shifted terminal')
    with zipfile.ZipFile(archive) as z:
        items=[n for n in z.namelist() if n.rsplit('/',1)[-1]=='new-directed-material-shift.json']
        if len(items)!=1: raise ValueError('missing shifted rational matrix')
        raw=z.read(items[0]);p=json.loads(raw)
    r=p['result']
    if (r['unprojectedComparisonNegative'],r['rankTwoComparisonNegative'],r['physicalLowerInertia'])!=(8773827,8773827,50588):
        raise ValueError('different meridian inertia')
    if set(r['sourceReserves'])!={'239577087/500000000000000000','243/1000000000000'} or not all(v['commonSourceReserveProven'] for v in r['sourceReserves'].values()):
        raise ValueError('original common source check')
    rows=[]
    for alpha in map(F,('1','.975','.96','.952','.95','.9','.8','.75','.65','.5','.25','0')):
        rho=F('4.79154174e-10')
        gate=source_gate(p,alpha,rho)
        # Only the unprojected check is used for a whole-space source bound.
        rooms=[F(x)-F('.49')*rho for x in r['lowerRooms']]
        full=gate['ordinary']['certified'] and min(rooms)>C+F('2.253431e-10')+F('1e-14') and F(r['radialCoercivity'])>F('.0998')
        ratio=F(gate['fullWeightFraction'])
        record=dict(alpha=str(alpha),physicalPorts=gate['physicalPorts'],matrix=gate['ordinary'],
                    rankTwoMatrix=gate['restricted'],fullCertified=full,
                    retainedWeightFraction=str(ratio),radialCoercivity=r['radialCoercivity'])
        if full and ratio:
            # sigma_old is the complete negative-ray source, including its original zero-end terms.
            # Z already obeys the beta_Z=.065 coefficient. Keep a separate ordinary charge for the two gauges.
            import math
            k=math.sqrt(1/float(ratio))*(1+1e-13)
            e,g,l=[float(x)*k*(1+1e-13) for x in ('5.587302e-14','2.983159e-6','146.999206')]
            c=float(C); xi=1.503783e-9
            tr=1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815
            resp=4.395e-17+xi*(tr+.0036)+(e+xi*g)/math.sqrt(c)+(2.241e-20+xi*3.074358e-18)/c
            norm_g=(tr+g/math.sqrt(c)+3.074358e-18/c)*(1+1e-12)
            norm_l=(6.754583+.029194208*532.702421+l/math.sqrt(c)+1.012397e-7/c)*(1+1e-12)
            # The Schur margin remains that of the full negative-ray original phase calculation.
            S=.00547921447066
            mat=[[1/c+norm_g*norm_l/S,norm_g/S],[norm_l/S,1/S]]
            record.update(rootTransfer=k,sigmaSource=e,sigmaPulse=g,sigmaAdjoint=l,
                          unborderedPulse=norm_g,unborderedPhaseRow=norm_l,
                          completePhaseMatrixUpper=[[x*(1+1e-12) for x in v] for v in mat],
                          phaseBorderedSource=(1+1e-12)*resp,
                          phaseBorderedInverse=(1+1e-12)*math.hypot(*[x for v in mat for x in v]))
        rows.append(record)
    soft=[]
    base=dict(alpha=None,fullCertified=True,retainedWeightFraction='1',sigmaSource=6.559012e-14,sigmaPulse=3.479143e-6)
    for ax in [base]+rows:
        if not ax['fullCertified'] or not F(ax['retainedWeightFraction']): continue
        alpha=None if ax['alpha'] is None else F(ax['alpha']);best=None
        for nu in map(F,('7e-8','6e-8','5e-8','4e-8','3e-8','2e-8','1e-8','5e-9','1e-9')):
            for beta in map(F,('.25','.5','1','2','4','8','16')):
                ans=soft_state_gate(p,alpha,nu,beta)
                if not ans['certified']: continue
                xi=1.503783e-9;c=float(C);tr=1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815
                h=4.395e-17+xi*(tr+.0036)+(ax['sigmaSource']+xi*ax['sigmaPulse']+(2.241e-20+xi*3.074358e-18)/math.sqrt(c))/math.sqrt(c+float(nu))
                best=dict(alpha=str(alpha),nu=str(nu),beta=str(beta),projectedHeldState=h*(1+1e-12),**ans)
                break
            if best:break
        soft.append(best or dict(alpha=str(alpha),certified=False))
    out=dict(terminalArchive=baseline_zip,terminalMember=hashlib.sha256(raw).hexdigest(),softState=soft,
             actualInputFractions=r['sourceReserves'],tests=rows)
    Path(output).mkdir(parents=True,exist_ok=True)
    target=Path(output)/'stronger-physical-source-in-the-original-shift.json'
    target.write_text(json.dumps(out,sort_keys=True,indent=1)+'\n')
    print('PHYSICALLY_WEIGHTED_COMPLETE_SHIFT',json.dumps([{k:v for k,v in row.items() if k in
          ('alpha','fullCertified','phaseBorderedSource','phaseBorderedInverse','unborderedPulse','unborderedPhaseRow')}
          for row in rows],sort_keys=True),flush=True)
    print('ORIGINAL_TWO_RIESZ_STATE_SHIFTS',json.dumps([{k:v for k,v in a.items() if k in ('alpha','nu','beta','projectedHeldState','certified','negative')} for a in soft],sort_keys=True),flush=True)
    print('SOURCE_RESERVE_MEMBER_SHA256',hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    import sys
    main(*sys.argv[1:])
