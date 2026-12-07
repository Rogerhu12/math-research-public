"""Select and certify a physical negative-Newton trial on all first sixteen angular rows."""
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import numpy as np

notes = Path(__file__).resolve().parent
area = Path(sys.argv[1]).resolve()
stage = sys.argv[2]
ids = {"2026-12-07-e68bc6c3-R556-negative-newton-shooting-design.py":"12477ad66fa807028e6427bb7cd4b80121a7e6e9","2026-12-07-e68bc6c3-R487-specific-material-newton-validation.py":"408d2db77b460764117353751fa99e977f25b61a","2026-12-07-e68bc6c3-R487-specific-material-load-stream.mjs":"b35ddd95d6e93a7a97429b65ae5ce629a7c39f4c","2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs":"fe85d21aa95271a66d40a13633241602f254cbc0"}

def pinned(name):
    data = (notes/name).read_bytes()
    if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() != ids[name]:
        raise ValueError('unreviewed upstream source '+name)
    return data.decode()

def rep(body, old, new):
    if body.count(old) != 1:
        raise ValueError('unexpected specialization point '+old)
    return body.replace(old, new)

def pyexec(name, body, runname='__main__'):
    scope = {'__file__':str(notes/name),'__name__':runname}
    exec(compile(body,str(notes/name),'exec'),scope)
    return scope

if stage == 'select':
    name = '2026-12-07-e68bc6c3-R556-negative-newton-shooting-design.py'
    src = rep(pinned(name),'m=3;e=m+1','m=15;e=m+1')
    # High raw ports have certified joint H^-1/2 norm <3.326e-15. Zero is a
    # design choice only; this entire allowance enters the subsequent proof.
    for side in ('south','north'):
        old = 'np.array([mid(r["'+side+'"]) for r in '+('rows' if side=='south' else 'north["rows"]')+'[:e]])'
        src = rep(src,old,'np.pad('+old+', (0,e-len('+('rows' if side=='south' else 'north["rows"]')+'[:e])))')
    src = rep(src,'delta=splu(J,permc_spec="COLAMD").solve(-positive)','''factor=splu(J,permc_spec="COLAMD")
delta=factor.solve(-positive)
for side,row in enumerate((0,(len(grid)-1)*e)):
    rhs=np.zeros_like(positive);rhs[row]=1.
    np.asarray(factor.solve(rhs),dtype="<f8").tofile(task/("unit-polar-%d.bin"%side))''')
    pyexec(name,src)
elif stage == 'stream':
    load = '2026-12-07-e68bc6c3-R487-specific-material-load-stream.mjs'
    coeff = '2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs'
    with TemporaryDirectory() as td:
        work = Path(td)
        modified = {load:rep(pinned(load),'e=8,','e=16,'),coeff:rep(pinned(coeff),'O=2,M=14,half=256','O=2,M=30,half=256')}
        for name,src in modified.items():
            (work/name).write_text(src)
            for dep in re.findall(r"from '\./([^']+)'",src):
                if dep not in modified and not (work/dep).exists():
                    (work/dep).symlink_to(notes/dep)
        subprocess.run(['node','--max-old-space-size=4600',str(work/load),str(area/'physical-input.v8'),
           '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb',str(area)],check=True)
elif stage == 'validate':
    # Work with -delta in the validated routine computing Bq - f.
    # This is exactly minus the error of the selected physical B delta + f.
    name = '2026-12-07-e68bc6c3-R487-specific-material-newton-validation.py'
    src = pinned(name).split("if __name__=='__main__':")[0]
    src = src[:src.index('    left=np.load')]+src[src.index('    # A primal correction'):]
    src = rep(src,'    ls,lss=b.slopes(leftField,grid,anchor)','')
    src = rep(src,'        ll=b.hfield(leftField,ls,lss,grid,i,tx)[0]','')
    src = src[:src.index('        # The distinct signed test')]+src[src.index('        wi=fmeta'):]
    src = src[:src.index('    for k in range(2):',src.index('    deltaU='))]+src[src.index('    return {"m":m'):]
    src = rep(src,'     "signedTrueLeftPairMid":direct.tolist(),"signedTrueLeftPairRadius":(direction_err*(1+4*FEE)+1e-23).tolist(),','')
    src = rep(src,'     "fullWeakResidualUpper":deltaU,"trueH1ErrorUpper":deltaU*(4678.08 if m==3 else 3086.18)*(1+FEE),"auxiliaryCoordinates":raw[-2:].tolist()}',
              '     "fullWeakResidualUpper":(deltaU+3.326e-15)*(1+2*FEE)+TINY,"physicalAuxiliaryCoordinates":(-raw[-2:]).tolist()}')
    src = rep(src,'    curr=np.zeros(e);','    energySquared=0.;curr=np.zeros(e);')
    src = rep(src,'        jet=[val,','''        local=(np.sum(weights[None,:]*(pa*pa+omega2[None,:]*ya*ya),axis=1)*h)
        energySquared+=math.fsum(local)*(1+2e-11)+TINY
        jet=[val,''')
    oldedge='edge=1.000008*norms(np.r_[bs0[:,1]/sd,(bn0[:,1]+end)/sd])'
    src = rep(src,oldedge,'''sr, nr = bs0[:,1].copy(),(bn0[:,1]+end).copy()
    rawMean=[float(sr[0]),float(nr[0])]
    if globals().get("splitMeans",False): sr[0]=0.;nr[0]=0.
    edge=1.000008*norms(np.r_[sr/sd,nr/sd])''')
    src = rep(src,'    return {"m":m,','    return {"trialProductIntegrated":math.sqrt(energySquared+sum(raw[-2:]**2))*(1+1e-10)+TINY,"rawMean":rawMean,"m":m,')
    scope = pyexec(name,src,'physical_primal')
    fn = scope['main']
    head=json.loads((area/'directional-head.json').read_text())
    clk=np.array(json.loads((area/'ritz-clock.json').read_text()))
    model=np.memmap(area/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clk),8,31,4)
    fm=np.array(json.loads((area/'specific-load-head.json').read_text()))
    force=np.memmap(area/'specific-load.bin',dtype='<f8',mode='r').reshape(len(fm),16,8)
    def read(name):return json.loads((notes/('2026-12-07-e68bc6c3-'+name+'-receipt.json')).read_text())
    cap=read('R487-final-radius-cap-source')
    base=read('R487-continuous-green-and-signed-forcing')
    srows=base['parts']['signedForcing']['completeLowWithSignedCaps']['rows']
    for rows in (srows,cap['rows']):
        if len(rows)!=8:raise ValueError('unexpected low polar source')
        z={'loQ128':'0','hiQ128':'0'}
        rows.extend([{'south':z,'north':z} for _ in range(8)])
    data=np.fromfile(area/'negative-newton-nodes.bin',dtype='<f8')
    np.save(area/'newton-m15.npy',-data)
    scope['splitMeans']=True
    result=fn(15,head,clk,model,force,fm,area,cap,base,[0,0])
    scope['splitMeans']=False
    import copy
    special=[]
    for side in (0,1):
        lowbase=copy.deepcopy(base); lowcap=copy.deepcopy(cap)
        for loc,rs in enumerate((lowbase['parts']['signedForcing']['completeLowWithSignedCaps']['rows'],lowcap['rows'])):
            for j,r in enumerate(rs):
                z=str((1<<128) if loc==side and j==0 else 0)
                r[('south','north')[loc]]={'loQ128':z,'hiQ128':z}
        np.save(area/'newton-m15.npy',np.fromfile(area/('unit-polar-%d.bin'%side),dtype='<f8'))
        # The same true operator, exactly zero density and a specified mean functional.
        unit=fn(15,head,clk,model,np.zeros_like(force),fm,area,lowcap,lowbase,[0,0])
        upper=(unit['trialProductIntegrated']+1987.763*unit['fullWeakResidualUpper'])*(1+2e-11)
        special.append({'port':('south','north')[side],'trial':unit['trialProductIntegrated'],
                        'fullWeakError':unit['fullWeakResidualUpper'],'wholeResponse':upper})
    result['unitPolarMean']=special
    result['reducedPositiveResidualUpper']=result['fullWeakResidualUpper']
    result['fullWeakResidualUpper']=(result['reducedPositiveResidualUpper']+1.000008*math.hypot(*result['rawMean']))*(1+2e-12)
    signedMean=sum(e*q['wholeResponse'] for e,q in zip(result['rawMean'],special))*(1+2e-12)
    result['meanResolvedTrueError']=(1987.763*result['reducedPositiveResidualUpper']+signedMean)*(1+2e-11)
    result['trueMaterialError'] = min(result['meanResolvedTrueError'], result['fullWeakResidualUpper']*1987.763*(1+1e-11))
    j=result['trialMaterialHessianAndSlopeSup']
    qnorm=math.sqrt(11.970*(j[0]**2+1.722**2*(j[1]**2+j[2]**2))+sum(data[-2:]**2))*(1+1e-11)
    qnorm=min(qnorm,result['trialProductIntegrated'])
    result['trueTrialProductNorm']=qnorm
    result['trueResponseProductNorm']=(qnorm+result['trueMaterialError'])*(1+1e-11)
    print('TRUE_SIXTEEN_PARTICULAR '+json.dumps(result,separators=(',',':')),flush=True)
else:raise ValueError(stage)
