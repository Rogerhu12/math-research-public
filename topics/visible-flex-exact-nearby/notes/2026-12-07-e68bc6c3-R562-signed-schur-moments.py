"""Enclose the full meridional P1 block and its zero-trace correction using signed polynomial moments."""
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np

notes = Path(__file__).parent
path = notes/'2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py'
spec = importlib.util.spec_from_file_location('physical_forms',path)
forms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(forms)
b = forms.b
FEE = 1e-10
TINY = 1e-240

def positive_rule():
    # Eleven symmetric rational nodes, exact on degrees 0..11.
    r = [F(0),F(3,10),F(4,7),F(7,9),F(15,16),F(1)]
    a = [[(1 if j==0 else 2)*v**(2*k) for j,v in enumerate(r)]+[F(1,2*k+1)] for k in range(6)]
    for k in range(6):
        a[k] = [v/a[k][k] for v in a[k]]
        for i in range(6):
            if i!=k:
                a[i] = [x-a[i][k]*y for x,y in zip(a[i],a[k])]
    w = [row[-1] for row in a]
    assert min(w)>0 and sum([w[0],*map(lambda v:2*v,w[1:])])==1
    return [(float(sign*x),float(v)) for j,(x,v) in enumerate(zip(r,w))
            for sign in ((1,) if j==0 else (-1,1))]

def cat(bs):
    depth=max(len(x.c) for x in bs)
    return b.Ball([np.concatenate([x.c[k] if k<len(x.c) else np.zeros_like(x.c[0]) for x in bs],axis=2) for k in range(depth)],
                  np.concatenate([np.broadcast_to(x.e,x.c[0].shape) for x in bs],axis=2))

def scalar(x):
    return forms.nested(x)

def width(x):
    return b.box(np.nextafter(x,-np.inf),np.nextafter(x,np.inf))

def eval_at(p,t):
    value=p.c[-1]
    for c in p.c[-2::-1]:
        value=c+t*value
    return value

def assemble(d):
    m=15
    grid=np.array(json.loads((d/'directional-head.json').read_text())['grid'])
    ck=np.asarray(json.loads((d/'ritz-clock.json').read_text()))
    model=np.memmap(d/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(ck),8,31,4)
    nt=len(grid)-1; e=m+1
    j=np.arange(e); nu=np.where(j,.5,1.); w0=nu*(1+9*j*j)
    weight=np.sqrt(np.r_[nu,w0]); zw=np.sqrt(nu)
    # Central ss, sa, aa; normalized form error and Schur upper diagonals;
    # the two weak columns in physical derivative/mean variables.
    count=3*e*e+4*e+4*e
    dst=np.memmap(d/'certified-moments.bin',mode='w+',dtype='<f8',shape=(nt,count))
    nodes=np.unique(np.r_[grid,ck[:,0],ck[:,1]])
    left=nodes[:-1];right=nodes[1:]; ie=np.searchsorted(grid,left,side='right')-1
    ic=np.searchsorted(ck[:,0],left,side='right')-1
    if ie.min()<0 or np.any(right>grid[ie+1]) or np.any(right>ck[ic,1]) or np.max(np.bincount(ie))>512:
        raise ValueError('invalid overlay')
    selection=np.searchsorted(ie,np.arange(nt+1))
    rule=positive_rule()
    col_direct=np.zeros(2);col_zero=np.zeros(2);max_bubble=0.
    abs_bounds=np.zeros(3)
    for st in range(0,nt,48):
        en=min(nt,st+48); sl=slice(selection[st],selection[en])
        ci=ic[sl]; cell=ie[sl]; idx=cell-st; l=left[sl]; r=right[sl]; h=r-l
        ml=grid[cell];mr=grid[cell+1];hg=np.diff(grid[st:en+1])
        tau=b.extend(b.coordinates(l,r,ck[ci,0],ck[ci,1],False))
        a=b.extend(b.coordinates(l,r,ml,mr,True))
        t=b.times(b.extend(width(mr-ml)),b.plus(a,b.plain(.5),-1))
        coeff=model[ck[ci,2].astype(int)]
        src=b.compose([b.plain(coeff[:,:,:,k]) for k in range(3)],tau,coeff[:,:,:,3])
        def profile(start):
            q=ck[ci]
            return b.compose([b.plain(q[:,start+k,None,None]) for k in range(3)],tau,q[:,start+3,None,None])
        c=profile(3);g=profile(7)
        D,S,G,V=[forms.moment_matrix(forms.cball(src,k),m,k) for k in range(4)]
        H=b.plus(G,V); St=b.transpose(S)
        rows=[scalar(forms.cball(src,k).pick((slice(None),slice(0,e)))) for k in range(4,8)]
        pe=b.times(c,rows[0]);qe=b.plus(b.times(g,rows[1]),b.times(c,rows[2]));kw=rows[3]
        # ss = D+t(S+S*)+t^2 H; sa=S+tH; aa=H.
        ss=b.plus(D,b.times(t,b.plus(b.plus(S,St),b.times(t,H))))
        sa=b.plus(S,b.times(t,H))
        def group(values):
            y=np.zeros((en-st,)+values.shape[1:])
            hw=h.reshape((-1,)+(1,)*(values.ndim-1))
            np.add.at(y,idx,hw*values)
            return y/hg.reshape((-1,)+(1,)*(values.ndim-1))
        def moments(u):
            v,err=b.average(u)
            return group(v),group(err+FEE*(u.norm()+TINY))*(1+FEE)+TINY
        centers=[];errors=[]
        for x in (ss,sa,H):
            a0,err=moments(x);centers.append(a0);errors.append(err)
        def blocks(uu,uv,vv):
            return np.concatenate([np.concatenate([uu,uv],axis=2),
                                   np.concatenate([uv.transpose(0,2,1),vv],axis=2)],axis=1)
        # Every nominal self-block is explicitly symmetrized.
        for k in [0,2]:
            centers[k]=(centers[k]+centers[k].transpose(0,2,1))*.5
            errors[k]=(errors[k]+errors[k].transpose(0,2,1))*.5+FEE*(np.abs(centers[k])+TINY)
        errmat=blocks(*errors)/weight[None,:,None]/weight[None,None,:]
        prices=np.sum(errmat,axis=2)*(1+FEE)+TINY
        centerp=[];errp=[]
        for col in (cat([b.plus(pe,b.times(t,qe)),b.times(t,kw)]),cat([qe,kw])):
            a0,er=moments(col);centerp.append(a0);errp.append(er)
        Ec=np.concatenate(errp,axis=1)/weight[None,:,None]
        col_direct+=np.sum(hg[:,None]*np.sum(Ec**2,axis=1),axis=0)
        # Subtract one arbitrary matrix constant on each mother before estimating
        # the complete Z trace action. It is essential to restart the q primitive
        # at each mother, including its error radius.
        P=cat([b.plus(D,b.times(t,S)),S,pe,b.scale(kw,0.)])
        Q=cat([b.plus(St,b.times(t,H)),H,qe,kw])
        qq=b.primitive_from_left(Q,b.extend(b.scale(width(h),.5)))
        R=b.plus(P,qq,-1)
        qmean,qe0=b.average(Q)
        pref=np.zeros_like(qmean[0]);preferr=pref.copy()
        R.e=np.broadcast_to(R.e,R.c[0].shape).copy()
        for i in range(len(h)):
            if i==0 or cell[i]!=cell[i-1]:
                pref.fill(0);preferr.fill(0)
            old=R.c[0][i].copy()
            R.c[0][i]-=pref
            R.e[i]+=preferr+FEE*(abs(old)+abs(pref)+TINY)
            step=qmean[i]*h[i]
            preferr+=h[i]*qe0[i]+FEE*(abs(pref)+abs(step)+TINY)
            pref+=step
        av,_=b.average(R); offset=group(av)[idx]
        R.e+=FEE*(np.abs(R.c[0])+np.abs(offset)+TINY)
        R.c[0]-=offset
        if len(R.c)>6:raise ValueError('quadrature degree too low')
        allw=np.r_[weight,1.,1.]
        normscale=zw[None,:,None]*allw[None,None,:]
        E=(R.e+FEE*(R.norm()+TINY))/normscale
        Esq=group(np.sum(E[:,:,:2*e]*np.sum(E[:,:,:2*e],axis=2,keepdims=True),axis=1))
        parerr=group(np.sum(E[:,:,2*e:]**2,axis=1))
        gram=np.zeros((len(h),2*e,2*e)); gm=gram.copy()
        parg=np.zeros((len(h),2));pare=parg.copy()
        for u,wt in rule:
            M=eval_at(R,u)/normscale
            F=M[:,:,:2*e];p=M[:,:,2*e:]
            gram+=wt*(F.transpose(0,2,1)@F)
            af=np.abs(F)
            gm+=wt*(af.transpose(0,2,1)@af)
            v=wt*np.sum(p**2,axis=1);parg+=v;pare+=np.abs(v)
        # Young's inequality after integrating the true polynomial center square.
        # Row sums bound its actual signed matrix. The unknown radius is priced
        # independently; directed costs use at most 512 children per group.
        cost=np.sum(np.abs(group(gram))+FEE*group(gm),axis=2)*1.03+Esq*(1+1/.03)
        cost=(cost+TINY)*(1+FEE)/.09605485
        par=group(parg+FEE*pare)*1.03+parerr*(1+1/.03)
        col_zero+=np.sum(hg[:,None]*par,axis=0)
        max_bubble=max(max_bubble,float(cost.max()))
        abs_bounds=np.maximum(abs_bounds,[prices.max(),cost.max(),E.max()])
        out=[v.reshape(en-st,-1) for v in [*centers,prices,cost,*centerp]]
        dst[st:en]=np.concatenate(out,axis=1)
    del dst
    direct=(np.sqrt(col_direct)*(1+3e-9)+TINY)
    zero=np.sqrt(col_zero)*(1+3e-9)+TINY
    reduced=direct+np.sqrt(max_bubble/.09605485)*(1+3e-9)*zero
    data=dict(m=m,cells=nt,columnsPerElement=count,completeSourceError=reduced.tolist(),
              direct=direct.tolist(),zero=zero.tolist(),bubble=max_bubble,pointBounds=abs_bounds.tolist())
    (d/'moment-inertia.json').write_text(json.dumps(data))
    print('SIGNED_MOMENT_ENCLOSURE '+json.dumps(data),flush=True)

if __name__=='__main__':
    assemble(Path(sys.argv[1]))
