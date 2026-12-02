"""All-grid nonlinear acceptance with exact Jacobians at the selected physical contacts."""
import argparse
import hashlib
import json
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
from two_cuff_contact import spectral
from two_cuff_forms import terms
from two_cuff_joint import radial
from two_cuff_moments import quadrature
from two_cuff_open_field import OpenField,OpenKernel
from two_cuff_source_basis import SourceField,SourceKernel,lift

def run(args):
    if args.family=='source':
        lift(args.parent,args.lifted)
        path=args.lifted;cls,ker=SourceField,SourceKernel
    else:path=args.parent;cls,ker=OpenField,OpenKernel
    data=np.load(path);keys=data['keys'];x=data['coeff'];j,m=keys[:,:2].max(0);j+=1
    L,w,b=[float(data[k]) for k in ('length','width','b')]
    kernel=ker((j,m),L,w,b,32)
    U=lambda n,a:(np.arange(n)+a)*np.pi/n
    Y=lambda n,a:(np.arange(n)+a)/n
    comb=lambda a,b:np.unique(np.r_[a,b])
    grids=[(np.linspace(0,1,38),U(37,.19)),(Y(55,.37),U(37,.19)),(Y(101,.41),U(67,.71)),
       (Y(83,.23),U(51,.53)),(Y(133,.33),U(81,.57)),
       (comb(np.linspace(0,1,31),Y(43,.41)),comb(U(31,.19),quadrature(5)[0])),
       (Y(99,.37),comb(U(61,.67),quadrature(7)[0])),
       (Y(87,.51),comb(U(69,.29),quadrature(9)[0])),
       (Y(151,.11),comb(U(89,.83),quadrature(11)[0]))]
    def actual(z,ys,us,jac=False):
        mod=cls(j,m,ys,us,L,w,b)
        if jac:mod.jacobian()
        sg=np.where(ys<.2,1.,-1.)[:,None]
        out=terms(mod,z,jac,1.,(1.,1.,1.),radial(mod,z,kernel.H,jac),(sg,1.))
        val=out[0].reshape(-1,9);J=out[1].reshape(-1,9,len(z)) if jac else None
        gs,dgs=spectral(val,J)
        ii=np.arange(len(val));ki=np.argmax(val[:,5:7],axis=1);si=np.argmax(val[:,7:9],axis=1)
        v=[abs(val[:,3]),val[ii,7+si],gs,1+val[ii,5+ki]]
        dv=None if not jac else [np.sign(val[:,3,None])*J[:,3],J[ii,7+si],dgs,J[ii,5+ki]]
        return v,dv,out[-1]
    def scan(z,meshes,choose=False):
        peak=np.zeros(4);geoms=[];candidates=[[] for _ in range(4)]
        for ys,uu in meshes:
            us=comb(uu,np.mod(-uu,np.pi))
            p=np.zeros(4);npos=nbad=0;D=0
            for yb in np.array_split(ys,(len(ys)+args.block-1)//args.block):
                v,dv,geom=actual(z,yb,us)
                for k,val in enumerate(v):
                    p[k]=max(p[k],val.max())
                    if choose:
                        ii=np.argsort(val)[-args.per_block:]
                        candidates[k].extend((float(val[t]),float(yb[t//len(us)]),float(us[t%len(us)])) for t in ii)
                npos+=int(geom[3]);nbad+=int(geom[4]);D=max(D,geom[6])
            peak=np.maximum(peak,p);geoms.append(p.tolist()+[npos,nbad,float(D)])
        wanted=defaultdict(dict)
        if choose:
            for k,group in enumerate(candidates):
                for val,y,u in sorted(set(group),reverse=True)[:args.keep]:
                    wanted[y].setdefault(u,[]).append(k)
        return peak,geoms,wanted
    p,obs,_=scan(x,grids)
    scale=np.maximum(p[:2],.0003);caps=np.maximum(p[2:]+1e-7,[args.gram,args.kcap])
    print('source',len(x),hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),'nine_grid',p.tolist(),'caps',caps.tolist(),flush=True)
    for step in range(args.steps):
        old,obs,need=scan(x,grids,True)
        A=[];rhs=[]
        for y,lookup in need.items():
            us=np.array(list(lookup));v,dv,o=actual(x,np.array([y]),us,True)
            for iu,u in enumerate(us):
                for k in lookup[u]:
                    if k<2:A.append(np.r_[dv[k][iu]/scale[k],-1.]);rhs.append(-v[k][iu]/scale[k])
                    else:A.append(np.r_[dv[k][iu],0.]);rhs.append(caps[k-2]-v[k][iu])
        d=args.trust/(1+keys[:,0]/5+keys[:,1]/5)
        lp=linprog(np.r_[np.zeros(len(x)),1.],A_ub=np.array(A),b_ub=rhs,bounds=list(zip(-d,d))+[(0,None)],method='highs')
        if not lp.success: print('LP',lp.message,flush=True);break
        found=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            trial=x+alpha*lp.x[:-1];p,ob,_=scan(trial,grids)
            E,G,ep,gp,gpp=kernel.radial(np.array([.2]),trial)[0]
            sep=float((-gpp/(2*E*G)+gp*gp/(4*E*G*G)+ep*gp/(4*E*E*G))[0,0])
            if max(p[:2]/scale)<max(old[:2]/scale) and np.all(p[2:]<=caps) and sep<0:
                x=trial;found=True
                np.savez(args.output,keys=keys,coeff=x,length=L,width=w,b=b)
                print('accepted',step+1,alpha,len(A),p.tolist(),'sep',sep,'sha',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),flush=True)
                break
        if not found:print('unaccepted',step+1,flush=True);break
    p,ob,_=scan(x,grids)
    fresh,fo,_=scan(x,[(Y(157,.47),comb(U(97,.71),quadrature(13)[0]))])
    print(json.dumps(dict(peak=p.tolist(),grids=ob,independent=fresh.tolist(),fresh=fo,source_norm=float(np.linalg.norm(x[keys[:,3]==2])),
                     odd_norm=float(np.linalg.norm(x[keys[:,3]==1])),sha=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())),flush=True)
    np.savez(args.output,keys=keys,coeff=x,length=L,width=w,b=b)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--parent',required=True);a.add_argument('--output',required=True)
    a.add_argument('--family',choices=['open','source'],default='source');a.add_argument('--lifted',default='lifted456.npz')
    a.add_argument('--steps',type=int,default=4);a.add_argument('--trust',type=float,default=.0008)
    a.add_argument('--gram',type=float,default=.052);a.add_argument('--kcap',type=float,default=2.75)
    a.add_argument('--block',type=int,default=7);a.add_argument('--per-block',type=int,default=18);a.add_argument('--keep',type=int,default=200)
    run(a.parse_args())
