"""Batch independent virtual observations through one material pivot chain."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve, lu_factor, lu_solve

from material_terminal_dyadic_blocks import dot, inverse_certificate, mag, pair, plus, sgn, sl, sym, tr, U
from material_terminal_complete_element_observations import ORDER, SAMPLES, anchored, shapes
from material_terminal_centered_scalar import n
from material_terminal_segment_backward import add_block, charge
from material_terminal_selected_interface_gram import EPS, UP


def subtract(a,b):
    return plus(a,sgn(b))


def inverse_columns(A,B,solve,k):
    Y=pair(solve(B[0]))
    for repeat in range(2):
        AY,ey=dot(A,Y,k)
        residual=subtract(B,AY)
        if repeat==0:
            Y=plus(Y,pair(solve(residual[0]+residual[1])))
    return Y,mag(residual)+ey+20*U**2*(mag(B)+mag(AY))


def schur_entry(C,Y,B,e,k,symmetric):
    product,ep=dot(tr(Y),B,k)
    out=subtract(C,product)
    err=ep+80*U**2*(mag(C)+mag(product))+(mag(Y).T@e)*(1+2e-11)
    if symmetric:
        out=sym(out)
        err=(err+err.T)*(.5+4*U)
    return out,err*(1+1e-12)+1e-250


def batched_pivot(M,X,D,weight,positive,k):
    # Each virtual experiment consists of the common matrix, one tall X block
    # and its own symmetric D. There is no joint bound across virtual experiments.
    a,t=slice(0,n),slice(n,None)
    A=sl(M,a,a)
    if not np.array_equal(A[0],A[0].T) or not np.array_equal(A[1],A[1].T):
        raise ArithmeticError('asymmetric material pivot')
    if positive:
        f=cho_factor(A[0],lower=True,check_finite=False)
        solve=lambda b:cho_solve(f,b,check_finite=False)
    else:
        f=lu_factor(A[0],check_finite=False)
        solve=lambda b:lu_solve(f,b,check_finite=False)
    neg,_=inverse_certificate(A,solve,positive)
    if positive and neg:
        raise ArithmeticError('lost material bubble coercivity')
    B,C=sl(M,a,t),sl(M,t,t)
    Y,er=inverse_columns(A,B,solve,k)
    Mnew,e22=schur_entry(C,Y,B,er,k,True)
    inv=1/np.sqrt(weight)
    v,u=inv[a],inv[t]
    common=np.r_[v*(er@u),u*(er.T@v+e22@u)]*UP+1e-245
    Xnew=[];Dnew=[];rows=[]
    for xx,dd in zip(X,D):
        bb,cc=sl(xx,a,slice(None)),sl(xx,t,slice(None))
        yy,ee=inverse_columns(A,bb,solve,k)
        cx,ec=schur_entry(cc,Y,bb,ee,k,False)
        dx,ed=schur_entry(dd,yy,bb,ee,k,True)
        Xnew.append(cx);Dnew.append(dx)
        # Freeze the single orientation cx, and its exact transpose, together.
        # The identity tilde B=A Y, tilde C=Cnew+Y^T A Y proves e22,ec,ed
        # in the original coordinates; no inverse norm is multiplied into rows.
        fields=common+np.r_[v*ee.sum(axis=1),u*ec.sum(axis=1)]*UP+1e-245
        virtual=(ee.T@v+ec.T@u+ed.sum(axis=1))*UP+1e-245
        if not np.isfinite(fields).all() or not np.isfinite(virtual).all():
            raise ArithmeticError('nonfinite back substitution')
        rows.append(np.r_[fields,virtual])
    return Mnew,Xnew,Dnew,rows,common,neg


def initialize(blocks,cols,weight,p,is_anchor):
    size=7*n+p
    M=(np.zeros((size,size)),np.zeros((size,size)))
    for j,a in enumerate(ORDER):
        s=slice(j*n,(j+1)*n)
        for l,b in enumerate(ORDER):
            t=slice(l*n,(l+1)*n)
            for k in (0,1): M[k][s,t]=blocks[a][b][k]
        t=slice(7*n,7*n+p-2)
        for k in (0,1):
            M[k][s,t]=cols[a][k]
            M[k][t,s]=cols[a][k].T
    if is_anchor:anchored(M,5*n+np.arange(n),7*n+p-1)
    base=charge((abs(M[0]-M[0].T)+abs(M[1]-M[1].T))*.5+60*U**2*mag(M),weight)
    M=sym(M)
    X=[];D=[];errs=[]
    j=np.arange(n)
    for x in SAMPLES:
        xx=(np.zeros((size,n)),np.zeros((size,n)))
        v=shapes(x)
        for k,a in enumerate(ORDER):xx[0][k*n+j,j]=EPS*v[a]
        X.append(xx);D.append((np.zeros((n,n)),np.zeros((n,n))))
        errs.append(np.r_[base,np.zeros(n)])
    return M,X,D,np.array(errs),base


def condense(blocks,cols,weight,p,is_anchor):
    M,X,D,errs,common=initialize(blocks,cols,weight,p,is_anchor)
    for k in range(5):
        M,X,D,err,base,count=batched_pivot(M,X,D,weight[k*n:],True,5)
        if count:raise ArithmeticError('indefinite radial bubble')
        common[k*n:]+=base
        errs[:,k*n:]+=np.asarray(err)
    return M,X,D,errs,common


def close(M,X,D,errs,weight,front,back):
    M=tuple(a.copy() for a in M)
    p=len(front.ports)
    rows=np.zeros(2*n+p)
    for first,ext in ((0,front),(n,back)):
        take=np.r_[np.arange(first,first+n),np.arange(2*n,2*n+p)]
        add_block(M,take,ext.matrix,weight[5*n:],rows)
        rows[first:first+n]+=ext.trace
        rows[2*n:]+=ext.ports
    errs[:,5*n:7*n+p]+=rows[None,:]
    neg=front.negative+back.negative
    for k in (5,6):
        M,X,D,er,_,count=batched_pivot(M,X,D,weight[k*n:],False,5)
        errs[:,k*n:]+=np.asarray(er)
        neg+=count
    for xx,dd,r in zip(X,D,errs):
        field=UP*max(front.inner,back.inner,float(r[:7*n].max()))
        yield tuple(np.block([[m,x],[x.T,d]]) for m,x,d in zip(M,xx,dd)),r[7*n:]*UP,field,neg



from functools import lru_cache


@lru_cache(maxsize=1)
def fourier_grid():
    from decimal import Decimal,localcontext
    j=np.arange(n);mid=2*(n-1)
    index={(s,t):(t*j[None,:]-s*j[:,None]+mid).ravel() for s in (-1,1) for t in (-1,1)}
    amplitudes=[]
    for strip in ('0','.0009','.00225','.005'):
        with localcontext() as ctx:
            ctx.prec=65
            ex=np.array([float((Decimal(strip)*int(3*v)).exp()) for v in j])
        for k in range(3):
            m=(3*j).astype(float)**k/2
            amplitudes.append(((1,m/ex),(-1,m*ex*(-1)**k)))
    N=8192;angle=6.283185307179586/N
    unit=complex(1-angle**2/2+angle**4/24-angle**6/720,angle-angle**3/6+angle**5/120)
    roots=np.ones(N,complex)
    for i in range(1,N):roots[i]=roots[i-1]*unit
    return index,amplitudes,roots.real[(np.arange(mid+1)[:,None]*np.arange(N))%N]


def signed_angular_coefficients(C):
    # Real part of exp(i k X) is common to the two signed scalar sides.
    # Each bin is the sum of at most 355 dyadic products for each ordered pair.
    index,amps,_=fourier_grid();mid=2*(n-1)
    coeff=[];err=[]
    for vectors in amps:
        f=np.zeros(2*mid+1);absolute=0.
        for s,x in vectors:
            for t,y in vectors:
                v=C*x[:,None]*y[None,:]
                f+=np.bincount(index[s,t],weights=v.ravel(),minlength=len(f))
                absolute+=abs(v).sum()
        coeff.append(np.r_[f[mid],f[mid+1:]+f[mid-1::-1]])
        err.append(2.5e-13*absolute+1e-235)
    return np.asarray(coeff),np.asarray(err)


def pack_port(M,er,field,neg,gram):
    p=len(M[0])-n
    A,B=M
    R=A[p:,p:]+B[p:,p:]
    # Direct dyadic half-word summation and the final Fourier rounding both
    # move only the virtual diagonal. Preserve the complete cross port columns.
    c,e=signed_angular_coefficients(R)
    rfee=3e-15*(abs(A[p:,p:])+abs(B[p:,p:])).sum(axis=1)+1e-235
    return dict(P0=A[:p,:p],P1=B[:p,:p],Y0=A[:p,p:],Y1=B[:p,p:],
                fourier=c,ferr=e,rowRadius=rfee,errors=er,field=field,negative=neg,gram=gram)


def combine_port(L,H,sgn,mean_only=False):
    from fractions import Fraction as F
    from material_terminal_merge_backward import inertia
    from material_terminal_matched_source_merge import physical_budgets
    from material_terminal_selected_interface_gram import solve
    perm=[0,1,4,5,2,3];idx=[0,1,2,3,0,0]
    s=np.array([1,1,-1,-1,0,0]);mask=np.outer(s,s)
    def ent(d,key,i=None):
        raw=np.asarray(d[key+'0'],dtype=np.longdouble)+np.asarray(d[key+'1'],dtype=np.longdouble)
        return raw if i is None else raw[i]
    P=ent(L,'P')[np.ix_(perm,perm)]-mask*ent(H,'P')[np.ix_(idx,idx)]
    y=ent(L,'Y',perm)-(s*sgn)[:,None]*ent(H,'Y',idx)
    G=L['gram'];P[4:,4:]-=np.longdouble(6)/35*G
    el,eh=L['errors'],H['errors']
    ep=el[perm]+abs(s)*eh[idx]; ep[:4]+=2*np.asarray(physical_budgets(),float)
    et=max(5.73401e-7+1.648946e-8+5.60167e-7+1.601156e-8,
           5.60167e-7+1.601156e-8+5.47765e-7+1.557460e-8)/35
    ep[4:]+=et*UP+1.001e-10
    ey=el[6:]+eh[4:]+L['rowRadius']+H['rowRadius']
    # Enclose both original two-word arrays before conditioning on P.
    yl=abs(L['Y0'][perm])+abs(L['Y1'][perm])
    yh=abs(s[:,None])*(abs(H['Y0'][idx])+abs(H['Y1'][idx]))
    py=3e-15*(yl+yh)+1e-240
    ep+=py.sum(axis=1)
    ey+=py.sum(axis=0)
    pl=abs(L['P0'][np.ix_(perm,perm)])+abs(L['P1'][np.ix_(perm,perm)])
    ph=abs(mask)*(abs(H['P0'][np.ix_(idx,idx)])+abs(H['P1'][np.ix_(idx,idx)]))
    ep+=3e-15*(pl+ph).sum(axis=1)
    ep[4:]+=3e-15*abs(G).sum(axis=1)
    P[np.diag_indices(6)]-=ep*UP
    pf=np.asarray(P,float)
    pf[np.diag_indices(6)]=np.nextafter(pf.diagonal()-3e-15*(abs(pf).sum(axis=1)+ep)-1e-235,-np.inf)
    if not np.array_equal(pf,pf.T):raise ArithmeticError('asymmetric small terminal')
    rat=[[F(float(v)) for v in row] for row in pf]
    ng=inertia(rat)
    if ng!=1 or inertia([r[:4] for r in rat[:4]])!=1 or 8773825+int(L['negative'])-int(H['negative'])+ng-2!=8773827:
        raise ValueError('complete material inertia')
    pi=np.asarray(solve(rat,[[F(i==j) for j in range(6)] for i in range(6)]),float)
    yy=np.asarray(y,float)
    if mean_only:
        # The angular integral only uses the diagonal of the conditioned
        # covariance. Contract its six real ports before summing any Fourier bins.
        j=3*np.arange(n)
        center=np.sum(yy*(pi@yy),axis=0)
        size=abs(yy).T@(abs(pi)@abs(yy).sum(axis=1))
        diag=center+ey*UP+2.1e-13*size+1e-220
        norm=[]
        for strip in (0.,.0009,.00225,.005):
            for order in range(3):
                wt=np.where(j,.5,1.)*j**(2*order)*np.cosh(2*j*strip)
                d=float(np.dot(wt,diag))
                err=2e-13*np.dot(wt,abs(diag))+1e-220
                k=len(norm)
                val=(d-L['fourier'][k,0]+H['fourier'][k,0]+err+
                     L['ferr'][k]+H['ferr'][k]+3e-15*(abs(d)+abs(L['fourier'][k,0])+
                                                        abs(H['fourier'][k,0])))
                if val<=0:raise ArithmeticError('lost positive angular mean')
                norm.append(val*UP/(2*EPS**2))
        return np.asarray(norm).reshape(4,3)
    C=yy.T@(pi@yy)
    e=2e-13*((abs(yy).T@abs(pi))@abs(yy))+1e-230
    C=(C+C.T)*.5
    C[np.diag_indices(n)]+=UP*(e.sum(axis=1)+ey)
    D,ed=signed_angular_coefficients(C)
    coeff=D-L['fourier']+H['fourier']
    ferr=ed+L['ferr']+H['ferr']+2e-15*(abs(D)+abs(L['fourier'])+abs(H['fourier'])).sum(axis=1)
    _,_,ct=fourier_grid()
    ab=abs(coeff).sum(axis=1);upper=(coeff@ct).max(axis=1)+3e-11*ab+ferr
    den=1-.5*(3.14159265359*(2*n-2)/8192)**2
    bound=np.minimum(ab+ferr,upper/den)*UP/(2*EPS**2)
    if np.min(bound)<=0 or not np.isfinite(bound).all():raise ValueError('invalid physical angular bins')
    mean=(coeff[:,0]+ferr)*UP/(2*EPS**2)
    if np.min(mean)<=0 or not np.isfinite(mean).all():
        raise ArithmeticError('invalid complete angular covariance mean')
    return (np.sqrt(bound)*UP).reshape(4,3),mean.reshape(4,3)



def unpack_input(root, side):
    from types import SimpleNamespace
    banks=root/'banks'
    args=dict(which=side,radial=root/'radial/penalties.bin',clock=banks/'ritz-clock.json',
              head=banks/'directional-head.json',midpoint=root/'features/midpoint.bin',
              local=root/('posterior.ndjson' if side<0 else 'features/new.ndjson'),
              bank=[],low_border=[],high_border=[],trace=root/'trace',
              zero=root/'matched-radial/signed-radial.bin',inside=[])
    for i in range(24):
        args['bank'].append(banks/f'material-eight-shard-{i}-47927124421/rows.bin')
        args['low_border'].append(root/f'spline/spline-low-border-{i}-47937527657/border.bin')
        args['high_border'].append(root/('spline/spline-high-border-0-47937527657/border.bin' if i==0
                                        else f'high/spline-border-{i}-47935367082/border.bin'))
    args['inside']=[root/f'interior/real-meridian-trial-interiors-{i}-47962796091' for i in range(8)]
    return SimpleNamespace(**args)


def prepare_side(root,side,lo,hi,skip,local,out,share):
    import json
    from material_terminal_complete_element_observations import advance,open_graph,raw_material
    from material_terminal_centered_scalar import w,nn
    from material_terminal_load_budget import radial_file
    from material_terminal_selected_segment_exteriors import Panel,save_exterior
    from material_terminal_segment_backward import elem
    source=unpack_input(root,side)
    rd=radial_file(source.radial)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    h=np.diff(nodes)
    def W(i):
        extent=(h[i-1] if i else 0)+(h[i] if i<len(h) else 0)
        return np.asarray(extent*w*(1+nn**2)/56,float)
    p=6 if side<0 else 4
    first,end,(left,right),gram=open_graph(root/'exteriors',side,lo)
    if not first<=lo<hi<=end:raise ValueError('uncovered physical cell')
    build,anchor=raw_material(source,rd)
    def weights(i):
        return np.r_[np.concatenate([4*w/(h[i]*(2*k-1)) for k in ORDER[:5]]),
                     W(i),W(i+1),np.ones(p)].astype(float)
    parts=[]
    for i in range(first,end):
        blocks,cols=build(i)
        if lo<=i<hi and i not in skip:
            E,X,D,errors,core=condense(blocks,cols,weights(i),p,nodes[i]==anchor)
            fields={'errors':errors}
            for a,(xx,dd) in enumerate(zip(X,D)):
                for k in (0,1):
                    fields[f'x{a}-{k}']=xx[k];fields[f'd{a}-{k}']=dd[k]
            np.savez_compressed(local/f'open-{i}.npz',**fields)
            del X,D,errors,fields
        else:
            E,core,_=elem(blocks,cols,weights(i),p,5)
            if nodes[i]==anchor:anchored(E,np.arange(n),-1)
        del blocks,cols
        parts.append(Panel(i,i+1,E,core[5*n:6*n],core[6*n:7*n],float(np.max(core[:5*n])),core[7*n:],0))
    backs={}
    for i in range(end-1,lo-1,-1):
        if i<hi:backs[i]=right
        if i>lo:right=advance(right,parts[i-first],True,W)
    summaries=[]
    for i in range(first,hi):
        part=parts[i-first]
        if lo<=i<hi and i not in skip:
            base=local/f'open-{i}.npz'
            with np.load(base,allow_pickle=False) as z:
                X=[tuple(z[f'x{a}-{k}'] for k in (0,1)) for a in range(7)]
                D=[tuple(z[f'd{a}-{k}'] for k in (0,1)) for a in range(7)]
                errs=z['errors']
            base.unlink()
            name=f'exterior-{side}-{i}.npz'
            sha=save_exterior(out/name,left,backs[i],p)
            t=share/f'graph-{side}-{i}.npz'
            packed={}
            for a,(M,er,field,neg) in enumerate(close(part.matrix,X,D,errs,weights(i),left,backs[i])):
                for key,value in pack_port(M,er,field,neg,gram).items():
                    if key!='gram':packed[f'{key}{a}']=value
            np.savez_compressed(t,**packed,gram=gram,width=h[i],nodes=nodes[i:i+2])
            summaries.append([i,name,sha])
            print('COMPLETE_MATERIAL_PORTS',side,i,flush=True)
            del X,D,packed,errs
        if i+1<hi:left=advance(left,part,False,W)
    (out/f'physical-exteriors-{side}.json').write_text(json.dumps(summaries)+'\n')




def radial_weights():
    from fractions import Fraction as F
    result=[]
    for m in range(256):
        a,b=F(m,256),F(m+1,256)
        row=[]
        for k,x in enumerate(SAMPLES):
            bound=F(1)
            for v in SAMPLES:
                if v!=x:bound*=max(abs(a-v),abs(b-v))/abs(x-v)
            row.append(float(bound)*UP)
        # The primitive of the shifted P_j is Lipschitz with constant one.
        mid=(a+b)/2;t=2*mid-1
        P=[F(1),t]
        for k in range(2,7):P.append(((2*k-1)*t*P[-1]-(k-1)*P[-2])/k)
        I=[mid]+[(P[k+1]-P[k-1])/(4*k+2) for k in range(1,6)]
        r=b-sum((2*k+1)*max(abs(v)-(b-a)/2,F(0))**2 for k,v in enumerate(I))
        result.append((row,float(min(r,b,1-a,F('0.027993005')))*UP))
    return np.array([x[0] for x in result]),np.array([x[1] for x in result])


def price_local(local,i):
    from material_terminal_centered_scalar import w,nn
    qs=[];sigma=[];rho=[]
    with np.load(local/f'graph--1-{i}.npz') as l,np.load(local/f'graph-1-{i}.npz') as u:
        width=float(l['width'])
        points=l['nodes']
        if not np.array_equal(points,u['nodes']):raise ValueError('different material element')
        charges=[];counts=[]
        for a in range(7):
            keys=('P0','P1','Y0','Y1','fourier','ferr','rowRadius','errors','field','negative')
            L={key:l[f'{key}{a}'] for key in keys};L['gram']=l['gram']
            H={key:u[f'{key}{a}'] for key in keys};H['gram']=u['gram']
            qs.extend(combine_port(L,H,s) for s in (-1,1))
            margin=.49*(min(1.3e-9-3e-10-float(L['field']),1.003e-7-9e-8-float(H['field']))-3e-11)
            r=4.79154174e-10
            shift=margin-.49*r-2.253431e-10-4e-15
            if shift<=0:
                r=2.43e-10;shift=margin-.49*r-2.253431e-10-4e-15
            if shift<=0:raise ArithmeticError(('inadequate source reserve',i,a))
            sigma.append(shift*(1-1e-10));rho.append(r)
            charges.append([float(L['field']),float(H['field'])]);counts.append([int(L['negative']),int(H['negative'])])
    roots=np.asarray([q[0] for q in qs]).reshape(7,2,4,3).max(axis=1)
    # Integrate the sum of both positive signed bounds. The maximizing
    # orientation may depend on angle, so a maximum of the two means is unsafe.
    meanroots=np.sqrt(np.asarray([q[1] for q in qs]).reshape(7,2,4,3).sum(axis=1))*UP
    height=np.array([[(nn**k*np.cosh(nn*b))**2/w for k in range(3)]
                     for b in (0.,.0009,.00225,.005)])
    ordinary=np.sqrt(np.sum(height/np.sqrt(1+nn**2),axis=2))*1.00001
    source=2.27989e-13*np.sqrt(4.79154174e-10/np.array(rho))[:,None,None]
    field=source*roots
    scalar=2.241009e-20*np.minimum(2.533*4094536292*ordinary[None,:,:],
                                    roots/np.sqrt(sigma)[:,None,None])
    retained=(2.533*1.66906e-13*ordinary[None,:,:]+field+scalar)*UP
    coeff,radius=radial_weights()
    interp=(coeff@np.asarray(retained.reshape(7,12),float)).reshape(256,4,3)*UP
    z=np.sqrt(width*radius[:,None,None]*np.sum(height,axis=2)[None,:,:])*1.00001
    full=(interp+z*UP*(1.66906e-13+np.sqrt(306/.0998)*
          (2.27989e-13+2.241009e-20/np.sqrt(9.4384e-12))))*UP
    if not np.isfinite(full).all():raise ValueError('invalid positive material bound')
    # The angular L2 norm is normalized over one period. Parseval cancels
    # the cosine mass of the input energy. The operator norm over all modes is
    # the largest single Fourier multiplier, with no hypothesis on its phases.
    mass=np.array([[nn**(2*k)*np.cosh(2*nn*b) for k in range(3)]
                   for b in (0.,.0009,.00225,.005)])
    tr2=np.sqrt(np.max(mass/np.sqrt(1+nn**2),axis=2))*1.00001
    scalar2=2.241009e-20*np.minimum(2.533*4094536292*tr2[None,:,:],
                                     meanroots/np.sqrt(sigma)[:,None,None])
    sample2=(2.533*1.66906e-13*tr2[None,:,:]+source*meanroots+scalar2)*UP
    interp2=(coeff@sample2.reshape(7,12)).reshape(256,4,3)*UP
    z2=np.sqrt(width*radius[:,None,None]*mass.max(axis=2)[None,:,:])*1.00001
    l2=interp2+z2*UP*(1.66906e-13+np.sqrt(306/.0998)*
                       (2.27989e-13+2.241009e-20/np.sqrt(9.4384e-12)))
    if not np.isfinite(l2).all():raise ArithmeticError('invalid angular L2 observation')
    return dict(element=i,nodes=points.tolist(),sample=retained.astype(float).tolist(),
                l2=np.minimum(full,l2*UP).max(axis=0).tolist(),
                trace=roots.tolist(),meanTrace=meanroots.tolist(),shift=sigma,reserve=rho,fieldCharges=charges,
                negativeCounts=counts,complete=full.max(axis=0).astype(float).tolist())



def main():
    import argparse
    import json
    from pathlib import Path
    from tempfile import TemporaryDirectory
    p=argparse.ArgumentParser()
    p.add_argument('op',choices=['config','segment','join','aggregate'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int);p.add_argument('--part',type=int)
    o=p.parse_args()
    if o.op=='aggregate':
        from material_terminal_selected_interface_gram import NODE
        result=[]
        for f in o.root.rglob('continuous-angular-observations.json'):
            result.extend(json.loads(f.read_text()))
        pilot=list(o.root.rglob('whole-element-prices.json'))
        if len(pilot)!=1:raise ValueError('certified critical element absent')
        c=json.loads(pilot[0].read_text())
        if len(c)!=1 or c[0]['element']!=NODE:raise ValueError('different verified pilot')
        # The preexisting pilot sup bound also encloses its normalized L2.
        result.append(dict(element=NODE,complete=c[0]['continuous'],l2=c[0]['continuous']))
        result.sort(key=lambda q:q['element'])
        if [q['element'] for q in result]!=list(range(4119)):
            raise ArithmeticError('incomplete material meridian or repeated element')
        prices=np.asarray([q['complete'] for q in result],float)
        if prices.shape!=(4119,4,3) or not np.isfinite(prices).all() or np.min(prices)<=0:
            raise ArithmeticError('incomplete angular derivative budget')
        o.out.mkdir(exist_ok=True,parents=True)
        np.save(o.out/'continuous-prices.npy',prices)
        l2=np.asarray([q['l2'] for q in result],float)
        if l2.shape!=prices.shape or not np.isfinite(l2).all() or np.min(l2)<=0:
            raise ArithmeticError('incomplete angular L2 coverage')
        np.save(o.out/'continuous-angular-l2.npy',l2)
        maxima={'upper':prices.max(axis=0).tolist(),'element':prices.argmax(axis=0).tolist()}
        (o.out/'maximum-prices.json').write_text(json.dumps(maxima)+'\n')
        print('FULL_CONTINUOUS_MERIDIAN',json.dumps(maxima),flush=True)
        return
    if o.op=='config':
        pool=o.root/'exteriors'
        spec=json.loads((pool/'common-partition.json').read_text())
        if len(spec)!=100 or spec[0]['first']!=0 or spec[-1]['end']!=4119:raise ValueError('physical cover')
        sides=[]
        for s in (-1,1):
            m=json.loads((pool/f'manifest-{s}.json').read_text())
            for k,row in enumerate(m['segments']):
                sides.append(dict(side=s,part=k,first=row[0],end=row[1]))
        stacks=[dict(part=i,first=q['first'],end=q['end'],lo=q['lowerLeaf'],hi=q['upperLeaf'])
                for i,q in enumerate(spec)]
        with o.out.open('a') as f:
            for key,a in [('segments',sides),('joins',stacks)]:
                f.write(key+'='+json.dumps({'include':a},separators=(',',':'))+'\n')
        return
    if o.op=='segment':
        import os
        # Workers already running have a frozen source snapshot. Preserve their
        # output. Resume the other segments from a missing-parts manifest.
        if os.environ.get('GITHUB_RUN_ID')=='48166677231' and os.environ.get('GITHUB_RUN_ATTEMPT')=='1':
            print('DEFERRED_BEFORE_SCIENCE',o.side,o.part,flush=True)
            raise SystemExit(75)
        if o.side not in (-1,1):raise ValueError('unknown physical side')
        pool=o.root/'exteriors'
        m=json.loads((pool/f'manifest-{o.side}.json').read_text())
        lo,hi=m['segments'][o.part][:2]
        ext=o.out/'exterior';pub=o.out/'prices'
        ext.mkdir(exist_ok=True,parents=True);pub.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=o.root) as td:
            prepare_side(o.root,o.side,lo,hi,{2032},Path(td),ext,pub)
        return
    o.out.mkdir(exist_ok=True,parents=True)
    inputs=list(o.root.rglob('graph--1-*.npz'))
    lo={int(q.stem.split('-')[-1]):q for q in inputs}
    hi={int(q.stem.split('-')[-1]):q for q in o.root.rglob('graph-1-*.npz')}
    spec=json.loads((o.root/'partition.json').read_text())[o.part]
    wanted=set(range(spec['first'],spec['end']))-{2032}
    if set(lo)&set(hi)!=wanted:raise ValueError(('missing joint exterior',o.part))
    result=[]
    with TemporaryDirectory() as td:
        local=Path(td)
        for i in sorted(wanted):
            for q in (lo[i],hi[i]):(local/q.name).symlink_to(q.resolve())
            r=price_local(local,i)
            result.append(r)
            print('COMPLETE_PHYSICAL_ELEMENT',i,r['complete'],flush=True)
    (o.out/'continuous-angular-observations.json').write_text(json.dumps(result)+'\n')


if __name__=='__main__':
    main()
