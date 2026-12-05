"""Correlated Bernstein restrictions and the moving cap frame for complete transition-box curvature bounds."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_enclose_the_entire_moving_cap_and_fourier_difference_in_three_coordinates_in_both_spindle_transition_belts as mixed

ref,rim,c,a=mixed.ref,mixed.rim,mixed.c,mixed.a
av=a.av
vec=mixed.vec
zero=arb(0)


class Jet:
    """An Arb value with its three real first derivatives, ordered time, meridian, longitude."""
    def __init__(self,x,d=None):
        self.v=x if isinstance(x,arb) else arb(x)
        self.d=vec((zero,zero,zero) if d is None else d)
    @staticmethod
    def cast(x):return x if isinstance(x,Jet) else Jet(x)
    def __add__(self,b):
        b=self.cast(b);return Jet(self.v+b.v,self.d+b.d)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d)
    def __sub__(self,b):return self+(-self.cast(b))
    def __rsub__(self,b):return self.cast(b)+(-self)
    def __mul__(self,b):
        b=self.cast(b);return Jet(self.v*b.v,self.d*b.v+b.d*self.v)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=self.cast(b);return Jet(self.v/b.v,(self.d-b.d*(self.v/b.v))/b.v)
    def __rtruediv__(self,b):return self.cast(b)/self
    def sqrt(self):
        z=self.v.sqrt();return Jet(z,self.d/(2*z))
    def sin(self):return Jet(self.v.sin(),self.d*self.v.cos())
    def cos(self):return Jet(self.v.cos(),-self.d*self.v.sin())
    def atan(self):return Jet(self.v.atan(),self.d/(1+self.v**2))


def cap_frame(pose,S,theta,angle,side):
    hv,k,R,hp,kp,omega=pose
    h=Jet(hv,(hp,zero,zero));scale=Jet(S)
    th=Jet(theta,(zero,-side/S,zero));beta=Jet(side*angle-k,(-kp,zero,side))
    sn,co=th.sin(),th.cos();sb,cb=beta.sin(),beta.cos()
    x=sn*cb;d=(1-x*x).sqrt();dh=(1-h*h*x*x).sqrt()
    psi=(sn*sb/co).atan()/h;cp,sp=psi.cos(),psi.sin()
    xs=-side*co*cb/scale;xu=-side*sn*sb
    ps=-side*sb/(scale*h*d*d);pu=side*sn*co*cb/(h*d*d)
    def spatial(dx,dp):
        dz=-x*dx/d
        return vec([scale*dh/d*dx,scale*h*(dz*sp+d*cp*dp),scale*h*(dz*cp-d*sp*dp)])
    def ambient(local):
        val=vec(z.v for z in local)
        derivatives=[vec(z.d[i] for z in local) for i in range(3)]
        derivatives[0]+=np.cross(omega,val)
        return [mixed.apply(R,row) for row in [val,*derivatives]]
    p,u=spatial(xs,ps),spatial(xu,pu)
    normal=vec((h*x,dh*sp,dh*cp))
    k1=h*d/(scale*dh);k2=dh/(scale*h*d);P=scale*sn;Ps=-side*co
    def second(dx,dy,px,py):
        return -scale*scale*(k1*dx*dy/(d*d)+k2*(h*d)*(h*d)*px*py)
    b11=second(xs,xs,ps,ps);b12=second(xs,xu,ps,pu);b22=second(xu,xu,pu,pu)
    ss=vec(z*b11 for z in normal)
    su=vec(z*b12+w*Ps/P for z,w in zip(normal,u))
    uu=vec(z*b22-w*P*Ps for z,w in zip(normal,p))
    jets=[ambient(row) for row in (p,u,ss,su,uu)]
    frame=[jets[0][0],jets[1][0]/P.v,ambient(normal)[0]]
    return jets,frame,[b11.v,b12.v,b22.v],P.v,Ps.v


def restrict_rational(values,l,r):
    n=len(values)-1;result=[]
    for i in range(n+1):
        rows=values
        for x in [l]*(n-i)+[r]*i:rows=(1-x)*rows[:-1]+x*rows[1:]
        result.append(rows[0])
    return np.stack(result)


def restrict_integer(q,e,axis,l,r):
    v=np.moveaxis(q,axis,1)
    out,err=mixed.clip.restricted_coefficients(v[None],e,l,r)
    return np.moveaxis(out[0],1,axis),err


def trig_table(u,n):
    table=[]
    for p in range(4):
        rr=[]
        for k in range(n):
            x=u*k+arb.pi()*p/2
            pair=[]
            for z in (x.cos(),-x.sin()):
                q=int(float(z)*c.T)
                if not abs(z-arb(q)/c.T)<arb(2)/c.T:raise ArithmeticError('unresolved direction')
                pair.append(q)
            rr.extend(pair)
        table.append(np.array(rr,dtype=np.int64)[:,None])
    return table


class FourierPatch:
    def __init__(self,raw,errors,span_t,span_s,t,s,angle):
        ta,tb=span_t;sa,sb=span_s
        self.tscale=tb-ta;self.sscale=sb-sa;self.cache={}
        self.raw=raw;self.errors=errors
        self.axes=[((t[0]-ta)/(tb-ta),(t[1]-ta)/(tb-ta)),
                   ((s[0]-sa)/(sb-sa),(s[1]-sa)/(sb-sa))]
        u0,u1=angle
        self.du=av((u1-u0)/2)
        self.trig=[trig_table(av(w),raw[0].shape[-3]) for w in (u0,(u0+u1)/2,u1)]

    def coeff(self,ns,nt):
        if (ns,nt) in self.cache:return self.cache[ns,nt]
        j=min(ns,2);q=self.raw[j];er=self.errors[j];factor=F(1)
        if ns>2:
            nr=q.shape[1]-1;q=nr*np.diff(q,axis=1);er=2*nr*er;factor/=self.sscale
        if nt:
            n=q.shape[0]-1;q=n*np.diff(q,axis=0);er=2*n*er;factor/=self.tscale
        for axis,(l,r) in enumerate(self.axes):q,er=restrict_integer(q,er,axis,l,r)
        mid=mixed.midpoint_integer(mixed.midpoint_integer(q,0),1)
        em=er+q.shape[0]+q.shape[1]-2
        result=(q,er,mid,em,av(factor))
        self.cache[ns,nt]=result
        return result

    def at(self,ns,p,nt=0,center=False):
        q,er,mid,em,fac=self.coeff(ns,nt)
        def values(v,e,which):
            z=c.angular(v,e,p,self.trig[which],1)
            return mixed.boxvec(z,0)
        if center:return values(mid,em,1)*fac
        left=values(q,er,0);right=values(q,er,2)
        # Each Bernstein control is Fourier in u. Its chord interpolation has
        # error <= |u1-u0|^2 sup|f_uu|/8. Convex weights in t,s remain common.
        m=np.abs(q).reshape(-1,*q.shape[-3:]).max(axis=0)+er
        order=np.arange(q.shape[-3],dtype=object)**(p+2)
        d2=np.sum(m.astype(object)*order[:,None,None],axis=(0,2))
        return vec(x.union(y)+mixed.normbox(self.du**2*int(k)/(2*a.Q)) for x,y,k in zip(left,right,d2))*fac


def project(frame,v):
    return vec(sum(x*y for x,y in zip(row,v)) for row in frame)


class Data:
    def __init__(self):
        with np.load('input/movie-0.npz') as z:
            self.ts=list(map(a.frac,z['times']));self.ss=list(map(a.frac,z['s']))
            self.S,self.pole,self.inner,self.outer=[a.frac(z[k]) for k in ('S','pole','inner','outer')]
            m=a.spline_controls(z['times'])
            self.poses=[tuple(m@a.fractions(z[f'{k}_{i}']) for k in ['C','quat','h_phase_yaw']) for i in (0,1)]
        with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
            self.raw=[z[f'field_{i}'] for i in range(3)];self.er=[z[f'error_{i}'] for i in range(3)]
            self.ix=z['radial_indices'];self.lookup={int(k):i for i,k in enumerate(self.ix)}
        with np.load('repaired/normal-fields.npz') as z:self.rows=z['rows'];self.cw=z['coefficients']

    def cell(self,side,ep,ri,t,s,u):
        ta,tb=self.ts[ep:ep+2];sa,sb=self.ss[ri:ri+2];ct,qu,par=self.poses[(1+side)//2]
        index=self.lookup[ri]
        raw=[q[ep,:,index].copy() for q in self.raw];er=[q.copy() for q in self.er]
        co=np.array([int(v*a.Q) for v in ct[ep].flat],dtype=np.int64).reshape(4,3)
        raw[0][:,:,0,:,0]-=co[:,None,:];er[0][0,:,0]+=1
        patch=FourierPatch(raw,er,(ta,tb),(sa,sb),t,s,u)
        mid=lambda box:(box[0]+box[1])/2
        qt=restrict_rational(qu[ep],(t[0]-ta)/(tb-ta),(t[1]-ta)/(tb-ta))
        pr=restrict_rational(par[ep],(t[0]-ta)/(tb-ta),(t[1]-ta)/(tb-ta))
        if t[0]==t[1]:
            raise ValueError('positive cell required')
        pose=mixed.hpose(qt,pr,t[0],t[1])
        center=(mid(t)-ta)/(tb-ta)
        def pose_at(val):return np.repeat(restrict_rational(val[ep],center,center)[:1],4,axis=0)
        p0=mixed.hpose(pose_at(qu),pose_at(par),ta,tb)
        S=av(self.S);theta=(self.pole-side*mid(s))/self.S
        th=rim.box(*sorted((self.pole-side*z)/self.S for z in s));angle=rim.box(*u)
        cj,frame,second,P,Ps=cap_frame(pose,S,th,angle,side)
        c0,_=mixed.cap(p0,S,av(theta),av(mid(u)),side,128,True)
        cp0=mixed.cap(p0,S,av(theta),av(mid(u)),side,128,False)
        _,cpt=mixed.cap(pose,S,th,angle,side,64,True)
        seq=[(1,0),(0,1),(2,0),(1,1),(0,2)]
        half=vec(av((box[1]-box[0])/2) for box in (t,s,u))
        def vary(v,grads):
            return v+vec(mixed.normbox(sum(abs(g[i])*h for g,h in zip(grads,half))) for i in range(3))
        diff=[]
        for i,(j,p) in enumerate(seq):
            value=patch.at(j,p,center=True)-c0[i]
            grad=[patch.at(j,p,nt=1)-cj[i][1],patch.at(j+1,p)-cj[i][2],patch.at(j,p+1)-cj[i][3]]
            diff.append(vary(value,grad))
        dp=vary(patch.at(0,0,center=True)-cp0,[patch.at(0,0,nt=1)-cpt,diff[0],diff[1]])
        w=(th-av(self.inner))/av(self.outer-self.inner);ws=-side/av(self.S*(self.outer-self.inner))
        weight=w**3*(10-15*w+6*w**2);w1=30*w**2*(1-w)**2*ws;w2=60*w*(1-w)*(1-2*w)*ws**2
        ds,du,dss,dsu,duu=diff
        error=[ds*weight+dp*w1,du*weight,dss*weight+ds*(2*w1)+dp*w2,dsu*weight+du*w1,duu*weight]
        for row,b in zip(self.rows,self.cw):
            if not b:continue
            cs,ww,ctt,wt=map(a.frac,[row[0],row[3],row[2],row[5]])
            if s[0]>=cs+ww or s[1]<=cs-ww or t[0]>=ctt+wt or t[1]<=ctt-wt:continue
            ang=angle-av(a.frac(row[1]))
            trig=tuple(tuple(np.array([v]) for v in mixed.limits(z)) for z in (ang.sin(),ang.cos()))
            corr=ref.bump(ref.exact_box(*t),ref.exact_box(*s),trig,row)
            if corr is not None:
                for i,v in enumerate(corr):error[i]+=mixed.boxvec(ref.add_vector(v,row[8:11],b),0)
        ps,pu,ssv,suv,uuv=error
        E=[project(frame,ps),project(frame,pu/P),project(frame,ssv),
           project(frame,(suv-pu*(Ps/P))/P),project(frame,(uuv+ps*(P*Ps))/(P*P))]
        E[0][0]+=1;E[1][1]+=1
        E[2][2]+=second[0];E[3][2]+=second[1]/P;E[4][2]+=second[2]/P**2
        boxes=[mixed.arbs_to_box([row]) for row in E]
        def passes(b):return bool(c.curv(*boxes,b)[0])
        left=0.;right=2.
        if not passes(right):return None
        for _ in range(16):
            b=(left+right)/2
            if passes(b):right=b
            else:left=b
        return right

    def bound(self,side,t,s,u):
        t=(max(t[0],F(0)),min(t[1],F(1)))
        end=sorted(side*(self.pole-self.S*x) for x in (self.inner,self.outer))
        s=(max(s[0],end[0]),min(s[1],end[1]))
        vals=[]
        for ep,(ta,tb) in enumerate(zip(self.ts[:-1],self.ts[1:])):
            tl,tr=max(ta,t[0]),min(tb,t[1])
            if tl>=tr:continue
            for ri in self.ix:
                sa,sb=self.ss[ri:ri+2];sl,sr=max(sa,s[0]),min(sb,s[1])
                if sl>=sr:continue
                kk=self.cell(side,ep,ri,(tl,tr),(sl,sr),u)
                if kk is None:return None
                vals.append(kk)
        if not vals:return None
        return max(vals)


def run(cfg,out):
    ctx.prec=136
    data=Data()
    saved=json.loads(Path('hot/summary.json').read_text())
    report=dict(input=47495688726,centers_source=47509543207,boxes=[])
    def save(): (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for side in saved['sides']:
        for j,point in enumerate(side['refined']):
            center=list(map(a.frac,[point['time'],point['s'],point['u']]))
            for width in cfg['radii']:
                w=F(width)
                intervals=[(x-b*w,x+b*w) for x,b in zip(center,[F(1),F(1),F(5,2)])]
                upper=data.bound(side['side'],*intervals)
                row=dict(side=side['side'],index=j,center=[float(x) for x in center],radius=width,
                         upper=upper,passes=upper is not None and upper<1.3875)
                report['boxes'].append(row);save()
                print('TRUE_CENTERED_DIFFERENCE_BOX',json.dumps(row),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
