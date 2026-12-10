"""Integral and launch bounds at candidate northern cut times on the true two-turn metric."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
from r634_rational_two_physical_cauchy_legs import Q,lo,hi,up,down,divu,sl,su,eu,fp

def run(root):
    def data(f,h):
        raw=(root/f).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==h
        return root/f
    a=np.load(data('physical-slopes.npy','ff832e0317f504dbe70be15e72a8cfee4f73340f649110204bb67a5406d7586c'))
    clock=json.loads(data('r607-wave-clock.json','c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599').read_bytes())
    L,R=[np.array([v[k] for v in clock]) for k in ('l','r')]
    mid=5.45176731631273
    targets=[6.22,6.223,6.224,6.225,6.226,6.227,6.228,6.229,6.23]
    nodes=np.unique(np.r_[a[:,0],a[:,1],L,R,mid,targets])
    nodes=nodes[(nodes>=a[0,0])&(nodes<=a[-1,1])]
    x,y=nodes[:-1],nodes[1:]
    i0,i1=[np.searchsorted(z,x,'right')-1 for z in (a[:,0],L)]
    assert (i0>=0).all() and (i1>=0).all() and (a[i0,1]>=y).all() and (R[i1]>=y).all()
    U=rate=0;mass=[0,0];log=[]
    for i,(j,k) in enumerate(zip(i0,i1)):
        v=clock[k];r=a[j];h=hi(float(y[i]))-lo(float(x[i]));l=lo(float(y[i]))-hi(float(x[i]))
        u=hi(v['u'][1]);p=hi(r[19])
        U+=up(h,up(u,p))
        if x[i]<mid:continue
        e=hi('.000087058');m=hi(max(r[2:4]));p+=up(e,2*m+e)
        n0,n1=lo(v['q'][0]),hi(v['q'][1]);qt=hi(v['qt'][1])
        mix=max(0,u+divu(qt,2*(n1 if qt<0 else n0)))
        if x[i] in targets:
            assert n0>0
            log.append([float(x[i]),-fp(-sl(n0)),fp(su(n1)),-fp(-(lo(r[8])-divu(e,sl(n0)))),
                        fp(hi(r[21])+divu(e,sl(n0))),fp(m+e),fp(up(hi('2.36'),eu(rate))),mass[:]])
        rate+=up(h,mix+up(u,5*p+up(m+e,m+e)))
        mass[0]+=down(l,sl(max(0,n0)))
        mass[1]+=up(h,su(max(0,n1)))
    assert len(log)==len(targets)
    print('log-cost',fp(U),'full north slope-ratio',fp(up(hi('2.36'),eu(rate))))
    for row in log:
        r=row.pop()
        print('launch',*row,'remaining',-fp(r[0]-mass[0]),fp(mass[1]-r[1]))

if __name__=='__main__':run(Path(sys.argv[1]))
