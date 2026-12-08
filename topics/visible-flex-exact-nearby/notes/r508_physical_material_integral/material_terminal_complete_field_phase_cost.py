"""Measure the true field row against the encoded P6 covector and its two trial waves."""
import argparse,json
from pathlib import Path
import numpy as np
from material_terminal_phase_row import digest,only
from material_terminal_joint_source import shape_dual
from material_terminal_phase_radial_complement import ISHAS
from r508_material_scalar import Ball

UP=1.0000001
HASHES=('08ac0adeb7e26831ee27bdc00769fedbbdf6b00d9cc7aa6387e596aed7cdf8aa',
        'dbe5aa2f97b336bc8a7a28e9acdd70d2b363ac59fc9e62bec0060533a452c0bc',
        '78b55d45029e6340ab46ff85e1cd4f4d4a8c7f715b5cd1af4ee4b8281cc480d1',
        'fbe910aee9fcf34ab0f8c19161a8d06b4a371ee6010eca03b6230aaa64b40480')

def run(root,out):
    bp=only(root,'phase-body.npy');encoded=np.load(bp,mmap_mode='r')
    old=json.loads(bp.with_name('phase-row.json').read_text())
    if encoded.shape!=(4119,7,355) or digest(bp)!=old['bodySHA']:raise ValueError('wrong signed comparison row')
    yf=only(root,'trace-pair.npy');pair=json.loads(yf.with_name('two-sided.json').read_text())
    if pair['phaseRow']!=old or digest(yf)!=pair['files']['trace-pair.npy']:raise ValueError('different field response')
    yf0=np.load(yf,mmap_mode='r')
    cache=only(root,'phase-pair-prices.npz');office=np.load(cache)
    nodes=office['nodes'];width=np.diff(nodes)
    if not np.array_equal(nodes,np.load(bp.with_name('nodes.npy'))) or yf0.shape!=(4120,355,2):raise ValueError('time coordinates changed')
    W=office['commonWeight'];energy=office['energy']
    if W.shape!=(4119,3) or energy.shape!=(4119,3,2) or np.min(W)<=0 or np.min(energy)<0:raise ValueError('incomplete physical energy')
    d=-np.array(encoded);rounding=np.zeros_like(d);fee=np.zeros((4119,3));z2=np.zeros((4119,355))
    files=sorted(root.rglob('actual-field-phase.npz'),key=lambda p:int(np.load(p)['first']))
    if len(files)!=4:raise ValueError('incomplete actual phase row')
    stop=1216
    for path,sha in zip(files,HASHES):
        if digest(path)!=sha:raise ValueError('changed phase cell ledger')
        with np.load(path) as f:
            a,b=int(f['first']),int(f['end'])
            if a!=stop or not np.array_equal(f['nodes'],nodes[a:b+1]):raise ValueError('time gap')
            stop=b;center=f['body'];d[a:b]+=center
            rounding[a:b]=f['arithmetic']+1e-14*(abs(center)+abs(encoded[a:b]))+1e-135
            fee[a:b]=f['coefficientL2Squared'];z2[a:b]=f['zeroDerivativeSquared']
    if stop!=3160:raise ValueError('incomplete negative band')
    recorded=[]
    for frac in (.25,.5,1.):
        R=4.79154174e-10;rho=R*frac
        weight=(np.maximum(0.,W-R)+rho)*(1-1e-10)
        sw=shape_dual(d,rounding,width,weight)
        unc=np.sqrt(np.sum(fee/weight))*UP
        recorded.append(dict(rho=rho,signedRetained=sw,coefficientRetained=unc,combined=(sw+unc)*UP))
    cb=np.sqrt(z2.sum(axis=1))*UP
    az=cb+np.sqrt(fee[:,0])+width/11*(1062*np.sqrt(fee[:,1])+np.sqrt(fee[:,2]))
    context=json.loads(only(root,'eta-readout.json').read_text())
    lo,hi=context['signedInterval'];deltaEta=Ball.endpoints(lo,hi)-old['eta16']
    wave=Ball(np.zeros(2));tails=np.sum(np.sqrt(fee[:,:,None]*energy),axis=(0,1))*UP+1e-130
    for pol in root.rglob('interiors.npy'):
        item=json.loads(pol.with_name('part.json').read_text());a,b=int(item['first']),int(item['end'])
        part=next(i for i in range(8) if a==i*4119//8)
        if digest(pol)!=ISHAS[part] or b!=(part+1)*4119//8:raise ValueError('different encoded pair')
        trace=np.load(pol,mmap_mode='r')
        if trace.shape!=(b-a,5,355,2):raise ValueError('wrong reconstructed wave')
        for i in range(a,b):
            v=np.concatenate((yf0[i:i+2],trace[i-a]),axis=0)
            z=Ball(d[i,:,:,None],rounding[i,:,:,None])*v
            wave=wave+z.sum(axis=0).sum(axis=0)
    if len(list(root.rglob('interiors.npy')))!=8:raise ValueError('missing signed wave parts')
    wave=Ball(wave.c,wave.r+tails)
    add=deltaEta*np.array([0.,pair['directPhysicalCoordinates'][0]])
    complete=wave+add
    result=dict(retained=recorded,zeroDerivative=float(np.sqrt(np.sum(az**2))*UP),knownZero=float(np.sqrt(np.sum(z2))*UP),
        ordinaryFieldUncertainty=float(np.sqrt(np.sum(fee))*UP),
        actualMinusEncodedOnTwoFields=wave.hull(),withActualEtaOnPrimal=complete.hull(),scaledEtaDifference=deltaEta.hull(),
        inputs=[digest(cache),digest(yf),digest(bp),*HASHES],nominalEta=old['eta16'],
        scope='complete phase covector on R607 and its two reference fields; the physical operator, source pulse, polar and solved border defects are separate')
    out.mkdir(parents=True,exist_ok=True)
    (out/'field-phase-comparison.json').write_text(json.dumps(result,default=lambda x:x.tolist())+'\n')
    print('FULL_PHASE_COMPARISON',json.dumps(result,default=lambda x:x.tolist()),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('out',type=Path)
    o=p.parse_args();run(o.inputs,o.out)
