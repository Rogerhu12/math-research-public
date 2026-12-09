"""Assemble the two original scalar rows including both complete positive wings."""
import argparse
import math
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r623_endpoint_measurements import decimal, dyad, file_sha, sqrt_up
from r623_negative_material_loads import MASS, MESH_SHA, UP, TINY, original_shapes
from r623_adaptive_terminal_matrix import DATA


TURN=((4.67141821484552,4.67141821484573),(6.23092033107630,6.23092033107966))
M=355


def antiderivative_complement(t,a,b):
    # Riesz norm of value at t on a zero-node cell whose radial derivative
    # is orthogonal to P0,...,P5, for unit L2 norm of that derivative.
    w=b-a;x=2*(t-a)/w-1
    p=[F(1),x]
    for j in range(1,6):p.append(((2*j+1)*x*p[-1]-j*p[-2])/(j+1))
    val=(t-a)*(b-t)/w-sum(w*(p[k+1]-p[k-1])**2/(4*(2*k+1)) for k in range(1,6))
    if val<0:raise ValueError('negative radial complement')
    return float(sqrt_up(val))*UP+TINY


def signed_endpoint(side,direction,tab,recorded,record,profile):
    # NATIVE physical +tau for both traversals. Every returned center already
    # includes +p_N or -p_S, at the respective recorded inner endpoint.
    remote=(side=='north')==(direction=='sn')
    p,weight=tab['port355' if remote else 'incidentPort355'],tab['residualWeight']
    if p.shape!=(M,) or weight.shape!=(M,) or np.min(weight)<=0:raise ValueError('bad head')
    roots=TURN[side=='north']
    t=roots[side=='south'];delta=UP*(roots[1]-roots[0])+TINY
    lam=np.sqrt(1+9*np.arange(M,dtype=float)**2)
    # The entire root bracket is at least four time units from both material
    # boundaries, so the Neumann H1 value kernel is < .501/lambda.
    green=.501/lam
    if min(roots[0]-profile[0],profile[-1]-roots[1])<=4 or profile[-1]-profile[0]<8:
        raise ValueError('material domain too short for the stated trace bound')
    alpha=tab['radius355' if remote else 'incidentRadius355'].item()
    trace_cost=UP*alpha*math.sqrt(np.max(weight*green))+TINY
    if remote:
        old=np.array([[float(lo),float(hi)] for lo,hi in
                     [(r['lower'],r['upper']) for r in record['rows347to354']]])
        center=old.mean(axis=1)
        eps=(old[:,1]-old[:,0])/2+3e-15*np.max(abs(old),axis=1)+TINY
        othercost=UP*(float(tab['radius347'])*math.sqrt(np.max(weight[:347]*green[:347]))+
                      np.linalg.norm(eps*np.sqrt(green[347:])))+TINY
        if othercost<trace_cost:
            p=np.r_[tab['port347'],center];trace_cost=othercost
    sig=1 if side=='north' else -1
    # Revised full wing alone at the true root, excluding native p, has
    # this center. Its model error has already been paid at the true root.
    native=recorded[:M,1]
    cshift=UP*math.sqrt(delta)*np.linalg.norm(p-sig*native)+TINY
    e=np.searchsorted(profile,t,side='right')-1
    if any(np.searchsorted(profile,u,side='right')-1!=e for u in roots):
        raise ValueError('root enclosure crosses node')
    a,b=map(dyad,profile[e:e+2]);tf=dyad(t);x=float(2*(tf-a)/(b-a)-1)
    phi,_=original_shapes([x],float(b-a))
    weak=phi[0,:,None]*(np.sqrt(MASS)*p)[None,:]
    error=UP*(4e-13*np.linalg.norm(p))+TINY
    zero=UP*antiderivative_complement(tf,a,b)*np.linalg.norm(p)+TINY
    return e,p,weak,error,trace_cost,cshift,zero



def cut_mean_bound(side, direction, height, native, pressure, reads):
    """Estimate the outer material mean using compact physical witnesses."""
    import r623_adaptive_terminal_matrix as terminal
    from r623_endpoint_measurements import DATA, ROWS
    from r623_broadband_low_turn_loads import form_limits, interval_times
    if file_sha(pressure)!=DATA[side][0]:
        raise ValueError('changed positive witnesses')
    j=tuple(map(int,ROWS))
    remote=(side=='north')==(direction=='sn')
    trace_constant=F('486367.292887') if side=='north' else F('12294.740176')
    with np.load(pressure) as source:
        residual=list(map(dyad,np.min(source['allResidual'],axis=0)))
        G=source['gram']
        radii=source['formRadius']
    h=list(map(dyad,height))
    if not remote:
        if h[355]<=0 or sum(v!=0 for v in h)!=1:raise ValueError('wrong incident trace')
        return h[355]*residual[8]*sqrt_up(trace_constant)
    read=json.loads(reads.read_text())
    if read['end']!=side or read['trialEndpoint']!=terminal.ENDPOINT[side]:
        raise ValueError('wrong measured positive form')
    sign=1 if side=='north' else -1
    ab=F(read['quadraticTrace']['completeOppositeQuadratic']['lower'])
    crosses=[(F(row['lower'])-sign*dyad(native[i]),F(row['upper'])-sign*dyad(native[i]))
             for i,row in zip(j,read['rows'])]
    L,U,_=form_limits(side,len(h))
    h2=sum(x*x*u for x,u in zip(h,U))
    lowh=sum(x*x*u for x,u in zip(h,L))
    d=np.array([float(U[i]) for i in j])
    hc=np.array([float(h[i]) for i in j])
    ref=np.array([float((l+r)/2) for l,r in crosses])
    opt=np.linalg.lstsq(np.diag(d)-(G+G.T)/2,d*hc-ref,rcond=1e-10)[0]
    candidates=[list(map(dyad,v)) for v in (np.zeros(17),hc,opt) if np.isfinite(v).all()]
    winner=None
    for z in candidates:
        upper=h2+sum(((h[i]-v)**2-h[i]**2)*U[i] for i,v in zip(j,z))
        lower=ab+sum(interval_times(-2*v,ci)[0] for v,ci in zip(z,crosses))
        lower+=sum(zi*zj*dyad(G[i,k])-abs(zi*zj)*dyad(radii[i,k])
                   for i,zi in enumerate(z) for k,zj in enumerate(z))
        lower=max(lower,lowh+sum(((h[i]-v)**2-h[i]**2)*L[i] for i,v in zip(j,z)))
        if upper<lower:raise ArithmeticError('inconsistent residual energy gap')
        fee=sum(abs(v)*r for v,r in zip(z,residual))+sqrt_up(upper-lower)
        if winner is None or fee<winner:winner=fee
    return winner*sqrt_up(trace_constant)


def affine_tests(data,wing,indices):
    """The original material P1 tests vanish at the marked latitude."""
    nodes=data['nodes'];mark=dyad(nodes[2032])
    report={}
    if mark!=F(5905219476436551,1125899906842624):raise ValueError('changed amplitude mark')
    for i,direction in enumerate(('sn','ns')):
        f=wing/(('north' if direction=='sn' else 'south')+'-broadband-ports.json')
        coeff=json.loads(f.read_text())
        north=direction=='sn'; endpoint=dyad(TURN[1][0] if north else TURN[0][1])
        step=1/abs(endpoint-mark);delta=dyad(TURN[north][1])-dyad(TURN[north][0])
        factor=1+delta*step
        G,R=(F('.000217392'),F('.001347848')) if north else (F('.000118862'),F('.000706306'))
        result={}
        for record in coeff['rows347to354']:
            m=int(record['mode'])
            if m not in indices:continue
            # The affine test increases into the northern exterior (or into
            # the south exterior for reverse launch). Native pressure is at
            # the recorded end. A true-root shift multiplies ONLY the cap
            # part; separately bound its native-pressure correction.
            lo,hi=F(record['lower']),F(record['upper'])
            pr=dyad(data[direction+('_n' if north else '_s')][m,1])
            transfer=step*20*G/(3*m)+factor*R+abs(pr)*delta*step
            lo=min(lo,lo*factor)-transfer
            hi=max(hi,hi*factor)+transfer
            result[str(m)]=[decimal(lo,-1),decimal(hi,1)]
        report[direction]=result
    return report

def potential_integral(direction,bank,gauss,previous):
    """An L1-time bound on the entire value coefficient times the literal height."""
    from r623_actual_body_transfer import FIELD_SHA, compression, overlap
    from r623_negative_material_loads import checked_packets
    if file_sha(gauss)!=FIELD_SHA:raise ValueError('different actual physical Gauss tape')
    with np.load(gauss) as f:
        l,r=f['left'],f['right']
        raw=f['terms'][0].sum(axis=1)*UP+1.885e-9*UP
        shell=f['physicalSupport']
    if len(l)!=12877 or np.any(r[:-1]!=l[1:]) or np.any(raw<=0):
        raise ValueError('missing Gauss coefficient')
    # R607 explicit rotation faces, real geometry, relative to R497.
    # On the extra 2.2e-11 shoulders use an independent bound: both exact
    # W factors are >=.568, which directly bounds their inverse cubes.
    interior=(l>=4.671418214845624+2.2e-11)&(r<=6.230920331077979-2.2e-11)
    J=.568**-1.5
    dJ=np.where(interior,1.5*2.343e-8*.568**-2.5,2*J)*UP
    dw2K=2501.*1.726**2*8.449e-13+1.699863e-7*shell
    V=UP*(2*(1.726**2*9.584*dJ+dw2K*J)+3*1.726**2*J/.568*raw)+TINY
    old=checked_packets(previous,{'sn':'south-to-north','ns':'north-to-south'}[direction],False)
    total=0.;jlast=-1;count=0
    for _,p in old:
        with np.load(p) as f:
            for row in f['rows']:
                native=int(row[0])
                if native!=jlast:
                    be=compression(bank.rows[native][0])[0][3];jlast=native
                ix,dt=overlap(l,r,row[1],row[2])
                total+=8*row[11]*(dt@(V[ix]+be))
                count+=1
    if count!={'sn':13291,'ns':18334}[direction]:raise ValueError('unverified height moments')
    return UP*total+TINY


def volume_prices(direction,data,i,integral):
    # An arbitrary material test has norm in the full radial H1 space. Its
    # point trace on the two interior root cells has square <=.501/lambda_j.
    # The same estimate holds across the negative band, which has distance
    # greater than four to each material edge. The cutoff only affects the
    # angular derivative of the test on the very short root pads.
    integral=min(integral,{'sn':.001347848,'ns':.000706306}[direction])
    square=data['physicalCoefficientSquares'][:,:,i].sum(axis=0)
    flux=math.sqrt(square[0]+square[1])
    value=min(math.sqrt(square[2]),math.sqrt(.501)*integral)
    pad=data['rootPadSquares'][:,:,i]
    nodes=data['nodes']; lammax=math.sqrt(1+9*(M-1)**2)
    time=np.zeros(len(pad))
    for lo,hi in TURN:
        cell=np.searchsorted(nodes,lo,side='right')-1
        if cell!=np.searchsorted(nodes,hi,side='right')-1:raise ValueError('inconsistent root pad')
        if min(lo-nodes[0],nodes[-1]-hi)<=4:raise ValueError('interior point trace changed')
        time[cell]=UP*(hi-lo+5e-15)
    radial=math.sqrt(pad[:,0].sum())
    angular=np.sqrt(.501*lammax*time*pad[:,1]).sum()
    val=np.sqrt(.501*time*pad[:,2]).sum()
    return UP*(flux+value+radial+angular+val)+TINY

def run(negative,wing,pressure,measurements,models,gauss,previous,out):
    from r623_adaptive_cap_wave import BANK_SHA
    from r607_south_physical_dtn import CollarBank
    bank=CollarBank(models,TURN[0][1],TURN[1][0])
    if set(bank.files.values())!=set(BANK_SHA) or len(bank.rows)!=3930:raise ValueError('wrong signed mother')
    with np.load(negative) as d:
        y={k:d[k] for k in d.files}
    base=y['negativeResidual'];nodes=y['nodes']
    if file_sha(negative)!='9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276':
        raise ValueError('changed signed volume')
    if base.shape!=(4119,7,M,2) or len(nodes)!=4120:raise ValueError('incomplete original weak space')
    report={'affineMaterialTests':affine_tests(y,wing,range(347,355))}; body=base.copy();step=np.diff(nodes);traces={}
    for i,direction in enumerate(('sn','ns')):
        integral=potential_integral(direction,bank,gauss,previous)
        h1coef=volume_prices(direction,y,i,integral)
        per_elem=(np.sqrt(y['referenceDensitySquares'][:,0,i])+
                  step*np.sqrt(y['referenceDensitySquares'][:,1,i]))
        rnd=y['coefficientMomentRadius'][:,:,i].copy()
        trace=0.;shift=0.;signed=0.;means={}
        for side in ('south','north'):
            key=side[0]
            f=wing/(side+'-broadband-ports.npz')
            rec=json.loads(f.with_suffix('.json').read_text())
            if file_sha(f)!=rec['output']:raise ValueError('changed full head certificate')
            with np.load(f) as t:
                e,p,m,error,c1,c2,z=signed_endpoint(side,direction,t,y[direction+'_'+key],rec,nodes)
            body[e,:,:,i]+=m
            rnd[e]+=error+3e-15*(np.max(abs(m),axis=1)+np.max(abs(base[e,:,:,i]),axis=1))
            per_elem[e]+=z
            trace+=c1;shift+=c2
            lam=np.sqrt(1+9*np.arange(M,dtype=float)**2)
            signed+=UP*np.linalg.norm(np.sqrt(.501/lam)*p)+TINY
            traces[direction+'_'+key]=p
            mat=next(z for z in pressure.rglob('*.npz') if file_sha(z)==DATA[side][0])
            endpoint=y[direction+'_'+key]
            means[side]=cut_mean_bound(side,direction,endpoint[:,0],endpoint[:,1],mat,measurements/(side+'.json'))
        # Bound numerical P6 moments on the derivative-orthogonal interpolant.
        # On the material endpoints the squared Neumann value norm is at most
        # 1.001/lambda: coth(lambda*L)<1.001 for the measured length L>8.
        value_factor=math.sqrt(float(np.sum(1.001/(lam*MASS))))*UP
        edge=UP*value_factor*float(rnd[:,:2].sum())+TINY
        bub=UP*np.sqrt(np.sum(1/MASS))*np.linalg.norm(
                .5*np.sqrt(step)*np.sum(rnd[:,2:]*np.sqrt(np.arange(3,12,2)),axis=1))+TINY
        zcost=UP*np.linalg.norm(per_elem)+TINY
        model=UP*np.sqrt(y['referenceDensitySquares'][:,:,i].sum())+TINY
        total=UP*(edge+bub+trace+shift+h1coef+zcost)+TINY
        report[direction]=dict(scalarModelErrorH1Dual=float(total),zeroP6Radial=float(zcost),
                  valueIntegral=float(integral),trueModelAndPads=float(h1coef),trueRootRange=float(shift),conormalModels=float(trace),
                  numericalRows=float(edge+bub),outerMeanGauge=decimal(sum(means.values()),1),
                  outerMeanBySide={k:decimal(v,1) for k,v in means.items()},signedPortsSchurFreeUpper=float(signed),
                  trueCompleteScalarRowUpper=float(UP*(model+signed+trace+shift+h1coef)+TINY))
    out.mkdir(exist_ok=True,parents=True)
    f=out/'two-full-scalar-material-columns.npz'
    np.savez_compressed(f,nodes=nodes,body=body,cut=np.zeros((2,M,2)),**traces)
    report['scope']='Complete signed scalar rows versus original P355 field; the complete mean gauge has the reported symmetric bound. Eta, kappa, xi, amplitude and phase are separate.'
    report['output']=file_sha(f)
    (out/'two-full-scalar-material-columns.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('COMPLETE_TWO_SCALAR_MATERIAL_LOADS',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for s in ('negative','wing','pressure','measurements','models','gauss','previous','out'):p.add_argument(s,type=Path)
    a=p.parse_args();run(**vars(a))
