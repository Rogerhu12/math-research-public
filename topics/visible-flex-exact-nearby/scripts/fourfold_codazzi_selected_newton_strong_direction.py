"""One new inhomogeneous full-even positive Newton trial, all powers of the selected parameter."""
import argparse
import base64
import concurrent.futures
import gzip
import hashlib
import json
import math
import multiprocessing
import os
import subprocess
import tempfile
import threading
import time
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

import fourfold_codazzi_finite_negative_root_five_columns as native
import fourfold_codazzi_finite_whole_cayley_waist as nominal
import fourfold_codazzi_selected_positive_primitive_receipt as prim
import fourfold_codazzi_selected_positive_primitive_math as poly
import fourfold_codazzi_charged_root_tent as tent

N=12
DIM=2*N+1
ONE=poly.ONE
DEN=prim.D
Y=prim.Y
YUP=[Y**i for i in range(6)]
TOP=tent.TOP
PARAM=TOP/'notes/2026-11-29-R150-finite-native-received-inputs.json'
RELAY=TOP/'scripts/fourfold_codazzi_finite_original_native_input_exchange.py'
WF='.github/workflows/visible-exact-selected-newton-strong-direction.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-newton-strong-direction-contract.md'
CELLS=4656
CTX=None


def need(ok,msg):
    if not ok:raise ValueError(msg)


def emit(label,body):
    raw=prim.canonical(body)
    print(label,raw.decode().strip(),flush=True)
    return hashlib.sha256(raw).hexdigest()


def capture(path):
    moments=[]
    orig=prim.payload
    def keep(packet):
        data,raw=orig(packet)
        if len(data)==11:
            i,row,piece,l,r,seg,C,E,b,g,cap=data
            need(i==len(moments),'one original ordered source cover')
            (path/str(i)).write_bytes(gzip.compress(raw,compresslevel=1,mtime=0))
            ids=[*range(N),288,*range(289,289+N)]
            moments.append((i,row,piece,F(l),F(r),seg,
                            np.array([[C[k][j]/DEN for k in range(4)] for j in ids])))
        return data,raw
    with patch.object(prim,'payload',keep):
        rec=prim.receive(threading.Event())
    need(len(moments)==CELLS and rec['all_original_job_log_sha256']=='658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab'
         and rec['terminal_actual_sha256']=='97b8432e4bfc81e07ed1ceabbfd07ea86e20d1e2332f5de32b72459ce9141f3f','original moment and every correction receipt')
    return moments


def get_native(tree,old):
    desc=json.loads((tree/PARAM).read_bytes())
    need(tent.sha((tree/RELAY).read_bytes())==desc['source_sha256'],'immutable portable reader')
    relay=native.module(tree/RELAY,'positive_direction_native_input')
    inputs,tmp,man,roles,admit=relay.admitted_portable(native,old,desc)
    global np,solve,bsr_matrix,splu
    import numpy as np
    import flint
    from scipy.linalg import solve
    from scipy.sparse import bsr_matrix
    from scipy.sparse.linalg import splu
    flint.ctx.prec=320
    c,tc,positive,nu,helper,base,direction,offs,rows,read,chosen,ident=native.make_context(np,flint,inputs,tmp,man,roles,admit)
    return helper,base,direction,offs,rows,read,ident


def gauss_trial(mom,nom,pref):
    # Unknowns are positive complex sine-imaginary, independent mean, cosine-real.
    # The old nominal matrix uses normalized real coordinates.
    norm=np.r_[np.full(N,-np.sqrt(2.)),1.,np.full(N,np.sqrt(2.))]
    def mat(piece,row,r):return nom.matrix(piece,row,r)*norm[None,:]/norm[:,None]
    a11=.25;a12=.25-np.sqrt(3)/6;a21=.25+np.sqrt(3)/6
    E=np.eye(DIM)
    count=len(mom)
    blocks=np.zeros((2*(count+1),DIM,DIM))
    blocks[0,:N,N+1:]=np.eye(N)
    blocks[1,N,N]=1.
    blocks[1,N+1:,:N]=np.eye(N)
    blocks[1,N+1:,N+1:]=-pref*np.eye(N)
    rhs=np.zeros(((count+1)*DIM,4))
    ind=[0,count]
    for i,row,piece,l,r,seg,M in mom:
        dt=float(r-l);mid=float((r+l)/2)
        if seg<0:
            step=E
        else:
            gl=mat(piece,row,mid-dt*np.sqrt(3)/6)
            gr=mat(piece,row,mid+dt*np.sqrt(3)/6)
            b=np.block([[E-dt*a11*gl,-dt*a12*gl],[-dt*a21*gr,E-dt*a11*gr]])
            # Work in scaled derivatives already multiplied by the interval length.
            z=solve(b,np.vstack((np.column_stack((dt*gl,M)),np.column_stack((dt*gr,M)))),
                    check_finite=False)
            extension=(z[:DIM]+z[DIM:])/2
            step=E+extension[:,:DIM]
            rhs[(i+1)*DIM:(i+2)*DIM]=extension[:,DIM:]
        blocks[2*i+2]=-step;blocks[2*i+3]=E
        ind.extend((i,i+1))
    matall=bsr_matrix((blocks,np.asarray(ind),2*np.arange(count+2)),
                       shape=((count+1)*DIM,(count+1)*DIM)).tocsc()
    state=splu(matall,permc_spec='COLAMD').solve(rhs).reshape(count+1,DIM,4)
    state[0,N+1:,:]=0.
    state[1]=state[0]
    slopes=np.zeros((count,2,DIM,4))
    for i,row,piece,l,r,seg,M in mom:
        if seg<0:continue
        h=float(r-l)
        slopes[i,0]=h*mat(piece,row,float(l))@state[i]+M
        slopes[i,1]=h*mat(piece,row,float(r))@state[i+1]+M
    need(np.isfinite(state).all() and np.isfinite(slopes).all(),'complete finite new forced trial')
    return state,slopes


def archive(state,slopes):
    h=hashlib.sha256()
    for i in range(0,CELLS,6):
        j=min(CELLS,i+6)
        raw=np.concatenate((state[i:j],slopes[i:j,0],slopes[i:j,1]),axis=1).astype('<f8').tobytes()
        if j==CELLS:raw+=state[-1].astype('<f8').tobytes()
        h.update(raw)
        packet=gzip.compress(raw,compresslevel=6,mtime=0)
        emit('SELECTED_NEWTON_FORCED_ANCHOR',dict(first=i,stop=j,bytes=len(raw),sha256=tent.sha(raw),
             gzip_sha256=tent.sha(packet),base64=base64.b64encode(packet).decode()))
    return h.hexdigest()


def upper_integer(x,den):
    return -(-x//den)


def scaled(x):
    return F.from_float(float(x))


def interval_ball_field(C,E,dt,odd):
    s=-1 if odd else 1
    ids=range(0,288) if odd else range(288,577)
    ids=list(ids)
    rows=[];err=[]
    if odd:rows=[[0]*4];err=[0]
    q=DEN*dt.numerator
    for j in ids:
        n=C[j]*ONE*dt.denominator
        m=poly.nearest(n,q)
        rows.append([m,0,0,0])
        err.append(upper_integer(E[j]*ONE*dt.denominator+abs(n-q*m),q))
    return poly.Field(int(odd),[[s*v for v in z] for z in rows[:0:-1]]+rows,err[:0:-1]+err)


def hermite(left,right,dl,dr,dt,odd):
    rows=[];errs=[];ds=[];de=[]
    if odd:rows=[[0]*4];errs=[0];ds=[[0]*4];de=[0]
    for x,y,a,b in zip(left,right,dl,dr):
        x,y,a,b=map(scaled,(x,y,a,b))
        cc=[x,a,3*(y-x)-2*a-b,2*(x-y)+a+b]
        co=poly.affine(cc,F(1,2),F(1,2))
        q,er=poly.enclosed(co,F(0));rr,re=poly.enclosed([k*co[k]*2/dt for k in range(1,4)],F(0))
        rows.append(q);errs.append(er);ds.append(rr);de.append(re)
    def fld(c,e):
        return poly.Field(int(odd),[[(-v if odd else v) for v in z] for z in c[:0:-1]]+c,e[:0:-1]+e)
    return fld(rows,errs),fld(ds,de)


def coeff_sets(beta,K,gamma,u,v,a,b):
    S=[u*u+K*v*v,2*(u*a+K*v*b),a*a+K*b*b]
    zero=poly.Field.exact(0)
    us=[u,a];vs=[v,b]
    out=[]
    for n in range(3):
        pairs=[(i,n-i) for i in range(2) if 0<=n-i<2]
        def prod(X,Y):
            z=[X[i]*Y[j] for i,j in pairs]
            return z[0] if len(z)==1 else z[0]+z[1]
        uu=prod(us,us);vv=prod(vs,vs);uv=prod(us,vs)
        one=1 if n==0 else 0
        meanrow=(gamma*K*vs[n].derivative(),-gamma*us[n].derivative()) if n<2 else None
        out.append((-beta*S[n].primitive(),gamma*vs[n].mean() if n<2 else zero,
                    -beta*(3*uu+K*vv+one),-2*beta*K*uv,-2*beta*uv,
                    beta*(-uu-3*K*vv+one),meanrow,pairs))
    return out,us,vs


def apply(co,us,vs,K,beta,h):
    x,y=h;xp=x.derivative();yp=y.derivative()
    inner=[(U*x+K*V*y).primitive() for U,V in zip(us,vs)]
    out=[]
    for d,vmean,aa,bb,cc,ee,ms,ii in co:
        U=d*xp+vmean*K*yp+aa*x+bb*y
        V=d*yp-vmean*xp+cc*x+ee*y
        if ms is not None:U=U+ms[0]*y.mean();V=V+ms[1]*y.mean()
        for i,j in ii:
            U=U-2*beta*us[i].derivative()*inner[j]
            V=V-2*beta*vs[i].derivative()*inner[j]
        out.append((U,V))
    return out


def norms(pair):
    # Nonnegative upper on each positive complex Fourier coefficient in units ONE.
    result=[0]*577
    for field in pair:
        start=1 if field.p else 0
        for j in range(start,field.d+1):
            ix=j-1 if field.p else 288+j
            need(ix<577,'trial applied support fits complete signed coefficient carrier')
            ii=field.d+j
            result[ix]=sum(map(abs,field.rows[ii]))+field.e[ii]
    return result


def sqrti(n):
    r=math.isqrt(n)
    return r+int(r*r<n)


def block_stats(v,Z):
    high=2*sum(v[j]**2 for j in (*range(64,288),*range(353,577)))
    low=2*sum(v[j]**2 for j in (*range(64),*range(289,353)))
    return F(sqrti(high),Z),F(sqrti(low),Z),F(v[288],Z)


def pair_value(vec):
    # Exact upper amplitudes over the common parameter interval for one node.
    absvals=[]
    for row in vec:
        absvals.append(sum(YUP[k]*abs(scaled(row[k])) for k in range(4)))
    return absvals


def gates(vec):
    m=pair_value(vec)
    weights=[*range(1,N+1),0,*range(1,N+1)]
    A0=sum((2 if j else 1)*v for j,v in zip(weights,m))
    slope=sum((2 if j else 1)*4*j*v for j,v in zip(weights,m))
    A3=sum((2 if j else 1)*(1+4*j)**3*v for j,v in zip(weights,m))
    h1=m[N]**2+sum(2*(1+(4*j)**2)*m[N+j]**2 for j in range(1,N+1))
    return F(893)*A0+80*slope+4500*m[N],A3,h1


def worker(i):
    directory,context,mom,state,slopes=CTX
    helper,base,drn,offs,rows,read,_=context
    _,row,piece,l,r,seg,_=mom[i];dt=r-l
    rec=json.loads(gzip.decompress((directory/str(i)).read_bytes()))
    ix,rr,pp,ll,hh,ss,C,E,bub,src,cap=rec
    need((i,row,piece,l,r,seg)==(ix,rr,pp,F(ll),F(hh),ss),'same signed source cell')
    beta,K,gamma,s=(poly.scalar(rows[row],k,l,r,read) for k in ('beta','K','gamma','s'))
    (u,w),_=poly.cubic(base,offs['base'],piece,l,r,F(helper.ALPHA),F(1))
    (aa,bb),_=poly.cubic(drn,offs['direction'],piece,l,r,F(1),poly.DELTA)
    co,us,vs=coeff_sets(beta,K,gamma,u,s+w,aa,bb)
    R=[None]*6
    for k in range(4):
        trial=[];der=[]
        for odd,sl in ((True,slice(0,N)),(False,slice(N,DIM))):
            z,zz=hermite(state[i,sl,k],state[i+1,sl,k],slopes[i,0,sl,k],slopes[i,1,sl,k],dt,odd)
            trial.append(z);der.append(zz)
        # Start from derivative minus the exact original interval average.
        if seg>=0:
            der=[field-interval_ball_field(C[k],E[k],dt,o) for field,o in zip(der,(True,False))]
        R[k]=der if R[k] is None else [z+s0 for z,s0 in zip(R[k],der)]
        for p,act in enumerate(apply(co,us,vs,K,beta,trial)):
            idx=k+p
            R[idx]=[-z for z in act] if R[idx] is None else [a-z for a,z in zip(R[idx],act)]
    total=[0]*577
    for k,v in enumerate(R):
        ym=YUP[k]
        for idx,a in enumerate(norms(v)):
            total[idx]+=upper_integer(a*ym.numerator,ym.denominator)
    H,L,m=block_stats(total,ONE)
    if seg<0:
        # The ordinary source on this whole uncertain bracket is charged in raw units.
        bubble=F(src[0],DEN)
        b0=b1=F(0)
    else:
        # Here b'=f-f_average, b vanishes at both ends and its complete A0 and
        # A0 angular-derivative bounds are exactly the saved original bubble bounds.
        bubble=F(poly.recv(bub,cap),DEN)
        b0,b1=F(bub[0],DEN),F(bub[1],DEN)
    # Use exact dyadic Hermite Bezier control points; no rounded float interpolation.
    maxbody=F(0)
    for n in range(4):
        bmode=[]
        for j in range(DIM):
            vals=[]
            for k in range(4):
                a,b=scaled(state[i,j,k]),scaled(state[i+1,j,k])
                p,q=scaled(slopes[i,0,j,k]),scaled(slopes[i,1,j,k])
                vals.append((a,a+p/3,b-q/3,b)[n])
            bmode.append(sum(abs(x)*YUP[k] for k,x in enumerate(vals)))
        modes=[*range(1,N+1),0,*range(1,N+1)]
        maxbody=max(maxbody,sum((1 if not j else 2)*(893+320*j)*v for j,v in zip(modes,bmode))+4500*bmode[N])
    return i,(H,L,m,bubble,maxbody+(893+4500)*b0+80*b1)


def ceil160(q):
    scale=1<<160
    return F(tent.ceiling(q*scale),scale)


def root(q):
    scale=1<<160
    return F(sqrti(tent.ceiling(q*scale**2)),scale)


def decimal(v):
    den=10**24
    return str(F(tent.ceiling(v*den),den))


def lower_node(vec,kind):
    modes=[*range(1,N+1),0,*range(1,N+1)]
    mag=[]
    for x in vec:
        mag.append(max(F(0),abs(scaled(x[0]))-sum(YUP[k]*abs(scaled(x[k])) for k in (1,2,3))))
    if kind=='cut':return max([mag[N]]+[F(4*j)*mag[N+j] for j in range(1,N+1)])
    return sum((1 if not j else 2)*((1+4*j)**3 if kind=='end' else 893+320*j)*v for j,v in zip(modes,mag))+(4500*mag[N] if kind=='body' else 0)


def run(tree,old,keep):
    import fourfold_codazzi_charged_selected_ordinary_source as measured
    global CTX
    moment_dir=keep/'moments';moment_dir.mkdir()
    context=get_native(tree,old)
    moment=capture(moment_dir)
    helper,base,direction,offs,rows,read,ident=context
    need(moment[0][3]==helper.ROOT[0] and moment[0][4]==helper.ROOT[1]
         and moment[0][5]==-1 and moment[-1][4]==F(25,8),'actual uncertain root and full positive interval')
    nominal.N=N
    nom=nominal.Nominal(np,rows,base,offs,helper,read)
    last=moment[-1]
    # -1/m_R in the simple terminal trial, with the true physical row validated below.
    raw=base['piece_coefficients'][:,last[2],32]
    r=float(last[4]);dx=r-nom.nodes[last[2]];dz=r-nom.center[last[1]]
    mR=nom.scalar[last[1],3]@np.array([1.,dz,dz*dz])+nom.alpha*np.polyval(raw,dx)+nom.offset[last[2],32]
    need(mR<0,'same nominal terminal radial mean')
    state,slopes=gauss_trial(moment,nom,-1/mR)
    anchor=archive(state,slopes)
    cut=next(i for i,v in enumerate(moment) if v[3]==F(9,10))
    cuttr=root(gates(state[cut])[2]);endtr=gates(state[-1])[1]
    emit('SELECTED_NEWTON_FORCED_NODES',dict(complete=True,trial_archive_sha256=anchor,cells=CELLS,
         cut_even_H1=decimal(cuttr),end_A3=decimal(endtr),cut_lower=str(lower_node(state[cut],'cut')),
         end_lower=str(lower_node(state[-1],'end')),all_even_root_exact=True,admission=tent.sha(prim.canonical(ident))))
    point=[]
    save=tent.restore_grams
    def retain(path):
        rows,card=save(path)
        point.append((tent.ROOT_LO,tent.BODY,F(1),F('.83')))
        point.extend((F(r[1]),F(r[2]),rec[0],rec[1]) for r,rec in zip(rows,card))
        return rows,card
    with patch.object(tent,'restore_grams',retain):
        metric=measured.read_metric(keep)
    need(len(point)==4651,'complete physical density for both signed cut tests')
    CTX=(moment_dir,context,moment,state,slopes)
    chain=bytes(32)
    sqraw=sqJ=F(0);peak=F(0);ix=0
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for i,(H,L,m,bub,gate) in pool.map(worker,range(CELLS),chunksize=5):
            a,b=moment[i][3:5]
            p=a
            while p<b:
                while metric[ix][1]<=p:ix+=1
                lo,hi,w,h,g,off,q,mu=metric[ix];right=min(b,hi);need(lo<=p<right,'complete true Gram and forcing overlap')
                j0=root(w*((F(9,8)*H)**2/h+(F(9,8)*L)**2/g+(q*m+F(9,8)*off*L)**2/mu))
                # Unknown disposition of the true bubble is kept in the full joint gain.
                rate=root(max(w*F(81,64)/h,w*(F(81,64)/g+F(81,64)*off**2/mu+q*q/mu)))
                raw=root(H*H+L*L+m*m)+bub
                dual=min(F('4.70032')*raw,j0+min(F('4.70032'),rate)*bub)
                sqraw+=ceil160((right-p)*raw**2);sqJ+=ceil160((right-p)*dual**2);p=right
            peak=max(peak,gate)
            row=prim.canonical([i,*map(str,(H,L,m,bub,gate))]);chain=hashlib.sha256(chain+hashlib.sha256(row).digest()).digest()
            if i%256==255:emit('SELECTED_NEWTON_VERIFIED_PREFIX',dict(count=i+1,chain=chain.hex(),raw=decimal(root(sqraw)),J=decimal(root(sqJ)),trial_body=decimal(peak)))
    need(ix==4650,'all complete body rows')
    # Signed simple terminal trial, original normalized physical remainder and independent scalar.
    rr=state[-1]
    yp=root(sum(2*x*x for x in pair_value(rr)[N+1:]))
    zp=pair_value(rr)[N]
    signed=F(0)
    for decay in (F(1,8),F(1,5)):
        amps=[sum(YUP[k]*abs(-scaled(rr[j-1,k])+decay*scaled(rr[N+j,k])) for k in range(4)) for j in range(1,N+1)]
        signed=max(signed,root(2*sum(x*x for x in amps)))
    bc=5*(signed+F('.0004')*yp+F('7.28e-14'))+F('.659')*(zp+F('.00023')*yp+F('1.04e-17'))
    J=root(sqJ);raw=root(sqraw)
    energy=2*J+root(F('2.95e-11'))*bc
    Yerr=root((bc**2+J**2/F('3.55e-13'))/F('.20'))
    oddfee=signed+F('.0004')*yp+F('7.28e-14')
    meanfee=zp+F('.00023')*yp+F('1.04e-17')
    endpoint_error=root(Yerr**2+(F('.2004')*Yerr+oddfee)**2+(F('.00023')*Yerr+meanfee)**2)
    modes=[*range(1,N+1),0,*range(1,N+1)]
    carr=state[cut]
    cut_bounds=[]
    for j in range(N+1):
        gains=[]
        for power in range(3,19):
            length=F(1,2**power);c=F(9,10)
            # Use both signs of the one-sided cut identity with the true physical L2 source.
            for sign in (-1,1):
                left=min(c,c+sign*length);right=left+length
                sq=F(0);running=F(0)
                for a,b,w0,sigma in point:
                    start=max(left,a);stop=min(right,b)
                    if start>=stop:continue
                    d=stop-start
                    t0,t1=(start-left)/length,(stop-left)/length
                    if sign==1:t0,t1=1-t1,1-t0
                    C=F(4*j*172+1394)
                    v0=1/length+C*t0;v1=1/length+C*t1
                    sq+=d*(v0*v0+v0*v1+v1*v1)/(3*w0*sigma)
                    running+=d
                need(running==length,'complete observed collar')
                gains.append(root(sq)*energy+root(length/3)*raw)
        cut_bounds.append(min(gains))
    def lowmag(row):
        return max(F(0),abs(scaled(row[0]))-sum(YUP[k]*abs(scaled(row[k])) for k in (1,2,3)))
    def loamp(row,j,bound):
        # A raw L2 bound costs that same amount on a single complex coefficient.
        return max(F(0),lowmag(row)-bound)
    cutlo=[loamp(row,j,cut_bounds[j]) for row,j in zip(carr,modes)]
    endlo=[loamp(row,j,endpoint_error) for row,j in zip(rr,modes)]
    # root() is upward; take one dyadic unit off for a nonnegative lower square root.
    cutH1lo=max(F(0),root(cutlo[N]**2+sum(2*(1+(4*j)**2)*cutlo[N+j]**2 for j in range(1,N+1)))-F(1,1<<160))
    endA3lo=sum((2 if j else 1)*(1+4*j)**3*v for j,v in zip(modes,endlo))
    bodylo=max(sum((2 if j else 1)*(893+320*j)*v for v,j in zip(vv,modes))+4500*vv[N] for vv in (endlo,cutlo))
    # End-point derivative and actual high-frequency coefficients are covered by RE.(1).
    # H4 aperture is computed conservatively on the original selected data as in the contract.
    return dict(complete=True,common_trial_anchor_sha256=anchor,actual_full_defect_chain=chain.hex(),
         true_full_raw_defect=decimal(raw),true_charged_defect_J=decimal(J),true_terminal_affine_B=decimal(bc),
         whole_infinite_charged_error=decimal(energy),whole_terminal_even_raw_error=decimal(Yerr),
         trial_body_gate=decimal(peak),trial_cut_even_H1=decimal(cuttr),trial_terminal_A3=decimal(endtr),
         trial_cut_single_lower=str(lower_node(state[cut],'cut')),trial_terminal_A3_lower=str(lower_node(rr,'end')),
         true_cut_H1_lower=str(cutH1lo),true_terminal_A3_lower=str(endA3lo),true_body_L_lower=str(bodylo),
         true_cut_per_quarter_raw_error=[decimal(e) for e in cut_bounds],
         true_cut_H1_upper='c_2002',true_terminal_A3_upper='c_2002',true_body_L_upper='c_2002',
         strong_upper_recurrence='c_0=10^30; c_(j+1)=(1000*c_j)^1000',
         strong_true_gates_by_trial_only=False,original_scientific_producer_calls=0,
         common_parameter=str(Y),trial_quarter_modes=N,true_residual_quarter_modes_at_most=480)


def main():
    import sys
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    old=tree/'finite-original'
    need(os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['GITHUB_REPOSITORY']==prim.REPO,'first registered true forced direction')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(RELAY),str(PARAM)]
    for mod in (native,nominal,prim,poly,tent,tent.audit,tent.original,tent.charged):
        subjects.append(str(TOP/'scripts'/Path(mod.__file__).name))
    subjects += [str(TOP/'scripts'/Path(__file__).name),str(TOP/'scripts/fourfold_codazzi_charged_selected_ordinary_source.py')]
    lock=threading.Lock();last=[0.]
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
            print('SELECTED_NEWTON_RULE_HEAD',head,flush=True);last[0]=time.monotonic()
            return head
    stop=threading.Event()
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();th=threading.Thread(target=watch,daemon=True);th.start()
    try:
        with tempfile.TemporaryDirectory() as path:
            result=run(tree,old,Path(path))
        result.update(event=ev,latest_rule_checked_head=check(),source_sha256=tent.sha(Path(__file__).read_bytes()))
        digest=emit('SELECTED_NEWTON_FORCED_RESULT',result);print('SELECTED_NEWTON_FORCED_SHA256',digest,flush=True)
        if 'GITHUB_OUTPUT' in os.environ:
            with open(os.environ['GITHUB_OUTPUT'],'a') as out:
                out.write('result='+prim.canonical(result).decode().strip()+'\nsha256='+digest+'\n')
    finally:stop.set();th.join(timeout=2)


if __name__=='__main__':
    main()
