"""Four physical cut observations on the genuine nonlinear selected positive branch."""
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
from unittest.mock import patch

import fourfold_codazzi_selected_newton_physical_observations as obs

d=obs.donor
poly=d.poly
TOP=d.TOP
WF='.github/workflows/visible-exact-selected-nonlinear-cut-adjoint.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-nonlinear-cut-adjoint-contract.md'
N=d.N
DIM=d.DIM
COUNT=d.CELLS
ONE=poly.ONE
DEN=d.DEN
Y=d.Y
E_TUBE=F('4.966e-9')
P_MAX=F('.0008')/893
ANCHOR='65ce04585e5d751d829755508c9fcb74803e4920a3a1f6e2dce09675eb6a7d00'
RESULT='5cb35d31d4cc55d3c779787770300bcf6dc90ed365ed3f3f11896d225ab9988c'
need=d.need
rt=d.root
CTX=None


def full_trial():
    np=d.np
    chunks=[]
    uncompress=gzip.decompress
    def receive_anchor(z):
        raw=uncompress(z)
        chunks.append(raw)
        return raw
    with patch.object(obs.gzip,'decompress',receive_anchor):
        _,_,_,receipt=obs.receive()
    need(receipt['complete_newton_source_result_sha256']==RESULT and receipt['complete_newton_anchor_sha256']==ANCHOR and
         receipt['original_log_bytes']==18439792 and receipt['original_log_sha256']=='861a6c03873b71fb5a2d1109496f7176ba13188ca9e4d5642cb0c069a3bfc5b2' and
         len(chunks)==COUNT//6,'one fully authenticated cubic trial')
    state=np.empty((COUNT+1,DIM,4));slopes=np.empty((COUNT,2,DIM,4))
    for k,raw in enumerate(chunks):
        a=6*k;b=a+6
        vec=np.frombuffer(raw,dtype='<f8')
        if b==COUNT:
            state[-1]=vec[-4*DIM:].reshape(DIM,4)
            vec=vec[:-4*DIM]
        z=vec.reshape(6,3,DIM,4);state[a:b]=z[:,0];slopes[a:b]=z[:,1:]
    return state,slopes,receipt


def heads(context):
    from flint import arb,arb_poly,fmpq
    obs.arb,obs.arb_poly,obs.fmpq=arb,arb_poly,fmpq
    pr=obs.true_point(context,F(9,10))
    zeros=[obs.ball(0)]*(N+1)
    a,b=zip(*pr)
    def rows(y):
        v=[u+w*y for u,w in pr]
        _,_,h,tail,*unused=obs.calc(v,zeros,4)
        m=abs(v[0])
        phi=2*sum(abs(v[n]/(n*v[0])) for n in range(1,len(v)))
        return h,tail,F(obs.lo(m)),F(obs.hi(phi))
    h,_,_,_=rows(obs.ball(0))
    q=d.np.zeros((DIM,4))
    for j in range(4):
        q[N,j]=float(h[j+1][0].mid())
        for n in range(1,N+1):q[N+n,j]=float(h[j+1][n].mid())/2
    cover=[]
    for i in range(8):
        l=Y*F(i-4,4);u=l+Y/4
        H,T,m,phase=rows(obs.ball(l).union(obs.ball(u)))
        cover.append((l,u,[[(obs.lo(v),obs.hi(v)) for v in row] for row in H],list(map(obs.hi,T)),m,phase))
    return q,cover


def adjoint_trial(mom,nom,q,pref):
    np=d.np
    scale=np.r_[np.full(N,-np.sqrt(2.)),1.,np.full(N,np.sqrt(2.))]
    def mat(piece,row,r):return -nom.matrix(piece,row,r).T*scale[None,:]/scale[:,None]
    eye=np.eye(DIM)
    count=len(mom)+1
    blocks=np.zeros((2*(count+1),DIM,DIM))
    # Independent odd and mean root columns vanish, all terminal nonmean variations annihilate the simple trial Robin graph.
    blocks[0,:N,:N]=np.eye(N);blocks[0,N,N]=1.
    blocks[1,N+1:,:N]=pref*np.eye(N);blocks[1,N+1:,N+1:]=np.eye(N)
    rhs=np.zeros(((count+1)*DIM,4));ids=[0,count]
    points=[]
    for i,row,piece,l,r,seg,_ in mom:
        if i==obs.CM:points.append(None)
        points.append((i,row,piece,l,r,seg))
    for z,point in enumerate(points):
        step=eye
        if point is None:rhs[(z+1)*DIM:(z+2)*DIM]=-q
        else:
            i,row,piece,l,r,seg=point
            if seg>=0:
                h=float(r-l);m=float((r+l)/2);k=np.sqrt(3)/6
                g1=mat(piece,row,m-h*k);g2=mat(piece,row,m+h*k)
                lhs=np.block([[eye-h*g1/4,-h*(.25-k)*g1],[-h*(.25+k)*g2,eye-h*g2/4]])
                st=d.solve(lhs,np.vstack((h*g1,h*g2)),check_finite=False)
                step=eye+(st[:DIM]+st[DIM:])/2
        blocks[2*z+2]=-step;blocks[2*z+3]=eye;ids.extend((z,z+1))
    overall=d.bsr_matrix((blocks,np.asarray(ids),2*np.arange(count+2)),shape=((count+1)*DIM,(count+1)*DIM)).tocsc()
    x=d.splu(overall,permc_spec='COLAMD').solve(rhs).reshape(count+1,DIM,4)
    x[0,:N+1]=0.;x[1]=x[0]
    ds=np.zeros((len(mom),2,DIM,4));s=np.empty((len(mom),2,DIM,4))
    for z,point in enumerate(points):
        if point is None:continue
        i,row,piece,l,r,seg=point
        s[i]=x[z:z+2]
        if seg>=0:
            ds[i,0]=float(r-l)*mat(piece,row,float(l))@s[i,0]
            ds[i,1]=float(r-l)*mat(piece,row,float(r))@s[i,1]
    need(np.isfinite(s).all() and np.isfinite(ds).all(),'finite four complete adjoint proposals')
    return s,ds


def full_adjoint(co,us,vs,K,beta,ell):
    x,y=ell;xp=x.derivative();yp=y.derivative()
    # I^*=-I. The original ordered primitive is retained on each parameter power.
    inner=[(a.derivative()*x+b.derivative()*y).primitive() for a,b in zip(us,vs)]
    acts=[]
    for drift,speed,aa,bb,cc,ee,ms,pairs in co:
        U=-(drift*x).derivative()+speed*yp+aa*x+cc*y
        V=-(drift*y).derivative()-speed*K*xp+bb*x+ee*y
        if ms is not None:V=V+(ms[0]*x+ms[1]*y).mean()
        for i,j in pairs:
            U=U+2*beta*us[j]*inner[i]
            V=V+2*beta*K*vs[j]*inner[i]
        acts.append((U,V))
    return acts


def hermite_pair(left,right,a,b,dt,k):
    val=[];der=[]
    for odd,sl in ((1,slice(0,N)),(0,slice(N,DIM))):
        u,v=d.hermite(left[sl,k],right[sl,k],a[sl,k],b[sl,k],dt,odd)
        val.append(u);der.append(v)
    return val,der


def source_pair(ell,C,E):
    z=er=0
    for f in ell:
        for n in range(f.p,f.d+1):
            m=2 if n else 1;j=n-1 if f.p else 288+n
            v=f.rows[f.d+n];e=f.e[f.d+n];av=3*v[0]+v[2]
            z+=m*av*C[j]
            er+=m*(abs(av)*E[j]+3*e*(abs(C[j])+E[j]))
    return F(z,3*ONE*DEN),F(er,3*ONE*DEN)


def field_pair(P,Q):
    c=e=0
    for a,b in zip(P,Q):
        need(a.p==b.p,'reflected Hilbert pair')
        for n in range(a.p,min(a.d,b.d)+1):
            ix=a.d+n;iy=b.d+n
            x=a.rows[ix];y=b.rows[iy];ex=a.e[ix];ey=b.e[iy]
            m=2 if n else 1
            # Mean of xi^k on [-1,1] through degree six, denominator 105.
            val=105*x[0]*y[0]+35*(x[0]*y[2]+x[1]*y[1]+x[2]*y[0])+21*(x[1]*y[3]+x[2]*y[2]+x[3]*y[1])+15*x[3]*y[3]
            c+=m*val
            e+=m*(sum(map(abs,x))*ey+sum(map(abs,y))*ex+ex*ey)
    return F(c,105*ONE**2),F(e,ONE**2)


def norm(pair):
    h,l,m=d.block_stats(d.norms(pair),ONE)
    return rt(h*h+l*l+m*m)


def cell(i):
    path,context,mom,U,V,ell,slp=CTX
    helper,base,drn,offs,rows,read,_=context
    _,row,piece,l,r,seg,_=mom[i];dt=r-l
    ix,rr,pp,aa,bb,ss,C,E,bub,src,cap=json.loads(gzip.decompress((path/str(i)).read_bytes()))
    need((i,row,piece,l,r,seg)==(ix,rr,pp,F(aa),F(bb),ss),'same signed primitive cell')
    beta,K,gamma,s=(poly.scalar(rows[row],k,l,r,read) for k in ('beta','K','gamma','s'))
    (u,w),_=poly.cubic(base,offs['base'],piece,l,r,F(helper.ALPHA),F(1))
    (a,b),_=poly.cubic(drn,offs['direction'],piece,l,r,F(1),poly.DELTA)
    co,us,vs=d.coeff_sets(beta,K,gamma,u,s+w,a,b)
    P=[hermite_pair(U[i],U[i+1],V[i,0],V[i,1],dt,k)[0] for k in range(4)]
    b0=F(bub[0],DEN) if seg>=0 else F(0)
    Umax=min(F('2.32e-9'),sum(Y**k*norm(v) for k,v in enumerate(P))+b0)
    rowsout=[]
    for j in range(4):
        L,Lp=hermite_pair(ell[i,0],ell[i,1],slp[i,0],slp[i,1],dt,j)
        LN=norm(L);Lx=norm([w.derivative() for w in L])
        A=F('7.000003');D=F('6.00002')
        B=F('.0004')*max((3*A*Lx+(48*A+3*D)*LN)/893,(14+3*A)*LN/80,14*Lx/4500)
        defect=full_adjoint(co,us,vs,K,beta,L)
        defect[0]=tuple(x+y for x,y in zip(defect[0],Lp))
        amp=[0]*577
        for k,p in enumerate(defect):
            y=Y**k
            for n,v in enumerate(d.norms(p)):amp[n]+=d.upper_integer(v*y.numerator,y.denominator)
        hi,lo,mu=d.block_stats(amp,ONE)
        raw=rt(hi*hi+lo*lo+mu*mu)
        center=[F(0)]*6;error=[F(0)]*6
        if seg>=0:
            for k in range(4):center[k],error[k]=source_pair(L,C[k],E[k])
            remainder=dt*norm(Lp)*b0
            for a,f in enumerate(defect):
                for b,p in enumerate(P):
                    c,e=field_pair(f,p)
                    center[a+b]+=dt*c;error[a+b]+=dt*e
            remainder+=dt*raw*b0
        else:
            # The true initial point may lie anywhere in this bracket.
            remainder=dt*(LN*F(src[0],DEN)+raw*Umax)
        rowsout.append((center,error,remainder,hi,lo,mu,raw,B,Umax))
    return i,rowsout
def endpoint(s,j):
    x=list(map(d.scaled,s[:,j]))
    ycap=F('3e-8');dm=F('3.4e-11')
    Robin=max(rt(2*sum((x[N+n]+k*x[n-1])**2 for n in range(1,N+1))) for k in (F(1,8),F(1,5)))
    cost=F('.00130')*ycap+F('.0049e-100')+F('7.2')*F('1.01e-14')+F('.064')*F('1.04e-17')
    return Robin*ycap+rt(2*sum(t*t for t in x[:N]))*cost+abs(x[N])*dm


def jump_fee(ell,slab,j):
    l,u,h,tail,m,phase=slab
    dx=[d.scaled(a)-d.scaled(b) for a,b in zip(ell[obs.CM-1,1,:,j],ell[obs.CM,0,:,j])]
    def mag(lo,hi):return max(abs(lo),abs(hi))
    er=max(abs(v-dx[N]) for v in h[j+1][0])**2+2*sum(t*t for t in dx[:N])
    for n in range(1,N+1):
        lo,hi=h[j+1][n]
        er+=mag(lo-2*dx[N+n],hi-2*dx[N+n])**2/2
    return P_MAX*(rt(er)+tail[j+1])


def curve(slab,j):
    _,_,_,_,m,phase=slab
    z=F('.0008')/(893+4500)
    G=F('.0008')/(893+320)+z*phase
    a=m-z
    need(a>3,'nonvanishing whole moving mean on the actual cut')
    return z*z/(m*m*a)+j*G*z*(2+z/m)/(m*a*a)+j*j*G*G/(2*a**3)


def poly_range(co,l,u):
    lo=hi=F(0)
    for c in reversed(co):
        vals=(l*lo,l*hi,u*lo,u*hi)
        lo=c+min(vals);hi=c+max(vals)
    return lo,hi


def choose_bound(data):
    # For any selected cells use a single Cauchy-Schwarz energy over their union;
    # each other cell instead costs its real body supremum times L1 of the test.
    total=sum(x[1] for x in data)
    ranked=sorted(data,key=lambda z:float(z[0]/z[1]) if z[1] else float('inf'))
    acc=F(0);left=total;best=total;where=0
    for n,(a,b) in enumerate(ranked,1):
        acc+=a;left-=b
        if n%8==0 or n==len(ranked):
            v=E_TUBE*rt(acc)+left
            if v<best:best=v;where=n
    return best,where,E_TUBE*rt(acc),total


def run(tree,old,keep):
    global CTX
    context=d.get_native(tree,old)
    state,slopes,receipt=full_trial()
    path=keep/'moments';path.mkdir();mom=d.capture(path)
    need(mom[obs.CM][3]==F(9,10) and mom[0][5]==-1 and mom[-1][4]==F(25,8),'true root-cut-end')
    q,cover=heads(context)
    helper,base,direction,offs,rows,read,identity=context
    d.nominal.N=N;nom=d.nominal.Nominal(d.np,rows,base,offs,helper,read)
    last=mom[-1];rr=float(last[4]);dx=rr-nom.nodes[last[2]];dz=rr-nom.center[last[1]]
    mR=nom.scalar[last[1],3]@d.np.array([1.,dz,dz*dz])+nom.alpha*d.np.polyval(base['piece_coefficients'][:,last[2],32],dx)+nom.offset[last[2],32]
    need(mR<0,'nominal terminal proposal mean')
    ell,slp=adjoint_trial(mom,nom,q,-1/mR)
    anchor=hashlib.sha256()
    for a,b in zip(ell,slp):
        anchor.update(a.astype('<f8').tobytes());anchor.update(b.astype('<f8').tobytes())
    gr,card=d.tent.restore_grams(keep)
    metric=[(d.tent.ROOT_LO,d.tent.BODY,F(1),F('.83'),F('.83'),F(0),F('.83'),F(27))]
    for rec,(w,sig,g,V,h) in zip(gr,card):
        metric.append((F(rec[1]),F(rec[2]),w,sig,g,rt(V/g),h,F(1)))
    need(len(metric)==4651,'full charged body carrier')
    CTX=path,context,mom,state,slopes,ell,slp
    ctr=[[F(0)]*6 for _ in range(4)];err=[[F(0)]*6 for _ in range(4)]
    rest=[F(0)]*4;unknown=[[] for _ in range(4)]
    peak=[F(0)]*4;ix=0;chain=bytes(32)
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for i,allrows in pool.map(cell,range(COUNT),chunksize=4):
            l,r=mom[i][3:5];p=l
            for j,(center,error,fee,H,L,m,raw,B,umax) in enumerate(allrows):
                for k in range(6):ctr[j][k]+=center[k];err[j][k]+=error[k]
                # The explicit known trial portion in the changing generator.
                rest[j]+=d.ceil160(fee+(r-l)*B*umax)
            while p<r:
                while metric[ix][1]<=p:ix+=1
                a,b,w,sig,g,off,h,mu=metric[ix];right=min(r,b)
                need(a<=p<right,'complete shared cover')
                for j,(_,_,_,H,L,m,raw,B,_) in enumerate(allrows):
                    dual=rt((H*H/h+L*L/g+(m+off*L)**2/mu)/w)+B*rt(1/(w*sig))
                    aa=d.ceil160((right-p)*dual**2)
                    bb=d.ceil160((right-p)*(raw+B)*(P_MAX+F('2.32e-9')))
                    unknown[j].append((aa,bb))
                    peak[j]=max(peak[j],raw)
                p=right
            rec=d.prim.canonical([i,[[*[list(map(str,t)) for t in row[:2]],*map(str,row[2:])] for row in allrows]])
            chain=hashlib.sha256(chain+hashlib.sha256(rec).digest()).digest()
            if i%256==255:d.emit('SELECTED_CUT_ADJOINT_PREFIX',dict(count=i+1,chain=chain.hex()))
    need(ix==4650,'all genuine matrix cells')
    summary=[]
    for j in range(4):
        epart,nsel,full,raw=choose_bound(unknown[j])
        end=endpoint(ell[-1,1],j)
        re=rest[j]+sum(Y**k*v for k,v in enumerate(err[j]))
        lo=min(poly_range(ctr[j],row[0],row[1])[0] for row in cover)
        hi=max(poly_range(ctr[j],row[0],row[1])[1] for row in cover)
        hull=[]
        for slab in cover:
            c,e=poly_range(ctr[j],slab[0],slab[1])
            jump=jump_fee(ell,slab,j)
            geom=curve(slab,j+1)
            fee=epart+end+jump+geom
            hull.append((min(F(0),c-re)-fee,max(F(0),e+re)+fee))
        # The separate signed central prediction multiplies t. All other bounds are two-sided.
        summary.append(dict(quarter_mode=j+1,source_and_adjoint_trial_center_polynomial=list(map(str,ctr[j])),
              unit_center_span=[str(lo),str(hi)],unit_signed_receiver_remainder=d.decimal(re),
              error_field_bulk=d.decimal(epart),energy_cells=nsel,energy_only_error=d.decimal(full),
              raw_only_error=d.decimal(raw),terminal_fee=d.decimal(end),
              physical_jump_fee=d.decimal(max(jump_fee(ell,row,j) for row in cover)),
              full_real_angle_quadratic_fee=d.decimal(max(curve(row,j+1) for row in cover)),
              full_branch_signed_physical_displacement_interval=[str(min(x[0] for x in hull)),str(max(x[1] for x in hull))],
              max_full_adjoint_defect=d.decimal(peak[j])))
    return dict(complete=True,entire_nonlinear_branch=True,source_and_true_state_both_included=True,
                quarter_rows=summary,full_physical_cut_A0_closed=False,old_science_calls=0,
                original_cubic_trial_solve_calls=0,source_cells=COUNT,charged_cells=4650,
                adjoint_binary64_proposal_sha256=anchor.hexdigest(),full_adjoint_certificate_chain=chain.hex(),
                full_trial_receipt=receipt,native_admission_sha256=d.tent.sha(d.prim.canonical(identity)))


def main():
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    need(os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==d.prim.REPO,'first four-row nonlinear cut adjoint')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(d.RELAY),str(d.PARAM)]
    for m in (obs,d,d.native,d.nominal,d.prim,d.poly,d.tent,d.tent.audit,d.tent.original,d.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(m.__file__).name))
    subjects.append(str(TOP/'scripts'/Path(__file__).name))
    lock=threading.Lock();stop=threading.Event()
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();print('SELECTED_CUT_ADJOINT_RULE_HEAD',h,flush=True);return h
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();threading.Thread(target=watch,daemon=True).start()
    with tempfile.TemporaryDirectory() as keep:res=run(tree,tree/'finite-original',Path(keep))
    res.update(event=ev,latest_rule_checked_head=check(),source_sha256=d.tent.sha(Path(__file__).read_bytes()))
    h=d.emit('SELECTED_CUT_ADJOINT_RESULT',res);print('SELECTED_CUT_ADJOINT_SHA256',h,flush=True)
    stop.set()


if __name__=='__main__':
    main()
