"""Continuous angle/time cap flux residuals for exact dyadic Bernstein trials."""
import argparse, hashlib, json
from math import comb
from fractions import Fraction
from pathlib import Path
import numpy as np
from r508_material_scalar import Scalar,Ball,root_table,ballstack,dot_matrix
from r508_material_taylor import Taylor,poly,addcost
from r508_material_field import scalar_fields,centered
from verified_material_wave_panels import basis,ScalarAngular

def upward(x):return float(np.nextafter(x,np.inf))
def lower(x):return float(np.nextafter(x,-np.inf))
def mag(x):return Ball(float(np.max(x.mag())))
def interval(a,b):return Ball.endpoints(float(a),float(b))
def power_table(d):
    # Coefficients of the exact Bernstein basis at (1+x)/2.
    return np.array([[comb(d,i)*sum(comb(i,l)*comb(d-i,k-l)*(-1)**(k-l)
                         for l in range(max(0,k+i-d),min(i,k)+1))/2**d
                       for i in range(d+1)] for k in range(d+1)])
def jet(poly_rows,x,width):
    d=len(poly_rows)-1
    return poly(poly_rows,x),poly([poly_rows[k]*k*2/width for k in range(1,d+1)],x)
def real_rms(z,N):
    a=Ball(z.rng().mag());return (a*a).sum()/N
def weighted_square(z,wt,N,alias=1e-25):
    # Quadrature of |z|^2 is exact before multiplication by wt.
    a=Ball(z.rng().mag());return ((a*a)*(wt+alias)).sum()/N
def safe_sqrt(z):
    x=float(z.mag());return Ball(upward(np.sqrt(x))+1e-280)
def hull(x,y):
    return interval(min(float(x.c-x.r),float(y.c-y.r)),max(float(x.c+x.r),float(y.c+y.r)))

class Fields:
    def __init__(self,path,N,cs):
        d=np.load(path);self.h=d['u'];self.F=d['flux'];self.grid=d['grid'];self.orders=list(d['orders'])
        self.base={};self.N=N
        if self.h.shape[2]>65 or self.F.shape[2]>145 or N not in (2048,4096):raise ValueError('angular degree or quadrature')
        self.b=[basis(self.h.shape[2]-1,N,cs,3),basis(self.F.shape[2]-1,N,cs,2)]
        for v in (self.h,self.F):
            if not np.array_equal(v[1:,0],v[:-1,-1]):raise ValueError('discontinuous flux or trial')
            if np.any(v[-1,-1]):raise ValueError('nonzero far trace')
        h=self.h[0,0]
        if 'boundary' in d:
            expected=d['boundary']
        else:
            expected=np.zeros_like(h)
            for k,j in enumerate(self.orders):expected[j,k]=1
        if not np.array_equal(h,expected):raise ValueError('wrong near trace')
        self.pi=-1
    def init(self,i,ids):
        if i==self.pi:return
        self.pi=i;self.base={}
        for f,v in enumerate((self.h,self.F)):
            d=v.shape[1]-1
            for j in ids:
                c=dot_matrix(Ball(power_table(d)),Ball(v[i,:,:,j]))
                self.base[(f,j)]=[dot_matrix(c,m) for m in self.b[f]]
    def eval(self,i,ids,l,r,mid,side,root):
        self.init(i,ids);s=2*side-1;w=Ball(self.grid[i+1])-Ball(self.grid[i])
        t=(centered(l,r,root)*s-Ball(self.grid[i]))*2/w-1.
        out=[]
        for j in ids:
            hs=self.base[0,j];ls=self.base[1,j]
            h,dh=jet([hs[0].at(k) for k in range(len(hs[0].c))],t,w)
            ha,haa=[poly([row.at(k) for k in range(len(row.c))],t) for row in hs[1:]]
            P,dtP=jet([ls[0].at(k) for k in range(len(ls[0].c))],t,w)
            Pa=poly([ls[1].at(k) for k in range(len(ls[1].c))],t)
            out.append((h,dh,ha,haa,P,dtP,Pa))
        return out

def metric(row,l,r):
    length=Ball(row['r'])-Ball(row['l'])
    mid=((Ball(l)-Ball(row['l']))+(Ball(r)-Ball(row['r'])))/length
    z=Taylor.affine(mid,(Ball(r)-Ball(l))/length);ret=[]
    rem=row['remainder']
    for key,f in zip(['u','k','lw'],[rem[0],rem[1],rem[-1]]):
        x=poly([interval(*v) for v in row[key]],z);x.e=addcost(x.e,f);ret.append(x)
    return ret[0],ret[1],ret[2].exp()
def scalar_at(AF,i,l,r,side):
    (v,a,aa,aaa),(p,pa,paa,_)=scalar_fields(AF,i,l,r,'after' if side else 'before')
    x=centered(l,r,Ball(AF.Z.times[i]))/(Ball(AF.Z.times[i+1])-Ball(AF.Z.times[i]))
    q=poly([AF.base(i)[0].at(j+2) for j in range(6)],x)
    return v,a,aa,aaa,p,pa,paa,q

def enclose(AF,trial,ids,i,j,row,l,r,side,root,energy,already_priced=()):
    orient=2*side-1;u,k,w=metric(row,l,r);J=w*w
    v,a,aa,aaa,p,pa,paa,q=scalar_at(AF,i,l,r,side)
    C=aa+u*p-J;M=pa-u*a;B=q-u*p-J;Ca=aaa+u*pa;Ma=paa-u*aa
    T=2*J*v-p*p-a*a;Ta=2*(J*a-p*pa-a*aa);Tt=2*(J*(p+2*u*v)-p*q-a*pa)
    f=B*C-M*M-k*T
    if np.min(w.rng().c-w.rng().r)<.27:raise ValueError('active radius hypothesis')
    cr=(-C).rng();tr=T.rng();wr=(T/J).rng();jr=J.rng()
    if np.any(cr.c<=cr.r):raise ValueError('positive parallel denominator')
    pp=(jr*wr*wr.sqrt()).recip()
    sweight=AF.weight*pp*cr.recip()
    sw0=AF.weight*pp*pp
    rweight=sw0/((cr*cr*tr)*(cr*cr*tr))
    fields=trial.eval(j,ids,l,r,None,side,root)
    Lmax=upward(max(0.,float((Ball(l)-root).mag()),float((Ball(r)-root).mag())))
    # Enclose exp using the correctly rounded decimal routine of Taylor.exp.
    x=Ball(Lmax);zeta=Ball((1.276001,3.043001)[side]);eta=1+zeta*2
    ep=lambda y:Taylor.const(y).exp().rng()
    alpha=(ep(eta*x)-1)/eta;beta=Ball((2.490001,4.300001)[side])*Ball((2.490001,4.300001)[side])*(ep(x)-1)
    lbound=safe_sqrt(Ball(24.10001)*Ball((1.000021,6.80001)[side])*Ball(min(float(alpha.mag()),float(beta.mag()))))
    price=[];h_norm=[];N=AF.N;weight=Ball(2.51)
    # Numerator degrees for E,R and signed energy are at most 162,552,518.
    # For N=2048, exp(-.044*(2048-1104))<1e-18.
    # Positive lower bounds also hold on the complex y strip, uniformly in time.
    ji=J.rng().recip();ja=mag(ji);j2=ja*ja;j4=j2*j2
    aliasR=1e-25 if N==4096 else (Ball(6.4e-11)*j4*j4).mag()
    aliasS=1e-25 if N==4096 else (Ball(1e-24)*j2).mag()
    fmi=Ball((2.490001,4.300001)[side])
    mtrace=safe_sqrt(Ball(51.500001)*Ball((1.000021,6.80001)[side])*ep(x)*
                     Ball(min(float(ep(2*zeta*x).mag()),float((fmi*fmi).mag()))))
    for col,(h,dh,ha,haa,P,dtP,Pa) in enumerate(fields):
        norm=lambda v:safe_sqrt(weight*real_rms(v,N))
        if col in already_priced:
            price.append((Ball(0.),Ball(0.),Ball(0.)))
            h_norm.append(tuple(norm(v) for v in (h,dh,ha)))
            continue
        E=-C*dh+orient*M*ha-P;G=-orient*M*P-k*T*ha
        Ga=-orient*(Ma*P+M*Pa)-k*(Ta*ha+T*haa)
        R=C*C*((dtP+orient*u*P)*T-1.5*orient*Tt*P)+C*T*Ga-(Ca*T+1.5*C*Ta)*G+J*C*C*(2*k*T+3*f)*h
        s=safe_sqrt(weighted_square(E,sweight,N,aliasS));s0=safe_sqrt(weighted_square(E,sw0,N,aliasS))
        b=safe_sqrt(weighted_square(R,rweight,N,aliasR))
        nh,nt,na,naa=[norm(v) for v in (h,dh,ha,haa)]
        # P is the stored numerator. The common physical flux is P*sqrt(J)/T^(3/2).
        Wlow=Ball(.63156)
        rpp=(J.rng()*Wlow*Wlow.sqrt()).recip();np0=mag(rpp)*norm(P)
        wa=Ball(31.1);npa=mag(rpp)*norm(Pa)+1.5*wa*np0
        ds=4.503e-9*nt+2.385e-9*na
        dr=.000260949*np0+1.023e-8*npa+.000602441*na+2.127e-8*naa+5.175e-7*nh
        s=s*1.000000109+4.898*ds
        price.append((s*s,lbound*(b+dr+zeta*(s0+ds)),mtrace*(b+dr+zeta*(s0+ds))))
        h_norm.append((nh,nt,na))
    energies=[];dx=Ball(r)-Ball(l)
    if energy:
        # Trapezoidal alias relative to the exact flat L2 norm of the numerator.
        ww=(J*(T/J)*(T/J).sqrt()*C*T).recip()*AF.weight
        for ia,(h,dh,ha,*_) in enumerate(fields):
            for ib in range(ia,len(fields)):
                if ia in already_priced and ib in already_priced:
                    energies.append(Ball(0.))
                    continue
                g,dg,ga,*_=fields[ib]
                n= -C*C*T*dh*dg+orient*M*C*T*(dh*ga+ha*dg)-(M*M+k*T)*T*ha*ga-J*C*(2*k*T+3*f)*h*g
                value=(n*ww).mean(N).integral(dx);tail=safe_sqrt(real_rms(n,N))*(1e-25 if N==4096 else 1e-17)
                hu,ht,ha0=h_norm[ia];gu,gt,ga0=h_norm[ib]
                fee=4.503e-9*ht*gt+2.385e-9*(ht*ga0+ha0*gt)+5.152e-8*ha0*ga0+5.175e-7*hu*gu
                plus=(dx*(fee+tail)).mag();energies.append(Ball(value.c,value.r+plus+abs(value.c)*1e-15+1e-280))
    return price,energies

def run(args):
    if args.nodes not in (2048,4096):raise ValueError('alias budget requires 2048 or 4096')
    rows=sorted([json.loads(s) for s in args.metric.read_text().splitlines()],key=lambda x:x['l'])
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    cs=root_table(args.nodes);Z=Scalar(args.data/'meta.json',args.data/'jets.bin')
    AF=ScalarAngular(Z,args.nodes,cs);T=Fields(args.trial,args.nodes,cs)
    sides=[4.671418214845624,6.230920331077978];side=args.side;sg=2*side-1;c=sides[side]
    root=Ball(c,3e-15);starts=c+sg*T.grid
    # Each physical material knot maps into this explicit tiny bracket.
    knots=np.r_[np.nextafter(starts-7e-15,-np.inf),np.nextafter(starts+7e-15,np.inf)]
    lo=min(knots);hi=max(knots)
    if rows[0]['l']>lo or rows[-1]['r']<hi:raise ValueError('metric does not include both ends')
    left=np.array([x['l'] for x in rows]);right=np.array([x['r'] for x in rows])
    points=np.unique(np.r_[knots,Z.times[(Z.times>lo)&(Z.times<hi)],left[(left>lo)&(left<hi)]])
    indices=[T.orders.index(j) for j in args.orders]
    reuse=getattr(args,'already_priced',[])
    if any(j not in args.orders for j in reuse):raise ValueError('unrecognized paired column')
    already_priced={args.orders.index(j) for j in reuse}
    def enc(b):return [float(b.c),float(b.r)]
    done=min(args.stop or len(points)-1,len(points)-1);begin=args.start
    sums=[[Ball(0.),Ball(0.),Ball(0.)] for j in indices]
    energies=[Ball(0.) for _ in range(len(indices)*(len(indices)+1)//2)]
    for n in range(begin,done):
        a,b=points[n:n+2];i=Z.times.searchsorted(a,'right')-1
        k=left.searchsorted(a,'right')-1
        if b>Z.times[i+1] or b>right[k]:raise ValueError('uncovered source data')
        bounds=[sg*(Fraction.from_float(float(x))-Fraction.from_float(float(c))) for x in (a,b)]
        rr=Fraction.from_float(3e-15)
        pmin=lower(float(min(bounds)-rr));pmax=upward(float(max(bounds)+rr))
        j0=max(0,T.grid.searchsorted(pmin,'left')-1);j1=min(len(T.grid)-2,T.grid.searchsorted(pmax,'right')-1)
        acc=None;eacc=None
        for j in range(j0,j1+1):
            v,e=enclose(AF,T,indices,i,j,rows[k],a,b,side,root,args.energy,already_priced)
            if acc is None:acc=[[z for z in vv] for vv in v];eacc=e
            else:
                acc=[[Ball(max(float(a0.mag()),float(b0.mag()))) for a0,b0 in zip(aa,bb)] for aa,bb in zip(acc,v)]
                eacc=[hull(a0,b0) for a0,b0 in zip(eacc,e)]
        if acc is None:continue
        if pmin<0 or pmax>T.grid[-1]:
            eacc=[hull(e,Ball(0.)) for e in eacc]
        dt=Ball(b)-Ball(a)
        for j in range(len(indices)):
            for h in (0,1,2):sums[j][h]=sums[j][h]+dt*acc[j][h]
        energies=[x+y for x,y in zip(energies,eacc)]
        if (n+1)%100==0:print('closed cap cells',side,n+1,'/',done,flush=True)
    out=dict(side=side,orders=args.orders,angularNodes=args.nodes,totalCells=len(points)-1,closedCells=[begin,done],
             integrals=[[enc(x) for x in z] for z in sums],bilinear=[enc(x) for x in energies],
             actualState='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
             fileSHA256={k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in [('trial',args.trial),('metric',args.metric)]})
    if reuse:
        out['alreadyPriced']=reuse
        for ii,j in enumerate(args.orders):
            if j in reuse:out['integrals'][ii]=None
        if args.energy:
            pos=0
            for ia,a in enumerate(args.orders):
                for b in args.orders[ia:]:
                    if a in reuse and b in reuse:out['bilinear'][pos]=None
                    pos+=1
    args.out.write_text(json.dumps(out,indent=2)+'\n')
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('metric',type=Path)
    p.add_argument('trial',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,required=True)
    p.add_argument('--orders',type=int,nargs='+',default=[10,13]);p.add_argument('--nodes',type=int,default=4096)
    p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int);p.add_argument('--energy',action='store_true')
    p.add_argument('--already-priced',type=int,nargs='*',default=[],
                   help='omit residuals and mutual energies of existing compact columns when pairing new tests')
    print(json.dumps(run(p.parse_args())),flush=True)
