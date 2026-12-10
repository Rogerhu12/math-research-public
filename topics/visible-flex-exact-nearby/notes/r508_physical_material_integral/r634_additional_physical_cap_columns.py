"""Read new turn-pressure columns and their actual midpoint observations from the two saved P4 bases."""
import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np

import r634_cap_trial_forms as forms
import r634_free_cap_rows as original


def upper(a):
    return 1.00002 * np.asarray(a) + 1e-75


def zero_and_trace_costs(side, nominal, physical, orders):
    size = int(orders[-1]) + 1
    r = forms.zero_radii(side, nominal, physical, size)[orders]
    def magnitude(table):
        diagonal = np.diagonal(table, axis1=-2, axis2=-1)[..., orders]
        return upper(np.sqrt(1.00002 * np.maximum(0., diagonal) + 1e-90))
    southern = side == 'south'
    pad = 4e-13 if southern else 4e-12
    zeta, fp, mean, trace, delta = ((1.276,.402,.000035918234,8.147e-8,6.85e-8)
        if southern else (3.043,.2326,.000004099099,1.235e-9,8.88e-8))
    nominal_near = magnitude(nominal['signedCenterGrams'][1]) + magnitude(nominal['errorGramsOnAbsoluteCoefficients'][1])
    physical_near = magnitude(physical['slots'][3]+physical['radii'][3] if southern else
                              physical['rootAngular']+physical['rootRadius'])
    b = (nominal_near + physical_near) * np.sqrt(.05 / pad)
    p = magnitude(nominal['endPressureSquare']) + upper(nominal['endPressureError'][orders])
    k = 3*orders
    pd = p + .451*k
    pdt = 3*771*p + 3e5*k + .451*k*k
    b += 1.2*pad*(3e5*k+3*k*k+10*pdt+2e4*pd+66+zeta*pd)
    b += 1.2/fp*((mean+trace+delta)*abs(physical['cutMean'][orders])+
                 (trace+delta)*magnitude(physical['cutOsc']+physical['cutOscRadius']))
    return upper(r), upper(b)


def pressure(base, side, envelope):
    f, moments, nominal, physical = forms.read(base,side)
    modes=f['modes']; nodes=f['nodes']; coeff=f['coefficients']; cut=f['outerHeight']
    # Rows store the angular support of each P4 trial; columns are the actual unit boundary inputs.
    count=min(len(modes),coeff.shape[-1],cut.shape[1],nominal['endPressureSquare'].shape[-1],
              physical['cutMean'].size, physical['weak'].shape[1])
    orders=np.arange(5,count)
    assert len(orders)>0 and np.array_equal(modes,np.arange(64))
    assert np.array_equal(nodes,moments['nodes']) and np.array_equal(f['legendreCoefficients'],forms.V)
    C=coeff[:,:,:,orders]; cut=cut[:,orders]
    assert np.array_equal(C[:-1,1],C[1:,0])
    assert np.array_equal(C[-1,1] if side=='south' else C[0,0],np.eye(64)[:,orders])
    assert np.array_equal(cut,C[0,0] if side=='south' else C[-1,1])
    r,b=zero_and_trace_costs(side,nominal,physical,orders)
    h=np.diff(nodes); M=moments['moments']; full=np.zeros((772,len(orders)))
    free=.225620999 if side=='south' else .143429934
    full[:64]=(free*3*modes)[:,None]*cut
    integrals=np.zeros((4,64,len(orders)))
    for e,width in enumerate(h):
        ce=C[e];full+=forms.root_primitive(M[e],width,ce)
        for k,(T,col,derivative) in enumerate(((forms.T,ce,True),(forms.V,ce,False),
                                               (abs(forms.T),abs(ce),True),(abs(forms.V),abs(ce),False))):
            q=np.einsum('ap,aik->pik',T,col,optimize=True)
            integrals[k] += (1. if derivative else width)*np.sum(abs(q),axis=0)
    i=np.arange(64)[:,None];j=np.arange(772)
    spec=np.pad(envelope,((0,0),(0,128)))
    dif=abs(i-j);summ=i+j
    s=3*j*(spec[1,dif]+spec[1,summ])
    g=9*i*j*(spec[2,dif]+spec[2,summ])+spec[3,dif]+spec[3,summ]
    T,Y,Ta,Ya=integrals
    rnd=upper(np.linalg.norm(upper(2.001e-8*(s.T@T+g.T@Y)+1e-11*(s.T@Ta+g.T@Ya))+1e-9,axis=0))
    out=(full,orders,r,upper(b+rnd))
    for v in (f,moments,nominal,physical):v.close()
    return out


def middle(base, side, Tmax, full, orders, r, b):
    e=0 if side=='south' else 1
    with zipfile.ZipFile(base/'ends.zip') as z:
        raw=z.read('physical-true-root-%d-0.npz'%e)
    assert hashlib.sha256(raw).hexdigest()==original.NUM[e][0]
    with np.load(io.BytesIO(raw),allow_pickle=False) as seed:
        y=seed['endpointTrial'][:,:,0];q=seed['endpointTrial'][:,:,1]
        assert list(seed['ranks'])==original.RANK and y.shape==(257,66)
        L,En=original.physical_heights(side,seed,Tmax)
        test=full[:257].T@y
        center=test + (-q[orders] if side=='south' else q[orders])
        errs=[];scale=np.sqrt(1+(3*np.arange(772))**2)
        for i,j in enumerate(orders):
            # This is the original full H^-1 height alternative, and all frequency partitions.
            broad=np.linalg.norm(full[:,i]*scale)*seed['heightError'][-1]
            prefix=[np.zeros(66)]
            for stop,k in enumerate(original.RANK):
                prefix.append(np.min([prefix[t]+upper(np.linalg.norm(full[
                    0 if t==0 else original.RANK[t-1]+1:k+1,i])*seed['heightError'][stop])
                    for t in range(stop+1)],axis=0))
            high=np.linalg.norm(full[257:,i]*scale[257:])*seed['heightError'][-1]
            charge=np.minimum(broad,prefix[-1]+high)
            k=next(k for k,m in enumerate(original.RANK) if m>=j)
            errs.append(upper(charge+seed['pressureError'][k]+r[i]*En+b[i]*L+
                              1e-12*(1+abs(full[:257,i])@abs(y))))
    return center,np.stack(errs)


def run(base,out):
    out.mkdir(parents=True,exist_ok=True)
    bounds={}
    for side in ('south','north'):
        f=forms.get(base,side,'-turn-trials-00.npz',forms.FILES[side][0])
        nodes=f['nodes'];bounds[side]=(nodes[0],nodes[-1]);f.close()
    bank,middle_bound=original.spectra(base,bounds)
    payload={}
    for s in ('south','north'):
        full,j,r,b=pressure(base,s,bank[s])
        a,err=middle(base,s,middle_bound,full,j,r,b)
        assert np.isfinite(full).all() and np.isfinite(err).all()
        name=out/(s+'-additional-physical-cap-heights.npz')
        np.savez_compressed(name,orders=j,meanAndCosinePressure=full,energyDual=r,massDual=b,
                            physicalMidpointActions=a,wholeObservationRadii=err)
        payload[s]={'orders':j.tolist(),'file':name.name,'sha256':hashlib.sha256(name.read_bytes()).hexdigest(),
                    'firstEnergyAndTrace':np.column_stack([r[:8],b[:8]]).tolist()}
    (out/'additional-turn-pressures.json').write_text(json.dumps(payload,sort_keys=True)+'\n')
    print('ADDITIONAL_PHYSICAL_HEIGHTS',json.dumps(payload,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('base',type=Path);p.add_argument('out',type=Path);args=p.parse_args()
    run(args.base,args.out)
