"""Fixed R395 metric, cooriented principal-curvature rows and unrestricted Cartesian motion."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np


def mod(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


R=mod('3f95_short_waist_cooriented_priced')
A=mod('3f95_short_waist_cooriented_sign_screen')
X=R.X;P=R.P


def elliptic(q,orient,target,limit,threshold=.00001):
    # If K_g>0 and |kappa|<=1/.370, an exact branch with the prescribed orientation has each signed kappa>=.370 K_g.
    v=orient[:,None]*q.K
    branch=np.argmin(v,axis=1)
    ix=np.arange(len(v));loss=.370*target-v[ix,branch]
    ok=target>threshold
    worst=float(np.max(loss[ok]))
    ell=np.where(ok,loss,-np.inf)
    ii=q.candidates(ell,limit);ii=ii[ok[ii]]
    picked=branch[ii]
    p=np.choose(picked,[e[0][ii] for e in q.dirs])
    b=np.choose(picked,[e[1][ii] for e in q.dirs])
    E,F,G,d=q.first;ac=q.A[ii]*(p*p)[:,None]+2*q.B[ii]*(p*b)[:,None]+q.D[ii]*(b*b)[:,None]
    j=np.einsum('ij,ij->i',ac,q.V[ii]);k=np.einsum('ij,ij->i',ac,q.U[ii])
    j,k=(G[ii]*j-F[ii]*k)/d[ii],(E[ii]*k-F[ii]*j)/d[ii]
    s,u,ss,su,uu=[q.basis(i,ii) for i in (1,2,3,4,5)]
    sm=lambda a:a[:,None,None]
    val=ss*sm(p*p)+2*su*sm(p*b)+uu*sm(b*b)-s*sm(j)-u*sm(k)
    tang=q.V[ii]*p[:,None]+q.U[ii]*b[:,None]
    grad=val[...,None]*q.N[ii,None,None,:]-2*(s*sm(p)+u*sm(b))[...,None]*(q.K[ii,picked,None]*tang)[:,None,None,:]
    return -grad*orient[ii,None,None,None],loss[ii],worst,int(np.sum(loss[ok]>0))


def main():
    a=argparse.ArgumentParser();a.add_argument('warm',type=Path);a.add_argument('out',type=Path);a.add_argument('--steps',type=int,default=8);o=a.parse_args()
    with np.load(o.warm,allow_pickle=False) as raw:
        assert str(raw['physical_parent'])=='13b7ec9a' and str(raw['target'])=='R395-original-angular-mean'
        c=raw['c'];nr=int(raw['spans']);ks=raw['ks']
    par=X.C.Outer();space=R.real_space(par,nr,len(ks));ref=X.J.Waist()
    grids=[X.Grid(space,par,n,u,t,True) for n,u,t in ((51,77,.327),(67,95,.741),(83,131,.419))]
    occ=[]
    for g in grids:
        target,_=A.sign_mesh(g,ref)
        init=P.Data(g,0*c);sign=np.sign(init.K.sum(axis=1).reshape(-1,len(g.u)).sum(axis=1))
        occ.append((np.repeat(sign,len(g.u)),target))
    del init
    metrics=[P.Riesz(space,el) for el in (.075,.04)]
    def report(c):
        rows=[g.evaluate(c) for g in grids];ew=[]
        for g,(sign,target) in zip(grids,occ):
            q=P.Data(g,c);v=np.where(target>1e-5,.370*target-(sign[:,None]*q.K).min(axis=1),-np.inf)
            ew.append((float(v.max()),int(np.sum(v>0))))
        return rows,ew
    before=report(c);print('start',X.sha(c),json.dumps(before),flush=True);accept=0
    for k in range(o.steps):
        before=report(c);pk=max(z['peak'] for z in before[0]);dk=max(v[0] for v in before[1])
        K0=max(z['K'] for z in before[0]);rows=[];walls=[];er=[]
        for i in range(2):
            q=P.Data(grids[i],c)
            rows.extend(q.metric(q,5))
            walls.extend((j,b-pk) for j,b in q.walls(3,max(K0+1e-5,1/.370-.001),pk,.06))
            j,b,_,_=elliptic(q,*occ[i],10);er.append((j,b))
        mr,xm=R.material_row(space,c,par);walls.append((-.1*mr[None,...],np.array([.1*(.1852-xm)])))
        best=None
        for margin,weight in ((.91,.012),(.985,.014),(1.,.022)):
            extra=[(j*weight,(b-max(0.,dk*margin))*weight) for j,b in er]
            for d in R.proposals(rows,walls+extra,metrics[k%2],space,pk):
                for sc in (1.,.55,.25,.1,.04):
                    y=c+sc*d;rr,ee=report(y);peak=max(z['peak'] for z in rr);debt=max(v[0] for v in ee)
                    if peak>=pk or debt>=dk or max(z['K'] for z in rr)>max(1/.370,K0):continue
                    m=X.material(space,y,par);t=grids[-1].tube(y)
                    if m<=.185 or t['support']<=.370 or t['offset']>=2 or max(z['rmax'] for z in rr)>=1.85:continue
                    obj=peak+.014*debt
                    if best is None or obj<best[0]:best=obj,y,rr,ee,m,sc
            if best:break
        if not best:break
        _,c,rr,ee,m,alpha=best;accept+=1
        np.savez(o.out,c=c,ks=ks,spans=nr,equator_multiplicity=3,eps=par.eps,roots=par.bs,
                 physical_parent='13b7ec9a',target='R395-original-angular-mean')
        print('accepted',json.dumps(dict(n=accept,coef=X.sha(c),rows=rr,elliptic=ee,material=m,alpha=alpha)),flush=True)
    print('final',json.dumps(dict(accepted=accept,coef=X.sha(c),obs=report(c))),flush=True)


if __name__=='__main__':main()

