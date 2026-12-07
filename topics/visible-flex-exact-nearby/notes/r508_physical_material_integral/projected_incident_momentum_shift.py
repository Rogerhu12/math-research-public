"""Price the root evaluation of the same compact momentum on an independently chosen cut."""
import argparse,json
import numpy as np
from r508_material_scalar import Ball


def check(path,side):
    center,delta=[(4.671418214845624,2.501e-11),(6.230920331077978,4.501e-10)][side]
    with np.load(path) as z:
        t0,t1=z['times'];dt=Ball(t1)-Ball(t0);x=(Ball(center,delta+1e-14)-Ball(t0))/dt
        def norm(v):
            a=Ball(v.mag());b=a*a
            return (2.51*(b.sum()+b.at(0))/2+1e-260).sqrt()
        rec=[]
        for j,data in zip(z['orders'],z['raw']):
            a,da,b,db=[Ball(v[1]) for v in data]
            diff=b-a
            # Separate the secant from the endpoint slopes before normalization.
            c=diff-dt*da;e=dt*(db-da)
            p=a+x*(dt*da+x*(3*c-e+x*(e-2*c)))
            rate=da+x*(2*(3*c-e)+3*x*(e-2*c))/dt
            rec.append(dict(j=int(j),momentum=float(np.nextafter(norm(p).mag(),np.inf)),
                       movement=float(np.nextafter((norm(rate)*delta).mag(),np.inf))))
    return dict(side=side,rows=rec)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive');p.add_argument('side',type=int,choices=[0,1])
    a=p.parse_args();print(json.dumps(check(a.archive,a.side),separators=(',',':')),flush=True)
