"""Genuine first/second-order wall updates including normal-offset transversality contacts."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


def load(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module);return module


J=load('3f95_strong_waist_twofold_gauss_jet_projection');S=J.S
F=load('3f95_strong_waist_twofold_section_support')
G=S.G;B=S.B;W=S.W


def core(theta,coef):
    m=(len(coef)//2-1)//2
    k=2*np.arange(1,m+1);v=theta[...,None]*k
    base=F.harmonics(theta,m)
    d=np.concatenate([np.zeros_like(theta)[...,None],-np.sin(v)*k,np.cos(v)*k],axis=-1)
    a,b=np.split(coef,2)
    return base@a,base@b,d@a,d@b


def rows_at(jets,angular,outer,l,coef,differentiate):
    X,V,U=jets[:3];N=np.cross(V,U)
    scale=np.linalg.norm(N,axis=-1);sgn=1 if outer else -1
    N*=sgn/scale[...,None]
    Y=X+l*N
    rho=np.linalg.norm(Y[...,:2],axis=-1)
    if np.min(rho)<=0:raise ArithmeticError('offset polar coordinates')
    eu=np.zeros_like(Y);eu[...,:2]=Y[...,:2]/rho[...,None]
    et=np.stack([-eu[...,1],eu[...,0],np.zeros_like(rho)],axis=-1)
    theta=angular+np.arctan2(Y[...,1],Y[...,0]);a,b,ap,bp=core(theta,coef)
    C=eu*a[...,None];C[...,2]+=b
    z=Y-C
    val=B.dot(N,z)
    if not differentiate:return val
    ct=ap[...,None]*eu+a[...,None]*et;ct[...,2]+=bp
    p=N-et*(B.dot(N,ct)/rho)[...,None]
    hn=z+l*p
    tang=(sgn/scale)[...,None]*(hn-B.dot(N,hn)[...,None]*N)
    return val,np.stack([p,np.cross(U,tang),np.cross(tang,V)])


def contacts(g,c,outer,radius,coef,number,weight):
    y=g.base[:3]+g.apply(c,W.ORD[:3])
    buf=[]
    for off in (-radius,0.,radius):
        val,grad=rows_at(y,g.u,outer,off,coef,True)
        idx=np.argpartition(val.ravel(),min(5*number,val.size-1))[:5*number]
        for pos in idx:
            i,j=np.unravel_index(pos,val.shape)
            buf.append((val[i,j],i,j,off,grad[:,i,j]))
    out=[];seen=set()
    for val,i,j,off,f in sorted(buf,key=lambda a:a[0]):
        k=(round(g.v[i]*100),round((g.u[j]%np.pi)*23),off)
        if k in seen:continue
        seen.add(k);blocks=[]
        for a,r in zip(g.a,g.r):
            der=sum(r[x][i,:,None]*(a[y][j]@h)[None,:] for (x,y),h in zip(W.ORD[:3],f))
            blocks.append(der.ravel())
        out.append((float(val),-np.concatenate(blocks)*weight))
        if len(out)>=number:break
    return out


def evaluate(gs,c,outer,radius,coef):
    out=[]
    for g in gs:
        y=g.base[:3]+g.apply(c,W.ORD[:3]);report=g.report(c)
        report['offset_support']=float(min(rows_at(y,g.u,outer,l,coef,False).min()
                                       for l in np.linspace(-radius,radius,7)))
        out.append(report)
    v=np.array([max(x['gram'][0] for x in out),max(x['curvature'][0] for x in out),
                min(x['offset_support'] for x in out)])
    return v,out


def fit(p,outer,o,coef,path):
    basis=W.Basis(o.spans,o.modes);c=np.zeros(basis.ends[-1])
    gs=[W.Grid(p,basis,outer,o.rad+i,o.angles+j,d) for i,j,d in ((0,0,.13),(6,10,.59),(12,20,.89))]
    green=G.Sobolev(basis,.0005)
    def merit(k):return k[0]+o.kweight*max(k[1]-o.kcap,0)+o.sweight*max(.003-k[2],0)
    for step in range(o.steps):
        k,old=evaluate(gs,c,outer,o.radius,coef);old_merit=merit(k)
        # The epigraph LP includes the true derivative from each of the three
        # maximum terms in the scalar merit. Their physical magnitudes remain
        # distinct. Every accepted step is measured by reevaluating all jets.
        A=[];vals=[];types=[]
        scale=np.array([1.,o.kweight,o.sweight])
        for g in gs:
            rr=G.select(g,G.rows(g,c),o.contacts,np.ones(2))
            for typ,val,row in rr:
                A.append(row*scale[typ]);vals.append((val-(o.kcap if typ==1 else 0))*scale[typ]);types.append(typ)
            for val,row in contacts(g,c,outer,o.radius,coef,o.contacts,o.sweight):
                A.append(row);vals.append((.003-val)*o.sweight);types.append(2)
        A=np.stack(A);vals=np.array(vals);types=np.array(types)
        inv=green.inverse(A);directions=-inv/np.sqrt(np.maximum(np.sum(A*inv,axis=1),1e-18))[:,None]
        directions/=np.maximum(np.max(abs(A@directions.T),axis=0),1e-10)[:,None]
        grid=gs[step%3];jets=grid.base[1:]+grid.apply(c,S.orders)
        ph=J.proposals(p,outer,grid,jets,k[:2])
        target=S.targets(jets,grid.e,grid.g,min(.8,.8*k[0]),min(k[1]*.85,o.kcap))
        ph.extend(S.integral(grid,target,t) for t in (.001,.01))
        directions=np.vstack([directions,ph,-np.asarray(ph)])
        Acol=A@directions.T
        indicators=-np.eye(3)[types]
        cost=np.r_[np.zeros(len(directions)),np.ones(3)]
        budget=np.r_[np.ones(len(directions)-2*len(ph)),np.full(2*len(ph),.22)]
        candidates=list(ph)
        for tr in (.18,.6,1.5):
            mat=np.vstack([np.column_stack([Acol,indicators]),np.r_[budget,0,0,0]])
            lp=linprog(cost,A_ub=mat,b_ub=np.r_[-vals,tr],bounds=[(0,None)]*(len(directions)+3),method='highs')
            if lp.success:candidates.append(lp.x[:-3]@directions)
        best=None
        for i,d in enumerate(candidates):
            for alpha in (1.,.6,.3,.13,.05,.015):
                xx=c+alpha*d;v,row=evaluate(gs,xx,outer,o.radius,coef)
                sc=merit(v)
                if sc>=old_merit-1e-7:continue
                if best is None or sc<best[0]:best=(sc,xx,row,i,alpha,v)
        if best is None:
            print(json.dumps(dict(stage='support-contact-stop',outer=outer,step=step,three=k.tolist())),flush=True);break
        score,c,report,i,alpha,v=best
        np.savez_compressed(path,c=c,outer=outer,reference=p.physical_id,spans=basis.n,modes=basis.m,metric='R395-original-angular-mean')
        print(json.dumps(dict(stage='support-contact-physical-step',outer=outer,step=step+1,
                              old=k.tolist(),three=v.tolist(),old_merit=old_merit,merit=score,
                              choice=i,alpha=alpha,rows=report,field=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)


def fixture():
    r=np.random.default_rng(42)
    u=np.linspace(.1,5.,11)
    X=r.normal(scale=.05,size=(3,11,3));X[...,0]+=1.
    V=r.normal(size=X.shape);U=r.normal(size=X.shape)
    z=np.stack([X,V,U]);d=r.normal(size=z.shape)
    c=np.r_[.83,r.normal(scale=.04,size=4),.05,r.normal(scale=.03,size=4)]
    errs=[]
    for o in (True,False):
        for l in (-.36,0.,.36):
            _,f=rows_at(z,u,o,l,c,True)
            h=1e-6
            fd=(rows_at(z+h*d,u,o,l,c,False)-rows_at(z-h*d,u,o,l,c,False))/(2*h)
            err=np.max(abs(fd-np.sum(f*d,axis=(0,3))))/(1+np.max(abs(fd)))
            errs.append(float(err))
    if max(errs)>4e-8:raise ArithmeticError(errs)
    print(json.dumps(dict(stage='mixed-core-offset-position-Jacobian',errors=errs)))


def main():
    a=argparse.ArgumentParser();a.add_argument('--fixture',action='store_true')
    a.add_argument('paths',type=Path,nargs='*');a.add_argument('--after-pose',type=Path,action='append',default=[])
    a.add_argument('--height',type=float,default=-.30);a.add_argument('--yaw-change',type=float,default=0)
    a.add_argument('--radius',type=float,default=.36);a.add_argument('--kcap',type=float,default=2.67)
    a.add_argument('--kweight',type=float,default=.10);a.add_argument('--sweight',type=float,default=.85)
    a.add_argument('--spans',type=int,default=52);a.add_argument('--modes',type=int,default=13)
    a.add_argument('--contacts',type=int,default=20);a.add_argument('--rad',type=int,default=43)
    a.add_argument('--angles',type=int,default=91);a.add_argument('--steps',type=int,default=8)
    o=a.parse_args()
    if o.fixture:fixture();return
    if len(o.paths)<6:a.error('upper, original, yaw, contacts, lowered, optional parents, output')
    up,old,yaw,contacts_path,low,*rest=o.paths
    p=J.R.mount(up,old,yaw,contacts_path,low,rest[:-1],o.height,o.yaw_change)
    for folder in o.after_pose:p.append(*J.H.pair(folder))
    blocks=list(F.grids(p,np.linspace(0,np.pi/3,3),25,59,.31,o.radius,3))
    coef,lo,hi,its=F.solve(blocks,3);del blocks
    print(json.dumps(dict(stage='true-parent-core-choice',field=p.physical_id,coefficients=coef.tolist(),radius=o.radius,
                     sampled_support=lo,finite_lp_upper=hi,rounds=its)),flush=True)
    out=rest[-1];out.mkdir(parents=True,exist_ok=True)
    for side,name in ((True,'outer.npz'),(False,'inner.npz')):fit(p,side,o,coef,out/name)
    p.append(*J.H.pair(out));seams=B.seams(p)
    if max(seams)>5e-11:raise ArithmeticError('terminal C2')
    vals=[float(np.min(b-a@coef)) for a,b,_ in F.grids(p,np.linspace(0,np.pi/3,5),42,89,.83,o.radius,3)]
    print(json.dumps(dict(stage='independent-transverse-core-physical-field',radius=o.radius,
                          actual_core_offset_margin=min(vals),seams=seams,**J.H.M.observe(p,57,113,6))),flush=True)


if __name__=='__main__':main()
