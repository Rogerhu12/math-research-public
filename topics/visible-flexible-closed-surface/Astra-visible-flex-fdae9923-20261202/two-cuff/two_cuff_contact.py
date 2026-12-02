"""Actual minimax restoration on the complete fifth-order shell; common free-metric observers."""
import argparse
import hashlib
import json
import numpy as np
from scipy.optimize import linprog
from two_cuff_fifth import FifthShell
from two_cuff_forms import terms

def spectral(r,J):
    a=r[:,0]; b=r[:,1]/np.sqrt(2); c=r[:,2]
    av=(a+c)/2; d=(a-c)/2; h=np.hypot(d,b)
    sig=np.where(av>=0,1.,-1.)
    f=abs(av)+h
    if J is None:return f,None
    inv=1/np.maximum(h,1e-16)
    grad=sig[:,None]*(J[:,0]+J[:,2])/2+(d*inv)[:,None]*(J[:,0]-J[:,2])/2+(b*inv)[:,None]*J[:,1]/np.sqrt(2)
    return f,grad

def run(args):
    src=np.load(args.parent);keys=src['keys'];x=src['coeff'];j,m=keys[:,:2].max(0);j+=1
    grids=[(38,37,0,.19),(55,37,.37,.19),(101,67,.41,.71),(83,51,.23,.53)]
    def scan(x,grids,jac=False):
        peak=np.zeros(4);geometry=[];coll=[([],[]) for _ in range(4)]
        for ny,nu,dy,du in grids:
            y=(np.arange(ny)+dy)/ny if dy else np.linspace(0,1,ny)
            u=(np.arange(nu)+du)*np.pi/nu
            obs=[]
            for yb in np.array_split(y,(ny+args.block-1)//args.block):
                model=FifthShell(j,m,yb,u,args.length,args.width,args.b)
                out=terms(model,x,jac,1.,(1.,1.,1.))
                raw=out[0].reshape(-1,7)
                J=out[1].reshape(-1,7,len(x)) if jac else None
                gram,jgram=spectral(raw,J)
                absgauss=abs(raw[:,3])
                kidx=np.argmax(raw[:,5:7],axis=1)
                inds=np.arange(len(kidx))
                vals=[raw[:,4],gram,1+raw[inds,5+kidx],absgauss]
                if jac:grads=[J[:,4],jgram,J[inds,5+kidx],np.sign(raw[:,3,None])*J[:,3]]
                for h,t in enumerate(vals):
                    peak[h]=max(peak[h],t.max())
                    if jac:
                        idx=np.argsort(t)[-args.active:]
                        coll[h][0].extend(t[idx].tolist());coll[h][1].extend(grads[h][idx])
                obs.append(out[-1])
            o=np.array(obs)
            geometry.append((int(o[:,3].sum()),int(o[:,4].sum()),float(o[:,6].max())))
        return peak,geometry,coll
    initial,geo,_=scan(x,grids)
    caps=np.array([np.inf,max(args.gram,initial[1]+1e-6),max(args.kcap,initial[2]+1e-6),max(args.gauss,initial[3]+1e-6)])
    print('initial',initial.tolist(),'paid caps',caps[1:].tolist(),'grids',geo,flush=True)
    for step in range(args.steps):
        old,geo,coll=scan(x,grids,True)
        M=[];b=[]
        for h,(v,rows) in enumerate(coll):
            vals=np.array(v);idx=np.argsort(vals)[-args.keep:]
            grads=np.asarray(rows)[idx]
            M.append(np.c_[grads,(-np.ones(len(idx)) if h==0 else np.zeros(len(idx)))])
            b.extend((-vals[idx] if h==0 else caps[h]-vals[idx]).tolist())
        d=args.trust/(1+keys[:,0]/4+keys[:,1]/4)
        lp=linprog(np.r_[np.zeros(len(x)),1],A_ub=np.vstack(M),b_ub=np.array(b),
            bounds=list(zip(-d,d))+[(0,None)],method='highs')
        if not lp.success:print('LP',lp.message,flush=True);break
        found=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            trial=x+alpha*lp.x[:-1]
            peak,geo,_=scan(trial,grids)
            if peak[0]<old[0] and np.all(peak[1:]<=caps[1:]):
                x=trial;found=True
                print('accepted',step+1,alpha,peak.tolist(),geo,flush=True)
                np.savez(args.output,keys=keys,coeff=x,length=args.length,width=args.width,b=args.b)
                break
        if not found:print('no admissible nonlinear step',flush=True);break
    extra,geo,_=scan(x,[(133,81,.33,.57)])
    print(json.dumps(dict(independent=extra.tolist(),geometry=geo,sha=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())),flush=True)
    np.savez(args.output,keys=keys,coeff=x,length=args.length,width=args.width,b=args.b)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--parent',required=True);a.add_argument('--output',required=True)
    a.add_argument('--length',type=float,default=2.2);a.add_argument('--width',type=float,default=.08);a.add_argument('--b',type=float,default=.02)
    a.add_argument('--gram',type=float,default=.045);a.add_argument('--kcap',type=float,default=2.70);a.add_argument('--gauss',type=float,default=1.18)
    a.add_argument('--trust',type=float,default=.0025);a.add_argument('--active',type=int,default=12);a.add_argument('--keep',type=int,default=230)
    a.add_argument('--steps',type=int,default=4);a.add_argument('--block',type=int,default=5)
    run(a.parse_args())
