"""Trace short marked chords as paths and compare against a shared radial distance on the fixed material."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


def radial_primitive(R,ref,n):
    y=np.linspace(0.,1.,n)
    def speed(u):
        G=R.frozen(u,ref)
        return np.sqrt(G[:,0,0]-G[:,0,1]**2/G[:,1,1])
    m=np.concatenate([speed(y[j:j+16]) for j in range(0,len(y),16)])
    a=cumulative_simpson(m,x=y,initial=0)
    coarse=cumulative_simpson(m[::2],x=y[::2],initial=0)
    return PchipInterpolator(y,a),dict(radial=y.tolist(),primitive=a.tolist(),coarse_difference=float(np.max(abs(a[::2]-coarse))),
                                        directed=False)


def graph_grid(g,primitive,config):
    # Include the two actual material poles and dense samples from all four pieces.
    ids=[np.flatnonzero((g.kind=='disk')&(g.x==0))[0],
         np.flatnonzero((g.kind=='base')&(g.x==0)&(g.a==0))[0]]
    for kind,count in zip(('disk','bridge','shell','base'),config['graph_counts']):
        jj=np.flatnonzero(g.kind==kind)
        ids.extend(jj[np.linspace(0,len(jj)-1,min(count,len(jj)),dtype=int)])
    ids=np.asarray(list(dict.fromkeys(ids)),int)
    s=np.empty(len(ids))
    for name in ('disk','bridge','shell','base'):
        ix=np.flatnonzero(g.kind[ids]==name);x=g.x[ids[ix]];p=g.a[ids[ix]]
        if name=='disk':s[ix]=x
        if name=='bridge':s[ix]=g.R.a+primitive(x)
        if name=='shell':s[ix]=g.R.a+primitive(1.)+g.R.cfg['side_arclength']*x
        if name=='base':s[ix]=g.R.a+primitive(1.)+g.R.cfg['side_arclength']+g.R.b-np.hypot(x,p)
    anchors=[0,1]
    for frac in [.17,.34,.52,.68,.83]:
        idx=np.argsort(abs(s-frac*s[1]))[:8]
        anchors.extend([idx[0],idx[-1]])
    return ids,s,np.asarray(list(dict.fromkeys(anchors)),int)


def path_observation(g,q,D,grid,phases,cfg,der):
    ids,s,anchors=grid;tau=.1*D;factor=np.sqrt(1-cfg['desired_eta']);results=[]
    for beta in phases:
        X=g.evaluate(q,beta,ids)[:,0]
        pairs=cKDTree(X).query_pairs(2*tau*cfg['graph_edge_fraction'],output_type='ndarray')
        if len(pairs)==0:continue
        i,j=pairs.T;chord=np.linalg.norm(X[i]-X[j],axis=1)
        keep=chord>1e-12
        i,j,chord=i[keep],j[keep],chord[keep]
        U=2*tau*np.arcsin(chord/(2*tau))
        edges=coo_matrix((np.r_[U,U],(np.r_[i,j],np.r_[j,i])),shape=(len(ids),len(ids))).tocsr()
        ds,pred=dijkstra(edges,indices=anchors,directed=False,return_predecessors=True)
        debt=(factor*abs(s[anchors,None]-s[None,:])-ds)/tau
        debt[~np.isfinite(debt)]=-np.inf
        debt[np.arange(len(anchors)),anchors]=-np.inf
        for f in np.argsort(debt.ravel())[-cfg['graph_rows']:]:
            a,j=np.unravel_index(f,debt.shape)
            if not np.isfinite(debt[a,j]):continue
            path=[j]
            while path[-1]!=anchors[a]:
                prev=int(pred[a,path[-1]])
                if prev<0 or len(path)>len(ids):raise ValueError('invalid path predecessor')
                path.append(prev)
            nodes=ids[path]
            results.append((float(debt[a,j]),float(beta),nodes,float(ds[a,j]),
                            float(abs(s[anchors[a]]-s[j]))))
    rows=[];doc=[]
    if der and results:
        X=g.evaluate(q)[:,0];ds,i,j=farthest(X);_,j0=g.evaluate(q,ids=[i,j],der=True)
        dt=.1*((X[i]-X[j])@(j0[0,0]-j0[1,0]))/np.sqrt(ds)
    for debit,beta,nodes,budget,radial in sorted(results,key=lambda r:r[0],reverse=True)[:cfg['graph_rows']]:
        Y=g.evaluate(q,beta,nodes,der)
        if der:Y,J=Y
        delta=np.diff(Y[:,0],axis=0);l=np.linalg.norm(delta,axis=1);z=l/(2*tau)
        if der:
            dl=np.einsum('nd,ndk->nk',delta/l[:,None],np.diff(J[:,0],axis=0))
            gU=np.sum(dl/np.sqrt(1-z*z)[:,None],axis=0)+float(np.sum(2*(np.arcsin(z)-z/np.sqrt(1-z*z))))*dt
            rows.append(('path',debit,(-gU-debit*dt)/tau))
        doc.append(dict(debit=debit,beta=beta,material=[g.location(i) for i in nodes],chords=l.tolist(),
                        intrinsic_upper_if_reach=budget,radial_difference_quadrature=radial))
    return dict(peak=max((r['debit'] for r in doc),default=0.),paths=doc,directed_integral=False),rows
