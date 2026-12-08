"""Simultaneous finite physical and marked period response on the true nonround constant-holonomy initial movie."""
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csc_matrix,eye,vstack,diags
import osqp
import mass
import axis
import harm_world as hw
from sections import signed_witness
from signed import direction,weightval
T=2*np.pi
def hats(t):return np.maximum(0.,1-4*abs(t-np.arange(5)/4))
step=np.r_[np.full(12,.012),[.009,.42,.45,.055,.11,.48],np.full(2,.09),np.full(16,.06)]
def mk(model,t,v,shape,mat,rg,work,geo,norm=0):
    z=v*step;b,fix,slope=model.axis(t,z[:12],192 if not norm else 321);at=mass.MassAtlas(b,shape+z[12:18],model.tar,*work)
    X,D,N,G,inv=at.material(mat,z[18:]);pm=mass.grid(35 if not norm else 53,43 if not norm else 61);_,D0,_,_,_=at.material(pm,np.zeros(18))
    P=hw.Periods(T*D0);finite,k=at.geometry(geo,rg)
    return dict(v=v,t=t,at=at,x=X,g=G,Der=D,gm=D0,ip=axis.inv2(P.H),P=P,FD=inv,gates=finite,k=k,dn=abs(at.s.nu-1))
def evals(m,C,sh,ts,g,w,n,gm,norm=0):
    base=mk(m,0.,hats(0)@C,sh,g,None,w,gm,norm);r=base['gates']['D']/10
    return [base if t==0 else mk(m,t,hats(t)@C,sh,g,r,w,gm,norm) for t in ts]
def report(st):
    D=st[0]['gates']['D'];g=[o['g'] for o in st];hr=np.ptp([o['ip'] for o in st],axis=0)
    x,y=[o['x'].reshape(-1,3) for o in (st[0],st[-1])]
    return dict(log=mass.alt(g),mean=max(float(direction(z,np.mean(g,axis=0))[0].max()) for z in g),H_range=hr.tolist(),macro=[signed_witness(x,y,sg)['lower']/D for sg in (1,-1)],diameter=[D,st[-1]['gates']['D']],focal=max(o['gates']['focal'] for o in st),ball=min(o['gates']['ball'] for o in st),area=max(abs(o['gates']['area_root_error']) for o in st),hol=max(o['dn'] for o in st),actual_uniform_area_range=np.ptp([o['at'].A for o in st]),inverse_residual=max(o['FD'] for o in st))
def lin(m,st,C,sh,mat,work,gm,trust):
    nc=C.size;n=36;all=[];rows=[];lims=[]
    d0=st[0]['gates']['D'];r0=d0/10;ids=[]
    for o in st:
        t=o['t'];v=o['v'];z=v*step;at=o['at'];P=o['P'];k=o['k'];ii=np.argsort(k.ravel())[-20:];ds=[];xs=[];ks=[];Ds=[];hs=[]
        for j,q in enumerate(np.eye(n)):
            eps=1.5e-4;geom=[]
            for s in (1,-1):
                zp=(v+s*eps*q)*step
                if j<18:
                    bb,_,_=m.axis(t,zp[:12]);bt=mass.MassAtlas(bb,sh+zp[12:18],m.tar,*work)
                    gate,cur=bt.geometry(gm,r0);pm=mass.grid(*P.shape);_,dd,_,_,_=bt.material(pm,np.zeros(18))
                else:bt=at;gate=o['gates'];cur=k;dd=o['gm']
                x,_,_,g,_=bt.material(mat,zp[18:]);geom.append((g,x,cur.ravel()[ii],gate['D'],dd))
            a,b=geom;ds.append((a[0]-b[0])/(2*eps));xs.append((a[1]-b[1]).reshape(-1,3)/(2*eps));ks.append((a[2]-b[2])/(2*eps));Ds.append((a[3]-b[3])/(2*eps))
            if j>=18:hs.append(np.zeros(2));continue
            dG=((a[4]@a[4].swapaxes(-1,-2))-(b[4]@b[4].swapaxes(-1,-2)))*(T*T/(2*eps))
            dC=.5*np.sum(P.inverse*dG,axis=(-1,-2))[...,None,None]*P.C-P.density[...,None,None]*(P.inverse@dG@P.inverse)
            H=(P.D.swapaxes(-1,-2)@dC@P.D).mean((0,1));hs.append(axis.dinv2(P.H,H))
        all.append([np.stack(ds,-1),np.stack(xs,-1),np.stack(ks,-1),np.array(Ds),np.stack(hs,-1)]);ids.append(ii)
    ext=lambda i,q:(hats(st[i]['t'])[:,None]*q[None,:]).ravel()
    def put(q,b,h=0,metric=0):rows.append(np.r_[q,metric,h]);lims.append(b)
    dd0=ext(0,all[0][3]);D1=st[-1]['gates']['D'];dd1=ext(len(st)-1,all[-1][3])
    put(dd0,2.68-d0);sgn=np.sign(D1-d0);put(-sgn*(dd1-dd0),sgn*(D1-d0)-.14)
    for i,o in enumerate(st):
        for j,k0 in enumerate(o['k'].ravel()[ids[i]]):
            put(r0*ext(i,all[i][2][j])+.1*k0*dd0,.994-r0*k0)
        for j,h in enumerate(st[:i]):
            l,w,v=direction(o['g'],h['g'])
            for a in np.argsort(l.ravel())[-14:]:
                k=np.unravel_index(a,l.shape)
                put(ext(i,w[k]@all[i][0][k])+ext(j,v[k]@all[j][0][k]),-l[k],metric=-1)
            for k in range(2):
                der=ext(i,all[i][4][k])-ext(j,all[j][4][k]);val=o['ip'][k]-h['ip'][k]
                for s in (1,-1):put(s*der,-s*val,h=-1)
    x,y=[o['x'].reshape(-1,3) for o in (st[0],st[-1])]
    for sg in (1,-1):
        b=signed_witness(x,y,sg);v=weightval(x,y,b);d=0
        for i in (0,len(st)-1):
            cc=[];a=.0001
            for z in np.moveaxis(all[i][1],-1,0):
                w=(weightval(x+a*z,y,b)-weightval(x-a*z,y,b)) if i==0 else (weightval(x,y+a*z,b)-weightval(x,y-a*z,b))
                cc.append(w/(2*a))
            d+=ext(i,np.array(cc))
        put(.309*dd0-d,v-.309*d0)
    A=vstack([csc_matrix(rows),eye(nc+2)],format='csc');lb=np.r_[np.full(len(lims),-np.inf),np.full(nc,-trust),0,0];ub=np.r_[lims,np.full(nc,trust),np.inf,np.inf]
    sol=osqp.OSQP();sol.setup(P=diags(np.r_[np.full(nc,.009),1e-9,1e-9],format='csc'),q=np.r_[np.zeros(nc),1.,27.],A=A,l=lb,u=ub,verbose=False,eps_abs=3e-6,eps_rel=3e-6,max_iter=30000,polishing=True)
    a=sol.solve()
    if a.x is None or not a.info.status.lower().startswith('solved'):return None,dict(status=a.info.status)
    return a.x[:-2].reshape(C.shape),dict(epigraph=a.x[-2:].tolist(),rows=len(lims),status=a.info.status)
def main():
    prior=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    old=json.loads((prior/'released-spatial-axes-and-both-true-periods.json').read_text());con=json.loads((prior/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').read_text())
    # The physical widths are evaluated once by this new primitive, before any joint corrections.
    mass.check();trials=json.loads((out/'explicit-whole-nonround-isoarea-hamiltonian-fields.json').read_text())['rows']
    keep=[x for x in trials if x['focal']<.985 and x['ball']>=-1e-7 and x['macro']>.302]
    if not keep:print('no new complete anisotropic seed passed simultaneous geometry and uniform-material motion',flush=True);return
    selected=min(keep,key=lambda a:a['log']);sh=np.array([selected['alpha'],.54,.8,.075,.04,.3])
    model=mass.Complete(old,next(s for s in con['branches'] if s['target']==1));C=np.zeros((5,36));ts=np.linspace(0,1,9);hs=np.linspace(0,1,17)
    mat=mass.grid(25,29,.21);work=(59,63);geo=mass.grid(37,43,.28);fine=mass.grid(47,55,.33);fg=mass.grid(65,71,.37)
    st=evals(model,C,sh,ts,mat,work,0,geo);ss=evals(model,C,sh,hs,fine,(83,91),0,fg);baseline=report(ss)
    rep=dict(radius=model.R,shape=sh.tolist(),controls=C.tolist(),initial=baseline,accepted=[])
    save=lambda:(out/'full-area-physical-period-joint-nonround-body.json').write_text(json.dumps(rep,indent=1))
    print('new common holonomy and uniform mass metric start',baseline,flush=True);save()
    def merit(z):return z['log']+27*max(z['H_range'])
    for it in range(6):
        d,pred=lin(model,st,C,sh,mat,work,geo,.38);print('actual nonround geometry period and full tensor step',it,pred,flush=True)
        if d is None:break
        accept=False
        for fac in (1.,.5,.25,.125,.0625):
            cc=C+fac*d
            try:
                sub=evals(model,cc,sh,ts,mat,work,0,geo);rr=report(sub)
                if rr['focal']>1 or min(rr['macro'])<.303 or rr['ball']<-1e-7:continue
                hh=evals(model,cc,sh,hs,fine,(83,91),0,fg);r=report(hh)
                if r['focal']>.998 or min(r['macro'])<.302 or r['ball']<-1e-7 or r['diameter'][1]-r['diameter'][0]<.135:continue
                if merit(r)>=merit(baseline)-1e-6 or r['log']>baseline['log']+.015:continue
            except (ValueError,ArithmeticError,np.linalg.LinAlgError):continue
            C,st,baseline=cc,sub,r;accept=True;rep['accepted'].append(dict(factor=fac,held=r,model=pred));rep['controls']=C.tolist();save()
            print('accepted actual nonround registered full metric',fac,r,flush=True);break
        if not accept:break
    hs=np.linspace(0,1,49);fine=mass.grid(69,81,.17);fg=mass.grid(83,97,.29);phi=evals(model,C,sh,hs,fine,(101,111),0,fg,1)
    end=report(phi);rep['final']=end;save();print('independent complete nonround holonomy area geometric motion and full metric',end,flush=True)
    np.savez_compressed(out/'all-49-isoarea-material-metrics.npz',metric=np.stack([o['g'] for o in phi]),time=hs,material_grid=fine,shape=sh,controls=C)
    for j in (0,24,48):
        obj=phi[j];np.savez_compressed(out/f'isoarea-complete-physical-family-{j}.npz',x=obj['x'],tangents=obj['Der'],g=obj['g'],N=obj['at'].material(fine,(obj['v']*step)[18:])[2],a=obj['at'].s.alpha,uniform_area=obj['at'].A,normal_holonomy=obj['at'].s.nu)
if __name__=='__main__':main()
