"""A directed upper path, a closed period calibration and an exhaustive homology covering on one fixed g."""
from pathlib import Path
from fractions import Fraction as F
import math
import json
import time
import numpy as np
from flint import arb
import r940_enclose_the_curvature_and_positive_gaussian_area_of_the_complete_fourier_and_quintic_torus_metric as core
Ball,Jet=core.Ball,core.Jet

def hi(q):return core.up(q.m+q.r)
def lo(q):return core.dn(q.m-q.r)
def exactball(x):
    z=float(x);return Ball(z,abs(z)*1.e-15+1e-275)


class Cal:
    def __init__(self,k,c,n,m):
        self.modes=k.astype(int);self.c=c;self.n=n;self.m=m
        x,y=self.modes.T
        self.x=core.roots(n,x);self.y=core.roots(m,y);a=len(x)
        self.w=(c[:a]-1j*c[a:2*a])
        self.xd=(1j*np.pi/n)*x;self.yd=(1j*np.pi/m)*y
        self.lim={};self.cf={}
        for axis in (0,1):
            f=self.w*(2j*np.pi*self.modes[:,axis])
            for i in range(5):
                for j in range(5-i):
                    v=f*self.xd**i*self.yd**j
                    self.cf[axis,i,j]=v
                    self.lim[axis,i,j]=float(core.up((abs(v.real)+abs(v.imag)).sum()*(1+1e-12)+1e-260))
    def fields(self,x,y):
        z=self.x[x]*self.y[y];ret=[]
        for axis in (0,1):
            center={}
            for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]:
                s=self.lim[axis,i,j];a=Ball((z@self.cf[axis,i,j]).real,core.widen(3e-11*s+1.e-250))
                if i+j==0:a=a+self.c[-2+axis]
                center[i,j]=a
            box={}
            for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
                d=center[i,j];old=center[i+1,j].mag()+center[i,j+1].mag()
                a=self.lim[axis,i+2,j]+2*self.lim[axis,i+1,j+1]+self.lim[axis,i,j+2]
                box[i,j]=Ball(d.m,core.widen(d.r+old+.5*a))
            ret.append((center,box))
        return ret


def price(c,f,isbox,axis,smin):
    trans=[(0,0),(1,0),(0,1)]+([(2,0),(1,1),(0,2)] if isbox else [])
    xyz=[Jet([c[key][i] for key in trans]) for i in range(4)];x,b,z,v=xyz
    if axis==0:p=Jet([Ball(1.)]+[Ball(0.)]*(len(trans)-1));q=Jet([Ball(0.)]*len(trans))
    else:p,q=[Jet([a[isbox][key] for key in trans]) for a in f]
    a=p/x.exp();d=(q-a*b)/z.exp()
    return (a*a+d*d)*(-2*v).exp()*smin.inv()


def run_cal(inp,ctrl,modes,c,sc,target):
    rx,ry=ctrl.shape;x,y=np.indices((rx,ry)).reshape(2,-1);area=F(0);mx=[0.,0.];hist=[]
    for lev in range(7):
        sub=2**lev;ev=core.Coeff(inp,ctrl,sub);cf=Cal(modes,c,ev.nx,ev.ny);pending=[];last=lev==6 or len(x)>600000
        for i in range(0,len(x),600):
            a,b=x[i:i+600],y[i:i+600];C,B=ev.values(a,b);f=cf.fields(a,b)
            ub=[]
            for coord in (0,1):
                v=price(C,f,False,coord,sc);w=price(B,f,True,coord,sc)
                t=v.d[0];r=core.widen(t.r+v.d[1].mag()+v.d[2].mag()+.5*(w.d[3].mag()+2*w.d[4].mag()+w.d[5].mag()))
                ub.append(core.up(np.minimum(t.m+r,hi(w.d[0]))))
            ok=(ub[0]<(1/target)**2)&(ub[1]<(float(c[-1])/target)**2)
            if last:ok[:]=True
            if ok.any():
                for q in (0,1):mx[q]=max(mx[q],float(ub[q][ok].max()))
                area+=F(int(ok.sum()),int(ev.nx*ev.ny))
            pending.append(np.stack([a[~ok],b[~ok]],axis=1))
        p=np.vstack(pending);hist.append([sub,len(x),len(p),mx.copy()])
        print('TRUE PERIOD ENCLOSURE',hist[-1],flush=True)
        if not len(p):break
        x=np.repeat(2*p[:,0],4)+np.tile([0,0,1,1],len(p));y=np.repeat(2*p[:,1],4)+np.tile([0,1,0,1],len(p))
    if area!=1:raise ArithmeticError(('lost calibration cells',str(area)))
    bounds=[core.dn(1/(math.sqrt(mx[0])*(1+1e-13))),core.dn(float(c[-1])/(math.sqrt(mx[1])*(1+1e-13)))]
    return bounds,hist


def cut(a,b,n):
    if a>b:a,b=b,a
    return range(math.floor(a*n)+1,math.ceil(b*n))

def curve_bound(inp,ctrl,C,w,sc,sub):
    Q=2**32;N=1024;u=np.arange(N)/N;K=np.arange(1,(len(C)-1)//2+1);phase=2*np.pi*u[:,None]*K
    H=np.column_stack([np.ones(N),np.cos(phase),np.sin(phase)]);pos=np.rint(Q*(u[:,None]*w+H@C)).astype(np.int64)
    pos=np.vstack([pos,pos[0]+Q*w]);ev=core.Coeff(inp,ctrl,sub);cells=[];vel=[];sizes=[]
    for a,b in zip(pos[:-1],pos[1:]):
        x,y=(F(int(i),Q) for i in a);dx,dy=(F(int(i),Q) for i in b-a)
        parts={F(0),F(1)}
        if dx:parts.update((F(q,int(ev.nx))-x)/dx for q in cut(x,x+dx,int(ev.nx)))
        if dy:parts.update((F(q,int(ev.ny))-y)/dy for q in cut(y,y+dy,int(ev.ny)))
        t=sorted(parts)
        if t[0]!=0 or t[-1]!=1:raise ArithmeticError('loop partition')
        for left,right in zip(t,t[1:]):
            mid=(left+right)/2;cells.append([int(math.floor((x+dx*mid)*ev.nx)%ev.nx),int(math.floor((y+dy*mid)*ev.ny)%ev.ny)])
            vel.append([float(dx),float(dy)]);sizes.append(float(right-left)*(1+1.e-14))
    cells=np.asarray(cells);vel=np.asarray(vel);sizes=np.asarray(sizes);total=0.
    for g in np.array_split(np.arange(len(cells)),max(1,math.ceil(len(cells)/512))):
        B=ev.values(cells[g,0],cells[g,1])[1][0,0];x,b,z,v=B
        i=x.exp()*vel[g,0]+b*vel[g,1];j=z.exp()*vel[g,1];q=hi((i*i+j*j)*(2*v).exp()*sc)
        total=core.up(total+core.up(float(np.sum(sizes[g]*np.sqrt(q)))*(1.+2e-13)))
    return float(total),len(cells),pos


def main():
    tic=time.monotonic();q=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
    z=np.load(next(Path('calibration').rglob('actual-coercive-closed-period-form-and-three-gram-metric.npz')))
    stats=json.loads(next(Path('calibration').rglob('real-material-period-calibration-enrichment.json')).read_text())
    cert=json.loads(next(Path('whole-cert').rglob('complete-area-and-curvature-certificate-for-the-new-resolvent-torus-target.json')).read_text())
    a,b=map(F,cert['true_scale']);v=q['controls'];c=q['base'];p=z['short_form'];d=min(5.97,float(stats['realized_short_calibration'])-.003)
    lb,h=run_cal(c,v,z['modes'],p,exactball(a),d)
    U,edges,pos=curve_bound(c,v,z['polygon_clock'],z['w'],exactball(b),8)
    T=arb(2)*arb.pi()*arb(94906)/100000
    if not(arb(59631)/10000<T and T<arb(59632)/10000):raise ArithmeticError('Fenchel threshold')
    result=dict(horizontal_comass_length_lower=float(lb[0]),vertical_comass_length_lower=float(lb[1]),
             all_nonzero_homotopy_systole_lower=float(min(lb)),one_closed_nontrivial_material_polygon_upper=U,
             threshold_94906='between 5.9631 and 5.9632',lower_exceeds_work_threshold=bool(min(lb)>5.9632),
             lower_bound_requested=d,loop_segments=edges,coverage='1',levels=h,seconds=time.monotonic()-tic)
    np.savez_compressed('actual-dyadic-essential-polygon-and-certified-period-calibration.npz',vertices=pos,denominator=2**32,modes=z['modes'],form=p)
    Path('whole-homotopy-length-window-on-the-precise-prescribed-area-target.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
