"""Certify chord and intrinsic length windows for the actual conformal marks; screen other triples using their own physical pairs."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
from numba import njit
import r940_select_three_actual_spherical_marks_for_an_exactly_conformal_normalization_and_price_the_remaining_scalar_density as prev
e,dy=prev.end,prev.dy
R=.815286

def graph(x,ids):
    tree=cKDTree(x);d,nb=tree.query(x,k=48);rows=np.repeat(np.arange(len(x)),nb.shape[1]-1);cols=nb[:,1:].ravel()
    dist=d[:,1:].ravel();use=(dist<1.9*R)&(dist>1e-9);rr=rows[use];cc=cols[use]
    i=np.minimum(rr,cc);j=np.maximum(rr,cc);edges=np.unique(np.stack([i,j],axis=1),axis=0);i,j=edges.T
    length=2*R*np.arcsin(np.linalg.norm(x[i]-x[j],axis=1)/(2*R))
    mat=coo_matrix((np.r_[length,length],(np.r_[i,j],np.r_[j,i])),shape=(len(x),len(x))).tocsr()
    return dijkstra(mat,directed=False,indices=ids,return_predecessors=True)

def chain(pred,i,j):
    row=[j]
    while row[-1]!=i:
        x=pred[row[-1]];assert x>=0 and len(row)<1000;row.append(x)
    return row[::-1]

def abnorm(q):return sum(x*x for x in q).sqrt()
def chord(a,b):
    v=[x-y for x,y in zip(a,b)]
    low=sum((min(abs(x.lower()),abs(x.upper())) if not x.contains(0) else arb(0))**2 for x in v)
    hi=sum(max(abs(x.lower()),abs(x.upper()))**2 for x in v)
    return low.sqrt().lower(),hi.sqrt().upper()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda s:np.load(next(root.rglob(s)));par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ax=get('analytic-reciprocal-sphere-6-0.npz')['axes'];st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    v=cur['donor'];coeff=cur['coeff'];inp=e.mass.build_samples(ax,np.vstack((coeff,v)));delta=dy(float(bal['offset']));axes=[[dy(z) for z in a] for a in ax]
    shapes=[];boxes=[];geo=[]
    for j,row in ((0,st[0]),(16,st[-1])):
        fun,rf,_,_,_,_,_=e.endpoint(inp,j,row[3:5],1536,48)
        if j==0:ref=rf
        S=[];D=[];bs=np.linspace(*row[3:5],257)
        for l,h in zip(bs,bs[1:]):
            A,M=fun(e.box(l-1e-12,h+1e-12));s=(ref[1]/(M*M-4*arb.pi()*A)).sqrt();d=(ref[0]-s*M)/(4*arb.pi())+delta;S.append(s);D.append(d)
        bd=lambda a:min(x.lower() for x in a).union(max(x.upper() for x in a))
        s,d=bd(S),bd(D);B=dy(row[3]).union(dy(row[4]));C=[dy(x)+B*dy(a) for x,a in zip(coeff[j],v)]
        boxes.append((C,s,d));shapes.append([coeff[j]+np.mean(row[3:5])*v,ax,float(s.mid()),float(d.mid())])
    ids=np.flatnonzero(bal['weights'].max(axis=0)>1e-9);orig=prev.unit(bal['material'][ids])
    raw=prev.unit(np.vstack([orig,prev.joint.sphere(cfg['sample'])[0]]));same=prev.unit(e.jointpath.maps(par,cur,bal,raw,1.)[0])
    # The former seed contains repeat directions at the mesh vertices. Deduplicate the physical material first.
    take=[]
    for i in range(len(raw)):
        if all(np.linalg.norm(raw[i]-raw[k])>1e-6 and np.linalg.norm(same[i]-same[k])>1e-6 for k in take):take.append(i)
    rr=[raw[take],same[take]];w0=prev.joint.sphere(cfg['route_grid'])[0]
    mesh=[];pos=[];idmap=[];pred=[];upper=[];srcpos=[];n0=len(take)
    for k,z in enumerate(rr):
        buf=list(z);tree=cKDTree(z);buf.extend(w0[tree.query(w0)[0]>1e-6]);q=prev.unit(np.array(buf));x=prev.positions(q,*shapes[k])
        dist,pp=graph(x,np.arange(n0));assert np.all(np.isfinite(dist[:,:n0]))
        mesh.append(q);pos.append(x);pred.append(pp);upper.append(dist[:,:n0]);srcpos.append(x[:n0])
    def world(k,i):
        C,s,d=boxes[k];q=e.unit([dy(x) for x in mesh[k][i]]);u,g=e.sphere_field(q,axes,C);w=(u*u+sum(x*x for x in g)).sqrt()
        return [s*q[a]/u+d*(u*q[a]+g[a])/w for a in range(3)]
    upper=np.array(upper);ch=np.array([np.linalg.norm(z[:,None]-z[None,:],axis=2) for z in srcpos])
    i,j=take.index(0),take.index(5);outcomes=[];saved=[]
    for k in range(2):
        best=chain(pred[k][i],i,j);coords=[world(k,int(t)) for t in best];dshort=chord(coords[0],coords[-1]);opp=chord(world(1-k,i),world(1-k,j))
        ar=arb(0);rad=arb('0.815286')
        for a,b in zip(coords,coords[1:]):
            _,hi=chord(a,b);assert hi<2*rad;ar+=2*rad*(hi/(2*rad)).asin()
        outc=[k,len(best),float(dshort[0])-1e-9,float(dshort[1])+1e-9,float(opp[0])-1e-9,float(opp[1])+1e-9,float(ar.upper())+1e-9]
        window=(opp[0]**2-ar.upper()**2)/(opp[0]**2+ar.upper()**2)
        outcomes.append(outc+[float(window.lower())-1e-9])
        saved.append(best)
        print('DIRECTED TRUE TWO-MARK CHORD AND INTRINSIC PATH TO THE OTHER ENDPOINT',outcomes[-1],best,flush=True)
    a=np.array(outcomes);delta=max(a[0,4]-a[0,3],a[1,4]-a[1,3])/2
    K=np.sqrt((1+1e-6)/(1-1e-6));admiss=(ch[0]<=K*upper[1]+.025)&(ch[1]<=K*upper[0]+.025)
    picks=[];weights=np.array([[i,j,12-i-j] for i in range(13) for j in range(13-i)],float)/12
    shortlist=screen(srcpos[0],srcpos[1],admiss,100)
    for iii in shortlist:
        x,y=srcpos[0][iii],srcpos[1][iii];vals=np.array([prev.value(x,y,z) for z in weights]);k=np.argmax(vals);picks.append([vals[k],*iii,*weights[k]])
    best=max(picks,key=lambda row:row[0]);print('TWO MARKS BOTH SIGNS DIRECTED / OTHER TRIPLES INSIDE THE TWO PHYSICAL PATH WINDOWS',delta,admiss.sum(),n0,best,flush=True)
    np.savez_compressed(out/'directed-two-physical-endpoint-chains-and-other-shortest-path-screened-witnesses.npz',outcomes=outcomes,chain0=saved[0],chain1=saved[1],directions0=mesh[0],directions1=mesh[1],other_triples=picks,compatible=admiss,distances=upper,chords=ch)

@njit
def screen(X,Y,ok,cap):
    score=np.full(cap,-1.);bank=np.zeros((cap,3),np.int64);lowest=0;w=np.ones(3)/3
    for i in range(len(X)-2):
        for j in range(i+1,len(X)-1):
            if not ok[i,j]:continue
            for k in range(j+1,len(X)):
                if not ok[i,k] or not ok[j,k]:continue
                ids=np.array([i,j,k]);v=prev.value(X[ids],Y[ids],w)
                if v>score[lowest]:score[lowest]=v;bank[lowest]=ids;lowest=np.argmin(score)
    return bank
if __name__=='__main__':main()
