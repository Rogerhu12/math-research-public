"""Continuous modewise receiver for the first twelve true nonmean positive harmonics."""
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

import fourfold_codazzi_selected_body_mean as mean

adj=mean.adj
d=adj.d
poly=d.poly
TOP=d.TOP
ONE=d.ONE
Y=d.Y
DEN=d.DEN
N=d.N
COUNT=d.CELLS
need=d.need
rt=d.root
up=d.ceil160
WF='.github/workflows/visible-exact-selected-body-harmonics.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-body-harmonics-contract.md'
LEVELS=[None]+[F(10)**j for j in range(-16,4)]+['all']
CTX=None


def nominal_lines(context,mom,modes):
    from scipy.linalg import expm
    np=d.np
    helper,base,direction,offs,rows,read,ident=context
    d.nominal.N=N
    model=d.nominal.Nominal(np,rows,base,offs,helper,read)
    mats=np.empty((COUNT,len(modes),2,2))
    for i,row,idx,l,r,seg,_ in mom:
        A=model.matrix(idx,row,float((l+r)/2))
        for j,n in enumerate(modes):
            a,b=n-1,N+n
            # Raw odd imaginary coefficient has the opposite sign to the normalized sine slot.
            mats[i,j]=[[A[a,a],-A[a,b]],[-A[b,a],A[b,b]]]
    _,row,idx,l,r,seg,_=mom[-1]
    rr=float(r);dx=rr-model.nodes[idx];delta=rr-model.center[row]
    terminal_mean=model.scalar[row,3]@np.array([1.,delta,delta*delta])+model.alpha*np.polyval(base['piece_coefficients'][:,idx,32],dx)+model.offset[idx,32]
    need(terminal_mean<0,'negative proposal mean')
    Q=np.empty((COUNT+1,len(modes),2));rates=np.empty((COUNT,len(modes),2))
    for j,n in enumerate(modes):
        Q[-1,j,0]=-1/terminal_mean
        Q[0,j,1]=-(4*n)**(-1/3)
        for route,sg in ((0,-1),(1,1)):
            for i in (reversed(range(COUNT)) if route==0 else range(COUNT)):
                left=i+int(sg<0);right=i+int(sg>0)
                q=Q[left,j,route]
                h=float(mom[i][4]-mom[i][3])
                if mom[i][5]<0:
                    Q[right,j,route]=q;rates[i,j,route]=0.
                    continue
                a=mats[i,j]
                vec=expm(sg*h*a)@np.array([q,1.])
                value=vec[0]/vec[1] if vec[1] else q
                if not np.isfinite(value):value=q
                Q[right,j,route]=min(16.,max(1/64,value)) if route==0 else max(-16.,min(-1/64,value))
                rates[i,j,route]=a[0,0]-(q+Q[right,j,route])*a[1,0]/2
    need(np.isfinite(Q).all() and np.isfinite(rates).all() and (Q[:,:,0]>Q[:,:,1]).all(),'two separated test directions')
    anchor=hashlib.sha256(Q.astype('<f8').tobytes()+rates.astype('<f8').tobytes()).hexdigest()
    return Q,rates,anchor


def basis(n,parity,coeff):
    row,er=poly.enclosed(coeff,F(0))
    z=[[0,0,0,0] for _ in range(2*n+1)]
    error=[0]*(2*n+1)
    z[-1]=row;z[0]=[-x for x in row] if parity else row.copy()
    error[0]=error[-1]=er
    return poly.Field(parity,z,error)


def actual_row(n,qL,qR,rate,cell,dt):
    C,E,bub,src,seg,co,us,vs,K,beta,P,pk,ucap=cell
    qu=max(abs(qL),abs(qR))
    mid=(qL+qR)/2;half=(qR-qL)/2
    x=basis(n,1,[F(1,2)])
    y=basis(n,0,[-mid/2,-half/2])
    L=(x,y)
    acts=adj.full_adjoint(co,us,vs,K,beta,L)
    acts[0]=(acts[0][0]+basis(n,1,[-rate/2]),
             acts[0][1]+basis(n,0,[(rate*mid-(qR-qL)/dt)/2,rate*half/2]))
    amp=[0]*577
    for k,pair in enumerate(acts):
        for ix,v in enumerate(d.norms(pair)):
            amp[ix]+=d.upper_integer(v*Y.numerator**k,Y.denominator**k)
    H,L0,mu=d.block_stats(amp,ONE)
    raw=rt(H*H+L0*L0+mu*mu)
    dualraw=max([F(amp[288],5393*ONE)]+
                [F(max(amp[j-1],amp[288+j]),(893+320*j)*ONE) for j in range(1,289)])
    LN=rt((1+qu*qu)/2)
    LP=rt(F(1,2))*abs(qR-qL)/dt
    LX=4*n*LN
    A=F('7.000003');D=F('6.00002')
    B=F('.0004')*max((3*A*LX+(48*A+3*D)*LN)/893,(14+3*A)*LN/80,14*LX/4500)
    center=[F(0)]*6;er=F(0)
    absolute=LN*src+raw*pk
    if seg>=0:
        for k in range(4):
            center[k],fe=adj.source_pair(L,C[k],E[k]);er+=Y**k*fe
        for a,test in enumerate(acts):
            for b,trial in enumerate(P):
                c,f=adj.field_pair(test,trial)
                center[a+b]+=dt*c;er+=dt*Y**(a+b)*f
        er+=dt*LP*bub
    else:
        er=dt*absolute
    return center,er,raw*bub+B*ucap,H,L0,mu,B,absolute,dualraw


def all_rows(i):
    path,context,mom,U,S,Q,rates,modes=CTX
    helper,base,drn,offs,rows,read,_=context
    _,row,pc,l,r,seg,_=mom[i];dt=r-l
    ix,rr,pp,aa,bb,ss,C,E,bu,fs,cap=json.loads(gzip.decompress((path/str(i)).read_bytes()))
    need((i,row,pc,l,r,seg)==(ix,rr,pp,F(aa),F(bb),ss),'each genuine ordered signed source')
    beta,K,gam,s0=(poly.scalar(rows[row],k,l,r,read) for k in ('beta','K','gamma','s'))
    (u,v),_=poly.cubic(base,offs['base'],pc,l,r,F(helper.ALPHA),F(1))
    (a,b),_=poly.cubic(drn,offs['direction'],pc,l,r,F(1),poly.DELTA)
    co,us,vs=d.coeff_sets(beta,K,gam,u,v+s0,a,b)
    P=[adj.hermite_pair(U[i],U[i+1],S[i,0],S[i,1],dt,k)[0] for k in range(4)]
    pk=sum(Y**k*adj.norm(pair) for k,pair in enumerate(P))
    bub=F(bu[0],DEN) if seg>=0 else F(0)
    cell=C,E,bub,F(fs[0],DEN),seg,co,us,vs,K,beta,P,pk,min(F('2.32e-9'),pk+bub)
    data=[]
    for j,n in enumerate(modes):
        for route in range(2):
            ql,qr,c=map(d.scaled,(Q[i,j,route],Q[i+1,j,route],rates[i,j,route]))
            data.append(actual_row(n,ql,qr,c,cell,dt))
    return i,data

def adjoint_mass(rec,cover):
    _,_,_,H,L,m,B,_,dualraw=rec
    aa=[];bb=[]
    for dr,w,sig,g,off,h,charge in cover:
        dual=rt((H*H/h+L*L/g+(m+off*L)**2/charge)/w)+B*rt(1/(w*sig))
        a=up(dr*dual*dual)
        b=up(dr*(F('.00080207')*dualraw+B*(adj.P_MAX+F('2.32e-9'))))
        aa.append((w*sig,a));bb.append((w*sig,b))
    return [(sum(x for ws,x in aa if t=='all' or (t is not None and ws>=t)),
             sum(x for ws,x in bb if t!='all' and (t is None or ws<t))) for t in LEVELS]


def transfer(mom,records,cover,Q,rates,j,route,start):
    sg=-1 if route==0 else 1
    center,known=start
    weight=[F(0)]*len(LEVELS);raw=[F(0)]*len(LEVELS)
    interior=[None]*COUNT
    for i in (reversed(range(COUNT)) if route==0 else range(COUNT)):
        dt=mom[i][4]-mom[i][3]
        rec=records[i][2*j+route]
        coef,er,explicit,_,_,_,_,absolute,_=rec
        z=sg*dt*d.scaled(rates[i,j,route])
        lo,hi=mean.exp_bounds(z) if z else (F(1),F(1))
        mx=max(F(1),hi);ker=max(1-min(F(1),lo),mx-1)
        mid=mean.fixed((lo+hi)/2)
        kap=max(abs(mid-lo),abs(hi-mid))
        pre=mean.abs_poly(center)
        partial=mx*known+ker*pre+mx*dt*(absolute+explicit)
        fees=[]
        for k,(a,b) in enumerate(adjoint_mass(rec,cover[i])):
            fees.append(mx*(adj.E_TUBE*rt(weight[k]+a)+raw[k]+b))
            weight[k]=up(hi*hi*weight[k]+mx*mx*a)
            raw[k]=up(hi*raw[k]+mx*b)
        interior[i]=(list(center),up(partial+min(fees)))
        nxt=[];rnd=F(0)
        for k,x in enumerate(coef):
            target=mid*center[k]+sg*x
            w=mean.fixed(target);nxt.append(w);rnd+=Y**k*abs(target-w)
        known=up(hi*known+kap*pre+er+ker*dt*absolute+mx*dt*explicit+rnd)
        center=nxt
    final=up(known+min(adj.E_TUBE*rt(a)+b for a,b in zip(weight,raw)))
    return interior,(center,final)


def actual_terminal(q):
    YR=F('3e-8')
    Robin=F('.00130')*YR+F('.0049e-100')+F('7.2')*F('1.01e-14')+F('.064')*F('1.04e-17')
    return rt(F(1,2))*(Robin+max(abs(q-F(1,8)),abs(q-F(1,5)))*YR)


def reconstruct(mom,Q,j,minus,plus):
    out=[]
    for i in range(COUNT):
        a,da=minus[i];b,db=plus[i]
        q=[(d.scaled(Q[k,j,0]),d.scaled(Q[k,j,1])) for k in (i,i+1)]
        gap=min(x-y for x,y in q);need(gap>0,'full true-cell separation of test directions')
        v=(mean.abs_poly([x-y for x,y in zip(a,b)])+da+db)/gap
        u=max(mean.abs_poly([h*x-k*y for x,y in zip(a,b)])+abs(h)*da+abs(k)*db for h,k in q)/gap
        out.append((up(u),up(v)))
    return out


def summarize(modes,outputs):
    cuts=[('a_true','9/10',range(adj.obs.CM)),('9/10','25/8',range(adj.obs.CM,COUNT)),
          ('a_true','25/8',range(COUNT))]
    out=[]
    for l,r,ids in cuts:
        rows=[];tot=[F(0)]*COUNT
        for n,vals in zip(modes,outputs):
            sums=[2*(893+320*n)*(u+v) for u,v in vals]
            for i in ids:tot[i]+=sums[i]
            rows.append(dict(quarter_mode=n,raw_odd=d.decimal(max(vals[i][0] for i in ids)),
                              raw_even=d.decimal(max(vals[i][1] for i in ids)),body_spend=d.decimal(max(sums[i] for i in ids))))
        out.append(dict(start=l,end=r,rows=rows,group_body_spend=d.decimal(max(tot[i] for i in ids))))
    return out


def run(tree,old,work,group):
    global CTX
    modes=tuple(range(1+4*group,5+4*group))
    context=d.get_native(tree,old)
    U,S,receipt=adj.full_trial()
    path=work/'moments';path.mkdir();mom=d.capture(path)
    gr,card=d.tent.restore_grams(work)
    metric=[(d.tent.ROOT_LO,d.tent.BODY,F(1),F('.83'),F('.83'),F(0),F('.83'),F(27))]
    metric.extend((F(v[1]),F(v[2]),w,sig,g,rt(V/g),h,F(1)) for v,(w,sig,g,V,h) in zip(gr,card))
    out=[[] for i in mom];idx=0
    for i,_,_,l,r,seg,_ in mom:
        z=l
        while z<r:
            while metric[idx][1]<=z:idx+=1
            a,b,*row=metric[idx];end=min(r,b);need(a<=z<end,'unbroken whole metric')
            out[i].append((end-z,*row));z=end
    need(idx==4650 and mom[0][5]<0 and mom[adj.obs.CM][3]==F(9,10) and mom[-1][4]==F(25,8),'true full radial receiver')
    Q,rates,anchor=nominal_lines(context,mom,modes)
    CTX=path,context,mom,U,S,Q,rates,modes
    records=[];chain=bytes(32)
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for i,rows in pool.map(all_rows,range(COUNT),chunksize=4):
            need(i==len(records),'ordered independent Fourier group')
            blob=d.prim.canonical([i,[[list(map(str,row[0])),*map(str,row[1:])] for row in rows]])
            chain=hashlib.sha256(chain+hashlib.sha256(blob).digest()).digest()
            records.append(rows)
            if i%256==255:d.emit('SELECTED_BODY_HARMONICS_PREFIX',dict(group=group,count=i+1,chain=chain.hex()))
    outputs=[]
    for j,n in enumerate(modes):
        plus,root=transfer(mom,records,out,Q,rates,j,0,([F(0)]*6,actual_terminal(d.scaled(Q[-1,j,0]))))
        # Both projective quantities are literally the same at the true root, where the even difference is zero.
        minus,_=transfer(mom,records,out,Q,rates,j,1,root)
        outputs.append(reconstruct(mom,Q,j,minus,plus))
    return dict(complete=True,quarter_modes=list(modes),radial_suprema=summarize(modes,outputs),
            true_root_and_outer_graph=True,full_nonlinear_error=True,source_cells=COUNT,charged_cells=4650,
            proposal_sha256=anchor,full_variational_row_chain=chain.hex(),authentic_trial=receipt,old_science_calls=0)


def main():
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    group=int(os.environ['HARMONIC_GROUP']);need(group in (0,1,2),'each distinct Fourier group')
    need(os.environ['GITHUB_REPOSITORY']==d.prim.REPO and os.environ['GITHUB_RUN_ATTEMPT']=='1','first actual body harmonic integration')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(d.RELAY),str(d.PARAM)]
    for m in (mean,adj,adj.obs,d,d.native,d.nominal,d.prim,d.poly,d.tent,d.tent.audit,d.tent.original,d.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(m.__file__).name))
    subjects.append(str(TOP/'scripts'/Path(__file__).name))
    lock=threading.Lock();stop=threading.Event()
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();print('SELECTED_BODY_HARMONICS_RULE_HEAD',h,flush=True);return h
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();threading.Thread(target=watch,daemon=True).start()
    with tempfile.TemporaryDirectory() as keep:res=run(tree,tree/'finite-original',Path(keep),group)
    res.update(event=ev,source_sha256=d.tent.sha(Path(__file__).read_bytes()),latest_rule_checked_head=check())
    h=d.emit('SELECTED_BODY_HARMONICS_RESULT',res);print('SELECTED_BODY_HARMONICS_SHA256',h,flush=True);stop.set()


if __name__=='__main__':
    main()
