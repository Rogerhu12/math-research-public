"""Intersect the true cap pressure residual with its measured first sixteen Fourier moments."""
import json
from pathlib import Path
import numpy as np
import r634_cap_trial_forms as forms
import r634_additional_crossed_pressure_prices as price

critical=price.critical
joint=price.joint
UP=1.00003

def read(work,member,sha=None):
    path=joint.unique(work,member)
    if sha is not None:
        assert joint.digest(path)==sha
    return path

def extended_form(*args):
    # The original routine also serves historic five-column callers. Widen its
    # column arrays locally; quadrature, angular support, operator and margins
    # are those of the original P4 calculation. Check every replacement count.
    import inspect
    source=inspect.getsource(forms.wing)
    changes=[
        ('[:,:,:,:5]','[:,:,:,:16]',1),('[:,:5]','[:,:16]',2),
        ('(772,5)','(772,16)',1),('(5,5)','(16,16)',3),
        ('reshape(320,5)','reshape(320,16)',1),('J=np.arange(5);','J=np.arange(16);',1),
        ('zero_radii(side,n,p,5)','zero_radii(side,n,p,16)',1),
        ('[:5,:5]','[:16,:16]',1)]
    for a,b,count in changes:
        if source.count(a)!=count:
            raise ValueError('unexpected original P4 form dimension '+a)
        source=source.replace(a,b)
    context=dict(vars(forms))
    exec(compile(source,'<sixteen-P4-dirichlet-forms>','exec'),context)
    return context['wing'](*args)

def low_bounds(work,base,out,actual):
    inputs={s:forms.read(base,s) for s in critical.SIDES}
    bounds={s:(a[0]['nodes'][0],a[0]['nodes'][-1]) for s,a in inputs.items()}
    rows,hashes=forms.bank_bounds(base,bounds)
    prior=json.loads(read(work,'additional-turn-pressures.json').read_text())
    data=[]
    for e,s in enumerate(critical.SIDES):
        gram=extended_form(base,out,s,inputs[s],rows[s],hashes)
        F=np.asarray(gram['form']);err=np.asarray(gram['entryRadius'])
        with np.load(read(work/'free',s+'-cap-trial-and-all-primitive.npz'),allow_pickle=False) as old:
            first=old['rootModelFreePressure'][:16]
        with np.load(read(work,prior[s]['file'],prior[s]['sha256']),allow_pickle=False) as add:
            assert np.array_equal(add['orders'],np.arange(5,16))
            literal=np.column_stack((first,add['meanAndCosinePressure'][:16]))
        assert F.shape==literal.shape==err.shape==(16,16)
        head=UP*(abs(F-literal)+err+(abs(F)+abs(literal)+1)*1e-10)+1e-80
        low=[np.linalg.norm(head[l:h+1],axis=0)*UP+1e-80 for l,h in zip(critical.FREQ,critical.ENDS) if h<16]
        assert len(low)==7
        data.append(dict(form=F.tolist(),radius=err.tolist(),literal=literal.tolist(),absolute=head.tolist(),
                         bands=np.asarray(low).tolist(),orders=actual['physicalOrders'][e]))
    return data

def supports(e,old,j,measured):
    if j>=16:return old
    a=np.asarray(measured['bands'])[:,j]
    # The unit ball in the old ellipsoid survives on the whole retained tail.
    # The norm in each of the seven low frequency blocks is also <= a_b.
    # Convex-combine their squared dual constraints before pricing all interactions.
    options=[old]
    assert np.all(a>0) and np.all(old>0)
    choices=[np.full(7,1/8),.99999*a/a.sum()]
    for eta in (1.,4.,16.):
        # The last tau setting uses these eight eta choices.
        offset=list((.1,.25,.5,1,2,4,8,16)).index(eta)
        base=old[-8+offset]
        for theta in (.35,.65,.90,.98,.997):
            for q in choices:
                weights=theta/base**2
                weights[:7]+=(1-theta)*q/a**2
                options.append((UP/np.sqrt(weights)+1e-80)[None,:])
    return np.concatenate(options)

def main(base,work,out):
    out.mkdir(parents=True,exist_ok=True)
    path=read(work,'fifteen-physical-entries.json','469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05')
    report=json.loads(path.read_text())
    observed=low_bounds(work,base,out,report)
    old=read(work,'all-local-physical-residuals.npz','242de9d3864057dc889fea3e82f2cd21b358e76a32c418bd6d15c18d681cc080')
    four=read(work,'additional-localized-source-defects.npz')
    eight=read(work,'eight-localized-source-defects.npz','1b01f5bd3437323831dde31fb7b2d107656af5a1fea4f1d667ecf2a8e1607675')
    with np.load(old) as a,np.load(four) as b,np.load(eight) as c:
        half=a['half']
        assert np.array_equal(half,b['half']) and np.array_equal(half,c['half'])
        for key in ('z','coupling'):
            assert max(np.max(abs(a[key]-x[key])) for x in (b,c))<1e-9
        z=np.maximum.reduce([x['z'] for x in (a,b,c)])
        mu=np.maximum.reduce([x['coupling'] for x in (a,b,c)])
        force=np.concatenate((a['forcing'][:,:,:,2:5],b['forcing'],c['forcing']),axis=3)
    assert force.shape==(3933,2,2,15)
    near=np.asarray(report['nearForcing'])
    cap=read(work/'free','cap-bilinear-test.json','f597e2049518f2e3000fe0798ba681a78ace43865f22b280bc4ae02751a67313')
    sw=json.loads(read(work,'critical-switches.json','be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20').read_text())
    _,T,_=critical.prepare(sw,json.loads(cap.read_text()),cap.parent)
    T=np.asarray(T,float)
    opts=[];far=0;middle=0
    for e,s in enumerate(critical.SIDES):
        r,b=np.asarray(report['sourceCosts'][e])
        side=[supports(e,price.groups(e,x,y),j,observed[e]) for x,y,j in zip(r,b,report['physicalOrders'][e])]
        opts.append(side)
        f,m=price.costs(s,e,sw,half,z,force,mu,near[1-e],side)
        far+=f;middle+=m
    dbl=np.asarray([[price.joint_pressure(T,opts[0][j],opts[1][i]) if max(i,j)>=7 else 0.
                     for j in range(15)] for i in range(15)])
    adjusted=[]
    for name,value in [('farPressureVolume',far),('middlePressureVolume',middle),('doublePressure',dbl)]:
        adjusted.append(np.minimum(np.asarray(report[name]),value))
    other=sum(np.asarray(report[k]) for k in ('firstPressure','changedCoefficients','allVolumes'))
    fee=price.UP*(other+sum(adjusted))+price.PAD
    center=np.asarray(report['signedCenterOutsideOldBlock'])
    pad=2e-10*(abs(center)+fee+1)
    lo=np.maximum(report['lo'],center-fee-pad);hi=np.minimum(report['hi'],center+fee+pad)
    lo[:7,:7]=np.asarray(report['lo'])[:7,:7];hi[:7,:7]=np.asarray(report['hi'])[:7,:7]
    assert np.all(np.isfinite(lo)) and np.all(np.isfinite(hi)) and np.min(hi-lo)>=0
    result={k:report[k] for k in ('physicalOrders','nearForcing','sourceCosts','literalMiddle','physicalMiddleLower')}
    result.update({'lo':lo.tolist(),'hi':hi.tolist(),'head':observed,'updated':[x.tolist() for x in adjusted]})
    (out/'resolved-cap-pressure-heads.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('RESOLVED_PRESSURE_HEAD_ACTIONS',json.dumps({k:result[k] for k in ('physicalOrders','lo','hi')},separators=(',',':')),flush=True)
    print('HEAD_WEAK_PRESSURE_RADII',json.dumps([np.max(np.asarray(x['absolute']),axis=0).tolist() for x in observed]),flush=True)
if __name__=='__main__':
    import sys
    main(*map(Path,sys.argv[1:]))
