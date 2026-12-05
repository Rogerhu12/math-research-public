"""Certify the two endpoint areas and enclosed-volume difference from the retained spatial sections, without spatial-frame ODEs."""
import json
import math
from pathlib import Path
import sys

import numpy as np
from flint import arb, acb, arb_mat, ctx

ctx.prec=100
R=arb('2.04');A=arb('1.005');TH=arb('2.14');W=arb('4.72');EDGE=arb('.048')
MID=A+1+arb('.012')-R*TH.sin()-arb('.30')*TH.cos()
L=R*TH/(1-EDGE);CUT=MID+L+arb('.30')
CENTERS=[arb(x) for x in ('-2.66','0','2.66','-3.78','-1.89','0','1.89','3.78')]
WIDTHS=[arb(x) for x in ('2.36','2.55','2.36','1.13','1.52','1.62','1.52','1.13')]
PI=arb.pi()
NUM=57
NC=[751,3577,1323,2989,2989,1323,3577,751]


def dyad(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b


def add(a,b):
    z=[arb(0)]*max(len(a),len(b))
    for i,v in enumerate(a):z[i]+=v
    for i,v in enumerate(b):z[i]+=v
    return z


def mul(a,b):
    z=[arb(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):z[i+j]+=v*w
    return z


def smul(a,v):
    return [q*v for q in a]


def val(a,x):
    z=0
    for q in a[::-1]:z=z*x+q
    return z


def der(a,step):
    return [i*a[i]/step for i in range(1,len(a))] or [arb(0)]


def smooth(a):
    b=float(val(a,arb('.5')))
    if b>=1:return [arb(1)]
    if b<=0:return [arb(0)]
    p=mul(a,a)
    return mul(mul(p,a),add([arb(10)],mul(a,add([arb(-15)],smul(a,6)))))


def polynomial_box(a,x,r):
    # Taylor at the real midpoint. The polynomial is real there and complex on the enclosing disk.
    c=val(a,x);d=0
    for k in range(1,len(a)):
        sk=val([a[i]*math.comb(i,k) for i in range(k,len(a))],x)
        d+=abs(sk).upper()*r**k
    e=arb(0,arb(d).upper())
    return acb(c+e,e)


def make_pieces():
    edges=[-CUT,CUT,arb(0)]
    for i in [MID,MID+EDGE*L,MID+(1-EDGE)*L,MID+L,arb('.78')*W,W]:
        edges.extend([-i,i])
    for c,w in zip(CENTERS,WIDTHS):edges.extend([c-w,c+w])
    vals=sorted(edges,key=float);all_edges=[]
    for x in vals:
        if not all_edges or abs(float(x)-float(all_edges[-1]))>1e-10:all_edges.append(x)
        else:assert abs(x-all_edges[-1])<arb('1e-22')
    pieces=[];mass=arb(0)
    for l,r in zip(all_edges[:-1],all_edges[1:]):
        d=r-l;s=[l,d];ab=smul(s,1 if float(l+r)>0 else -1)
        x=smul(add(ab,[-MID]),1/L)
        k=smul(mul(smooth(smul(x,1/EDGE)),smooth(smul(add([1],smul(x,-1)),1/EDGE))),1/R)
        chi=add([1],smul(smooth(smul(add(ab,[-arb('.78')*W]),1/(arb('.22')*W))),-1))
        rate=mul(chi,add([1],smul(k,-A)))
        ph=[mass]+[d*c/(i+1) for i,c in enumerate(rate)]
        mass=val(ph,arb(1));bands=[]
        for c,w in zip(CENTERS,WIDTHS):
            z=smul(add(s,[-c]),1/w);u=add([1],smul(mul(z,z),-1))
            if float(val(u,arb('.5')))>0:
                sq=mul(u,u);bands.append(mul(sq,sq))
            else:bands.append([arb(0)])
        pieces.append(dict(l=l,r=r,d=d,k=k,ph=ph,bands=bands))
    assert mass>1
    for c in pieces:
        c['ph']=add(smul(c['ph'],PI/mass),[-PI/2])
    return pieces


def linear(bands,vec):
    q=[arb(0)]
    for j,c in enumerate(vec):q=add(q,smul(bands[j],c))
    return q


class Field:
    def __init__(self,pc,raw,t):
        self.pc=pc;self.t=t;offs=0 if t==0 else 60
        old=np.array([dyad(x) for x in raw[offs:offs+30]],object).reshape(3,10)
        addp=np.array([dyad(x) for x in raw[96:]],object).reshape(5,5,3)[4*t]
        bands=pc['bands'];d=pc['d'];self.phase=pc['ph'];self.dp=der(self.phase,d)
        self.cs=[linear(bands[:3],old[:,i]) for i in range(4)]
        self.dc=[der(a,d) for a in self.cs]
        self.p=[add(linear(bands[:3],old[:,4+i]),linear(bands[3:],addp[:,i])) for i in range(3)]
        self.p[2]=add(self.p[2],[1])
        self.w=[linear(bands[:3],old[:,i]) for i in range(7,10)]
        self.gau=[dyad(x) for x in raw[90:96]]
        self.offset=add([self.gau[3]],add(smul(bands[0],self.gau[4]),smul(bands[2],self.gau[5])))
        self.doffset=der(self.offset,d)

    def data(self,x,radius=None):
        get=(lambda a:val(a,x)) if radius is None else (lambda a:polynomial_box(a,x,radius))
        F,D=get(self.phase),get(self.dp);k=get(self.pc['k']);g=self.gau
        slope=arb('.5')-self.t
        rot=slope*(g[0]*F+g[1]*(2*F).sin()+g[2]*(4*F).sin()+get(self.offset))
        drot=slope*(D*(g[0]+2*g[1]*(2*F).cos()+4*g[2]*(4*F).cos())+get(self.doffset))
        omega=[get(c) for c in self.w]
        omega[0]+=k*rot.sin();omega[1]+=k*rot.cos();omega[2]+=self.t*D+drot
        return [get(c) for c in self.cs],[get(c) for c in self.dc],[get(c) for c in self.p],omega


def norm_upper(v):
    return sum(abs(x).upper()**2 for x in v).sqrt().upper()


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]


def rotate(v,ds,k,ang,dang,sc):
    c,s=sc
    v0=[c*v[0]+s*v[1],-s*v[0]+c*v[1],v[2]]
    ds0=[c*ds[0]+s*ds[1],-s*ds[0]+c*ds[1],ds[2]]
    a,b=ang;e,f=dang;ca,sa=a.cos(),a.sin();cb,sb=b.cos(),b.sin()
    def ry(h):return [cb*h[0]+sb*h[2],h[1],-sb*h[0]+cb*h[2]]
    def rx(h):return [h[0],ca*h[1]-sa*h[2],sa*h[1]+ca*h[2]]
    u=ry(v0);un=ry(ds0);un[0]+=f*u[2];un[2]-=f*u[0]
    w=rx(u);wn=rx(un);wn[1]-=e*w[2];wn[2]+=e*w[1]
    undo=lambda h:[c*h[0]-s*h[1],s*h[0]+c*h[1],h[2]]
    return undo(w),undo(wn)


class Angular:
    def __init__(self,n):
        self.n=n;src=[2*PI*i/17 for i in range(17)];self.trigs=[[(k*x).cos() for x in src] for k in [1,3,4]]
        self.sins=[[(k*x).sin() for x in src] for k in [1,3,4]]
        ps=[];es=[]
        for i in range(NUM):
            tr=2*PI*i/NUM
            ps.append([2*sum((k*(tr-q)).sin()/k for k in range(1,8))/17 for q in src])
            es.append([(1+2*sum((k*(tr-q)).cos() for k in range(1,8)))/17 for q in src])
        self.pmat=arb_mat(ps);self.emat=arb_mat(es)
        sinc=[(PI*k/n).sin()/(PI*k/n) for k in range(1,29)]
        self.average=arb_mat([[(1+2*sum(sinc[k-1]*(2*PI*k*((arb(i)+arb('.5'))/n-arb(j)/NUM)).cos()
                                              for k in range(1,29)))/NUM for j in range(NUM)] for i in range(n)])

    def read(self,field,x):
        ang,dang,p,w=field.data(x);ev=[];dev=[]
        for j in range(17):
            y=[-self.sins[0][j],self.trigs[0][j],arb(0)];d=[arb(0)]*3
            for k,i in [(1,0),(2,2)]:
                y,d=rotate(y,d,k,ang[i:i+2],dang[i:i+2],(self.trigs[k][j],self.sins[k][j]))
            ev.append(y);dev.append(d)
        values=arb_mat(ev);Q=self.pmat*values*A;QU=self.emat*values*A;QS=self.pmat*arb_mat(dev)*A
        sample=[];vsum=arb(0)
        for j in range(NUM):
            q=[Q[j,i] for i in range(3)];u=[QU[j,i] for i in range(3)];qs=[QS[j,i] for i in range(3)]
            t=[a+b for a,b in zip(cross(w,q),qs)]
            h=cross(u,[a+b for a,b in zip(p,t)]);sample.append(h+[dot(h,h)])
            vsum+=dot(p,cross(q,u))/2+dot(q,cross(u,t))/3
        return arb_mat(sample),2*PI*vsum/NUM


def analytic(field,mid,rad):
    a,da,p,w=field.data(mid,rad)
    e=sum(abs(y.imag).upper() for y in a).exp()
    q=A*(PI/2)*e;qu=A*e;qs=q*sum(abs(y).upper() for y in da)
    pu=norm_upper(p);wu=norm_upper(w);rel=wu*q+qs
    B=(qu*(pu+rel)).upper()
    V=(2*PI*q*qu*(pu/2+rel/3)).upper()
    return B,V


def integrate(field,angular,n,target):
    partial=[arb(0)]*4;cache={};maxerr=arb(0);used=0
    def rec(left,right,depth):
        nonlocal maxerr,used
        mid=(left+right)/2;h=(right-left)/2;rho=10*h
        bound,vbound=analytic(field,mid,rho)
        # The eight positive closed Newton-Cotes weights integrate degrees 0..7 exactly.
        # The analytic Taylor tail contributes at most M*10^-8/(1-1/10) to either quadrature rule.
        factor=arb(2)/90000000
        be,ve=bound*factor,vbound*factor;se=bound**2*factor
        if (not be<target or not se<target or not ve<target*4) and depth<9:
            rec(left,mid,depth+1);rec(mid,right,depth+1);return
        assert be<target and se<target and ve<4*target,(str(be),str(se),str(ve))
        avg=None;v=arb(0)
        for j,iw in enumerate(NC):
            pt=left+(right-left)*j/7
            key=str(pt.mid())
            if key in cache:
                # The same shared endpoint, including exact rational enclosure.
                data=cache[key]
            else:
                data=angular.read(field,pt)
                if j in (0,7):cache[key]=data
            tab,vv=data;wt=arb(iw)/17280
            avg=tab*wt if avg is None else avg+tab*wt
            v+=vv*wt
        m=angular.average*avg;lb=arb(0);ub=arb(0)
        for i in range(angular.n):
            nm=sum(abs(m[i,k]).lower()**2 for k in range(3)).sqrt()
            lb+=nm-be
            ub+=(m[i,3]+se).sqrt()
        length=(right-left)*field.pc['d']
        partial[0]+=length*2*PI*lb/angular.n;partial[1]+=length*2*PI*ub/angular.n
        partial[2]+=length*(v-ve);partial[3]+=length*(v+ve)
        used+=1
    for i in range(n):rec(arb(i)/n,arb(i+1)/n,0)
    return partial,used


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);raw=np.load('previous/recover.npz')['control']
    assert len(raw)==171 and sum(NC)==17280
    for k in range(8):assert sum(NC[j]*j**k*(k+1) for j in range(8))==17280*7**k
    pieces=make_pieces();ang=Angular(cfg['angular_bins']);tot=[[arb(0)]*4 for t in range(2)]
    records=[];ct=0
    for i,pc in enumerate(pieces):
        row=[]
        for t in (0,1):
            vals,used=integrate(Field(pc,raw,t),ang,cfg['radial_bins_per_piece'],arb(cfg['analytic_normalized_target']))
            tot[t]=[a+b for a,b in zip(tot[t],vals)];ct+=used;row.append([str(v) for v in vals]+[used])
        records.append(row)
        if i%3==0:print('ARC_MOMENTS',i,len(pieces),ct,flush=True)
    low=tot[0][0]-tot[1][1];vol=tot[0][2]-tot[1][3]
    vupper=tot[0][3]-tot[1][2];ahi=tot[0][1]+tot[1][1]+arb('40.3')
    # Both true rounded caps occur twice in the denominator. Each has area below 10.075.
    # Their signed contributions cancel in the difference, and each cap pair contributes a positive volume.
    assert all(x[2]>0 for x in tot) and ahi>0
    result=dict(full_area_defect_lower=str(low),absolute_volume_difference_interval=[str(vol),str(vupper)],
          common_material_metric_error_lower=str(low/ahi),free_endpoint_bounds=[[str(v) for v in row] for row in tot],
          area_excludes_one_ppm=bool(low>ahi/10**6),distinct_volumes=bool(vol>0 or vupper<0),
          pieces=len(pieces),subpanels=ct,per_piece=records,source_zip=cfg['previous_archive_sha256'])
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('ARC_MOMENT_PROOF',json.dumps({k:v for k,v in result.items() if k!='per_piece'}),flush=True)

if __name__=='__main__':main()
