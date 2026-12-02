"""Minimax Gauss and elliptic-orientation restoration with one shared independent metric quadrature."""
import argparse
import hashlib
import json
import numpy as np
from scipy.optimize import linprog
from two_cuff_fifth import FifthShell
from two_cuff_forms import terms
from two_cuff_moments import moments,quadrature,curv
from two_cuff_contact import spectral

def run(args):
    src=np.load(args.parent);keys=src['keys'];x=src['coeff']
    j,m=keys[:,:2].max(0);layout=(int(j+1),int(m));n=len(x)
    length,width,b=[float(src[k]) for k in ('length','width','b')]
    def scan(x,y,u,order,jac=False):
        p=np.zeros(4); pool=[([],[]) for _ in range(4)]
        geometry=[];where=[None]*4
        for sy in np.array_split(y,(len(y)+args.block-1)//args.block):
            mo=moments(FifthShell,layout,sy,x,length,width,b,order,jac)
            mod=FifthShell(*layout,sy,u,length,width,b)
            # The two chosen signs are held across full radial components;
            # the separator is audited at each accepted physical field.
            sig=np.where(sy<.20,1.,-1.)[:,None]
            output=terms(mod,x,jac,1.,(1.,1.,1.),mo,(sig,1.))
            raw=output[0].reshape(-1,9);J=output[1].reshape(-1,9,n) if jac else None
            gram,ggrad=spectral(raw,J)
            ii=np.arange(len(raw));ki=np.argmax(raw[:,5:7],1);si=np.argmax(raw[:,7:9],1)
            vals=(abs(raw[:,3]),raw[ii,7+si],gram,1+raw[ii,5+ki])
            if jac: grads=(np.sign(raw[:,3,None])*J[:,3],J[ii,7+si],ggrad,J[ii,5+ki])
            for h,v in enumerate(vals):
                k=np.argmax(v)
                if v[k]>p[h]:p[h]=v[k];where[h]=(float(sy[k//len(u)]),float(u[k%len(u)]))
                if jac:
                    sel=np.argsort(v)[-args.keep_block:]
                    pool[h][0].extend(v[sel]);pool[h][1].extend(grads[h][sel])
            geometry.append(output[-1])
        obs=np.array(geometry)
        sep=curv(moments(FifthShell,layout,np.array([.2]),x,length,width,b,order))[0,0]
        return p,dict(positive=int(obs[:,3].sum()),wrong=int(obs[:,4].sum()),Dobs=float(obs[:,6].max()),separator=float(sep),peaks=where),pool
    y=np.unique(np.r_[np.linspace(0,1,args.ny),(np.arange(args.extra)+.41)/args.extra])
    uq,_=quadrature(args.angular_order)
    u=np.unique(np.r_[uq,(np.arange(args.nu)+.19)*np.pi/args.nu])
    p,geom,_=scan(x,y,u,args.order)
    print('initial',p.tolist(),geom,flush=True)
    scale=np.maximum(p[:2],.001)
    caps=np.maximum([args.gram,args.kcap],p[2:]+1e-6)
    for step in range(args.steps):
        initial,geo,pool=scan(x,y,u,args.order,True)
        coeff=[];rhs=[]
        for k,(vals,rows) in enumerate(pool):
            vals=np.asarray(vals);sel=np.argsort(vals)[-args.keep:]
            J=np.asarray(rows)[sel]
            if k<2:
                coeff.append(np.c_[J/scale[k],-np.ones(len(sel))]);rhs.extend(-vals[sel]/scale[k])
            else:
                coeff.append(np.c_[J,np.zeros(len(sel))]);rhs.extend(caps[k-2]-vals[sel])
        trust=args.trust/(1+keys[:,0]/5+keys[:,1]/5)
        answer=linprog(np.r_[np.zeros(n),1],A_ub=np.vstack(coeff),b_ub=np.asarray(rhs),bounds=list(zip(-trust,trust))+[(0,None)],method='highs')
        if not answer.success:print(answer.message,flush=True);break
        best=None
        for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            trial=x+alpha*answer.x[:-1]
            candidate,geom,_=scan(trial,y,u,args.order)
            if np.max(candidate[:2]/scale)<np.max(initial[:2]/scale) and np.all(candidate[2:]<=caps) and geom['separator']<0:
                best=(trial,alpha,candidate,geom);break
        if best is None:print('no accepted trial',flush=True);break
        x,alpha,p,geom=best
        np.savez(args.output,keys=keys,coeff=x,length=length,width=width,b=b)
        print('accepted',step+1,alpha,p.tolist(),geom,flush=True)
    ay=(np.arange(args.audit_y)+.37)/args.audit_y
    au=np.unique(np.r_[quadrature(args.angular_order+2)[0],(np.arange(args.audit_u)+.67)*np.pi/args.audit_u])
    peak,geo,_=scan(x,ay,au,args.audit_order)
    print(json.dumps(dict(audit=peak.tolist(),geometry=geo,sha=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())),flush=True)
    np.savez(args.output,keys=keys,coeff=x,length=length,width=width,b=b)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--parent',required=True);a.add_argument('--output',required=True)
    a.add_argument('--ny',type=int,default=31);a.add_argument('--extra',type=int,default=43);a.add_argument('--nu',type=int,default=31)
    a.add_argument('--angular-order',type=int,default=5);a.add_argument('--order',type=int,default=12)
    a.add_argument('--audit-y',type=int,default=99);a.add_argument('--audit-u',type=int,default=61);a.add_argument('--audit-order',type=int,default=20)
    a.add_argument('--block',type=int,default=4);a.add_argument('--keep-block',type=int,default=8);a.add_argument('--keep',type=int,default=180)
    a.add_argument('--steps',type=int,default=3);a.add_argument('--trust',type=float,default=.0015)
    a.add_argument('--gram',type=float,default=.048);a.add_argument('--kcap',type=float,default=2.73)
    run(a.parse_args())
