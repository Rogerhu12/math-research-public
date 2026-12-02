"""Test different spatial true-window Cauchy values for exactly the same unmarked intrinsic target."""
import argparse
import numpy as np
from monotone_fixed import FixedChart,PARS,EXPECTED,digest
from monotone_closed import P,physical_spline,true_waist,win
from monotone_shots import Shot
from monotone_splice import Metric


def run(metric,b,n,cut,rate,end):
    shot=Shot(metric,n,cut,'inner')
    z=shot.ini.copy()
    f,df=win(shot.u)
    z[:,0]=P*(1+b*df)
    z[:,2:5]=true_waist(shot.u,b)[0]
    z[:,4]=.18
    z[:,8:11]=np.c_[-np.sin(b*f),np.cos(b*f),np.zeros(n)]
    z[:,11:14]=np.c_[-np.cos(b*f),-np.sin(b*f),np.zeros(n)]
    y=0.
    index=0
    levels=[.4,.45,.475,.49,.495,.497,.498,.499,.5,.502,.505,end]
    level=0
    first7=None
    first10=None
    last=None
    rows=[]
    while y<end-1e-14:
        sl,_,a,asp,Q=metric(y)
        cs,m=z[:,0],z[:,1]
        speed=sl*np.max((abs(m)+np.sqrt(abs(Q)))/np.maximum(abs(cs),1e-25))
        step=min(1/rate,.70/max(1.,3*cut*speed),levels[level]-y)
        if step<2e-10:
            print('short step',b,y,step,flush=True)
            break
        a0=shot.rhs(y,z)
        a1=shot.rhs(y+step/2,z+step*a0/2)
        a2=shot.rhs(y+step/2,z+step*a1/2)
        a3=shot.rhs(y+step,z+step*a2)
        z+=step/6*(a0+2*a1+2*a2+a3)
        y+=step
        index+=1
        hit=abs(y-levels[level])<1e-12
        if hit or index%8==0:
            val=shot.audit(y,z)
            last=(y,*val)
            if val[1]>7.5 and first7 is None:
                first7=last
            if val[1]>10 and first10 is None:
                first10=last
            if hit:
                rows.append(last)
                level+=1
            if val[1]>20 or val[0]>.025 or not np.isfinite(val).all():
                break
    print('fixed target cuff finite scan b/angular/cut/radial-rate',b,n,cut,rate,'end',end,
          'first focal over 7.5',first7,'first over 10',first10,'last',last,'steps',index,flush=True)
    for row in rows:
        print('cuff-scan row b y Gram absK minabsC Xuerr Cmin Cmax Kg',b,*row,flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--angular',type=int,default=256)
    p.add_argument('--cut',type=int,default=127)
    p.add_argument('--rate',type=int,default=8192)
    p.add_argument('--metric-rows',type=int,default=2048)
    p.add_argument('--contact',type=int,default=0)
    p.add_argument('--b',type=float,nargs='+',default=[1e-5,.001,.005])
    p.add_argument('--end',type=float,default=.51)
    opt=p.parse_args()
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    m=Metric(FixedChart(sp,768),opt.metric_rows,opt.contact)
    for b in opt.b:
        run(m,b,opt.angular,opt.cut,opt.rate,opt.end)


if __name__=='__main__':
    main()
