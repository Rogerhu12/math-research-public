"""Retriangulate the identical high cap material nodes on two saved physical states and evaluate both Green data."""
import json
import sys
from pathlib import Path

import numpy as np

from all_soft_release import H
from true_two_ends import solve
from cubic_projected_rolling import annular_levels
from green_level_contrast import price
from signed_support_pressure import physical_coarea_adjoint


def det(a,b):
    return a[:,0]*b[:,1]-a[:,1]*b[:,0]


def entries(P,x,y,a,b):
    pa,pb,px,py = P[a],P[b],P[x],P[y]
    ea,fa = px-pa,py-pa
    eb,fb = px-pb,py-pb
    da,db = det(ea,fa),det(eb,fb)
    dx = det(px-pa,pb-pa)
    dy = det(py-pb,pa-pb)
    # Face order (x,y,a), (y,x,b) is inherited; the proposed order is
    # (a,x,b), (b,y,a). Both states must see the same locally simple quadrilateral.
    orient = np.sign(da)
    inside = (db*orient<0) & (dx*orient>1e-18) & (dy*orient>1e-18) & (abs(da)>1e-18) & (abs(db)>1e-18)
    cot = (np.sum(ea*fa,axis=1)/np.maximum(abs(da),1e-280)+
           np.sum(eb*fb,axis=1)/np.maximum(abs(db),1e-280))
    return inside,cot


def vertical_cosine(V,F):
    cross = np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    return cross[:,1]/np.maximum(np.linalg.norm(cross,axis=1),1e-280)


def canonical_edges(F,n):
    x=F.ravel()
    y=np.roll(F,-1,axis=1).ravel()
    return np.minimum(x,y)*np.int64(n)+np.maximum(x,y)


def choose_cap(states,F):
    allowed=np.ones(len(F),dtype=bool)
    for z in states:
        V=z['V']
        threshold=H+float(z['L'])+.94+.03-.17
        vert=vertical_cosine(V,F)
        high=np.min(V[F,1],axis=1)>threshold
        axis=np.sign(np.median(vert[high]))
        allowed &= high & (axis*vert>.65)
    ids=np.flatnonzero(allowed)
    if len(ids)<100:
        raise ArithmeticError('empty physical high cap')
    return ids


def quality(V,F):
    edges=V[np.roll(F,-1,axis=1)]-V[F]
    L=np.linalg.norm(edges,axis=2)
    area2=np.linalg.norm(np.cross(edges[:,0],-edges[:,2]),axis=1)
    qa=2*np.sqrt(3)*area2/np.sum(L**2,axis=1)
    return dict(minimum=float(np.min(qa)),p001=float(np.quantile(qa,.001)),
                below_one_percent=int(np.sum(qa<.01)),below_ten_percent=int(np.sum(qa<.1)))


def flip_graph(states,F,selected):
    ref=F.copy()
    n=len(states[0]['V'])
    charts=[z['V'][:,[0,2]] for z in states]
    initial_edges=np.sort(canonical_edges(F[selected],n))
    def boundaries(edges):
        keys,counts=np.unique(edges,return_counts=True)
        if np.any(counts>2):raise ArithmeticError('nonmanifold selected edge')
        return keys[counts==1]
    bd=boundaries(initial_edges)
    rounds=[]
    for it in range(180):
        T=F[selected]
        e=canonical_edges(T,n)
        order=np.argsort(e,kind='stable')
        eq=np.flatnonzero(e[order[:-1]]==e[order[1:]])
        p1,p2=order[eq],order[eq+1]
        i,j=p1//3,p2//3
        k,l=p1%3,p2%3
        x,y=T[i,k],T[i,(k+1)%3]
        a,b=T[i,(k+2)%3],T[j,(l+2)%3]
        ok=(T[j,l]==y)&(T[j,(l+1)%3]==x)&(a!=b)
        value=np.full(len(i),np.inf)
        for P in charts:
            legal,cot=entries(P,x,y,a,b)
            ok &= legal
            value=np.minimum(value,-cot)
        ids=np.flatnonzero(ok&(value>1e-7))
        if not len(ids):break
        i,j,x,y,a,b,value=(v[ids] for v in (i,j,x,y,a,b,value))
        f1,f2=np.stack((a,x,b),axis=1),np.stack((b,y,a),axis=1)
        edge_count=len(i)
        valid=np.ones(edge_count,dtype=bool)
        for z in states:
            V=z['V'];old=vertical_cosine(V,T[i])
            valid &= (np.sign(old)*vertical_cosine(V,f1)>.45)&(np.sign(old)*vertical_cosine(V,f2)>.45)
        if not valid.any():break
        i,j,f1,f2,value=(v[valid] for v in (i,j,f1,f2,value))
        # Select pairs with no common face. Exact ordered keys disambiguate ties.
        ranked=np.argsort(-value,kind='stable')
        used=np.zeros(len(T),dtype=bool);keep=[]
        for bindex in ranked:
            f,g=i[bindex],j[bindex]
            if not used[f] and not used[g]:
                used[f]=True;used[g]=True;keep.append(bindex)
        bindex=np.asarray(keep,dtype=int)
        F[selected[i[bindex]]]=f1[bindex]
        F[selected[j[bindex]]]=f2[bindex]
        rounds.append(len(keep))
    if not np.array_equal(boundaries(np.sort(canonical_edges(F[selected],n))),bd):
        raise ArithmeticError('changed a boundary or lost the cap manifold')
    if len(np.unique(F))!=len(np.unique(ref)):
        raise ArithmeticError('original material sites not retained')
    if len(rounds)==180:print('LIMITED_EDGE_FLIP_PASSES',len(rounds),flush=True)
    return rounds,len(bd)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for j in range(2):
        states=[]
        for item in cfg['registrations']:
            matches=list((root/str(item['artifact_id'])).rglob(item['member'].format(grid=j)))
            if len(matches)!=1:raise FileNotFoundError((item,matches))
            with np.load(matches[0]) as a:
                z={k:a[k] for k in ('V','F','s','L','strip_shape','side_shape','cap_shape','T','I')}
                if item['label']=='step-three':z['W6']=a['W6']
            states.append(z)
        initial,final=states
        if not np.array_equal(initial['F'],final['F']) or not np.array_equal(initial['s'],final['s']):
            raise ArithmeticError('two registered material triangulations disagree')
        old=initial['F']
        selected=choose_cap(states,old)
        F=old.copy()
        before=[quality(z['V'],old[selected]) for z in states]
        rounds,boundary=flip_graph(states,F,selected)
        after=[quality(z['V'],F[selected]) for z in states]
        print('SHARED_PHYSICAL_GRAPH_RETRIANGULATION',j,json.dumps(dict(selected=len(selected),
              old_new_different_faces=int(np.any(old!=F,axis=1).sum()),flips_each_pass=rounds,
              protected_boundary_edges=boundary,before=before,after=after)),flush=True)
        np.savez_compressed(out/f'exact-retained-material-cap-connectivity-{j}.npz',
                            selected=selected,F=F,boundary_count=boundary,flip_counts=rounds)
        if not rounds:raise ArithmeticError('no legal physical flip')
        for z,desc,q in zip(states,cfg['registrations'],after):
            s=z['s'];n=len(s);period=(s[1]-s[0])*n;hh=2*np.pi*H/period
            T,info,u,adj,G=solve(z['V'],F,n,hh)
            levels,left,right,data=annular_levels(z['V'],F,u)
            I=data['exact_PL_positive_price'];oldT=float(z['T']);oldI=float(z['I'])
            z.update(F=F,T=T,I=I,u=u,adj=adj,G=G,levels=levels,left=left,right=right)
            label=desc['label']+'-'+str(j)
            rep,_=price(z,label)
            if desc['label']=='step-three':
                GI,_,_,gi_report=physical_coarea_adjoint(z['V'],F,u,levels,left,right,n,I,hh)
                z['GI']=GI
                np.savez_compressed(out/f'reconnected-three-step-registered-whole-physical-annulus-{j}.npz',**z)
            else:
                np.savez_compressed(out/f'reconnected-parent-registered-green-field-{j}.npz',
                                    u=u,adj=adj,G=G,T=T,I=I,levels=levels,left=left,right=right)
            rep.update(original_trace=oldT,original_coarea=oldI,selected_quality=q)
            (out/(label+'-corrected-physical-triangulation.json')).write_text(json.dumps(rep,indent=2)+'\n')
            print('ACTUAL_GREEN_PRICES_AND_LEVEL_CONTRAST_AFTER_CAP_EDGE_FLIPS',j,json.dumps(rep),flush=True)


if __name__=='__main__':
    main()
