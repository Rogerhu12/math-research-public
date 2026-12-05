"""Working-row exchange for the whole moving annulus; the physical and material coordinates have separate variations."""
import numpy as np
from scipy.optimize import linprog
import r939_change_the_five_physical_transverse_speeds_and_two_positive_labels_while_protecting_the_waist_to_whole_cap_distances as core
geo=core.geom


def diagonalize(W,dirs):
    V=np.moveaxis(W[1:3],0,-1);G=V.transpose(0,2,1)@V
    T,U=W[1:3];C=np.sum(T*U,axis=1);P2=np.sum(U*U,axis=1);a=C/P2
    E=T-a[:,None]*U;v2=np.sum(E*E,axis=1);p=np.sqrt(P2);v=np.sqrt(v2)
    diag=np.stack([np.log(p),np.log(v),a*p/v],axis=0)
    if dirs is None:return G,diag,None,None
    dT,dU=dirs.transpose(1,0,2,3)
    inner=lambda b,z:np.einsum('ni,kni->kn',b,z)
    dp=inner(U,dU)/P2;dv=inner(E,dT-a[None,:,None]*dU)/v2
    da=(inner(U,dT)+inner(T,dU))/P2-2*a*dp
    drawn=[dp,dv,(da+a*(dp-dv))*(p/v)]
    dV=dirs.transpose(0,2,3,1);H=dV.transpose(0,1,3,2)@V+V.transpose(0,2,1)@dV
    return G,diag,H,np.stack(drawn,axis=0)


def select(signals,grad,nkeep,cut=0.):
    risk=signals-cut
    chosen=np.argsort(risk)[-nkeep:][::-1]
    return [(float(risk[i]),grad[i]) for i in chosen]


class Problem:
    def __init__(self,models,hard,times,chart_s,chart_u,route_s,route_u,r,o):
        self.models=models;self.hard=hard;self.times=times;self.sd=chart_s;self.ud=chart_u
        self.sr=route_s;self.ur=route_u;self.r=r;self.o=o
        self.T=np.stack([core.bernstein(t) for t in times]);self.k=models[0].size
    def rows(self,C,linear):
        T=self.T;K=self.k;sf=self.sd.ravel();uf=self.ud.ravel();sr=self.sr.ravel();ur=self.ur.ravel()
        forms=[];stats=[];mean_der=[];schur_der=[];hp=[];paths=[];ks=[];bs=[]
        blocks=[[],[],[],[],[]];nc=len(C);zc=np.zeros(nc);o=self.o
        for j,(model,h) in enumerate(zip(self.models,self.hard)):
            c=T[j]@C.reshape(4,K)
            if linear:
                W,dirs=model.field(sf,uf,c,True);G,F,H,D=diagonalize(W,dirs)
                mean_der.append(H);schur_der.append(D)
                raw,P=model.physical(sf,uf,c,True)
                k,dk,dn=geo.curvature_rows(raw,P)
                local=model.nf*2;kmax=abs(k).max();ks.append(float(kmax))
                gi=dk.transpose(2,1,0)*np.sign(k)[:,:,None]*self.r
                vals=self.r*abs(k)-1
                for z,d in select(vals.ravel(),gi.reshape(-1,local),o['rows']):
                    blocks[2].append((z,core.scatter(np.pad(d,(0,K-local)),T[j])))
                balls=geo.ball_rows(raw,P,h,self.r,o['rows'])
                bs.append(max([0.]+[a-1 for a,_ in balls]))
                for a,grad in balls:blocks[3].append((a-1,core.scatter(np.pad(grad,(0,K-local)),T[j])))
                Y,cols=model.physical(sr,ur,c,True)
                route=core.distance_paths(Y.reshape((6,)+self.sr.shape+(3,)),cols,o['short_reach'])
            else:
                W=model.field(sf,uf,c);G,F,_,_=diagonalize(W,None)
                raw=model.physical(sf,uf,c)
                k=geo.geometry(raw)[3];ks.append(float(abs(k).max()))
                # Penetration is measured again in physical length units for selection.
                balls=small_balls(raw,h,self.r)
                bs.append(max(balls)/self.r)
                Y=model.physical(sr,ur,c)
                route=core.distance_paths(Y.reshape((6,)+self.sr.shape+(3,)),None,o['short_reach'])
            hp.append(model.bounds(c));forms.append(G);stats.append(F);paths.append(route)
        G=np.mean(forms,axis=0);U=np.linalg.inv(np.linalg.cholesky(G))
        eig=[];loc=[]
        for j,H in enumerate(forms):
            vv,R=np.linalg.eigh(U@H@U.transpose(0,2,1));ray=U.transpose(0,2,1)@R;eig.append(vv)
            if not linear:continue
            v=np.abs(np.log(np.maximum(vv,1e-14)))/2
            for pos in np.argsort(v.ravel())[-o['rows']*2:]:
                station,branch=np.unravel_index(pos,v.shape);r=ray[station,:,branch];lam=vv[station,branch]
                row=np.zeros_like(C)
                for l,Z in enumerate(mean_der):
                    z=np.einsum('i,kij,j->k',r,Z[:,station],r)*((1/lam if l==j else 0.)-1/len(forms))
                    row+=core.scatter(z,T[l])
                blocks[0].append((v[station,branch],.5*np.sign(lam-1)*row))
        stats=np.stack(stats);spread=stats.max(axis=0)-stats.min(axis=0)
        if linear:
            for slot in range(3):
                for i in np.argsort(spread[slot])[-o['rows']:]:
                    top=np.argmax(stats[:,slot,i]);bot=np.argmin(stats[:,slot,i])
                    row=core.scatter(schur_der[top][slot,:,i],T[top])-core.scatter(schur_der[bot][slot,:,i],T[bot])
                    blocks[1].append((float(spread[slot,i]),row))
        target=np.max(np.stack([v[1] for v in paths]),axis=0)
        plain=np.max(np.stack([v[2] for v in paths]),axis=0)
        short=np.stack([target-v[0] for v in paths]);plainshort=np.stack([plain-v[0] for v in paths])
        # A working endpoint-direction lower estimate uses sampled upper bearings; no directed exclusion is inferred here.
        if linear:
            for j,route in enumerate(paths):
                for i in np.argsort(short[j])[-o['chain_rows']:]:
                    blocks[4].append((float(short[j,i]),core.scatter(np.pad(-route[3][i],(0,K-2*self.models[j].nf)),T[j])))
        ee=np.stack(eig)
        report=dict(metric_peak=float(abs(ee-1).max()),log_peak=float(abs(np.log(ee)).max()/2),
                    curvature=ks,ball=bs,spread=spread.max(axis=1).tolist(),
                    chart_guards=hp,each_path_upper_minimum=[float(q[0].min()) for q in paths],
                    each_directional_lower_maximum=[float(q[1].max()) for q in paths],
                    true_rim_grid_gap=float(short.max()),euclidean_only_rim_grid_gap=float(plainshort.max()))
        return report,blocks


def small_balls(W,h,r):
    from r939_fit_one_complete_curved_annulus_to_each_genuinely_moving_ruled_polar_disk_and_measure_the_same_material_metric_and_all_ordered_balls import small_balls as physical
    return physical(W,h,r)


def direction(C,groups,weights,step):
    n=len(C);ng=len(groups);A=[];bounds=[]
    for j,group in enumerate(groups):
        for val,grad in group:
            a=np.zeros(n+ng);a[:n]=grad;a[n+j]=-1;A.append(a);bounds.append(-val)
    sol=linprog(np.r_[np.zeros(n),weights],A_ub=A,b_ub=bounds,
            bounds=[(max(-step,-.20-c),min(step,.20-c)) for c in C]+[(0,None)]*ng,method='highs')
    return (sol.x[:n] if sol.success else None),dict(status=sol.message,rows=[len(x) for x in groups],
                predicted=sol.x[n:].tolist() if sol.success else [])


def score(d,r,weight):
    v=[d['log_peak'],max(d['spread']),max(0.,r*max(d['curvature'])-1),
       max(0.,max(d['ball'])),max(0.,d['true_rim_grid_gap'])]
    return float(np.asarray(v)@weight)
