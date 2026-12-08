"""Construct true interior points of the closing from the variance of two true core sites."""
from math import isqrt
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
import baseline as old, verify as rays
R=old.R;L=old.L
def cu(a):
    n=int(a@a);r=isqrt(n);return r+(r*r<n)
def inside(x,p,q,ep,eq,j):
    d=4*x-j*p-(4-j)*q
    upper=(cu(d)+j*ep+(4-j)*eq+4*R)**2+j*(4-j)*(cu(p-q)+ep+eq)**2
    return (4*L)**2-upper
def main():
    out=Path('result');out.mkdir(exist_ok=True);c,gg=old.setup();g=rays.Cones(gg)
    a=np.vstack([p for p,t,r in c.bank]);er=np.concatenate([np.full(len(p),L-r,dtype=int) for p,t,r in c.bank]);tr=cKDTree(a)
    raw=np.vstack([np.fromfile(f,'<i4').reshape(-1,11) for f in sorted(Path('intake').glob('actual-boundary-*.bin'))])
    assert len(raw)==54660
    _,ix=np.unique(raw[:,:3]//650,axis=0,return_index=True);ys=raw[ix,:3]
    basis=old.normals(9);sites=0;maxex=-1e20;best_known=None;records=[]
    original_fillet=(np.array([.036198246,.045029509,.49])*1e5-old.M/100).reshape(3)
    ia=tr.query(original_fillet)[1]
    for y in ys:
        d0,im=tr.query(y)
        ids=np.asarray(tr.query_ball_point(y,d0+1550),int)
        rel=a[ids]-y;which=[int(im),int(ia)];which.extend(ids[np.argmax(rel@basis.T,axis=0)].tolist())
        which=np.unique(which)
        pairs=np.asarray(list(combinations(which,2)),int)
        if not len(pairs):continue
        i,k=pairs.T;uu=np.linalg.norm(a[i]-a[k],axis=1)
        use=(uu>21600)&(np.linalg.norm(a[i]-y,axis=1)<L+2600)&(np.linalg.norm(a[k]-y,axis=1)<L+2600)
        i,k,uu=i[use],k[use],uu[use]
        if not len(i):continue
        for j in [1,2,3]:
            coeff=j/4.;m=coeff*a[i]+(1-coeff)*a[k]
            limit=np.sqrt(np.maximum(0.,L*L-coeff*(1-coeff)*(uu+er[i]+er[k]+1)**2))-R-coeff*er[i]-(1-coeff)*er[k]-4
            u=rays.dirs(y-m);v=(a[i]-a[k]).astype(float);v=rays.dirs(v-u*np.einsum('ij,ij->i',u,v)[:,None]);w=np.cross(u,v)
            for angle,direction in [(0,u),(.035,v),(-.035,v),(.05,w),(-.05,w)]:
                chosen=u if not angle else rays.dirs(u+angle*direction)
                x=np.rint(m+limit[:,None]*chosen).astype('int64');d,ni=tr.query(x)
                ex=d-er[ni]-49000
                sites+=len(x);highest=int(np.argmax(ex))
                if ex[highest]>maxex:
                    l=highest;maxex=float(ex[l]);best_known=[x[l].tolist(),int(i[l]),int(k[l]),j]
                select=np.flatnonzero((d+er[ni]>=49000)&(limit>0))
                for l in select:
                    records.append([*x[l],i[l],k[l],j,int(np.floor(ex[l]))])
    print('real_pair_variance_geometry','level_origins',len(ys),'physical_centers',sites,'outside_any_single_registered_ball',len(records),'largest_single_ball_slack',maxex,flush=True)
    if not records:
        (out/'pair-variance-and-opening.json').write_text(json.dumps({'total':sites,'outside_original_balls':0,'max_sampled_single_ball_slack':maxex,'sample':best_known})+'\n');return
    rec=np.array(records,dtype='int64');del records
    rec=rec[np.argsort(rec[:,-1])[::-1]];_,idx=np.unique(rec[:,:3]//270,axis=0,return_index=True);rec=rec[idx]
    # Every retained row must pass its exact full-ball proof with zero fitting tolerance.
    certs=np.array([inside(x[:3],a[x[3]],a[x[4]],er[x[3]],er[x[4]],int(x[5])) for x in rec]);rec=rec[certs>0]
    if not len(rec):raise RuntimeError('no transferable center')
    def cutscore(batch,ds):
        x=batch[:,:3];p=a[batch[:,3]];q=a[batch[:,4]]
        _,idx=tr.query(x,k=2);u=np.stack([rays.dirs(p-x),rays.dirs(q-x),rays.dirs(a[idx[:,0]]-x),rays.dirs(a[idx[:,1]]-x)],axis=1)
        u=np.concatenate([u,np.broadcast_to(ds,(len(x),len(ds),3))],axis=1)
        return np.max(g.deficit(x[:,None,:]+R*u),axis=1)
    rng=np.random.default_rng(804)
    if len(rec)>34000:
        rec=rec[rng.choice(len(rec),34000,False)]
    rank=np.concatenate([cutscore(b,old.normals(18)) for b in np.array_split(rec,max(1,(len(rec)+149)//150))])
    rec=rec[np.argsort(rank)[:200]]
    rank=np.concatenate([cutscore(b,old.normals(288)) for b in np.array_split(rec,5)])
    rec=rec[np.argsort(rank)];selected=[]
    for row in rec:
        if all(np.linalg.norm(row[:3]-z[:3])>450 for z in selected):selected.append(row)
        if len(selected)>=10:break
    aud=[]
    for row in selected:
        x,i,k,j=row[:3],row[3],row[4],int(row[5]);j4=j/4;m=j4*a[i]+(1-j4)*a[k]
        limit=np.sqrt(L*L-j4*(1-j4)*(cu(a[i]-a[k])+er[i]+er[k])**2)-R-j4*er[i]-(1-j4)*er[k]-4
        u=rays.dirs(x-m);e=rays.dirs(np.cross(u,[0,0,1]) if abs(u[2])<.8 else np.cross(u,[1,0,0]));f=np.cross(u,e)
        direction=lambda b: np.rint(m+limit*rays.dirs(u+b[0]*e+b[1]*f)).astype('int64')
        def peak(x,n):
            ds=old.normals(n);v=g.deficit(x+R*ds);order=np.argsort(v)[::-1];picked=[]
            for l in order:
                if all(np.dot(t,ds[l])<.996 for t in picked):picked.append(ds[l])
                if len(picked)>=5:break
            high=[];ang=[]
            for b in picked:
                h=rays.dirs(np.cross(b,[0,0,1]) if abs(b[2])<.8 else np.cross(b,[1,0,0]));hh=np.cross(b,h)
                unit=lambda w:rays.dirs(b+w[0]*h+w[1]*hh)
                obj=lambda w:-g.deficit((x+R*unit(w))[None,:])[0]
                sol=minimize(obj,[0.,0.],method='Nelder-Mead',options={'initial_simplex':np.array([[0,0],[.014,0],[0,.014]]),'maxiter':43,'xatol':3e-5})
                high.append(-float(sol.fun));ang.append(unit(sol.x))
            return max(high),np.array(ang)
        sign=np.zeros(2);ds=old.normals(96)
        for it in range(3):
            _,nxt=peak(direction(sign),620);ds=np.vstack([ds,nxt,rays.dirs(a[tr.query(direction(sign),k=4)[1]]-direction(sign))])
            def cost(w):
                xx=direction(w);return float(np.max(g.deficit(xx+R*ds)))
            sol=minimize(cost,sign,method='Nelder-Mead',options={'initial_simplex':np.vstack([sign,sign+np.eye(2)*.01]),'maxiter':48,'xatol':1e-5})
            sign=sol.x
        x=direction(sign);val,directions=peak(x,4100);margin=inside(x,a[i],a[k],int(er[i]),int(er[k]),j)
        if margin<=0:raise RuntimeError('lost true whole core-ball certificate')
        record={'x':x.tolist(),'source_centers':[a[i].tolist(),a[k].tolist()],'source_errors':[int(er[i]),int(er[k])],'weight_quarters':j,'strict_squared_core_margin_at_scale_4Q':int(margin),'outer_cap_finite_direction_deficit':val,'terminal_directions':directions.tolist()}
        if val<0:record['full_integer_Gamma_cover']=old.covers(x,g,hmin=32)
        aud.append(record);print('physical_certified_closing_point',x.tolist(),'inner_margin',margin,'outer_search_max',val,'integer_obstruction',record.get('full_integer_Gamma_cover',[False])[0],flush=True)
        if record.get('full_integer_Gamma_cover',[False])[0]:break
    (out/'pair-variance-and-opening.json').write_text(json.dumps({'level_boxes':len(ys),'total':sites,'audits':aud},indent=1)+'\n')
if __name__=='__main__':main()
