"""On the accepted full-speed world surface, price a new mirrored rank-two family and insert actual limiting neighbours."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from arclength_eighteenth import geometry_only
from curved_material_quadratic import make_rows
from curved_green_stress import independent_adjoint,new_price
from curved_pressure_exchange import sample_metrics,margins
from joined_material import member
from fitted_both_edges import Fitted,build_model
from polar_width_sweep import material_feet
import strong_polar_source as polar
from signed_fitted_height import BLOCKS
from global_height_inclusion import FreeHeight,vertical_work
from complete_soft_height import missing_fields
from tilted_height_world import ROT,Speed,pack,changed,six,Active,full,Replay


class Quiet:
    def add(self,*args):pass


class Body:
    def __init__(self,Y,c):
        self.Y,self.c=Y,c;self.data=[];self.raw=[];self.mat=[];self.grid=0
    def height(self,W):
        h,p,a=self.Y.values(W[:,0,1],self.c);q=W.copy();q[:,0,1]=h;q[:,1:3,1]*=p[:,None]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            q[:,k,1]=p*W[:,k,1]+a*W[:,i,1]*W[:,j,1]
        return q,p
    def add(self,W,x,t,kind):
        D=pack(W);self.data.append(D);self.raw.append(W)
        self.mat.append(np.column_stack((np.full(len(x),self.grid),np.full(len(x),kind),x,np.broadcast_to(t,np.shape(x)))))
        return D


class World(Fitted):
    def __init__(self,physical,ns,body,tangents):
        super().__init__(physical,ns,save_stress=True)
        self.body=body;self.window=Quiet();self.tangents=tangents;self.pod=[]
    def tensors(self,kind,x,t):
        super().tensors(kind,x,t)
        k,_,_,W,E=self.records.pop();q,p=self.body.height(W);E=E.copy();E[:,:,1]*=p[:,None]
        self.body.add(q,x,t,BLOCKS.index(kind))
        ar=np.linalg.norm(np.cross(E[:,0],E[:,1]),axis=1)
        G=E@E.transpose(0,2,1);A=ar[:,None,None]*np.linalg.inv(G)
        if self.tangents:
            X=q[:,0]@ROT.T;e=E@ROT.T
            self.pod.append((X[:,1],X[:,2],e[:,:,1],e[:,:,2],ar,A))
        return A,ar,[0.,0.,0.]


def polar_extra(physical,body):
    phi=2*np.pi*np.arange(384)/384;body.grid=4
    for b in np.linspace(-polar.DEL,polar.DEL,69):
        xz=material_feet(phi,np.full_like(phi,b));w=physical.move(physical.base.polar_patch(xz[:,0],xz[:,1]))
        body.add(body.height(w)[0],phi,b,8)


def refine_physical_side(physical,body,cfg,control,d):
    P=np.concatenate(body.data);M=np.concatenate(body.mat)
    ids=np.flatnonzero(M[:,1]==2);zero=np.zeros(control.n)
    z=full(control,P[ids],zero,d);seeds=[]
    # Work in original unit-speed longitude s, not the mesh angle, at new radial stations.
    atlas=Fitted(physical,cfg['speed_coefficients'])
    for j in [2,3,5]:
        for ii in np.argsort(z[:,j])[:2600]:
            _,_,x,t=M[ids[ii]]
            s=float(atlas.labels(np.array([x]),float(t))[0][0]*atlas.scale)
            if all(abs(t-b)>.022 or abs((s-a+atlas.P/2)%atlas.P-atlas.P/2)>.27 for a,b in seeds):
                seeds.append((s,t))
            if len(seeds)>=(j==2)*9+(j==3)*19+(j==5)*25:break
    body.grid=5
    for s,t in seeds:
        for tv in np.unique(np.clip(t+np.linspace(-.018,.018,23),0.,1.)):
            ss=(s+np.linspace(-.20,.20,39))%atlas.P
            w=physical.move(physical.base.side_patch(ss,np.full(len(ss),tv)))
            body.add(body.height(w)[0],ss,tv,9)
    return seeds


def actual_prices(levels,control,c):
    prices=[]
    for level,angles,radial in levels:
        replay=Replay(level,control,c)
        rows,n,waist,tail,_=make_rows(replay,angles,radial,3)
        if replay.pos!=len(level['u']):raise ArithmeticError('incomplete rank-two tensor replay')
        prices.append(float(new_price(rows,n,waist,tail)))
    return np.array(prices)


def search(levels,control,grad,oldJ,body,d0,out):
    P=np.concatenate(body.data);coords=np.concatenate(body.mat);zero=np.zeros(control.n)
    Z=full(control,P,zero,d0);baseline=Z.min(0)
    audit=0.
    probe=.0015*np.sin(1.17*np.arange(control.n)+.38)
    for ix in np.linspace(0,len(body.raw)-1,85,dtype=int):
        W=body.raw[ix][::max(1,len(body.raw[ix])//12)]
        x=Active(control,pack(W)).evaluate(probe,d0)
        y=Active(control,pack(changed(W,control,probe))).evaluate(zero,d0)
        audit=max(audit,float(np.max(np.abs(x-y)/(1+np.abs(x)+np.abs(y)))))
    if audit>2.e-9:raise ArithmeticError(('tilted true-world tensor/focal mismatch',audit))
    print('INDEPENDENT_NONZERO_TWIN_LAW_RAW_WORLD_SIX_JETS',audit,flush=True)
    cuts=set()
    def group(ids,number):
        for k in range(6):
            if Z[ids,k].min()>.6:continue
            cuts.update((int(i),k) for i in ids[np.argsort(Z[ids,k])[:number]])
    for g in np.unique(coords[:,0]):
        for b in np.unique(coords[coords[:,0]==g,1]):
            group(np.flatnonzero((coords[:,0]==g)&(coords[:,1]==b)),4)
    history=[];c=zero.copy();d=d0
    print('MORE_COMPLETE_REGISTERED_GEOMETRY_OF_PREVIOUS_REAL_HEIGHT_PARENT',len(P),baseline.tolist(),coords[np.argmin(Z,axis=0)].tolist(),flush=True)
    np.savez_compressed(out/'complete-mirror-pair-geometry-and-actual-new-neighbour-coordinates.npz',data=P,materials=coords,baseline=baseline,d=d0)
    best=max(0.,-baseline.min());proposed=set()
    for stage,(trust,reserve) in enumerate(((.004,2.e-5),(.015,2.e-5),(.05,2.e-5),(.11,2.e-5),(.06,1.e-6))):
        v=np.r_[c,d,max(0.,reserve-baseline.min()),max(grad@c)]
        for exchange in range(14):
            a=np.asarray(sorted(cuts),int)
            ids=np.unique(a[:,0]);ii=np.searchsorted(ids,a[:,0]);jj=a[:,1]
            active=Active(control,P[ids])
            def con(x,der=False):
                z,jac=active.evaluate(x[:control.n],x[-3],True)
                if not der:return np.r_[z[ii,jj]+x[-2]-reserve,x[-1]-grad@x[:control.n]]
                return np.vstack((np.column_stack((jac[ii,jj],np.ones(len(ii)),np.zeros(len(ii)))),
                                  np.column_stack((-grad,np.zeros((len(grad),2)),np.ones(len(grad))))))
            f=lambda x:450*x[-2]+x[-1]+.003*np.dot(x[:control.n],x[:control.n])
            df=lambda x:np.r_[.006*x[:control.n],0.,450.,1.]
            bounds=[(max(-.19,b-trust),min(.19,b+trust)) for b in c]+[(9.,9.55),(0,3),(-1,1)]
            sol=minimize(f,v,jac=df,method='SLSQP',bounds=bounds,constraints=[dict(type='ineq',fun=con,jac=lambda x:con(x,True))],options=dict(ftol=3.e-12,maxiter=135))
            v=sol.x
            if not np.all(np.isfinite(v)):break
            z=full(control,P,v[:control.n],v[-3]);w=z.min(0);off=max(0.,-w.min())
            rec=dict(stage=stage,exchange=exchange,ncut=len(cuts),e=float(v[-2]),d=float(v[-3]),c=v[:control.n].tolist(),slopes=(grad@v[:control.n]).tolist(),
                     reserve=reserve,slacks=w.tolist(),feet=coords[np.argmin(z,axis=0)].tolist(),solver=str(sol.message))
            history.append(rec);(out/'tilted-axis-whole-function-exchanges.json').write_text(json.dumps(history,indent=2))
            print('PHYSICAL_TWIN_COORDINATE_EXCHANGE',json.dumps(rec),flush=True)
            if off<best-1.e-11:
                best=off;np.savez_compressed(out/'best-actual-complete-mirror-geometry-phase-one.npz',c=v[:control.n],d=v[-3],slacks=w,lo=control.lo,hi=control.hi)
            if min(w)>=.6*reserve and max(grad@v[:control.n])<-.00000001:
                key=tuple(np.round(v[:control.n],12))
                if key not in proposed:
                    proposed.add(key)
                    J=actual_prices(levels,control,v[:control.n])
                    print('INDEPENDENT_TWO_NEW_GREEN_PRICES_AFTER_A_MIRRORED_LATERAL_CHANGE',J.tolist(),(J/oldJ).tolist(),flush=True)
                    if np.all(J<oldJ*(1-1.e-8)):
                        raw=np.min(np.stack([margins(sample_metrics(changed(W,control,v[:control.n])),v[-3]).min(0) for W in body.raw]),axis=0)
                        if min(raw)>0:
                            np.savez_compressed(out/'accepted-complete-mirror-height-pair-and-two-real-Green-prices.npz',
                                c=v[:control.n],d=v[-3],lo=control.lo,hi=control.hi,knots=control.q.t,columns=control.q.c,oldJ=oldJ,J=J,slacks=w,raw=raw)
                            print('TRUE_RAW_SIX_JETS_ON_EVERY_ORIGINAL_AND_NEW_MATERIAL_FOOT',raw.tolist(),flush=True)
                            return
            if min(w)>=reserve-v[-2]-4.e-8:
                c=v[:control.n].copy();d=float(v[-3]);break
            before=len(cuts)
            for j in range(6):
                bad=np.flatnonzero(z[:,j]<reserve-v[-2]-1.e-8)
                if len(bad):cuts.update((int(i),j) for i in bad[np.argsort(z[bad,j])[:24]])
            if len(cuts)==before:break
    print('NO_NEW_TILTED_LAW_MEETS_THE_STRICT_PHYSICAL_AND_BOTH_ACTUAL_PRICES',flush=True)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    parent=root/str(cfg['actual_speed_archive']);orig=root/str(cfg['fitted_archive']);polar.DEL=.00060
    with np.load(member(parent,'first-genuine-free-height-on-the-two-fixed-clipping-interfaces.npz')) as f:
        c=f['c'];d=float(f['d']);prevJ=f['J'];Y=FreeHeight(f['base'],float(f['hi']),len(c)+3)
        if not np.array_equal(Y.q.t,f['knots']) or not np.array_equal(Y.q.c,f['columns']):raise ArithmeticError('wrong free-height parent')
    body=Body(Y,c);physical,_=build_model(cfg,root);period=physical.base.waist.period
    ns=8192;s=np.arange(ns)*period/ns
    wz=physical.base.waist_patch(s,np.zeros_like(s))[:,0,2]
    # Unit-speed waist gives the unsampled diameter error bound P/(2ns).
    safe=(1.08+np.max(abs(wz))+period/(2*ns))/np.sqrt(2)
    lo=np.ceil(32*(safe+.01))/32
    levels=[];mu=[];parent_value=[]
    for j in range(2):
        with np.load(member(orig,f'global-fitted-curved-polar-primal-flux-and-closed-test-{j}.npz')) as f:
            angles=f['angles'];radial=[(k,f[k]) for k in BLOCKS[:8]];u=f['green'];p=f['test']
        atlas=World(physical,cfg['speed_coefficients'],body,True);body.grid=2*j
        rows,n,waist,tail,_=make_rows(atlas,angles,radial,3)
        lv={k:np.concatenate([q[i] for q in atlas.pod]) for i,k in enumerate(('u','v','du','dv','area','A'))}
        u,p=missing_fields(rows,n,waist,tail,u,p)
        adj,J=independent_adjoint(rows,n,waist,u,p)
        if abs(J-prevJ[j])>2.e-8:raise ArithmeticError(('previous physical price differs',J,prevJ[j]))
        ones=np.ones(len(lv['u']));gu=vertical_work(rows,dict(E=lv['du']),ones,u,p,adj);gv=vertical_work(rows,dict(E=lv['dv']),ones,u,p,adj)
        levels.append((lv,angles,radial));mu.append((gu,gv));parent_value.append(J)
        # Save new current full fields and covectors so future directions do not reconstruct them.
        np.savez_compressed(out/f'tilted-entire-real-parent-fields-and-pressure-{j}.npz',**lv,green=u,test=p,adjoint=adj,Mu=gu,Mv=gv,J=J,angles=angles,**dict(radial))
        del rows,atlas
        body.grid=2*j+1;blind=World(physical,cfg['speed_coefficients'],body,False)
        geometry_only(blind,angles,radial,4)
    polar_extra(physical,body)
    allmax=max(np.max(np.abs(q[:,1:3])) for q in body.data)
    hi=allmax-.035
    if hi<=lo+.12:raise ArithmeticError(('no released mirrored height interval',lo,hi))
    control=Speed(lo,hi,cfg['tilted_segments'])
    grad=np.stack([(uu@control.matrices(l['u'])[1]+vv@control.matrices(l['v'])[1])/J for (uu,vv),(l,_,_),J in zip(mu,levels,parent_value)])
    print('BOTH_ACTUAL_FITTED_SPHERE_PRESSURES_OF_THE_NEW_MIRROR_PAIR',lo,hi,allmax,grad.tolist(),flush=True)
    seeds=refine_physical_side(physical,body,cfg,control,d)
    print('ACTUAL_LOCAL_ARCLENGTH_AND_MERIDIAN_NEIGHBOURHOODS',seeds,flush=True)
    search(levels,control,grad,np.asarray(parent_value),body,d,out)


if __name__=='__main__':main()
