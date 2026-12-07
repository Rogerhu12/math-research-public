"""Independent analytic first variation of the positive-disk curvature chart.
For a spherical metric and f_4=epsilon, the exact first variation is
a_-2=-epsilon*((1+A*x*x)/(1+A))**2, A=(1-p)/(1+p).
Central differences test both outward-slope signs in physical l,m,n.
"""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np

def module(path):
    data=Path(path).read_bytes()
    git=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    if git!="ceaa3ac38e805fb92f91ef2d0aa2ac036a8423d3":
        raise ValueError("complete spin-disk identity")
    spec=importlib.util.spec_from_file_location("positive_spin_core",path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod,git

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("source")
    args=parser.parse_args();core,identity=module(args.source)
    rows=[];q=np.arange(128)*np.pi/64
    for p in [.17139786,-.45005292169285915]:
        g=core.Metric(.9901817704162154,p);A=(1-p)/(1+p)
        for epsilon in [.004,.002,.001]:
            plus=core.SpinDisk(g,6,16).fit(np.array([epsilon]))
            minus=core.SpinDisk(g,6,16).fit(np.array([-epsilon]))
            error=0.;gauss=0.;low=np.zeros(2)
            for x in np.linspace(0,1,33):
                factor=((1+A*x*x)/(1+A))**2
                expected=factor*np.array([-np.cos(2*q),np.sin(2*q),np.cos(2*q)])
                fp,fm=plus.fields(x,q),minus.fields(x,q)
                actual=(fp-fm)/(2*epsilon)
                error=max(error,float(np.max(abs(actual-expected))))
                K=float(g.at(x*x)[3])
                gauss=max(gauss,float(np.max(abs(fp[0]*fp[2]-fp[1]**2-K))),
                          float(np.max(abs(fm[0]*fm[2]-fm[1]**2-K))))
                if x==1:
                    dl,dm,dn=actual
                    direction=(dl+dn)/2-(np.exp(2j*q)*((dl-dn)/2-1j*dm)).real
                    low=np.array([direction.mean(),2*np.mean(direction*np.cos(2*q))])
            rows.append(dict(pOut=p,epsilon=epsilon,linearResponseError=error,
                             fullAngleGauss=gauss,lowFirstVariation=low.tolist(),
                             collocation=max(plus.error,minus.error)))
    print(json.dumps(dict(sourceGit=identity,rows=rows)),flush=True)
