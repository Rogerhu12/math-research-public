"""Eliminate the real vertical length to close area and squared curvature at every time."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import entire
import matches
import move


def augmented_routes(prior, points):
    f = np.load(next(prior.rglob('actual-graph-and-rigid-exterior-upper-balls.npz')))
    X, edges, w = f['X'], f['graph_edges'], f['integer_weights']
    tree = cKDTree(X)
    ids = []; extra = []
    for j, p in enumerate(points):
        neighbors = np.asarray(tree.query_ball_point(p, 1.5), dtype=int)
        if not len(neighbors):
            raise ValueError('lost original witness attachment')
        ds = np.linalg.norm(p-X[neighbors], axis=1) + 6.e-6
        g = np.full(len(neighbors), len(X)+j)
        ids.extend(zip(neighbors, g))
        extra.extend(np.ceil((2**30)*2*np.arcsin(ds/2)).astype(np.int64))
    e = np.vstack((edges, ids))
    weights = np.r_[w, extra].astype(np.int64)
    ii, jj = e.T
    n = len(X) + len(points)
    graph = coo_matrix((np.r_[weights, weights], (np.r_[ii, jj], np.r_[jj, ii])),
                       shape=(n,n)).tocsr()
    hard = np.arange(len(X), n)
    dist, pred = dijkstra(graph, indices=hard, return_predecessors=True)
    if not np.isfinite(dist[:,hard]).all():
        raise ValueError('unconnected hard path')
    return dist[:,hard]/2**30, pred, hard


class MovingLength:
    def __init__(self, N, H, K, w, group, o, b):
        self.N, self.H, self.K, self.w = N, H, K, w
        self.group=group; self.o=o; self.b=b
        self.A = sum(w); self.C = w@(K*K)
        self.pos = w@np.maximum(K,0.)
        self.C3 = w@(K**3); self.C4=w@(K**4)
        self.P, self.normals = matches.marked(o, b, 0.)
        self.upper = np.array(b['labels']+b['diameter_pair'])//144>=53
        if abs(w@K-4*np.pi)>2.e-5:
            raise ValueError('signed curvature integral of recovered native shape')
        self.u=(np.arange(128)+.271)*2*np.pi/128

    def quantities(self, n, d, mu):
        z2=np.clip((self.N@n)**2,0.,1.)
        q=np.sqrt(mu**2*(1-z2)+z2)
        J=1+d*self.H+d*d*self.K
        if J.min()<=0:
            raise ValueError('parallel Jacobian changed sign')
        raw=self.w@(q*J-1)
        k2=self.K**2
        ratio=1+self.w@(k2*(mu**4/(q**7*J)-1))/self.C
        l=np.sqrt(ratio)
        zn=(n[0]*np.cos(self.u)+n[1]*np.sin(self.u))**2
        cylinder=2*np.pi*(self.o.a+d)*np.sqrt(mu**2*(1-zn)+zn).mean()
        cut=(raw+self.A*(ratio-1)/ratio)/cylinder
        reach=l*(1-abs(d))*min(1.,mu)**2/max(1.,mu)
        return cut,l,reach

    def intrinsic_read(self,n,d,mu,l):
        z2=np.clip((self.N@n)**2,0.,1.);q=np.sqrt(mu**2*(1-z2)+z2)
        J=1+d*self.H+d*d*self.K; newK=self.K*mu**2/(J*q**4*l*l)
        density=self.w*q*J*l*l
        return dict(positive_curvature_change=float(density@np.maximum(newK,0.)-self.pos),
                    signed_third_relative_change=float((density@(newK**3))/self.C3-1.),
                    fourth_relative_change=float((density@(newK**4))/self.C4-1.),
                    squared_relative_change=float((density@(newK**2))/self.C-1.))

    def markers(self,n,d,mu,theta,cut,l):
        P=self.P.copy();N=self.normals.copy()
        P[self.upper]=move.rotate(P[self.upper],-theta)-cut*entire.EZ
        N[self.upper]=move.rotate(N[self.upper],-theta)
        n=move.rotate(n,-theta)
        B=P+d*N;Y=l*(B+(mu-1)*(B@n)[:,None]*n)
        newN=N+(1/mu-1)*(N@n)[:,None]*n
        newN/=np.linalg.norm(newN,axis=1)[:,None]
        return Y,newN


def tests(f,n,d,mu,yaw,U,cut,l,R):
    Y,N=f.markers(n,d,mu,yaw,cut,l)
    dm,de=matches.witness(f.b,Y)
    i,j=np.triu_indices(len(Y),1)
    D=Y[j]-Y[i];ds=np.linalg.norm(D,axis=1);unit=D/ds[:,None]
    r=.984
    ups=U[i,j]*np.sqrt((1+1.e-6)/(1-1.e-6))
    loss=0.
    for nz in (N[i],N[j]):
        a=np.arcsin(np.minimum(1.,abs((unit*nz).sum(1))))
        c=np.minimum(a,ups/(2*r));loss+=r*(c-np.sin(a)+np.sin(a-c))
    where=np.argmax(ds+loss-ups)
    return dict(axis=n.tolist(),offset=d,mu=mu,yaw=yaw,shortening=cut,scale=l,
        reach=R,marked_room=dm,unmarked_room=de,path_room=float((ups-ds-loss).min()),
        worst_pair=[int(i[where]),int(j[where])],markers=Y.tolist())


def score(x):
    return min(x['reach']-.985384, x['marked_room'], x['unmarked_room'], x['path_room'],
               1.175-x['shortening'])


def main(cfg,base,graph,budget,out):
    out.mkdir(parents=True,exist_ok=True)
    o=entire.Body(cfg['body'])
    b=next(x for x in json.loads(next(budget.rglob('three-rigid-invariant-spatial-motion-budgets.json')).read_text())
           if x['case']==cfg['case'])
    a=np.load(next(base.rglob('initial-and-terminal-invariant-quadrature.npz')))
    N=a['normal'].copy();H=a['trace'];K=a['K'];w=a['weight'].copy();g=a['patch']
    # Return exactly the old terminal quadrature labels to the initial body.
    N[(g>=4)&(g<=6)]=move.rotate(N[(g>=4)&(g<=6)],2.38)
    w[g==3]*=cfg['body']['vertical']/(cfg['body']['vertical']-.96)
    old=MovingLength(N,H,K,w,g,o,b)
    U,pred,hard=augmented_routes(graph,old.P)
    np.savez_compressed(out/'reused-graph-with-five-exact-witness-attachments.npz',
        upper=U,predecessors=pred,indices=hard,markers=old.P)
    axes=[*np.eye(3)]
    for el in cfg['elevations']:
        for az in cfg['azimuths']:
            axes.append(np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)]))
    best=[];number=0;passing=0
    for n in axes:
        for d in cfg['offsets']:
            for mu in cfg['stretches']:
                if abs(d)+abs(mu-1)<.005: continue
                cut,l,R=old.quantities(n,d,mu)
                if cut>1.175 or R<.97:continue
                for yaw in cfg['yaws']:
                    x=tests(old,n,d,mu,yaw,U,cut,l,R);number+=1
                    if score(x)>0:passing+=1
                    if min(x['marked_room'],x['unmarked_room'],x['path_room'])<-.12:continue
                    best.append(x)
    if not best:
        raise ValueError('all candidates fail relaxed terminal material and support gates')
    best.sort(key=score,reverse=True)
    select=[]
    for x in best:
        if any(abs(x['offset']-y['offset'])+abs(x['mu']-y['mu'])<.003 and
               abs(x['yaw']-y['yaw'])<.02 and abs(np.dot(x['axis'],y['axis']))>.975 for y in select):continue
        select.append(x)
        if len(select)>=cfg['retain']:break
    Nh,Hh,Kh,wh,gh=matches.axisymmetric(o,0.,cfg['held_order'],cfg['held_angles'])
    held=MovingLength(Nh,Hh,Kh,wh,gh,o,b)
    movies=[]
    for x in select:
        n=np.array(x['axis']);rows=[]
        for t in cfg['times']:
            mu=1+(x['mu']-1)*t;d=x['offset']*t
            cut,l,R=held.quantities(n,d,mu)
            y=tests(held,n,d,mu,x['yaw']*t,U,cut,l,R)
            y.update(held.intrinsic_read(n,d,mu,l));y['time']=t;rows.append(y)
        movies.append(rows)
    save=dict(evaluated=number,positive_working_all_terminal_margins=passing,selected=select,movies=movies)
    (out/'whole-time-integral-matching-true-shapes-and-the-five-labelled-paths.json').write_text(json.dumps(save,indent=1)+'\n')
    for z in movies[:5]:
        q=z[-1];print('NEW_FREELY_ELIMINATED_TOTAL_LENGTH',json.dumps({k:v for k,v in q.items() if k!='markers'}),
            'MIN_ALL_FRAME_REACH',min(t['reach'] for t in z),flush=True)
    print('NEW_ACTUAL_FIVE_WITNESS_GATE_COUNTS',number,passing,len(select),flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),*[Path(q) for q in sys.argv[2:]])
