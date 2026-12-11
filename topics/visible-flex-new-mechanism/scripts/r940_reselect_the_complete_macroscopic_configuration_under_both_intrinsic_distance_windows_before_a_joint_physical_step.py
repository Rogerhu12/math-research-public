"""Search smooth global material maps on two specified worlds and move the registered world with compatible finite marks."""
import sys,json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import r940_select_a_specific_true_mass_root_section_and_two_world_diameter_marks_for_the_physical_continuation as initial
import r940_release_the_mark_pair_and_jointly_change_the_terminal_sphere_and_its_full_mobius_registration as free
import r940_condense_the_spherical_trace_free_korn_response_before_moving_all_true_physical_and_material_coordinates as korn

joint=free.joint
R=.808


def arc(dist,r):
    return np.where(dist<2*r,2*r*np.arcsin(np.minimum(dist/(2*r),1.)),np.inf)


class IntrinsicGraph:
    def __init__(self,x,r):
        self.r=r;self.tree=cKDTree(x)
        pair=self.tree.query_pairs(1.8*r,output_type='ndarray')
        a,b=pair.T;values=arc(np.linalg.norm(x[a]-x[b],axis=1),r)
        mat=csr_matrix((np.r_[values,values],(np.r_[a,b],np.r_[b,a])),shape=(len(x),len(x)))
        self.upper=dijkstra(mat,directed=False)
        assert np.isfinite(self.upper).all()
    def evaluate(self,x):
        chord=cdist(x,x);length=arc(chord,self.r)
        dist,ids=self.tree.query(x,k=4);legs=arc(dist,self.r)
        for a in range(ids.shape[1]):
            for b in range(ids.shape[1]):
                lengths=legs[:,a,None]+self.upper[ids[:,a,None],ids[None,:,b]]+legs[None,:,b]
                np.minimum(length,lengths,out=length)
        return chord,length


def registered(n,boost,rot):
    z,ld=free.mob(n,boost,rot)
    den=1+2*(n@boost)+boost@boost;v=z@rot
    derivative=((1-boost@boost)*np.eye(3)+2*(boost-v)[:,:,None]*boost[None,None,:])/den[:,None,None]
    return z,rot@derivative@joint.local_frame(n)


def fastweights(x,y,sg):
    w=np.ones(len(x))/len(x);best=0.
    for it in range(12):
        v,err=free.motion(x,y,w,sg);best=max(best,v);idx=int(err.argmax())
        w*=1-1/(3+it);w[idx]+=1/(3+it)
    return best


def propose_grades(x,y,c0,d0,c1,d1,rng,extra):
    # Each edge of the conflict graph has a short surface route on the opposite world.
    defect=np.maximum(c1-d0,c0-d1);mask=defect<.000002
    np.fill_diagonal(mask,True)
    eligible=mask.sum(axis=1)
    inds=np.arange(len(x))
    scores=[]
    for sg in (1,-1):
        _,err=free.motion(x,y,np.ones(len(x)),sg);scores.append(err)
    leverage=np.sqrt(np.maximum(0,np.minimum(*scores)))
    orders=[np.argsort(-eligible),np.argsort(-leverage)]
    orders.extend(np.argsort(-leverage*.6-eligible/len(x)-rng.random(len(x))*.7) for i in range(extra))
    best=None
    for order in orders:
        chosen=[];possible=np.ones(len(x),bool)
        for i in order:
            if possible[i]:
                chosen.append(i);possible&=mask[i]
        if len(chosen)<4:continue
        ids=np.array(chosen)
        score=min(fastweights(x[ids],y[ids],sg) for sg in (1,-1))
        if best is None or score>best[0]:best=(score,ids)
    return best,float(defect.max())


def graph_check(x,y,X,Y,r):
    # Insert the material sites themselves into each new graph, with no nearest-node padding.
    chord=[];dist=[]
    for a,b in ((x,X),(y,Y)):
        v=np.vstack((a,b));pair=cKDTree(v).query_pairs(1.76*r,output_type='ndarray')
        i,j=pair.T;v0=arc(np.linalg.norm(v[i]-v[j],axis=1),r)
        mat=csr_matrix((np.r_[v0,v0],(np.r_[i,j],np.r_[j,i])),shape=(len(v),len(v)))
        dist.append(dijkstra(mat,directed=False,indices=np.arange(len(a)))[:,:len(a)])
        chord.append(cdist(a,a))
    return *chord,*dist


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=160
    get=lambda name:np.load(next(root.rglob(name)))
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    chosen=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    init,donor=old['coeff'],old['donor'];ax=world['axes'];t=chosen['local_time'];j=chosen['interval']
    centers=np.split(ax,np.cumsum([2*z+1 for z in range(6)]));m=joint.Model(6);m.centers=list(centers)
    angle,w=joint.quad(cfg['quadrature']);tab=m.tab(angle);raw=free.first.last.RawGeometry(ax,angle);f=raw.B@init[0]
    _,_,aa,mm,_=free.geo.moments(f,np.zeros_like(f),raw.B@donor,w,0.,0.,True)
    ref=[mm,mm*mm-4*np.pi*aa];offset=float(bal['offset'])
    make=lambda c:free.prev.Section(m,c,offset,tab,w,donor,ref)
    m.make=lambda c:make(free.prev.fit_mass(c,donor,tab,w,float(old['target']))[0])
    sc0=make((1-t)*init[j]+t*init[j+1]+np.mean(chosen['beta'])*donor)
    sc0.s=float(arb(chosen['s']).mid());sc0.d=float(arb(chosen['d']).mid())
    sc1=make(world['coeff'][-1]);sc1.s=float(world['s'][-1]);sc1.d=float(world['d'][-1])
    n=joint.sphere(2)[0];work=joint.sphere(3)[0]
    x=sc0.metric(n)[1];x0=sc0.metric(work)[1];x1=sc1.metric(work)[1]
    gg=IntrinsicGraph(x0,R);g1=IntrinsicGraph(x1,R);c0,d0=gg.evaluate(x)
    seeds=get('free-multi-mark-mobius-registration-and-changed-spherical-worlds.npz')['seeds']
    rng=np.random.default_rng(147);rank=[];rows=[]
    for i,row in enumerate(seeds):
        a=row[5:8];rot=row[8:17].reshape(3,3);pn,_=registered(n,a,rot);y=sc1.metric(pn)[1]
        c1,d1=g1.evaluate(y);q,err=propose_grades(x,y,c0,d0,c1,d1,rng,4)
        if q is None:continue
        score,ix=q;rows.append([int(i),score,len(ix),err])
        rank.append((score,int(i),ix));rank.sort(key=lambda z:-z[0]);del rank[14:]
    print('FULL SPHERE REGISTRATIONS AND MUTUALLY COMPATIBLE FINITE MARKS',len(seeds),[z[:2] for z in rank],flush=True)
    fine=joint.sphere(cfg['graph_level'])[0];xf=sc0.metric(fine)[1];yf=sc1.metric(fine)[1]
    best=None
    for _,i,ix in rank:
        row=seeds[i];a=row[5:8];rot=row[8:17].reshape(3,3);pn,_=registered(n,a,rot);y=sc1.metric(pn)[1]
        c0,c1,d0,d1=graph_check(x[ix],y[ix],xf,yf,R)
        ans,_=propose_grades(x[ix],y[ix],c0,d0,c1,d1,rng,32)
        if ans is None:continue
        _,jj=ans;ix=ix[jj]
        weights=[free.weights(x[ix],y[ix],sg,60) for sg in (1,-1)]
        mags=[free.motion(x[ix],y[ix],wi,sg)[0] for wi,sg in zip(weights,(1,-1))]
        take=np.ix_(jj,jj);offdiag=~np.eye(len(jj),dtype=bool)
        diff=max((c0[take]-d1[take])[offdiag].max(),(c1[take]-d0[take])[offdiag].max())
        if best is None or min(mags)>best[0]:best=(min(mags),i,ix.copy(),np.array(weights),mags,diff)
    assert best is not None
    score,i,ix,weights,mags,diff=best;a=seeds[i,5:8];rot=seeds[i,8:17].reshape(3,3)
    n1=registered(n[ix],a,rot)[0];xA,xB=map(lambda v:v.copy(),(n[ix],n1))
    dy=initial.dy;axes=[[dy(v) for v in row] for row in ax];B=dy(chosen['beta'][0]).union(dy(chosen['beta'][1]))
    C=[(1-dy(t))*dy(v)+dy(t)*dy(w0)+B*dy(k) for v,w0,k in zip(init[j],init[j+1],donor)]
    realx=[initial.point(v,C,axes,arb(chosen['s']),arb(chosen['d'])) for v in xA]
    # The saved binary rotation matrix is used by positive projectivization, so its tiny orthogonality
    # rounding does not enter the exact map. Evaluate the image of each normalized true source ray.
    uvec=initial.e.unit;aa=[dy(z) for z in a];aa2=sum(z*z for z in aa)
    rr=[[dy(z) for z in row] for row in rot]
    det=sum(rr[0][k]*(rr[1][(k+1)%3]*rr[2][(k+2)%3]-rr[1][(k+2)%3]*rr[2][(k+1)%3]) for k in range(3))
    assert aa2<1 and det>0
    cy=[dy(v) for v in world['coeff'][-1]];realy=[]
    for xv in xA:
        un=uvec([dy(z) for z in xv]);dot=sum(z*b for z,b in zip(un,aa))
        vv=[(1-aa2)*z+2*(1+dot)*b for z,b in zip(un,aa)]
        un=uvec([sum(z*b for z,b in zip(row,vv)) for row in rr])
        U,gg=initial.e.sphere_field(un,axes,cy);ww=(U*U+sum(z*z for z in gg)).sqrt()
        realy.append([dy(sc1.s)*z/U+dy(sc1.d)*(U*z+b)/ww for z,b in zip(un,gg)])
    enclosure=[initial.price.signed(realx,realy,wi,sg) for wi,sg in zip(weights,(1,-1))]
    print('INDEPENDENT DIRECTED WITNESSES AND FINITE TWO-WAY PATH DIFFERENCE',i,len(ix),diff,[str(v) for v in enclosure],list(mags),flush=True)
    np.savez_compressed(out/'actual-mutually-compatible-marks-on-two-certified-spherical-worlds.npz',initial=xA,terminal=xB,ids=ix,weights=weights,seed=i,boost=a,rotation=rot,trial_table=rows,certified_signed_lower=[float(v.lower())-1e-9 for v in enclosure],offdiagonal_path_difference=diff)
    workn=np.vstack((work,n[ix]));G,X,_=sc0.metric(workn);L=np.linalg.inv(np.linalg.cholesky(G));pw,J=registered(workn,a,rot)
    wrow=np.zeros((2,len(workn)));wrow[:,-len(ix):]=weights
    bank=korn.basis(cfg['smooth_degree']);guard=joint.sphere(4)[0];sc=sc1;records=[];layers=[];states=[]
    for it in range(cfg['world_steps']+1):
        H,Y,_=sc.metric(pw);b=korn.col(joint.local_frame(pw))@J@korn.col(L)
        ev=np.linalg.eigvalsh(korn.col(b)@H@b);mag=free.prev.marked(X,Y,wrow)[0];geo=free.first.last.RawGeometry(ax,fine).budget(sc)
        rec=[it,ev.min(),ev.max(),*mag,*geo];records.append(rec);states.append(sc.c.copy())
        print('JOINT PHYSICAL COEFFICIENT AND SMOOTH MATERIAL UPDATE AT THE CONCRETE STATION',rec,flush=True)
        np.savez_compressed(out/'updated-physical-sphere-and-smooth-material-isotopy-from-the-actual-initial-station.npz',coeff=states,steps=np.asarray(layers).reshape(-1,len(bank[0])),records=records,axes=bank[0],degrees=bank[1],kinds=bank[2],boost=a,rotation=rot,marked_initial=xA,weights=weights)
        if it==cfg['world_steps']:break
        ret=korn.solve_shape(sc,pw,J,L,wrow,X,bank,m,guard,.80762,.3*8.07614+.0001,True,False)
        if ret is None:break
        sc,pw,J,action,detail=ret;layers.append(action)
    test=joint.sphere(4)[0];q0,X0,_=sc0.metric(test);v,J=registered(test,a,rot);v,J=korn.enact(v,J,*bank,layers)
    qi,_Y,_=sc.metric(v);L0=np.linalg.inv(np.linalg.cholesky(q0));z=korn.col(joint.local_frame(v))@J@korn.col(L0)
    ev=np.linalg.eigvalsh(korn.col(z)@qi@z)
    yn,JJ=registered(xA,a,rot);yn,_=korn.enact(yn,JJ,*bank,layers)
    c0,c1,d0,d1=graph_check(sc0.metric(xA)[1],sc.metric(yn)[1],xf,sc.metric(fine)[1],.80762)
    tri=np.triu_indices(len(ix),1);excess=max((c0-d1)[tri].max(),(c1-d0)[tri].max())
    print('INDEPENDENT FINAL GRAM AND HONEST ROUTES ON THE CHANGED WORLD',len(layers),ev.min(),ev.max(),excess,flush=True)
    np.savez_compressed(out/'independent-endpoint-spectrum-and-all-retained-shortest-path-windows.npz',spectrum=ev,initial_chord=c0,terminal_chord=c1,initial_chain=d0,terminal_chain=d1,initial=xA,terminal=yn)
if __name__=='__main__':
    main()
