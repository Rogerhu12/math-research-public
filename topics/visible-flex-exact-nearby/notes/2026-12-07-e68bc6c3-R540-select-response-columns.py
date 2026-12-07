"""Select the two complete smooth-shell responses on the material finite element design."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu

def load_module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    impl=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(impl)
    return impl

def main(path):
    here=Path(__file__).parent
    system=load_module(here/'2026-12-06-e68bc6c3-R487-low-schur-select-directions.py').system
    profiles=load_module(here/'r508_physical_material_integral'/'moderate_profiles.py').profiles
    header=json.loads((path/'directional-head.json').read_text())
    grid=np.array(header['grid'])
    raw=np.memmap(path/'directional-head.bin',dtype='<f8',mode='r',shape=(len(grid)-1,3,9,15))
    samples=np.fromfile(path/'moderate-samples.bin',dtype='<f8').reshape(-1,40)
    times=samples[:,0]
    jets=np.array([profiles(t,6.230920331077978,2) for t in times])
    cell=samples[:,1].astype(int)
    xi=samples[:,2]
    weight=samples[:,3]
    geom=np.fromfile(path/'geometry.bin',dtype='<f8').reshape(len(grid),2)
    rows=[]
    for m in [3,7]:
        jac,riesz,gauges,cols,sources,_=system(header,raw,m)
        lu=splu(jac,permc_spec='COLAMD')
        loads=[]
        moments=samples[:,4:16] if m==3 else samples[:,16:40]
        moments=moments.reshape(-1,3,m+1)
        for control in (0,1):
            f=np.einsum('ab,abc->ac',jets[:,control,::-1],moments)
            b=np.zeros((len(grid),m+1))
            np.add.at(b,cell,(weight*(1-xi))[:,None]*f)
            np.add.at(b,cell+1,(weight*xi)[:,None]*f)
            rhs=np.r_[b.ravel(),0.,0.]
            x=lu.solve(-rhs)
            if max(abs(jac@x+rhs))>2e-10:raise ArithmeticError('failed design residual')
            nodal=x[:-2].reshape(len(grid),m+1)
            slopes=np.gradient(nodal,grid,axis=0,edge_order=2)
            second=np.gradient(slopes,grid,axis=0,edge_order=2)
            modes=3*np.arange(m+1)
            w=geom[:,0];u=abs(geom[:,1]);w2=w*w
            firstZ=abs(nodal).sum(axis=1); firstP=abs(slopes).sum(axis=1);firstA=abs(nodal)@modes
            hss=(abs(second).sum(axis=1)+u*firstP)/w2
            hst=(abs(slopes)@modes+u*firstA)/w2
            htt=(abs(nodal)@(modes*modes)+u*firstP)/w2
            complete=np.stack([firstZ,firstP/w,firstA/w,hss,hst,htt],axis=-1)
            rootMask=(grid>4.6714)&(grid<6.231)
            cores=(grid>6.23092-.0188)&(grid<6.23092-.0002)
            capMask=w<.3
            loads.append(dict(control=control+1,norm=float(np.linalg.norm(riesz.T@x)),eta=float(x[-2]/16),kappa=float(x[-1]),
                linearAlgebraError=float(np.max(abs(jac@x+rhs))),rhsL1=float(np.abs(rhs).sum()),
                newtonSha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),massMoments=np.sum(b,axis=0).tolist(),
                unweightedMoment=(grid@b).tolist(),sampledJets=[np.max(complete[mask],axis=0).tolist() for mask in [np.ones(len(grid),bool),cores,rootMask,capMask]],
                capTraces=[nodal[0].tolist(),nodal[-1].tolist()]))
        bounds=[(4.752e-7,4.515e-6),(7.737e-7,7.439e-6)][m==7]
        comb=lambda key: (sum(v*abs(np.array(k[key])) for v,k in zip(bounds,loads))).tolist()
        rows.append(dict(m=m,controls=loads,combinedH1=comb('norm'),combinedEta=comb('eta'),combinedAux=comb('kappa'),combinedSampledJets=comb('sampledJets')))
    receipt=dict(status='binary64 design only; finite full raw contributions, no interval residual or current-operator inverse here',state=header['state'],materialTimes=header['clock'],cache=header['cache'],
              assemblerHash=header['coefficientHash'],samples=len(samples),rows=rows)
    (path/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,separators=(',',':')))
if __name__=='__main__': main(Path(sys.argv[1]))
