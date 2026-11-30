"""Two-ended scalar propagation of the true independent moving mean throughout the positive body."""
import concurrent.futures
import gzip
import hashlib
import json
import multiprocessing
import os
import subprocess
import tempfile
import threading
from fractions import Fraction as F
from pathlib import Path

import fourfold_codazzi_selected_nonlinear_cut_adjoint as adj

d=adj.d
p=d.poly
rt=d.root
need=d.need
Y=d.Y
ONE=d.ONE
DEN=d.DEN
N=d.N
COUNT=d.CELLS
TOP=d.TOP
WF='.github/workflows/visible-exact-selected-body-mean.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-body-mean-contract.md'
PCAP=F('.0008')/1213
ZCAP=F('.0008')/5393
ECAP=PCAP+F('2.32e-9')
CTX=None


def mag(x):
    need(x.d==0 and x.p==0,'actual scalar')
    return F(sum(map(abs,x.rows[0]))+x.e[0],ONE)


def scalar_norm(x):
    return sum(Y**k*mag(v) for k,v in enumerate(x))


def prod(U,V):
    return [U[0]*V[0],U[0]*V[1]+U[1]*V[0],U[1]*V[1]]


def pair_norm(pair):
    H,L,m=d.block_stats(d.norms(pair),ONE)
    return rt(H*H+L*L+m*m)


def cell(i):
    path,context,mom,U,S=CTX
    helper,base,dr,offs,rows,read,_=context
    _,row,pc,l,r,seg,_=mom[i];dt=r-l
    ix,rr,pp,ll,hh,ss,C,E,bub,src,cap=json.loads(gzip.decompress((path/str(i)).read_bytes()))
    need((i,row,pc,l,r,seg)==(ix,rr,pp,F(ll),F(hh),ss),'actual signed source cover')
    beta,K,gamma,s0=(p.scalar(rows[row],key,l,r,read) for key in ('beta','K','gamma','s'))
    (u,v),_=p.cubic(base,offs['base'],pc,l,r,F(helper.ALPHA),F(1))
    (a,b),_=p.cubic(dr,offs['direction'],pc,l,r,F(1),p.DELTA)
    U0=[u,a];V=[v+s0,b];M=[z.mean() for z in V];V0=[v-m for v,m in zip(V,M)]
    P=[adj.hermite_pair(U[i],U[i+1],S[i,0],S[i,1],dt,k)[0] for k in range(4)]
    pk=sum(Y**k*pair_norm(z) for k,z in enumerate(P))
    ucap=min(F('2.32e-9'),pk+F(bub[0],DEN))
    Pbase=[(a+K*b).mean() for a,b in zip(prod(U0,U0),prod(V0,V0))]
    co=[beta*(p.Field.exact(1 if k==0 else 0)-q-3*K*m) for k,(q,m) in enumerate(zip(Pbase,prod(M,M)))]
    c=F(co[0].rows[0][0],ONE)
    first=p.Field(0,[[0,*co[0].rows[0][1:]]],co[0].e)
    dev=scalar_norm([first,*co[1:]])
    D=[(-2*beta*a,-2*beta*K*b) for a,b in zip(prod(M,U0),prod(M,V0))]
    amp=[0]*577
    for k,z in enumerate(D):
        v=Y**k
        for j,a in enumerate(d.norms(z)):amp[j]+=d.upper_integer(a*v.numerator,v.denominator)
    H,L,dm=d.block_stats(amp,ONE)
    # Exact constant coefficient of D is zero; the finite fields may carry cancelling interval radii there.
    raw=rt(H*H+L*L+dm*dm)
    betaabs=mag(beta);Kabs=mag(K);K1=max(1,Kabs);mabs=scalar_norm(M)
    Qabs=sum(Y**j*pair_norm((x,K*y)) for j,(x,y) in enumerate(zip(U0,V0)))
    dev+=betaabs*(Kabs*(3*mabs+ZCAP)*ZCAP+2*Qabs*PCAP+K1*PCAP**2)
    B=betaabs*mabs*K1*PCAP
    body=centererr=F(0);cen=[F(0)]*6
    rawsrc=F(src[0],DEN)
    if seg>=0:
        for k in range(4):
            cen[k]=F(C[k][288],DEN);centererr+=Y**k*F(E[k][288],DEN)
        for k,g in enumerate(D):
            for h,hp in enumerate(P):
                z,e=adj.field_pair(g,hp);cen[k+h]+=dt*z;centererr+=dt*Y**(k+h)*e
        body=dt*raw*F(bub[0],DEN)
    else:
        # Supremum and all integrals start at the true uncertain point of this one bracket.
        centererr=dt*(rawsrc+raw*pk)
    return i,cen,centererr,body,H,L,dm,raw,B,ucap,rawsrc+raw*pk,c,dev


def fixed(x):
    return F(p.fixed(x),ONE)


def dump_up(x):
    return d.ceil160(x)


def exp_bounds(x):
    import flint
    v=flint.arb(flint.fmpq(x.numerator,x.denominator)).exp()
    # The entire positive ball is widened by one binary64 ulp at both ends.
    return adj.obs.lo(v),adj.obs.hi(v)


def abs_poly(coeff):
    best=F(0)
    for k in range(8):
        a=Y*F(k-4,4);b=a+Y/4
        lo,hi=adj.poly_range(coeff,a,b);best=max(best,abs(lo),abs(hi))
    return best


def chain_pass(mom,data,over,U,S,sign):
    # left-to-right (+) from the true R189 root or right-to-left (-) from the actual scalar endpoint
    iroot=(sign==1)
    init=[d.scaled(v) for v in U[0,N]] if iroot else [F(0)]*4
    coeff=init+[F(0)]*2
    known=F('3.078e-9') if iroot else F('3.4e-11')
    levels=[None]+[F(10)**k for k in range(-16,4)]+['all']
    weighted=[F(0)]*len(levels);crude=[F(0)]*len(levels)
    out=[None]*COUNT
    for i in (range(COUNT) if iroot else reversed(range(COUNT))):
        _,cen,ce,bub,H,L,dm,raw,B,ucap,ordinary,c,dev=data[i]
        dt=mom[i][4]-mom[i][3];br=mom[i][5]<0
        dx=sign*dt*c
        el,eh=exp_bounds(dx-dt*dev)[0],exp_bounds(dx+dt*dev)[1]
        if br:el,eh=min(F(1),el),max(F(1),eh)
        mid=F(1) if br else fixed(sum(exp_bounds(dx))/2)
        sch=max(abs(mid-el),abs(eh-mid))
        mx=max(F(1),eh);ker=max(F(1)-min(F(1),el),mx-1)
        pre=abs_poly(coeff)
        # Partial cell starts may be at either end. Kernel deviates from 1 by at most ker.
        forcing=ce+dt*ker*ordinary+mx*(bub+dt*B*ucap)
        roundfee=F(0)
        nxt=[]
        for k,v in enumerate(cen):
            exact=mid*coeff[k]+sign*v
            fr=fixed(exact);nxt.append(fr);roundfee+=Y**k*abs(fr-exact)
        # Direct signed mean and true mean of e share the pointwise leading contribution.
        prop=dump_up(eh*known+sch*pre+forcing+roundfee)
        # For an arbitrary interior partial step, retain the full absolute cell source and known bubble.
        partial=dump_up(mx*known+ker*pre+mx*(dt*ordinary+bub+dt*B*ucap))
        cand=[]
        for j,thr in enumerate(levels):
            w0=F(0);r0=F(0)
            for length,w,sig,g,off,h,mu in over[i]:
                A=rt((H*H/h+L*L/g+(dm+off*L)**2/mu)/w)+B*rt(1/(w*sig))
                if thr=='all' or (thr is not None and w*sig>=thr):w0+=length*A*A
                else:r0+=length*(raw+B)*ECAP
            wp=dump_up(mx*mx*(weighted[j]+w0))
            cp=dump_up(mx*(crude[j]+r0))
            cand.append(partial+adj.E_TUBE*rt(wp)+cp)
            weighted[j]=dump_up(eh*eh*weighted[j]+mx*mx*w0)
            crude[j]=dump_up(eh*crude[j]+mx*r0)
        fee=min(cand)
        # All unknown t in [0,1], and all positions in the current cell.
        zm=pre+fee
        # At interior times U_m contains its genuine signed cubic and actual zero-end cell bubble.
        ex=[F(0)]*6
        for k in range(4):
            l,r=d.scaled(U[i,N,k]),d.scaled(U[i+1,N,k])
            a,b=d.scaled(S[i,0,N,k]),d.scaled(S[i,1,N,k])
            row=(l,l+a/3,r-b/3,r)
            origin=(l if iroot else r)
            ex[k]=origin
            fee+=Y**k*max(abs(v-origin) for v in row)
        eb=abs_poly([a-b for a,b in zip(coeff,ex)])+fee+(F(0) if br else over_bubble(i))
        out[i]=(zm,eb)
        coeff=nxt;known=prop
    return out


def over_bubble(i):
    return BUBBLES[i]


def run(tree,root,work):
    global CTX,BUBBLES
    context=d.get_native(tree,root)
    U,S,identity=adj.full_trial()
    path=work/'moments';path.mkdir();mom=d.capture(path)
    need(mom[0][5]==-1 and mom[adj.obs.CM][3]==F(9,10),'true bracket and cut')
    BUBBLES=[]
    for i in range(COUNT):
        rec=json.loads(gzip.decompress((path/str(i)).read_bytes()))
        BUBBLES.append(F(rec[8][0],DEN))
    gr,card=d.tent.restore_grams(work)
    metric=[(d.tent.ROOT_LO,d.tent.BODY,F(1),F('.83'),F('.83'),F(0),F('.83'),F(27))]
    metric+= [(F(row[1]),F(row[2]),w,sig,g,rt(V/g),h,F(1)) for row,(w,sig,g,V,h) in zip(gr,card)]
    over=[[] for _ in mom];ix=0
    for i,_,_,l,r,_,_ in mom:
        z=l
        while z<r:
            while metric[ix][1]<=z:ix+=1
            a,b,*met=metric[ix];edge=min(b,r);need(a<=z<edge,'every genuine charged interval')
            over[i].append([edge-z,*met]);z=edge
    need(ix==4650,'whole scalar body')
    CTX=path,context,mom,U,S
    records=[];chain=bytes(32)
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for z in pool.map(cell,range(COUNT),chunksize=6):
            rec=d.prim.canonical([z[0],list(map(str,z[1])),*map(str,z[2:])])
            chain=hashlib.sha256(chain+hashlib.sha256(rec).digest()).digest();records.append(z)
            if len(records)%512==0:d.emit('SELECTED_BODY_MEAN_PREFIX',dict(cells=len(records),chain=chain.hex()))
    left=chain_pass(mom,records,over,U,S,1);right=chain_pass(mom,records,over,U,S,-1)
    bounds=[[min(a,b) for a,b in zip(x,y)] for x,y in zip(left,right)]
    cuts=[(F(0),F(9,10)),(F(9,10),F(25,8)),(F(0),F(25,8))]
    out=[]
    for a,b in cuts:
        ids=[i for i,_,_,l,r,_,_ in mom if a<r and l<b]
        x=max(bounds[i][0] for i in ids);e=max(bounds[i][1] for i in ids)
        out.append(dict(interval=[str(a) if a else 'a_true',str(b)],full_mean=d.decimal(x),full_mean_minus_trial=d.decimal(e),
            mean_and_A0_double_charge=d.decimal(5393*x),original_body_mean_gate_strict=x<ZCAP))
    return dict(complete=True,measurements=out,known_trial=identity,source_cells=COUNT,
         genuine_unknown_nonlinearity=True,independent_root_and_terminal_means=True,old_science_calls=0,
         full_scalar_source_chain=chain.hex(),entire_body_gate_proved=False)


def main():
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    need(os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==d.prim.REPO,'first original whole positive body mean')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(d.RELAY),str(d.PARAM)]
    for m in (adj,adj.obs,d,d.native,d.nominal,d.prim,d.poly,d.tent,d.tent.audit,d.tent.original,d.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(m.__file__).name))
    subjects.append(str(TOP/'scripts'/Path(__file__).name))
    lock=threading.Lock();stop=threading.Event()
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();print('SELECTED_BODY_MEAN_RULE_HEAD',h,flush=True);return h
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();threading.Thread(target=watch,daemon=True).start()
    with tempfile.TemporaryDirectory() as keep:res=run(tree,tree/'finite-original',Path(keep))
    res.update(event=ev,latest_rule_checked_head=check(),source_sha256=d.tent.sha(Path(__file__).read_bytes()))
    h=d.emit('SELECTED_BODY_MEAN_RESULT',res);print('SELECTED_BODY_MEAN_SHA256',h,flush=True)
    stop.set()


if __name__=='__main__':
    main()
