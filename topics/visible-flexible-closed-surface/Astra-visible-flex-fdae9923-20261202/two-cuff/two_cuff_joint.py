"""Shared angular matrices, all inherited observer grids and real Gauss/orientation contacts."""
import argparse
import hashlib
import json
import numpy as np
from scipy.optimize import linprog
from two_cuff_fast_field import FastFifth
from two_cuff_angular_gram import AngularGram
from two_cuff_forms import terms
from two_cuff_contact import spectral
from two_cuff_moments import quadrature

def radial(model,x,H,jac):
    rs=model.rs;nc=model.nc;axes=[]
    for r,base in zip(rs,model.base):
        a=base.copy();a[:,:nc]+=r@x.reshape(-1,nc);axes.append(a)
    a,b,c=axes;h,k=H
    hb=b@h;hc=c@h;ka=a@k;kb=b@k;kc=c@k
    dot=lambda q,p:np.sum(q*p,axis=1,keepdims=True)
    vals=(dot(b,hb),dot(a,ka),2*dot(c,hb),2*dot(b,ka),2*(dot(b,kb)+dot(c,ka)))
    if not jac:return vals,None
    def dx(s,v):return (s[:,:,None]*v[:,None,:nc]).reshape(len(s),1,-1)
    f,fd,fdd=rs
    derivatives=(2*dx(fd,hb),2*dx(f,ka),2*(dx(fdd,hb)+dx(fd,hc)),2*(dx(fd,ka)+dx(f,kb)),2*(2*dx(fd,kb)+dx(fdd,ka)+dx(f,kc)))
    return vals,derivatives

def run(args):
    raw=np.load(args.parent);keys=raw['keys'];x=raw['coeff'];j,m=keys[:,:2].max(0);j+=1
    length,width,b=[float(raw[k]) for k in ('length','width','b')]
    kernel=AngularGram((j,m),length,width,b,args.rule)
    U=lambda n,a:(np.arange(n)+a)*np.pi/n
    Y=lambda n,a:(np.arange(n)+a)/n
    old=[(np.linspace(0,1,38),U(37,.19)),(Y(55,.37),U(37,.19)),(Y(101,.41),U(67,.71)),(Y(83,.23),U(51,.53)),(Y(133,.33),U(81,.57))]
    old.extend([(np.unique(np.r_[np.linspace(0,1,31),Y(43,.41)]),np.unique(np.r_[U(31,.19),quadrature(5)[0]])),
                (Y(99,.37),np.unique(np.r_[U(61,.67),quadrature(7)[0]]))])
    new=(Y(87,.51),np.unique(np.r_[U(69,.29),quadrature(9)[0]]))
    old.append(new)
    def scan(x,grids,jac=False):
        globalpeak=np.zeros(4);pool=[([],[]) for _ in range(4)];obs=[]
        for y,u in grids:
            peak=np.zeros(4);maxD=0;positive=bad=0
            for yy in np.array_split(y,(len(y)+args.block-1)//args.block):
                model=FastFifth(j,m,yy,u,length,width,b)
                if jac:model.jacobian()
                sig=np.where(yy<.2,1.,-1.)[:,None]
                out=terms(model,x,jac,1.,(1.,1.,1.),radial(model,x,kernel.H,jac),(sig,1.))
                R=out[0].reshape(-1,9);J=out[1].reshape(-1,9,len(x)) if jac else None
                gram,dgram=spectral(R,J);idx=np.arange(len(R));q=np.argmax(R[:,7:9],axis=1);kk=np.argmax(R[:,5:7],axis=1)
                vals=(abs(R[:,3]),R[idx,7+q],gram,1+R[idx,5+kk])
                if jac:deriv=(np.sign(R[:,3,None])*J[:,3],J[idx,7+q],dgram,J[idx,5+kk])
                for k,v in enumerate(vals):
                    peak[k]=max(peak[k],v.max())
                    if jac:
                        sel=np.argsort(v)[-args.per_block:]
                        pool[k][0].extend(v[sel]);pool[k][1].extend(deriv[k][sel])
                o=out[-1];positive+=int(o[3]);bad+=int(o[4]);maxD=max(maxD,o[6])
            globalpeak=np.maximum(globalpeak,peak);obs.append(peak.tolist()+[positive,bad,float(maxD)])
        return globalpeak,obs,pool
    p,obs,_=scan(x,old)
    print('parent',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),'grid_count',len(old),'global',p.tolist(),'observers',obs,flush=True)
    scale=np.maximum(p[:2],.0005);caps=np.maximum([args.gram,args.kcap],p[2:]+1e-6)
    for step in range(args.steps):
        peak,_,pool=scan(x,old,True);mat=[];rhs=[]
        for k,(vals,gs) in enumerate(pool):
            val=np.asarray(vals);sel=np.argsort(val)[-args.keep:];v=val[sel];gr=np.array(gs)[sel]
            if k<2:mat.append(np.c_[gr/scale[k],-np.ones(len(sel))]);rhs.extend(-v/scale[k])
            else:mat.append(np.c_[gr,np.zeros(len(sel))]);rhs.extend(caps[k-2]-v)
        d=args.trust/(1+keys[:,0]/5+keys[:,1]/5)
        lp=linprog(np.r_[np.zeros(len(x)),1],A_ub=np.vstack(mat),b_ub=rhs,bounds=list(zip(-d,d))+[(0,None)],method='highs')
        if not lp.success:print('LP',lp.message,flush=True);break
        ok=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            trial=x+alpha*lp.x[:-1];candidate,obs,_=scan(trial,old)
            ee,gg,ep,gp,gpp=kernel.radial(np.array([.2]),trial)[0]
            separator=float((-gpp/(2*ee*gg)+gp*gp/(4*ee*gg*gg)+ep*gp/(4*ee*ee*gg))[0,0])
            if max(candidate[:2]/scale)<max(peak[:2]/scale) and np.all(candidate[2:]<=caps) and separator<0:
                x=trial;ok=True
                np.savez(args.output,keys=keys,coeff=x,length=length,width=width,b=b)
                print('accepted',step+1,alpha,candidate.tolist(),'sep',separator,'sha',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),flush=True)
                break
        if not ok:print('no true step',flush=True);break
    peak,obs,_=scan(x,old)
    fresh,over,_=scan(x,[(Y(151,.11),np.unique(np.r_[U(89,.83),quadrature(11)[0]]))])
    print(json.dumps(dict(global_peak=peak.tolist(),grids=obs,independent=fresh.tolist(),fresh_observer=over,sha=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())),flush=True)
    np.savez(args.output,keys=keys,coeff=x,length=length,width=width,b=b)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--parent',required=True);a.add_argument('--output',required=True)
    a.add_argument('--rule',type=int,default=32);a.add_argument('--steps',type=int,default=4);a.add_argument('--trust',type=float,default=.0015)
    a.add_argument('--block',type=int,default=2);a.add_argument('--keep',type=int,default=300);a.add_argument('--per-block',type=int,default=4)
    a.add_argument('--gram',type=float,default=.050);a.add_argument('--kcap',type=float,default=2.74)
    run(a.parse_args())
