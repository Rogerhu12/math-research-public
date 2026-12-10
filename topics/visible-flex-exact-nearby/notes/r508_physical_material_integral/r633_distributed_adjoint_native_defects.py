"""Compare each distributed-adjoint candidate with the true four-component material operator."""
import argparse
import ctypes
import json
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import MASS, MODE, WEIGHTS, cell, gauss, momnorm, only
from r633_new_meridian_native_actions import FULL, full_rates
from r633_distributed_adjoint_material_responses import NAMES, ORIENTATION, PROPOSAL
from r633_weighted_material_riesz_residual import exact_riesz, shape_matrices, global_nodes, lower_node_cost
from r623_positive_native_material_source_prices import cutoff_trace
from r633_closed_scalar_response_posterior import AFILES, EXTRA
from r633_global_material_observation_certificate import inverse

D=np.longdouble
UP=D('1.000008')
TINY=D('1e-120')
N=355


def packet(root,out,side,part,groups,library):
    if np.finfo(D).nmant<63: raise ArithmeticError('80-bit accumulation required')
    meta=json.loads(only(root/'traces','part.json').read_text())
    info=json.loads(only(root/'traces','adjoint-actions.json').read_text())
    if (meta['side']!=side or meta['names']!=NAMES or meta['kind']!=ORIENTATION or
            info['proposal']!=PROPOSAL):raise ValueError('different adjoints')
    data={}
    for f,folder in [('nodes.npy','traces'),('values.npy','traces'),('parameters.npy','traces'),('interiors.npy','bubbles')]:
        data[f]=np.load(only(root/folder,f,meta['files'][f]),mmap_mode='r')
    start,stop=meta['first'],meta['end']
    with np.load(only(root/'weights','installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        nodes=f['nodes']
    if not np.array_equal(nodes[start:stop+1], data['nodes.npy']):raise ValueError('changed nodes')
    first=start+(stop-start)*part//groups
    end=start+(stop-start)*(part+1)//groups
    rates=full_rates(only(root/'geo','full-material-coefficient-budgets.json.gz',FULL),nodes)
    # The Gauss time ledger encloses a difference on some of its pieces.
    # The R497 background is retained in both zero-order and typed angular entries.
    rates[:,2]+=D('2.09')/D('.242')*D('1.886e-9')
    rates[:,3]+=3*D('1.726')**2*D('2.09')/D('.612')*D('1.886e-9')
    si=int(side=='north')
    with np.load(only(root/'controls',side+'-two-active-native-rows.npz',AFILES[si]),allow_pickle=False) as f:
        if (int(f['first']),int(f['end']))!=(start,stop) or not np.array_equal(f['nodes'],nodes):
            raise ValueError('different physical parameter grid')
        controlRows=f['rows'][first-start:end-start]
        controlErrors=(np.sqrt(f['activeMaterialSquared'][first-start:end-start].astype(D))+
                       np.sqrt(f['activeArithmeticSquared'][first-start:end-start].astype(D)))
    if controlRows.shape!=(end-first,7,N,2) or controlErrors.shape!=(end-first,2,2):
        raise ValueError('incomplete two physical parameter columns')
    activeCenter=np.zeros((2,4),dtype=D);activeRadius=np.zeros_like(activeCenter)
    bank=CollarBank(root/'model',float(nodes[first]),float(nodes[end]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different native bank')
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),2048)
    gw=gauss()
    cache={'j':-1}
    size=end-first
    rows=np.empty((size,7,355,4));scale=np.empty((size,7,4))
    energy=np.empty((size,3,4));native=np.empty_like(energy);geom=np.empty_like(energy);zero=np.empty((size,4))
    trace=np.zeros((2,4))
    for ix,e in enumerate(range(first,end)):
        k=e-start
        raw=np.concatenate((data['values.npy'][k:k+2],data['interiors.npy'][k])).astype(D)
        v=raw.transpose(0,2,1)
        rr,er,dd,zz,en,bc,_,_=cell(e,Q(nodes[e]),Q(nodes[e+1]),v,abs(v),bank,fft,gw,None,cache)
        if e in (0,4118):
            ep=int(e==4118)
            cap=D((.225620999,.143429934)[ep])*MODE*MASS*v[ep]
            rr[ep]+=cap
            er[ep]+=np.asarray(D('5e-15')*(momnorm(cap)+momnorm(rr[ep]))+TINY,dtype=float)
            trace[ep]=np.sqrt(np.sum(v[ep]**2*(MASS*np.sqrt(1+MODE**2))[None,:],axis=1))*UP+TINY
        rows[ix]=rr.transpose(0,2,1)
        scale[ix]=er+np.asarray(D('1e-15')*momnorm(rr)+TINY,dtype=float)
        dr,ds,dg,dv=rates[e]
        h,t,a=np.sqrt(en.astype(D))
        dg0=np.stack((dr*t+ds*a,ds*t+dg*a,dv*h))+np.sqrt(bc.astype(D))
        # Scalar entries of B_A times the two physical parameter coordinates.
        # The gauge maps themselves have no explicit metric or curvature entry.
        cn=controlRows[ix].astype(D)
        activeCenter+=np.einsum('sja,sjb->ab',cn,raw)
        activeRadius+=D('5e-12')*np.einsum('sja,sjb->ab',abs(cn),abs(raw))
        activeRadius+=controlErrors[ix].T@np.stack((t,h))
        energy[ix]=en[[1,2,0]]
        geom[ix]=np.asarray(dg0*UP+TINY,dtype=float)
        native[ix]=np.asarray(np.sqrt(dd.astype(D))*UP+TINY,dtype=float)
        zero[ix]=np.asarray(np.sqrt(zz[0].astype(D))*UP+TINY,dtype=float)
    activeRadius[0]+=D('.000034432437')*trace[1]
    if not all(np.all(np.isfinite(v)) for v in
               (rows,scale,energy,native,geom,zero,trace,activeCenter,activeRadius)):
        raise ValueError('nonfinite action')
    out.mkdir(exist_ok=True,parents=True)
    p=out/f'four-adjoint-actions-{first}-{end}.npz'
    np.savez_compressed(p,first=first,end=end,identity=PROPOSAL,names=NAMES,
                        rows=rows,arithmetic=scale,native=native,trueDifference=geom,zeroNative=zero,
                        energy=energy,trace=trace,active=data['parameters.npy'],parameterCenter=activeCenter.astype(float),
                        parameterRadius=np.asarray(UP*(activeRadius+D('1e-14')*abs(activeCenter))+TINY,dtype=float))
    rules=[json.loads(x) for f in sorted((root/'rules').glob('*.jsonl')) for x in f.read_text().splitlines()]
    if not rules:raise ValueError('missing actual pull')
    rec=dict(first=first,end=end,data=digest(p),field=meta['files'],physical=FULL,controls=AFILES[si],rules=rules)
    p.with_suffix('.json').write_text(json.dumps(rec,sort_keys=True)+'\n')
    print('FOUR_ADJOINT_ACTIONS',json.dumps(rec,sort_keys=True),flush=True)

def posterior(root,out):
    from r633_distributed_adjoint_material_responses import Loads
    with np.load(only(root/'weights','installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        nodes=f['nodes'];principal=f['principal'].astype(D)
    h=np.diff(nodes.astype(D))
    mu=D('4.79154174e-10')
    old=(principal/34+mu)*(1-D('3e-12'))
    with np.load(only(root/'extra','extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different surplus grid')
        key='%g:%g:%d:%g:%g'%(float(mu),2.1e-6,9,.90,.065)
        surplus=f['extra'][f['key'].tolist().index(key)].astype(D)
    if surplus.shape!=(4119,2) or np.min(surplus)<0:raise ValueError('invalid derivative surplus')
    w=principal/(2*(1+1/D('.90')))+mu
    w[:,:2]+=surplus/4
    w*=D('.999999')
    if np.any(w<old):raise ValueError('old material reserve not dominated by the specified covariance')
    loads=Loads(only(root/'loads','manifest.json').parent,nodes)
    n=len(h)
    store=out/'ordinary-native-rows.npy'
    out.mkdir(exist_ok=True,parents=True)
    raw=np.lib.format.open_memmap(store,'w+','<f8',(n,7,N,4))
    sr=np.zeros((n,7,4),dtype=D);geo=np.empty((n,3,4),dtype=D)
    er=np.empty_like(geo);zero=np.empty((n,4),dtype=D);trace=np.zeros((2,4),dtype=D)
    end=0;beta=None;inputs=[];rules=[]
    activeCenter=np.zeros((2,4),dtype=D);activeRadius=np.zeros_like(activeCenter)
    def order(path):
        return int(path.stem.split('-')[-2])
    for path in sorted((root/'packets').rglob('four-adjoint-actions-*.json'),key=order):
        rec=json.loads(path.read_text())
        a,b=rec['first'],rec['end'];p=path.with_suffix('.npz')
        if (a!=end or not a<b<=n or digest(p)!=rec['data'] or rec['physical']!=FULL or
                rec['controls']!=AFILES[int(a>=2032)]):
            raise ValueError('incomplete signed material action')
        with np.load(p,allow_pickle=False) as f:
            if str(f['identity'])!=PROPOSAL or list(f['names'])!=NAMES or (int(f['first']),int(f['end']))!=(a,b):
                raise ValueError('changed observation or packet')
            if beta is None:beta=f['active'].astype(D)
            if not np.array_equal(beta,f['active']):raise ValueError('unmatched four dual parameter pairs')
            raw[a:b]=f['rows'];sr[a:b]=f['arithmetic']
            geo[a:b]=f['trueDifference'];er[a:b]=f['native'];zero[a:b]=f['zeroNative']
            trace+=f['trace']
            ctr=f['parameterCenter'].astype(D)
            activeCenter+=ctr
            activeRadius+=f['parameterRadius'].astype(D)+D('1e-14')*abs(ctr)
        inputs.append([a,b,rec['data']]);rules+=rec['rules'];end=b
    if end!=n or not np.isfinite(trace).all():raise ValueError('incomplete native actions')
    basis=shape_matrices();square=np.zeros(4,dtype=D)
    radius=np.zeros((n,7,4),dtype=D)
    jmode=np.arange(N,dtype=D)
    amp=(1-D(.43)**2)*jmode*D(.43)**np.maximum(0,jmode-1)
    for j in range(N):
        rhs=np.zeros((n,7,4),dtype=D)
        rhs[:,:,:2]=loads.q[:,:,j]
        rhs[:,0,2:]=loads.nodal[:-1,j]
        rhs[-1,1,2:]=loads.nodal[-1,j]
        r=np.zeros_like(rhs)
        r[:,:,:2]=loads.rad[:,:,j]
        g=np.zeros_like(rhs)
        if not j:
            g[0,0]=beta[0]
            g[-1,1]=-beta[0]
        if j:g[2031,1]=amp[j]*beta[1]
        v=raw[:,:,j].astype(D)
        signed=rhs-v-g
        scalar=(abs(rhs)+abs(v)+abs(g))*D('2e-13')+TINY
        radius+=(scalar+r)**2/MASS[j]
        vals,_=exact_riesz(h,w,signed,j,basis);square+=vals
    rad=np.sqrt(radius)+sr
    rad[2031,1]+=D('1e-12')*abs(beta[1])
    endpoint=lower_node_cost(h,w,global_nodes(rad[:,:2]))
    bubble=np.sum(rad[:,2:]**2*h[:,None,None]*np.arange(3,12,2)[None,:,None]/(4*w[:,0,None,None]),axis=(0,1))
    rounding=np.sqrt(endpoint**2+bubble)*UP
    coefficients=np.sqrt(np.sum((geo+er)**2/w[:,:,None],axis=(0,1)))*UP
    cut=sum(D(c)*cutoff_trace(w,nodes,side)*trace[side] for side,c in enumerate(('.00015','.00012')))
    p6=(np.sqrt(square)+rounding+coefficients+cut)*UP+TINY
    # The supplied zeroNative already encloses the complete primitive of the
    # signed 709-mode polynomial and the quadrature/FFT arithmetic. Coefficient
    # model errors on the same parent use the H1 zero-bubble estimate.
    dz=geo[:,0]+D('.061151')*h[:,None]*(1062*geo[:,1]+geo[:,2])
    Z=np.sqrt(np.sum((zero+dz)**2,axis=0))
    Z[:2]+=np.sqrt(D('5.073e-14'))
    Z=Z*UP+TINY
    zWeight=18*(1+1/D('.065'))/D('.0998')
    sigma=np.sqrt(p6*p6+zWeight*Z**2)*UP+TINY
    # The enhanced A/ray-minus source estimate and its two physical-coordinate
    # reads apply to z=B_A^-1(r_f-xi*p_f,0), before restoring gauge/pulse data.
    # The scalar observation uses precisely that same shared reserve and surplus.
    sigmaR=D('6.035906e-14')
    coords=UP*sigmaR*np.asarray(['2.002378','.02596661'],dtype=D)/np.sqrt(D(2))
    scalarFeedback=UP*sigmaR*sigma+TINY
    control=(abs(activeCenter)+activeRadius)*UP+TINY
    parameterFeedback=(coords@control)*UP+TINY
    feedback=(scalarFeedback+parameterFeedback)*UP+TINY
    calc=dict(source=PROPOSAL,fields=NAMES,covarianceWeight=key,surplusData=EXTRA,radialWeight=float(zWeight),referenceRiesz=np.sqrt(square).astype(float).tolist(),
              rounding=rounding.astype(float).tolist(),physicalModel=coefficients.astype(float).tolist(),
              naturalCut=cut.astype(float).tolist(),ordinary=p6.astype(float).tolist(),
              zeroDerivative=Z.astype(float).tolist(),scalarSigma=sigma.astype(float).tolist(),
              scalarFeedback=scalarFeedback.astype(float).tolist(),parameterCenter=activeCenter.astype(float).tolist(),
              parameterRadius=(UP*activeRadius+TINY).astype(float).tolist(),componentControls=coords.astype(float).tolist(),
              parameterFeedback=parameterFeedback.astype(float).tolist(),feedback=feedback.astype(float).tolist(),
              inputs=inputs,rules=rules,borders=beta.astype(float).tolist(),
              scope='Four complete transposed defects on the scalar-driven z. Both physical columns, the two actual gauge functionals, both cap errors and the non-P6 radial response are included.')
    p=out/'distributed-four-scalar-defects.json'
    p.write_text(json.dumps(calc,sort_keys=True,allow_nan=False)+'\n')
    for rec in rules: print('ORIGINAL_DISTRIBUTED_ACTION_PULL',json.dumps(rec,sort_keys=True))
    print('DISTRIBUTED_SCALAR_DEFECTS',json.dumps({k:calc[k] for k in ('fields','referenceRiesz','ordinary','zeroDerivative','scalarSigma','scalarFeedback')},sort_keys=True),digest(p),flush=True)
    enclose_source(root, out, calc)
    del raw
    store.unlink()


def upward_sqrt(x):
    if x<0:raise ValueError('negative upper square')
    den=10**40
    v=isqrt(x.numerator*den**2//x.denominator)
    if Q(v*v,den**2)<x:v+=1
    return Q(v,den)


def enclose_source(root,out,est):
    domain=only(root/'gram','domain-lower.zip','1cc3feb0d8e179176d758708a0e8279187cd73c44ebd84452385121cbf180f0e')
    with ZipFile(domain) as z:
        name,=[n for n in z.namelist() if n.endswith('-global-observations.json')]
        gram=json.loads(z.read(name))
    if gram['key']!='domain' or gram['proposal']!=PROPOSAL or gram['side']!=-1:
        raise ValueError('different four H1 observations')
    inv=inverse([[Q(v) for v in rr[:4]] for rr in gram['gram'][:4]])
    source=only(root/'source','four-distributed-original-source-actions.json')
    s=json.loads(source.read_text())
    data=only(root/'source','four-distributed-original-source-actions.npz',s['data'])
    if s['fields']!=NAMES or s['source']!=PROPOSAL:raise ValueError('unmatched actual source fields')
    widths=s['correctedHalfWidth']
    center=s['fiveCenter']
    if (len(center)!=5 or np.shape(center)!=(5,4) or np.shape(widths)!=(5,4)
            or min(est['feedback'])<0 or np.min(widths)<0):raise ValueError('invalid Bernstein source')
    boxes=[]
    for c,d in zip(center,widths,strict=True):
        conf=[(Q(v)+Q(w)) for v,w in zip(d,est['feedback'],strict=True)]
        vertex=[]
        for sign in product((-1,1),repeat=4):
            x=[Q(v)+i*dx for v,i,dx in zip(c,sign,conf,strict=True)]
            vertex.append(sum(x[i]*inv[i][j]*x[j] for i in range(4) for j in range(4)))
        boxes.append(dict(center=c,radii=list(map(str,conf)),square=str(max(vertex)),corner=int(np.argmax(vertex))))
    ymax=upward_sqrt(max(Q(b['square']) for b in boxes))
    fresh=Q('2.259636e-12')+upward_sqrt(Q('7.082200e-11')**2+Q('36.927315')*ymax**2)
    unheld=min(fresh,Q('7.104796e-10'))
    held=min(fresh+Q('.0036')*Q('1.503783e-9'),Q('7.158933e-10'))
    report=dict(load=s['source'],sourceAction=digest(source),sourceData=digest(data),domainGramFile=digest(domain),
                defect=digest(out/'distributed-four-scalar-defects.json'),boxes=boxes,observationUpper=str(ymax),
                newUnheldUpper=str(fresh),unheldUpper=str(unheld),heldUpper=str(held),
                gate1eMinus10=unheld<Q('1e-10'),uniformBernsteinDomain=True)
    path=out/'actual-controlled-distributed-source.json'
    path.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+'\n')
    print('ACTUAL_DISTRIBUTED_SOURCE',json.dumps(dict(y=float(ymax),candidate=float(fresh),
          unheld=float(unheld),held=float(held),gate=report['gate1eMinus10']),sort_keys=True),digest(path),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    actions=cli.add_subparsers(dest='action',required=True)
    q=actions.add_parser('packet')
    q.add_argument('root',type=Path);q.add_argument('out',type=Path);q.add_argument('side',choices=('north','south'))
    q.add_argument('part',type=int);q.add_argument('groups',type=int);q.add_argument('library',type=Path)
    r=actions.add_parser('join')
    r.add_argument('root',type=Path);r.add_argument('out',type=Path)
    a=vars(cli.parse_args());mode=a.pop('action')
    if mode=='packet':packet(**a)
    else:posterior(**a)
