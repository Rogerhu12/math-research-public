"""Unweighted cap Caccioppoli to three angular derivatives and actual moving high modes."""
import concurrent.futures
import hashlib
import gzip
import json
import math
import multiprocessing
import os
import subprocess
import threading
import tempfile
from fractions import Fraction as F
from pathlib import Path

import fourfold_codazzi_selected_body_mean as mean

adj=mean.adj
d=adj.d
poly=d.poly
TOP=d.TOP
rt=d.root
up=d.ceil160
need=d.need
WF='.github/workflows/visible-exact-selected-cap-third-angular.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-cap-third-angular-contract.md'
L=F(9,10)
R=F(25,8)
MIN_GAMMA=F('2.10')
ZERO=F(0)
ONE=F(1)
CTX=None


def field_angular(f,k,skipmean=False):
    return F(sum((4*j)**k*(2 if j else 1)*(sum(map(abs,f.rows[f.d+j]))+f.e[f.d+j])
                 for j in range(int(f.p or skipmean),f.d+1)),poly.ONE)


def cell(i):
    path,context,mom=CTX
    helper,base,drn,offs,rows,read,_=context
    _,row,pc,l,r,seg,_=mom[i]
    ix,rr,pp,ll,hh,ss,C,E,bu,fs,cap=json.loads(gzip.decompress((path/str(i)).read_bytes()))
    need((i,row,pc,l,r,seg)==(ix,rr,pp,F(ll),F(hh),ss) and l>=L,'genuine positive cap source')
    beta,K,gamma,s0=(poly.scalar(rows[row],key,l,r,read) for key in ('beta','K','gamma','s'))
    (u,v),_=poly.cubic(base,offs['base'],pc,l,r,F(helper.ALPHA),F(1))
    (du,dv),_=poly.cubic(drn,offs['direction'],pc,l,r,F(1),poly.DELTA)
    v=v+s0
    jets=[[up(field_angular(a,k)+d.Y*field_angular(b,k)) for k in range(5)] for a,b in ((u,du),(v,dv))]
    nv=up(field_angular(v,0,True)+d.Y*field_angular(dv,0,True))
    gs=[F(j,d.DEN) for j in fs]
    g2=min(gs[2]/4,rt(gs[1]*gs[2]))
    glo=max(MIN_GAMMA,F(gamma.rows[0][0]-sum(map(abs,gamma.rows[0][1:]))-gamma.e[0],poly.ONE))
    return [i,l,r,*jets,nv,glo,min(F(14),mean.mag(gamma)),mean.mag(beta),mean.mag(K),gs[0],gs[1],g2]


def binom(n,k):
    return math.comb(n,k)


def physical_jets(moving):
    u,v=moving;C=[F('.334')]
    for k in range(1,4):
        C.append(C[0]*sum(binom(k,j)*v[j]*C[k-j] for j in range(1,k+1)))
    B=[sum(binom(k,j)*u[j]*C[k-j] for j in range(k+1)) for k in range(4)]
    J=F('1.09');jp=F('6.001')*C[1];jpp=F('6.001')*C[2]
    def bounds(a):
        return [J*a[1],J*jp*a[1]+J*J*a[2],
                J*(jp*jp+J*jpp)*a[1]+3*J*J*jp*a[2]+J**3*a[3]]
    bx,cx=bounds(B),bounds(C)
    return [up(rt(x*x+y*y)) for x,y in zip(bx,cx)]


def windows(records,a,b):
    inside=[v for v in records if v[1]<b and a<v[2]]
    need(inside and inside[0][1]<=a and inside[-1][2]>=b,'complete angular window')
    moving=[[max(v[s][k] for v in inside) for k in range(5)] for s in (3,4)]
    phys=[max(v[-1][k] for v in inside) for k in range(3)]
    norms=[]
    for k in (10,11,12):
        norms.append(rt(sum((min(b,v[2])-max(a,v[1]))*v[k]**2 for v in inside)))
    return dict(moving=moving,phys=phys,nv=max(v[5] for v in inside),glo=min(v[6] for v in inside),
                ghi=max(v[7] for v in inside),beta=max(v[8] for v in inside),K=max(v[9] for v in inside),
                src=norms,f0=max(v[10] for v in inside))


def localized(records,start):
    # Below start use W'=k gamma_lower W. Above it the observation has unit weight.
    best=F('7.50e-8') # complete R207 including its independent mean
    for k in (F(1,2),F(1),F(3,2),F(2)):
        w=F(1);mass=src=F(0)
        for row in reversed(records):
            _,l,r,*_=row
            gl,gu,fs=row[6],row[7],row[10]
            for a,b,active in ((max(start,l),r,False),(l,min(r,start),True)):
                if a>=b:continue
                dt=b-a
                mass+=dt*w*gu
                src+=dt*w*fs*fs/gl
                if active:w=up(w*mean.exp_bounds(-k*dt*gl)[1])
        known=w*F('1.712e-15')+F('5e-21')+F('.066')*mass*F('6.553e-10')**2
        affine=min(rt(src),F('7.044651e-8')/lower_sqrt(F('2.10')))/2
        c=F('.631')-k/4
        v=(affine+rt(affine**2+4*c*known))/(2*c)
        best=min(best,up(rt(v*v+mass*F('6.553e-10')**2)))
    return best


def gauss_coeff(k,phys):
    s1,s2,s3=phys
    t=s1+F('4.1e-6')
    A,B,C=F('24.4'),F(440),F(10600)
    if k==1:return [A*s1]
    if k==2:return [A*s2+B*s1*s1,A*(t+s1)]
    return [A*s3+3*B*s2*s1+C*s1**3,3*A*s2+B*(t*t+t*s1+s1*s1),3*A*t]


def forcing(k,win,V):
    # Upper on the effective physical source after taking k-1 angular derivatives.
    # Its top unknown W^(k) I(Cg_v) cancels in the antisymmetric tested source.
    s1,s2,s3=win['phys'];t=s1+F('4.1e-6')
    f0,f1,f2=win['src'];gl=win['glo']
    if k==1:return min(4*(F('.353')+F('.0835')*t)*f0,
                  F('1.52')*F('7.044651e-8'))
    if k==2:return 4*(F('.385')*f1+(F('1.74')*t+F('.0835')*s2)*f0)
    return 4*(F('.42')*f2+F('5.55')*t*f1+
              (F('2.74')*s2+F('.0835')*s3+4*t*t)*f0+
              F('2.74')*win['f0']*V[2]/lower_sqrt(gl))


def lower_sqrt(q):
    return rt(q)-F(1,1<<160)


def angular_rungs(records,ends):
    V=[localized(records,ends[0][0])]
    for k in (1,2,3):
        a,b=ends[k-1];left,right=ends[k]
        w=windows(records,a,b);gl=w['glo'];slope=max(1/(left-a),1/(b-right))
        G=sum(c*v for c,v in zip(gauss_coeff(k,w['phys']),V))
        new=(4*slope*V[-1]/gl+F('2.062')*G+forcing(k,w,V)/lower_sqrt(gl))/F('.683')
        V.append(up(new))
    return V

class Jet:
    """One derivative: bounded base, optional uniform true sup, four L2 difference coefficients."""
    def __init__(self,b,t,fee):
        self.b,self.t,self.f=F(b),None if t is None else F(t),list(fee)
    def scale(self,x):
        return Jet(self.b*x,None if self.t is None else self.t*x,[c*x for c in self.f])
    def __add__(self,o):
        return Jet(self.b+o.b,None if self.t is None or o.t is None else self.t+o.t,[x+y for x,y in zip(self.f,o.f)])
    def __mul__(self,o):
        candidates=[]
        if self.t is not None:candidates.append([self.t*y+o.b*x for x,y in zip(self.f,o.f)])
        if o.t is not None:candidates.append([self.b*y+o.t*x for x,y in zip(self.f,o.f)])
        need(bool(candidates),'at most one unknown high derivative in each product')
        return Jet(self.b*o.b,None if self.t is None or o.t is None else self.t*o.t,min(candidates,key=sum))
    def size(self,V):
        return sum(x*y for x,y in zip(self.f,V))


def field(b,t,k):
    return Jet(b,t,[F(i==k) for i in range(4)])


def const(x):
    return Jet(x,x,[ZERO]*4)


def muljet(u,v):
    z=[]
    for k in range(min(len(u),len(v))):
        row=const(0)
        for i in range(k+1):
            row=row+(u[i]*v[k-i]).scale(binom(k,i))
        z.append(row)
    return z


def physical_to_moving(win,V):
    s1,s2,s3=win['phys'];slopes=[s1,s2,s3]
    B=[field(F('.0068'),F('.0068'),0)]
    C=[field(F('.334'),F('.334'),0)]
    for k,s in enumerate(slopes,1):
        t=s+F('4.1e-6') if k==1 else None
        B.append(field(s,t,k));C.append(field(s,t,k))
    inv=[Jet(F('6.001'),F('6.001'),[F('6.001')**2,0,0,0])]
    for k in range(1,4):
        row=const(0)
        for i in range(1,k+1):row=row+(C[i]*inv[k-i]).scale(binom(k,i))
        inv.append(inv[0]*row)
    m0=field(F('.334'),F('.334'),0)
    J=[m0*x for x in inv]
    J[0].b=J[0].t=F('1.096')
    def transform(x):
        ret=[]
        while x:
            ret.append(x[0].size(V));x=muljet(J,x[1:])
        return ret
    first=transform(muljet(B,inv));second=transform(inv)
    # Phase uses the original nonmean known C derivative and the true mean difference.
    phase=F('1.096')*F('.454')*(F('6.001')+F('6.001')**2*min(F('.334'),s1/4))
    uu,vv=win['moving'];rootj=rt(F('1.09'))
    return [up(rootj*rt(x*x+y*y)+phase*F('1.09')*rt(uu[k+1]**2+vv[k+1]**2)*V[0])
            for k,(x,y) in enumerate(zip(first,second))]


def moving_radial(win,V):
    u0,v0=win['moving'];be,K,ga=win['beta'],win['K'],win['ghi']
    cap0=F('.0008')/893;cap1=F('.00001');nv=win['nv']
    def data(base):
        return [field(z,z+(cap0 if k==0 else cap1) if k<=1 else None,k) for k,z in enumerate(base[:4])]
    u,v=data(u0),data(v0)
    S=[a+b.scale(K) for a,b in zip(muljet(u,u),muljet(v,v))]
    nbase=u0[0]**2+K*(2*F('6.001')+nv)*nv
    ntrue=(u0[0]+cap0)**2+K*(2*F('6.001')+nv+cap0)*(nv+cap0)
    drift=[Jet(be*nbase/4,be*ntrue/4,[a*be/4 for a in S[0].f]),
           Jet(be*nbase,be*ntrue,[a*be for a in S[0].f]),S[1].scale(be)]
    mm=field(F('6.001'),F('6.001'),0)
    uu=muljet(drift,u[1:])[2]+(mm*v[3]).scale(ga*K)+(u[2]+muljet(S,u)[2]).scale(be)
    vv=muljet(drift,v[1:])[2]+(mm*u[3]).scale(ga)+(v[2]+muljet(S,v)[2]).scale(be)
    return up(rt((uu.size(V))**2+(vv.size(V))**2)+win['src'][2])


def estimates(records,lo,hi):
    # Four nested intervals; these are exact real inputs, not grid snaps.
    pad=min(lo-L,R-hi)
    need(pad>0,'interior window')
    candidates=[]
    for frac in (F(3,4),F(1)):
        margin=frac*pad
        ends=[(lo-F(3-k,3)*margin,hi+F(3-k,3)*margin) for k in range(4)]
        V=angular_rungs(records,ends)
        win=windows(records,lo,hi)
        # V was measured in gamma dr through now. The physical-to-moving multiplication
        # is at fixed radius, after which this division gives the ordinary dr norm.
        M=[up(x/lower_sqrt(win['glo'])) for x in physical_to_moving(win,V)]
        rr=moving_radial(win,M)
        H=rt(M[2]*M[3]/(hi-lo)+2*M[3]*rr)
        candidates.append((H,V,M,rr,margin))
    H,V,M,rr,margin=min(candidates,key=lambda z:z[0])
    cutoffs=[12,32,64,96,192,512,1024,4096,16384,65536,262144,1048576]
    def fee(n):
        return rt(F(2))*H*(80+F(893,4*(n+1)))/(8*n)
    return dict(window=[str(lo),str(hi)],padding=str(margin),weighted_physical_orders_zero_to_three=list(map(d.decimal,V)),
          unweighted_moving_orders_zero_to_three=list(map(d.decimal,M)),whole_moving_radial_second=d.decimal(rr),
          continuous_moving_homogeneous_H_five_halves=d.decimal(H),
          nonmean_body_spend_above=[(n,d.decimal(fee(n))) for n in cutoffs])


def run(tree,old,work):
    global CTX
    ctx=d.get_native(tree,old)
    path=work/'moments';path.mkdir();mom=d.capture(path)
    need(mom[adj.obs.CM][3]==L and mom[-1][4]==R,'true cap endpoints')
    CTX=path,ctx,mom
    rows=[];chain=bytes(32)
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(cell,range(adj.obs.CM,d.CELLS),chunksize=8):
            row.append(physical_jets(row[3:5]))
            txt=d.prim.canonical([str(x) if not isinstance(x,list) else list(map(str,x)) for x in row])
            chain=hashlib.sha256(chain+hashlib.sha256(txt).digest()).digest()
            rows.append(row)
    need(len(rows)==1347 and rows[0][1]==L and rows[-1][2]==R and all(a[2]==b[1] for a,b in zip(rows,rows[1:])),'complete original 1347 cap cells')
    out=[]
    # Use a common exact cap mesh only to name intervals; each reported bound covers its whole closed interval.
    for i in range(9,24):
        lo,hi=F(i,8),F(i+1,8)
        out.append(estimates(rows,lo,hi))
    return dict(complete=True,cap_source_cells=len(rows),genuine_weighted_cap_chain=chain.hex(),observations=out,
        unknown_all_angular_modes=True,entire_original_positive_body_gate_proved=False,old_science_calls=0)


def main():
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    need(os.environ['GITHUB_REPOSITORY']==d.prim.REPO and os.environ['GITHUB_RUN_ATTEMPT']=='1','first three-derivative cap target')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(d.RELAY),str(d.PARAM)]
    for m in (mean,adj,adj.obs,d,d.native,d.nominal,d.prim,d.poly,d.tent,d.tent.audit,d.tent.original,d.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(m.__file__).name))
    subjects.append(str(TOP/'scripts'/Path(__file__).name))
    lock=threading.Lock();stop=threading.Event()
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();print('SELECTED_CAP_THIRD_RULE_HEAD',h,flush=True);return h
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();threading.Thread(target=watch,daemon=True).start()
    with tempfile.TemporaryDirectory() as keep:res=run(tree,tree/'finite-original',Path(keep))
    res.update(event=ev,source_sha256=d.tent.sha(Path(__file__).read_bytes()),latest_rule_checked_head=check())
    h=d.emit('SELECTED_CAP_THIRD_RESULT',res);print('SELECTED_CAP_THIRD_SHA256',h,flush=True);stop.set()


if __name__=='__main__':
    main()
