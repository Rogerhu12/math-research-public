"""Read the actual d1 rotation derivative on its compact physical support."""
import argparse,json
from hashlib import sha1
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from material_terminal_actual_phase_eta import (I,PI,TAU,N,UP,J,clip,ex,fit,frow,grow,lpol,mesh,pred_bounds,sq,zvar)
from material_terminal_phase_chart_derivative import inverse_grid
from material_terminal_phase_row import location,pulse
from r596_refined_compact_control import DensityMoments

def run(root,label,out):
    data,ts,B,bc,cg,mt,cm,_=mesh(root);north=ts[-1]
    lower=north-(1/16+4*(7/32)+1/32)/64-3e-14
    upper=north-(1/16)/64+3e-14
    extra=np.linspace(lower,upper,2049)
    allcuts=np.unique(np.r_[extra,ts,bc,cm])
    cuts=allcuts[(allcuts>=lower)&(allcuts<=upper)]
    f={k:np.asarray(data[k]) for k in ('p','l','r')}
    yy=np.arange(N)*TAU/N
    bb=label.read_bytes()
    if sha1(b'blob '+str(len(bb)).encode()+b'\0'+bb).hexdigest()!='d0db2a1c37be000451ba94a42602060570dc381b':raise ValueError('changed H0')
    coeff=json.loads(bb)['phase']['physicalOutputLabel']
    H0=grow(Ball(1+inverse_grid(np.r_[0,1.5*np.arange(1,77)*coeff])),.184295*PI/N+3e-11)
    logweight=sq(H0)*I(.9729,1.0272)
    held=np.array([2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523])
    held[1:]/=2
    kernel=DensityMoments()
    def profile(t):
        h,p,s=pulse(t,north,kernel)
        return grow(Ball(h),2e-16),grow(Ball(p),8e-14),grow(Ball(s),1e-9)
    reg=Ball(np.zeros(N));curv=Ball(np.zeros(N))
    for l,r in zip(cuts[:-1],cuts[1:]):
        i,ib,im=[location(z,l) for z in (ts,bc,cm)]
        if r>min(ts[i+1],bc[ib+1],cm[im+1]):raise ValueError('missing clock edge')
        ix,off,rad,jac=pred_bounds(f,i,ts,l,r,yy,yy)
        xm=zvar(l,r,cm[im],cm[im+1]);x=zvar(l,r,bc[ib],bc[ib+1]);row=mt[im]
        mrow=B.rows[ib][0];buf=B.data(ib)
        def symbol(ch,sine=False,angular=False):
            z=fit(buf[:,ch],x)
            if sine:z=z*(-1j)
            if angular:z=z*(3j*J)
            er=(8.63*mrow[ch+2]+2e-16)*(2124 if angular else 1)+1e-14
            return frow(z,ix,off,rad,er)
        Z=clip(symbol(4),-1.30,-.37);Jb=-Z*Z*Z
        Cb=clip(symbol(0)/Jb,-7.63,-.399);Mb=clip(-symbol(1,True)/Jb,-1.54,1.54)
        U=symbol(4,angular=True)/(Z*Z*Z);T=-symbol(6)/Jb
        den=clip(sq(Cb)+sq(Mb),.399**2,61.)
        p=clip(grow((Cb*T+Mb*U)/den,4e-7),-2.65,2.65)
        a=clip(grow((-Mb*T+Cb*U)/den,4e-7),-.91,.91)
        C=clip(grow(Cb,3e-6),-7.63,-.399);M=clip(grow(Mb,3e-6),-1.54,1.54)
        W=clip(grow(sq(Z.recip()),1e-5),.609,7.11);X=grow(symbol(2)/Jb,.0002)
        A=frow(Ball(held),ix,off,rad);At=frow(Ball(3j*np.arange(4)*held),ix,off,rad)
        lw,u,k=[lpol(np.asarray(row[key]),xm) for key in ('lw','u','k')]
        er=row['remainder'];w=ex(grow(lw,er[2]+5e-12));iw=w.recip()
        u=grow(u,er[0]+1e-8);n=(-grow(k,er[1]+1.84e-7)).sqrt()
        wt=W.sqrt();t=n*wt*iw;c=(-M+t)/C
        dt=Ball(r)-l;half=dt.mag()/2+2e-15
        d,dp,dd=profile(l+(r-l)/2);d=grow(d,.003418*half);dp=grow(dp,half);dd=clip(grow(dd,21000*half),-1.,1.)
        dm=-2*d*M-dp*a*sq(iw)
        dc=-2*d*(C+1)+dp*p*sq(iw)
        dr=t*d*(-1+(sq(p)+sq(a))*sq(iw)/W)
        bp=(-c*u-t*p/W)*sq(iw);ba=(-u*X/C-t*c*p/W)*sq(iw)
        reg=reg+jac/C*(-dm-c*dc+dr+dp*A*bp+d*At*ba+d*A*t/W)*dt
        K=jac*wt*iw/(2*n*C)
        integral=profile(r)[1]-profile(l)[1]
        selected=Ball(K.c);v=selected*integral+(K-selected)*dd*dt
        first=K*dd*dt
        lo=np.maximum(first.c-first.r,v.c-v.r);hi=np.minimum(first.c+first.r,v.c+v.r)
        if np.any(lo>hi):raise ArithmeticError('incompatible integral enclosures')
        v=I(lo,hi)
        curv=curv+v
    ans=(logweight*(reg+curv)).sum()/N*(3/PI)
    out.mkdir(exist_ok=True,parents=True)
    info=dict(cells=len(cuts)-1,support=[lower,upper],central=float(ans.c),radius=float(ans.r),
        signed=[float(z) for z in ans.hull()],
        scope='R607 true normalized mean derivative at fixed compensated meridian; metric d1 and held field d1 A3')
    (out/'true-direct-pulse.json').write_text(json.dumps(info)+'\n')
    print('TRUE_DIRECT_D1',json.dumps(info),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--label',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args();run(o.root,o.label,o.out)
