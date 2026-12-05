"""Enclose the true image of each old rolling-center slab and the complete retained cap after contraction."""
import argparse
import hashlib
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,arb_poly,ctx


def ar(x):
    q=Q(x);return arb(int(q.numerator))/int(q.denominator)


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def lo(a):return float(down(float(a.lower())))
def hi(a):return float(up(float(a.upper())))


def canonical(raw,parts):
    x,y,s,b,px,py=[[Q(float(v)) for v in a] for a in np.split(raw,6)]
    K=[parts[0]]*5+parts+[parts[-1]]*5;n=len(x)
    m=[(K[j+6]-K[j])/6 for j in range(3,len(K)-9)]
    def integ(a):
        out=[Q(0)]
        for w,t in zip(m,a):out.append(out[-1]+w*t)
        return out
    v,u,bx,by=map(integ,(x,y,px,py))
    v[-1]=u[-1]=max(0,(u[-1]+v[-1])/2);bx[-1]=by[-1]=Q(0)
    def alpha(a):
        a=[max(Q(0),t) for t in a]
        return [(r-l)/w for l,r,w in zip(a,a[1:],m)]
    x,y,px,py=map(alpha,(v,u,bx,by))
    s=[max(old,abs(i),abs(j),abs(i+p),abs(j+q)) for old,i,j,p,q in zip(s,x,y,px,py)]
    b=[max(Q(0),i) for i in b]
    chk=sum(i*w for i,w in zip(x,m));assert chk==sum(j*w for j,w in zip(y,m))
    if max(s)>=Q(91,100):raise ArithmeticError('Out of smooth positive speed range')
    differences=[abs(val-Q(float(z))) for val,z in zip(x+y+s+b+px+py,raw)]
    # Integral B-spline controls include the three missing zeros at either end.
    def complete(a):return [Q(0)]*3+a+[Q(0)]*3
    def integrated(a):
        ans=[Q(0)];C=Q(float(1.485))
        for j,coef in enumerate(complete(a)):ans.append(ans[-1]+coef*(K[j+6]-K[j])/(6*C))
        return [K[0]]+K+[K[-1]],ans,6
    return [integrated(x),integrated(y),(K,complete(s),5),(K,complete(b),5)],chk/Q(float(1.485)),max(differences)


def local_poly(item,left,right):
    K,c,d=item
    k=next(i for i in range(len(K)-1) if K[i]==left and K[i+1]==right)
    net=[]
    for j in range(d+1):
        v=c[k-d:k+1].copy()
        for r,t in enumerate([left]*(d-j)+[right]*j,1):
            for h in range(d,r-1,-1):
                i=k+h-d;den=K[i+d-r+1]-K[i];w=(t-K[i])/den
                v[h]=v[h-1]*(1-w)+w*v[h]
        net.append(v[d])
    slope=d*max(abs(r-l) for l,r in zip(net,net[1:]))
    power=[];row=net
    for j in range(d+1):
        power.append(ar(math.comb(d,j)*row[0]));row=[r-l for l,r in zip(row,row[1:])]
    return arb_poly(power),ar(slope)


class Map:
    def __init__(self,raw,edges,M):
        parts=[Q(float(i)) for i in edges]
        splines,end,mv=canonical(raw,parts)
        self.position_error=hi(ar(mv));self.scale=end_arb=ar(end).cos()
        acc=ar(parts[0]);e=[];f=[];ku=[]
        for left,right in zip(parts,parts[1:]):
            terms=[local_poly(v,left,right) for v in splines];width=(right-left)/M;dw=ar(width)
            for j in range(M):
                mid=arb(2*j+1)/(2*M);values=[]
                for poly,der in terms:
                    m=poly(mid);delta=der/(2*M);values.append((m-delta).union(m+delta))
                x,y,s,b=values
                high=(1-s*s).sqrt()*((x+y)/2).cos()*(-b).exp()
                if not(high>0):raise ArithmeticError('Cannot enclose speed')
                # Lower edges and ordered upper endpoint ordinates enclose each lookup.
                e.append(lo(ar(left+j*width)));acc+=dw*high;f.append(hi(acc));ku.append(max(hi(x.cos()),hi(y.cos())))
        self.e=np.array(e);self.f=np.array(f);self.ku=np.minimum(1,np.maximum.accumulate(ku[::-1])[::-1])
        self.z0=float(edges[0]);self.z1=float(edges[-1]);self.top=acc
        self.cut_ku=hi(end_arb);self.tail=acc-ar(Q(float(edges[-1])))*end_arb
        if not(self.tail<0):raise ArithmeticError('Expected the upper disk to translate inward')

    def upper_height(self,x):
        j=np.clip(np.searchsorted(self.e,x,side='right')-1,0,len(self.f)-1)
        tail=up(hi(self.top)+up(self.cut_ku*up(x-self.z1)))
        return np.where(x<=self.z0,x,np.where(x>=self.z1,tail,self.f[j]))

    def upper_scale(self,x):
        j=np.clip(np.searchsorted(self.e,x,side='right')-1,0,len(self.f)-1)
        # Lower edge was rounded down. Select the preceding cell as well so
        # the suffix bound cannot skip a true interval containing x.
        return np.where(x<=self.z0,1.,np.where(x>=self.z1,self.cut_ku,self.ku[np.maximum(0,j-1)]))


def free(mapper,rows,angular,vertical):
    r=float(.30);items=[]
    nm=np.linspace(-1.,1.,angular+1);n0=nm[:-1];n1=nm[1:]
    assert angular==2**round(np.log2(angular))
    absmin=np.maximum(0,np.maximum(n0,-n1));nh=up(np.sqrt(np.maximum(0,up(1-down(absmin**2)))))
    for idx,L,H,old,*_ in rows:
        # The analytic receiver and clean jet transfers increase the upper
        # bound on each old center's origin radius by less than 5e-9.
        Rc=up(up(old+5.e-9)-r)
        line=np.linspace(L,H,vertical+1)
        # Floating linspace endpoints are enlarged in both directions at
        # every common boundary, irrespective of their internal rounding.
        zl=down(line[:-1,None]);zh=up(line[1:,None])
        planar=up(np.sqrt(np.maximum(0,up(up(Rc*Rc)-down(zl**2)))))
        xb=up(planar+up(r*nh))
        z0=down(zl+down(r*n0));z1=up(zh+up(r*n1))
        abslo=np.maximum(0,np.maximum(z0,-z1));abshi=np.maximum(-z0,z1)
        k=mapper.upper_scale(abslo);h=mapper.upper_height(abshi)
        val=up(np.sqrt(up(up(up(k*xb)**2)+up(h*h))))
        # Independent bound transferring the old center and its r-ball
        # through the proved 1-Lipschitz map.
        kt=mapper.upper_scale(zl);ft=mapper.upper_height(zh)
        cn=up(r+up(np.sqrt(up(up(up(kt*planar)**2)+up(ft*ft)))))
        total=np.minimum(val,cn);total=np.minimum(total,up(Rc+r))
        u,v=np.unravel_index(total.argmax(),total.shape)
        items.append(dict(i=int(idx),upper=float(total[u,v]),Z=[float(zl[u,0]),float(zh[u,0])],
                          normal_z=[float(n0[v]),float(n1[v])]))
    return items


def elliptic(v,h):
    sn,cs=v.sin(),v.cos();m=v;q=v;p=arb(1);c=arb(1)/2
    for j in range(1,42):
        m=((2*j-1)*m-sn**(2*j-1)*cs)/(2*j)
        p*=h*h;q-=c*p*m;c*=arb(2*j-1)/(2*j+2)
    rat=(h*sn)**2;tail=abs(v)*rat**42/(1-rat)
    return (q-tail).union(q+tail)


def receiver(M,count):
    S,h,H=map(lambda x:ar(Q(float(x))),(1.10,.69,1.44));O=H-S*h;r=ar(Q(float(.30)))
    v=ar(Q(float(.83+.006)));w=ar(Q(float(.0045)));g=h*v.sin();C=(1-g*g).sqrt();B=C-w
    rden=(h*h-1+C*C).sqrt();R=S*C/rden;Rp=S*(h*h-1)/rden**3;Rpp=-3*S*(h*h-1)*C/rden**5
    a0=S*h*v.cos();b=(a0-w*(R/2-w*Rp/7+5*w*w*Rpp/168))/(C-w/2)
    # Every retained point with center height at least ZR is translated
    # homothetically. The azimuthal radius is <= Sh on the hard cap,
    # <=a0/B on its taper, and b on its circular remainder.
    maxra=(S*h).max(a0/B).max(b);zr=arb('0.8405088216810488')
    minm=(zr-O)/(maxra-r);min_z=zr+r*minm
    if not(min_z>ar(Q(float(.923)))):raise ArithmeticError('The actual full cap does not lie in the stated similarity region')
    k=M.scale;V=k*O+M.tail
    if not(V>0):raise ArithmeticError('The maximizing receiver direction changes')
    p=[arb(0) for _ in range(8)]
    for i,chi in enumerate((0,0,0,10,-15,6)):
        for j,d in enumerate((R-w*Rp+w*w*Rpp/2-b,w*Rp-w*w*Rpp,w*w*Rpp/2)):p[i+j]+=chi*d
    pp=[arb(0) for _ in range(9)]
    for j,val in enumerate(p):
        for i in range(j+1):pp[i+1]+=val*math.comb(j,i)*(-B)**(j-i)/w**j
    def prim(t):
        s,c=t.sin(),t.cos();m=[t,s]
        for i in range(2,len(pp)):m.append((c**(i-1)*s+(i-1)*m[i-2])/i)
        return sum(y*z for y,z in zip(m,pp))
    ga=g.asin();gb=B.acos();start=prim(ga);xg=S*elliptic(v,h)
    def taper(t):
        c=t.cos();u=(c-B)/w
        return (xg+b*(t.sin()-g)+prim(t)-start,b*c+w*sum(z*u**(j+1)/(j+1) for j,z in enumerate(p)))
    hard=arb(0);smooth=arb(0);last=taper(ga)
    for i in range(count):
        vl=v*i/count;vr=v*(i+1)/count
        hard=hard.max(((k*S*elliptic(vr,h))**2+(V+k*S*h*vl.cos())**2).sqrt())
        nxt=taper(ga+(gb-ga)*(i+1)/count)
        smooth=smooth.max(((k*nxt[0])**2+(V+k*last[1])**2).sqrt());last=nxt
    xc=last[0]-b*gb.sin();th=(k*xc/V).atan()
    if not(th>gb and O+(b-r)*th.cos()>arb('0.8405088216810491')):raise ArithmeticError('Maximum not in retained circle')
    bulk=k*b+((k*xc)**2+V**2).sqrt()
    return dict(hard=hi(hard),taper=hi(smooth),circular=[lo(bulk),hi(bulk)],minimum_retained_z=lo(min_z))


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=192;op=cfg['diameter']
    old=json.loads((args.input/'bounds'/'summary.json').read_bytes())
    if len(old['actual_rows'])!=57:raise ArithmeticError('Incomplete old center support')
    ret=json.loads((args.input/'contracted'/'summary.json').read_bytes())
    out=dict(status='running',bodies=[]);dest=args.out/'summary.json'
    for tag in op['fields']:
        with np.load(args.input/'contracted'/tag) as arr:
            raw=arr['controls'];edges=arr['knots']
        M=Map(raw,edges,op['subdivisions']);parts=free(M,old['actual_rows'],op['normal_subdivisions'],op['height_subdivisions'])
        cap=receiver(M,op['receiver_subdivisions']);fr=max(q['upper'] for q in parts)
        R=max(fr,cap['hard'],cap['taper'],cap['circular'][1],1.395657)
        a=dict(field=tag,cap=cap,free_bound=fr,all_free=parts,cap_scale=[lo(M.scale),hi(M.scale)],
               changed_tail=[lo(M.tail),hi(M.tail)],canonical_control_change=M.position_error,
               diameter_lower=down(2*cap['circular'][0]),diameter_upper=up(2*R),
               root_macro_pays=bool(up(.3*up(2*R))<.85167130355317))
        # The certified opposite receiver points need only the analytical
        # spindle's own two symmetries, independently of the free mesh.
        out['bodies'].append(a);out['seconds']=time.perf_counter()-tic
        dest.write_text(json.dumps(out,allow_nan=False)+'\n')
    out['status']='complete';dest.write_text(json.dumps(out,allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
