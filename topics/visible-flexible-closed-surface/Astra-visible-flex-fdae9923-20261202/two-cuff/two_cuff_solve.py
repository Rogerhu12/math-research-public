"""Radial-block nonlinear physical solves for the two-cuff closed-shell construction."""
import argparse
import hashlib
import json
import numpy as np
from scipy.optimize import minimize
from two_cuff_physical import Shell, keys
from two_cuff_forms import terms

def aggregate(obs):
    out=np.array(obs).max(0)
    for i in (3,4):out[i]=sum(x[i] for x in obs)
    return out.tolist()

def run(args):
    layout=keys(args.radial,args.angular)
    n=len(layout);x=np.zeros(n)
    if args.parent:
        src=np.load(args.parent)
        previous=dict(zip(map(tuple,src['keys']),src['coeff']))
        x=np.array([previous.get(k,0.) for k in layout])
    y=np.linspace(0,1,args.ny)
    if args.extra:y=np.unique(np.r_[y,(np.arange(args.extra)+.37)/args.extra])
    u=(np.arange(args.nu)+.19)*np.pi/args.nu
    weights=(args.gauss,args.branch,1.)
    def blocks(y,u):
        for a in np.array_split(y,(len(y)+args.block-1)//args.block):
            yield Shell(args.radial,args.angular,a,u,args.length,args.width,args.b)
    def measure(x,y,u,matrix=False):
        f=0;H=np.zeros((n,n)) if matrix else None;g=np.zeros(n) if matrix else None;obs=[]
        for model in blocks(y,u):
            if matrix:
                r,J,o=terms(model,x,True,args.kcap,weights)
                H+=J.T@J;g+=J.T@r
            else:r,o=terms(model,x,False,args.kcap,weights)
            obs.append(o);f+=r@r
        return f,aggregate(obs),H,g
    limits=np.array([(.11 if m==0 else .22)/(1+j/5) for j,m,c in layout])
    scaling=np.array([1+j*j/30+m*m/20 for j,m,c in layout])
    # Keep each stage reproducible as a standalone source/CLI terminal.
    xx=(np.arange(args.audit_y)+.41)/args.audit_y
    uu=(np.arange(args.audit_u)+.71)*np.pi/args.audit_u
    print('identity',args.length,args.width,args.b,args.radial,args.angular,n,flush=True)
    audit=measure(x,xx,uu)[1]
    print('independent_initial',audit,flush=True)
    trust=args.trust
    for k in range(args.steps):
        f,old,H,g=measure(x,y,u,True)
        h=H+np.diag(args.ridge*np.maximum(H.diagonal(),1.))
        d=trust/scaling;hn=d[:,None]*h*d[None,:];gn=d*g
        def q(z):return .5*z@hn@z+gn@z,hn@z+gn
        bound=list(zip(np.maximum(-1,(-limits-x)/d),np.minimum(1,(limits-x)/d)))
        sol=minimize(q,np.zeros(n),method='L-BFGS-B',jac=True,bounds=bound,options={'maxiter':240,'ftol':1.e-13,'gtol':1.e-10,'maxcor':28})
        dx=d*sol.x
        accepted=None
        # Standard monotone nonlinear line search; the first accepted
        # physical field is retained and checkpointed immediately.
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=x+alpha*dx
            f1,obs,_,_=measure(trial,y,u)
            if f1<f:accepted=(trial,alpha,f1,obs);break
        if accepted is None:
            print('direction rejected',k+1,old,flush=True)
            break
        x,alpha,f1,obs=accepted
        np.savez(args.output,keys=np.array(layout),coeff=x,width=args.width,length=args.length,b=args.b)
        print('accepted',k+1,alpha,f1,obs,flush=True)
    audit=measure(x,xx,uu)[1];digest=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
    print(json.dumps(dict(variables=n,independent=audit,sha=digest)),flush=True)
    np.savez(args.output,keys=np.array(layout),coeff=x,width=args.width,length=args.length,b=args.b)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--radial',type=int,default=6);a.add_argument('--angular',type=int,default=3)
    a.add_argument('--ny',type=int,default=29);a.add_argument('--nu',type=int,default=25);a.add_argument('--extra',type=int,default=0)
    a.add_argument('--block',type=int,default=7);a.add_argument('--audit-y',type=int,default=101);a.add_argument('--audit-u',type=int,default=67)
    a.add_argument('--length',type=float,default=2.2);a.add_argument('--width',type=float,default=.08);a.add_argument('--b',type=float,default=.02)
    a.add_argument('--kcap',type=float,default=2.60);a.add_argument('--gauss',type=float,default=.09);a.add_argument('--branch',type=float,default=4.)
    a.add_argument('--trust',type=float,default=.035);a.add_argument('--ridge',type=float,default=.001);a.add_argument('--steps',type=int,default=8)
    a.add_argument('--parent');a.add_argument('--output',required=True)
    run(a.parse_args())
