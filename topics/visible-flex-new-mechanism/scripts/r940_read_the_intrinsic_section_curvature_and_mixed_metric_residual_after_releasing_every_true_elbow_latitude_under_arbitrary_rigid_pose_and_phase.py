"""Read which terminal sectional properties can survive arbitrary SE(3) motions and a material phase."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import entire


def diagnostic(o,x,u,Y,r):
    raw=o.sample(x,u);T=Y[:,:,2];X=Y[:,:,0];Q=Y[:,:,1];U=Y[:,:,5]
    guu=np.sum(T*T,axis=-1);p=np.linalg.norm(raw[:,:,2],axis=-1)
    ps=np.sum(raw[:,:,2]*raw[:,:,4],axis=-1)[:,0]/p[:,0]
    hh=np.linalg.norm(raw[:,:,1],axis=-1);hhi=hh.max(1);hlo=hh.min(1)
    for i in np.flatnonzero((x>=o.edges[3])&(x<=o.edges[4])):
        k=entire.turn_data(o.body.nose,(x[i]-o.edges[3])/o.lengths[3])[2]/o.lengths[3]
        hhi[i]=1+o.a*k;hlo[i]=1-o.a*k
    curve=np.linalg.norm(np.cross(T,U),axis=-1)/guu**1.5
    limit=np.sqrt(r**-2+(ps/(p[:,0]*hlo))**2)
    m=curve-limit[:,None]
    rel=[];rank=[];defect=[]
    for i in range(len(x)):
        V=np.column_stack((T[i],np.cross(X[i],T[i]),guu[i]))
        scale=np.linalg.norm(V,axis=0);V/=np.where(scale>0,scale,1.)
        z,l,_=np.linalg.svd(V,full_matrices=False);good=l>l[0]*1.e-12;z=z[:,good]
        F=np.sum(Q[i]*T[i],axis=1);w=F-z@(z.T@F);n=np.linalg.norm(w,1)
        if n>1.e-10:
            w/=n;rel.append(abs(w@F)/(p[i].max()*hhi[i]));defect.append(np.linalg.norm(w@V,np.inf))
        else:rel.append(0.);defect.append(0.)
        rank.append(int(good.sum()))
    loc=lambda i:[float(x[i]),int(np.searchsorted(o.edges[1:],x[i],side='right'))]
    im=int(np.argmax(rel));ic,iu=np.unravel_index(np.argmax(m),m.shape)
    mu=np.ones(len(x),bool);mu[(x>=o.edges[4])&(x<=o.edges[5])]=False
    # Tabulate the normal coordinates of the actual nearest ordered contacts, including the lower fixed shell.
    Y0,al=entire.complements(o,len(u));N=np.cross(T,Q);N/=np.linalg.norm(N,axis=-1)[:,:,None]
    V=np.vstack([X.reshape(-1,3),Y0]);A=np.vstack([N.reshape(-1,3),al]);tree=cKDTree(V);pairs=[]
    def location(i):
        if i>=X.size//3:return dict(static_point=int(i-X.size//3))
        ix,ia=divmod(int(i),len(u));return dict(i=ix,j=ia,x=float(x[ix]),u=float(u[ia]),piece=loc(ix)[1])
    for sg in [-1.,1.]:
        D,J=tree.query(V+sg*r*A,k=2);src=np.arange(len(V));w=(J[:,0]==src).astype(int)
        dst=J[src,w];cost=1-D[src,w]/r;ids=np.argsort(cost)[::-1];saved=[]
        for i in ids:
            v=location(i);j=location(dst[i])
            if any(abs(v.get('x',-100)-s['source'].get('x',-100))<.07 and abs(j.get('x',-100)-s['target'].get('x',-100))<.07 for s in saved):continue
            saved.append(dict(sign=sg,source=v,target=j,penetration=float(cost[i]),source_point=V[i].tolist(),
                              center=(V[i]+sg*r*A[i]).tolist(),target_point=V[dst[i]].tolist()))
            if len(saved)==6:break
        pairs+=saved
    sections=[]
    for k in range(6):
        ii=np.flatnonzero((x>=o.edges[k])&(x<=o.edges[k+1]))
        if not len(ii):continue
        z=ii[np.argmax(np.array(rel)[ii])];ic0,iu0=np.unravel_index(np.argmax(m[ii]),m[ii].shape);ic0=ii[ic0]
        sections.append(dict(piece=k,mixed=float(rel[z]),mixed_x=float(x[z]),rank=rank[z],mixed_dual_defect=float(defect[z]),
                             curvature_excess=float(m[ic0,iu0]),k_x=float(x[ic0]),k_u=float(u[iu0])))
    return dict(mixed=float(rel[im]),rank=rank[im],mixed_x=loc(im),annihilator_defect=float(defect[im]),
                section_curve_focal_excess=float(m[ic,iu]),curve_curvature=float(curve[ic,iu]),allowed=float(limit[ic]),
                curve_point=[*loc(ic),float(u[iu])],pieces=sections,contacts=pairs)


def main(cfg,old,prior,out):
    out.mkdir(parents=True,exist_ok=True);o=entire.Body(cfg['joint']['old']);r=o.cfg['ball_radius']
    table={}
    for name in ['work','held','final']:
        for key,source,where in [('frenet',old,'whole-binormal-elbow-1.000000-'),('median',prior,'whole-physical-median-final-')]:
            f=np.load(next(source.rglob(where+name+'.npz')))
            x,u=f['x'],f['u'];Y=f['actual' if key=='frenet' else 'jet'].reshape(len(x),len(u),6,3)
            d=diagnostic(o,x,u,Y,r);table[key+'-'+name]=d
            print('TRUE_SECTIONAL_RELEASE_SCREEN',key,name,json.dumps({k:v for k,v in d.items() if k!='contacts'}),
                  'worst actual pair',json.dumps(max(d['contacts'],key=lambda q:q['penetration'])),flush=True)
    (out/'entire-latitude-free-frame-screens-and-actual-contact-pairs.json').write_text(json.dumps(table,indent=1))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),*[Path(v) for v in sys.argv[2:]])
