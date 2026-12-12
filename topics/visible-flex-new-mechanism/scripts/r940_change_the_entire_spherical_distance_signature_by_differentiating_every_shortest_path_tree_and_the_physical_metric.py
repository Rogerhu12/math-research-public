"""Change the complete spherical shapes using nine global distance fields and every registered Gram component."""
import json
import sys
from pathlib import Path

import numpy as np
from numba import njit
from scipy.optimize import linprog
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r940_register_the_entire_changed_spherical_movie_by_smooth_landmark_fields_and_positive_maps_fixing_the_three_true_marks as reg

sel=reg.select
tr=reg.transpose


def parent_sample(world,t,q,w):
    ns,sq=world.norm(t);S=world.old.sample(t,q,w,ns)
    F=sel.mover.WorldFields(S[0],world.z['centers'],float(world.z['width']))
    return sel.peakfit.parallel_layer(S,F,world.coeff(t),sq)


def incoming(world,clock,p,t,delta):
    E=reg.frames(p)
    q,_,D,_=reg.map_jets(world,clock,t,p,E,delta)
    S=parent_sample(world,t,q,np.ones(len(q)))
    return S,tr(S[3])@D


def tangent_after(S,F,coeff,sq):
    y,J,N,den=F.raw(coeff,S[1]);JT=J@S[3]
    g=tr(JT)@JT;W=(N@coeff.T)*F.value;dv=F.delta@S[3]
    H=np.einsum('nk,nki,nkj->nij',W,dv,dv,optimize=True)/F.sigma**4-W.sum(axis=1)[:,None,None]*np.eye(2)/F.sigma**2
    dn=JT@np.linalg.solve(g,S[4]/den[:,None,None]-H)
    v=sq[0]*(JT+sq[1]*dn)
    return tr(v)@v


@njit
def accumulate_tree(prev,ordered,edge):
    result=edge.copy()
    for j in ordered:
        if prev[j]>=0:result[j]+=result[prev[j]]
    return result


class GraphResponse:
    def __init__(self,directions,anchors,basis,query,rate):
        self.dir=directions;tree=cKDTree(directions)
        self.anchors=tree.query(anchors)[1];self.ids=tree.query(basis)[1]
        vals=np.exp(rate*(np.minimum(query@basis.T,1.)-1))
        self.weights=vals/vals.sum(axis=1)[:,None]

    def price(self,X,r):
        net=sel.graph(X,r,1.88);D,P=dijkstra(net,indices=self.anchors,return_predecessors=True)
        if not np.isfinite(D).all():raise ArithmeticError('incomplete intrinsic graph')
        return self.weights@D[:,self.ids].T,D,P

    def derivative(self,X,r,V,dr,D,P):
        result=[]
        for l,prev in zip(D,P):
            ids=np.maximum(prev,0);edges=X-X[ids];d=np.linalg.norm(edges,axis=1)
            u=d/(2*r);u[prev<0]=0.;root=np.sqrt(1-u*u)
            unit=edges/np.maximum(d,1e-12)[:,None]
            dv=np.einsum('ni,nik->nk',unit,V-V[ids],optimize=True)/root[:,None]
            dv+=2*(np.arcsin(u)-u/root)[:,None]*dr[None,:];dv[prev<0]=0.
            ans=accumulate_tree(prev,np.argsort(l),dv)
            result.append(self.weights@ans[self.ids])
        return np.stack(result,axis=1)


def choose_bumps(world,clock,p,q,dir,X,N,graph,data,cfg):
    residual=data[1][0]-data[0][0];order=np.argsort(-abs(residual).ravel())
    centers=[];vectors=[];t0=[];hit=[]
    for k in order:
        i,j=np.unravel_index(k,residual.shape);ang=(p[i],q[i])
        for side in (0,1):
            dist,parents=data[side][1:]
            m=int(cKDTree(dir).query(ang[side])[1]);path=[m]
            while parents[j,m]>=0:
                m=int(parents[j,m]);path.append(m)
            if len(path)<4:continue
            for fraction in (.30,.65,.0):
                site=path[int(fraction*(len(path)-1))];pos=X[side][site]
                if any(side==a and np.linalg.norm(pos-z)<cfg['spacing'] for a,z in zip(t0,centers)):continue
                centers.append(pos);vectors.append(N[side][site]);t0.append(side);hit.append([i,j,side,site,float(residual[i,j])])
                if len(centers)==cfg['fields']:return np.array(centers),np.array(vectors),np.array(t0),hit
    raise ArithmeticError('insufficient distinct distance contacts')


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda name:np.load(next(root.rglob(name)))
    last=get('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')
    mat=get('genuine-positive-registration-of-the-entire-landmark-matched-spherical-movie.npz')
    world=reg.Physical(root,cfg,last);raw=last['graph_directions'];marks=last['marks']
    kernel=reg.Kernel(mat['sites'],marks[1],float(mat['rate']));clock=reg.Clock(marks,kernel);clock.steps=list(mat['controls'])
    p=sel.bank.old.lat.loop.joint.sphere(cfg['work_level'])[0];q=clock(1.,p)
    basis=sel.bank.old.lat.loop.joint.sphere(cfg['field_level'])[0]
    graphs=[GraphResponse(raw,mat['true_landmarks'][i],basis,z,cfg['field_rate']) for i,z in enumerate((p,q))]
    X=[];N=[]
    for i in (0,1):
        S=parent_sample(world,float(i),raw,np.ones(len(raw)));X.append(S[0]);N.append(S[1])
    D0=float(last['initial_diameter']);r0=D0/10;data=[graphs[i].price(X[i],r0) for i in (0,1)]
    centers,dirs,ends,hit=choose_bumps(world,clock,p,q,raw,X,N,graphs,data,cfg)
    print('NINE-FIELD TRUE GEODESIC-TREE CONTACTS',hit,flush=True)
    endpoint_grams=[]
    for i in (0.,1.):
        ss,dd=incoming(world,clock,p,i,cfg['delta']);endpoint_grams.append(tr(dd)@dd)
    reference=(endpoint_grams[0]+endpoint_grams[1])/2
    for tau in cfg['inner_times']:
        ss,dd=incoming(world,clock,p,tau,cfg['delta']);temp=tr(dd)@dd
        ll=np.log(reg.eigen(temp,reference)[0]);selected=[]
        for j in np.argsort(-np.max(abs(ll),axis=1)):
            if any(np.linalg.norm(ss[0][j]-ss[0][m])<cfg['spacing'] for m in selected):continue
            selected.append(j)
            if len(selected)==cfg['inner_fields']:break
        centers=np.vstack([centers,ss[0][selected]]);dirs=np.vstack([dirs,ss[1][selected]])
        ends=np.r_[ends.astype(float),np.full(len(selected),tau)]
    count=len(centers);width=cfg['width']
    kernels=[sel.mover.WorldFields(x,centers,width) for x in X]
    times=np.linspace(0,1,cfg['work_times']);d,w=sel.bank.old.lat.loop.joint.quad(cfg['work_order'])
    def setup(times,p,d,w):
        geometry=[];chart=[]
        for t in times:
            S=parent_sample(world,t,d,w);M=S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2
            geometry.append((S,sel.mover.WorldFields(S[0],centers,width),M))
            old,clock_der=incoming(world,clock,p,t,cfg['delta'])
            chart.append((old,sel.mover.WorldFields(old[0],centers,width),clock_der))
        return geometry,chart
    geo,chart=setup(times,p,d,w)
    wm=mat['witness_weights'];foot=[mat['witness_initial'],mat['witness_terminal']]
    truefoot=[parent_sample(world,float(i),foot[i],np.ones(len(foot[i]))) for i in (0,1)]
    footker=[sel.mover.WorldFields(S[0],centers,width) for S in truefoot]
    def coefficients(t,z):
        m=(ends!=0)&(ends!=1);weights=np.where(ends==0,1-t,t)
        weights[m]=t*(1-t)/(ends[m]*(1-ends[m]))*np.exp(-.5*((t-ends[m])/cfg['inner_width'])**2)
        return dirs*(weights*z)[:,None]
    def local(z,times,geo,chart):
        curv=[];flow=[];gram=[];norm=[]
        for t,(S,F,M),(cp,cf,Dr) in zip(times,geo,chart):
            c=coefficients(t,z);K,Q,sq=sel.peakfit.shape_response(S,F,c,M)
            mat0=tangent_after(cp,cf,c,sq);gram.append(tr(Dr)@mat0@Dr)
            curv.extend(np.max(abs(K),axis=1));flow.extend(Q);norm.append(sq)
        g=(gram[0]+gram[-1])/2
        vv=np.array([np.log(reg.eigen(G,g)[0]) for G in gram])
        return vv,np.array(curv),np.array(flow),norm
    def endpoints(z,norm):
        Y=[];Z=[]
        for i in (0,1):
            c=coefficients(float(i),z);sq=norm[-1 if i else 0]
            Y.append(sel.peakfit.material_price((X[i],N[i]),kernels[i],c,sq)[0])
            Z.append(sel.peakfit.material_price(truefoot[i][:2],footker[i],c,sq)[0])
        a,b=sel.fit.farthest(Y[0]);D=np.linalg.norm(Y[0][a]-Y[0][b])
        amp=sel.fit.procrustes(Z[0],Z[1],wm).min()
        return Y,D,amp
    def all_values(z,tt=times,gg=geo,cc=chart):
        sp,cu,flow,norm=local(z,tt,gg,cc);Y,D,amp=endpoints(z,norm);r=D/10
        dat=[graphs[i].price(Y[i],r) for i in (0,1)]
        return sp,cu*r,flow-r,D,amp,Y,dat,norm
    def summary(cur):
        sp,f,s,D,A,Y,dat,norm=cur
        ds=dat[1][0]-dat[0][0]
        return np.array([-sp.min(),sp.max(),abs(ds).max(),D,A,f.max(),s.min()])
    z=np.zeros(count);cur=all_values(z);records=[];summ=summary(cur)
    print('TRUE INITIAL NINE-DISTANCE AND COMPLETE GRAM PRICES',summ.tolist(),flush=True)
    for it in range(cfg['steps']):
        sp,fc,ss,D,A,Y,data,nrm=cur;ds=data[1][0]-data[0][0];summ=summary(cur)
        ls=np.argsort(sp.ravel())[:cfg['contacts']];us=np.argsort(-sp.ravel())[:cfg['contacts']]
        es=np.argsort(-abs(ds).ravel())[:cfg['contacts']];fs=np.argsort(-fc)[:cfg['focal_contacts']];ssidx=np.argsort(ss)[:12]
        def ot(sp,ds):return np.r_[-sp.ravel()[ls]/summ[0],sp.ravel()[us]/summ[1],
                            ds.ravel()[es]/summ[2],-ds.ravel()[es]/summ[2]]
        val=ot(sp,ds);hard=np.r_[fc[fs],-ss[ssidx],.3*D-A]
        dls=[];dup=[];dh=[];vel=[[],[]];dR=[]
        for j in range(count):
            ze=z.copy();ze[j]+=cfg['diff'];e=cfg['diff']
            s2,f2,q2,n2=local(ze,times,geo,chart);yy,DD,AA=endpoints(ze,n2)
            dls.append(-(s2-sp).ravel()[ls]/(e*summ[0]));dup.append((s2-sp).ravel()[us]/(e*summ[1]))
            dh.append((np.r_[f2[fs]*DD/10,-q2[ssidx]+DD/10,.3*DD-AA]-hard)/e)
            for i in (0,1):vel[i].append((yy[i]-Y[i])/e)
            dR.append((DD-D)/(10*e))
        deriv=[graphs[i].derivative(Y[i],D/10,np.stack(vel[i],axis=2),np.array(dR),*data[i][1:]) for i in (0,1)]
        JD=(deriv[1]-deriv[0]).reshape(-1,count)[es]/summ[2]
        J=np.vstack([np.array(dls).T,np.array(dup).T,JD,-JD])
        # Compare the tree derivative to a new actual graph at one fixed combined physical direction.
        if it==0:
            direction=np.cos(1.3+np.arange(count));delta=3e-5
            ck=all_values(z+delta*direction)
            actual=(ck[6][1][0]-ck[6][0][0]-ds).ravel()[es]/(delta*summ[2])
            print('TRUE TREE DIFFERENTIAL CHECK',float(abs(actual-JD@direction).max()),flush=True)
        cap=max(cfg['focal_ceiling'],summ[5]+1e-5)
        constraints=np.vstack([np.column_stack([J,-np.ones(len(J))]),
                   np.column_stack([np.asarray(dh).T,np.zeros(len(hard))])])
        rhs=np.r_[-val,np.r_[np.full(len(fs),cap),np.full(len(ssidx),-cfg['support_floor']),-cfg['macro_reserve']]-hard]
        sol=linprog(np.r_[np.zeros(count),1],A_ub=constraints,b_ub=rhs,
                    bounds=[(max(-cfg['trust'],-cfg['total']-a),min(cfg['trust'],cfg['total']-a)) for a in z]+[(None,None)],method='highs')
        if not sol.success:break
        best=None
        for scale in (1.,.5,.25,.125):
            zz=z+scale*sol.x[:-1];cc=all_values(zz);obs=summary(cc);score=max(obs[:3]/summ[:3])
            if obs[5]>cap or obs[6]<cfg['support_floor'] or obs[4]-.3*obs[3]<cfg['macro_reserve']:continue
            if score<1-2e-6 and (best is None or score<best[0]):best=score,zz,cc,obs
        if best is None:break
        score,z,cur,obs=best;records.append(obs.tolist())
        print('ACCEPTED WHOLE NINE-DISTANCE AND PHYSICAL WORLD STEP',it,score,obs.tolist(),flush=True)
    pp=sel.bank.old.lat.loop.joint.sphere(cfg['audit_level'])[0];tt=np.linspace(0,1,cfg['audit_times'])
    wd,ww=sel.bank.old.lat.loop.joint.quad(cfg['audit_order']);gg,cc=setup(tt,pp,wd,ww)
    ov=all_values(z,tt,gg,cc);fin=summary(ov)
    fine_signatures=[]
    for i,query in enumerate([pp,clock(1.,pp)]):
        fg=GraphResponse(raw,mat['true_landmarks'][i],basis,query,cfg['field_rate'])
        fine_signatures.append(fg.weights@ov[6][i][1][:,fg.ids].T)
    fin[2]=np.max(abs(fine_signatures[1]-fine_signatures[0]))
    print('INDEPENDENT SHAPE AND REGISTERED GRAM',fin.tolist(),'relative spectrum',[np.exp(-fin[0]),np.exp(fin[1])],flush=True)
    np.savez_compressed(out/'whole-nine-true-distance-tree-and-physical-gram-correction-of-the-fifth-spherical-layer.npz',
          coeff=z,centers=centers,directions=dirs,time_ends=ends,width=width,history=records,final=fin,
          normalizations=ov[-1],time=tt,angular_fields=fine_signatures,true_landmarks=mat['true_landmarks'],
          witness_initial=foot[0],witness_terminal=foot[1],witness_weights=wm)
if __name__=='__main__':main()
