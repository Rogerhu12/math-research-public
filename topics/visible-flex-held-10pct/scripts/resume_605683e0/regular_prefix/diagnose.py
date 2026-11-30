"""Read the unresolved q120 tensor span against its original accepted physical field."""
import argparse
import json
import sys
from pathlib import Path
import numpy as np

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(SCRIPTS))
sys.path.insert(0,str(SCRIPTS/"geometry_605683e0_cone/soft_turns"))
from audit import read_field,jets
from solve import digest,write
from cartesian_tensor_prefix import CartesianTensor
from smallcut_c2_representative import SharedJetQuintic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","packet","data","out"):p.add_argument("--"+key,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=False)
    meta,obj,flow,sol=read_field(args.source,args.packet)
    with np.load(args.data,allow_pickle=False) as z:data={k:z[k] for k in z.files}
    if digest(args.data)!="e55a88b006cbad2151355b8c86744fde1715eb0367efa243f09c29c1a902b414":
        raise ValueError("Different actual q120 tensor")
    tensor=CartesianTensor.__new__(CartesianTensor)
    tensor.odd=data["odd"];tensor.even=data["even"];tensor.nodd=len(tensor.odd)
    tensor.iz=2*tensor.nodd;tensor.n=tensor.iz+1+len(tensor.even)
    tensor.rep=SharedJetQuintic(data["knots"],data["jets"])
    tensor.width=0.
    first=121;lo,hi=data["knots"][first:first+2]
    s=np.linspace(lo,hi,129);N=4096;theta=2*np.pi*np.arange(N)/N
    height=flow.height_integral(sol,s,N,8)
    values=[[] for _ in range(6)]
    records=[]
    for start in range(0,len(s),8):
        at=s[start:start+8]
        X,Xs,Xss,Xp,Xpp,Xsp=tensor.evaluate(at,theta)
        g=flow.geo(at,N);rho=g["rho"];v=g["v"];rad=flow.profile(at)[0][:,None]
        Fs=Xs-v[:,:,None]*Xp;Ft=Xp/rho[:,:,None]
        old=jets(obj,flow,sol,at,height[start:start+8],N,flow.basis(N))
        new_first=Fs.copy();new_first[:,:,2]=old[1][:,:,2]
        for label,ds,dt in (("tensor",Fs,Ft),("native",old[1],old[2]),("tensor_native_mean_slope",new_first,Ft)):
            e=np.sum(ds*ds,axis=2)-1;f=np.sum(ds*dt,axis=2)/rad
            h=np.sum(dt*dt,axis=2)/rad**2-1
            op=(abs(e+h)+np.sqrt((e-h)**2+4*f*f))/2
            l1=np.sum(abs(np.fft.fft(np.stack((e,f,h),axis=-1),axis=1)/N),axis=1)
            j=np.unravel_index(op.argmax(),op.shape)
            records.append(dict(kind=label,max_operator=float(op[j]),max_fourier_l1=float(l1.max()),
                                s=float(at[j[0]]),theta=float(theta[j[1]])))
        # On this constant angular chart the native mean is the only scalar
        # difference replaced in the diagnostic, never claimed as a new map.
        native_mean=np.mean(old[1][:,:,2],axis=1)
        tensor_mean=tensor.rep(at,1)[tensor.iz]
        for j,ss in enumerate(at):
            values[0].append(ss);values[1].append(tensor_mean[j]);values[2].append(native_mean[j])
    worst={kind:max((r for r in records if r["kind"]==kind),key=lambda r:r["max_operator"])
           for kind in ["tensor","native","tensor_native_mean_slope"]}
    out=dict(tensor_sha256=digest(args.data),raw_sha256=meta["raw_sha256"],
             span=first,interval=[float(lo),float(hi)],physical_breaks=flow.breaks.tolist(),
             samples=129,angles=N,worst=worst,
             mean_slope_difference=float(np.max(np.abs(np.asarray(values[1])-np.asarray(values[2])))),
             scope="Actual finite sampling of one unresolved certified-metric span, to distinguish a weak enclosure from a real shared-mean interpolation defect. The replaced derivative is diagnostic only.")
    write(args.out/"diagnostic.json",out)
    np.savez_compressed(args.out/"mean-diagnostic.npz",s=values[0],tensor=values[1],native=values[2])
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
