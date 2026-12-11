"""Keep the changed physical endpoints and repair the whole connecting path with unmarked spectral loads."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r940_move_the_initial_terminal_and_three_quarter_spheres_using_their_actual_unmarked_shape_spectra as pair
prior=pair.prior;actual=pair.actual;prev=pair.prev;joint=pair.joint

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(rt.rglob(name)))
    par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');changed=get('complete-spherical-movie-after-paired-spectral-shape-changes.npz')
    dat=get('analytic-reciprocal-sphere-6-0.npz');m=joint.Model(6);m.centers=list(np.split(dat['axes'],np.cumsum([2*i+1 for i in range(6)])))
    v=changed['donor'];target=float(changed['target']);delta=float(changed['delta']);reference=changed['reference']
    def setup(level):
        a,w=joint.quad(level);return a,w,m.tab(a)
    ang,w,tab=setup(cfg['quadrature'])
    def section(c):
        return prev.Section(m,prev.fit_mass(c,v,tab,w,target)[0],delta,tab,w,v,reference)
    init=section(changed['coeff'][0]);D0=actual.diameter(m,init.c,ang)[0]*init.s+2*init.d;R=.1*D0+cfg['radius_slack']
    n=joint.sphere(cfg['work'])[0];C=joint.sphere(cfg['map_level'])[0];guard=joint.sphere(cfg['guard'])[0];gt=m.tab(guard)
    G0,X0,_=init.metric(n);L=np.linalg.inv(np.linalg.cholesky(G0));joint.measures=prev.marked;ww=np.full((2,len(n)),1/len(n))
    eig0=prior.spectrum(init,cfg['eigen_level'],cfg['count'],False)[0];k=len(v)-1;nk=k+2*len(C);co=[];states=[];prices=[]
    def full(t):return pair.maps(par,cur,bal,n,t)
    def merit(z,er,g):return z+cfg['ew']*np.max(abs(er))+cfg['stress']*max(0.,-np.min(g))
    for i,(oldc,endc) in enumerate(zip(bal['coeff'][::2],changed['coeff'])):
        t=i/32;p,J=full(t);pick=None
        for alpha in ([1.] if i in (0,32) else np.linspace(1,0,17)):
            sc=section(oldc+alpha*(endc-oldc));radii=actual.own_budget(m,sc,guard)
            if pick is None or min(radii)>min(pick[-1]):pick=(alpha,sc,radii)
            if min(radii)>=R+.002:pick=(alpha,sc,radii);break
        blend,sc,rad=pick;st=[];history=[]
        for it in range(cfg['steps'] if i not in (0,32) else 0):
            ev,_,je=prior.spectrum(sc,cfg['eigen_level'],cfg['count'],True);er=np.log(ev/eig0);ej=np.pad(je/ev[:,None],((0,0),(0,nk-k)))
            rr=joint.evaluate(sc,p,J,L,X0,ww,C,True);gg=actual.guards(sc,gt,R);ix=np.unique(np.argpartition(gg,cfg['contacts'],axis=0)[:cfg['contacts']].ravel())
            go,gj=actual.guards(sc,m.tab(guard[ix]),R,True);gj=np.pad(gj.reshape(-1,k),((0,0),(0,nk-k)))
            def block(A,j):
                z=np.zeros((len(A),3));z[:,j]=-1;return np.c_[A,-A,z]
            A=np.vstack([block(rr['J'],0),block(-rr['J'],0),block(ej,1),block(-ej,1),block(-gj,2),np.r_[np.ones(2*nk),0,0,0][None]])
            b=np.r_[-rr['res'],rr['res'],-er,er,go.ravel(),cfg['trust']]
            bounds=[(0,cfg['shape_step'])]*k+[(0,cfg['map_step'])]*(nk-k)
            lp=linprog(np.r_[np.full(2*nk,.001),1.,cfg['ew'],cfg['stress']],A_ub=csr_matrix(A),b_ub=b,bounds=bounds+bounds+[(0,None)]*3,method='highs')
            if not lp.success:break
            step=lp.x[:nk]-lp.x[nk:2*nk];old=merit(rr['peak'],er,gg);ok=False
            for a in 2.**(-np.arange(10)):
                cc=sc.c.copy();cc[1:]+=a*step[:k]
                try:ns=section(cc)
                except ValueError:continue
                ng=actual.guards(ns,gt,R)
                if min(0,np.min(ng))<min(0,np.min(gg))-.0001:continue
                pp,jj=joint.compose(p,J,C,a*step[k:]);r=joint.evaluate(ns,pp,jj,L,X0,ww,C)
                newev=prior.spectrum(ns,cfg['eigen_level'],cfg['count'],False)[0];ne=np.log(newev/eig0)
                if merit(r['peak'],ne,ng)>=old-2e-5:continue
                sc,p,J=ns,pp,jj;st.append(a*step[k:]);ok=True;history.append([a,r['peak'],np.max(abs(ne)),np.min(ng)]);break
            if not ok:break
        co.append(sc.c);states.append(np.asarray(st).reshape(-1,2*len(C)));prices.append([i,blend,len(st),*actual.own_budget(m,sc,guard)])
        print('CHANGED CONNECTING SECTION',prices[-1],history[-1:] if history else [],flush=True)
        np.savez_compressed(out/f'restored-connecting-sphere-{i:02d}.npz',coeff=sc.c,history=history,steps=states[-1],centers=C)
    np.savez_compressed(out/'complete-sampled-physical-bridge-and-new-material-layers.npz',coeff=co,work=prices,centers=C,delta=delta,reference=reference,target=target,donor=v,**{f'layer_{i}':z for i,z in enumerate(states)})
    ang,w,tab=setup(cfg['fine']);n=joint.sphere(cfg['validation'])[0];init=section(co[0]);g0,x0,_=init.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0))
    D0=init.s*actual.diameter(m,init.c,ang)[0]+2*init.d;gcheck=joint.sphere(cfg['fine_geometry'])[0];rows=[];spect=[]
    for it in range(65):
        t=it/64;i=min(31,it//2);a=32*t-i;sc=section((1-a)*co[i]+a*co[i+1]);p,J=pair.maps(par,cur,bal,n,t)
        p,J=joint.fixed_layers(p,J,C,states[i],1-a);p,J=joint.fixed_layers(p,J,C,states[i+1],a)
        H,X,_=sc.metric(p);B=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1);vals=np.linalg.eigvalsh(joint.gram(B,H@B))
        lo=hi=sp=1e6
        for group in np.array_split(gcheck,1+len(gcheck)//1000):
            kappa,support=joint.physical(m,sc.c,group)[-2:]
            lo=min(lo,sc.s/max(1e-8,kappa.max())+sc.d);hi=min(hi,-sc.s/min(-1e-8,kappa.min())-sc.d);sp=min(sp,sc.s*support.min()+sc.d)
        r=[lo,hi,sp]
        rows.append([t,vals.min(),vals.max(),*r,sc.s,sc.d,sc.positive-target])
        if it%8==0:spect.append(prior.spectrum(sc,cfg['eigen_validation'],cfg['count'],False)[0])
    wt,mag=actual.measures(x0,X,200);ar=np.array(rows);ss=np.array(spect);td=sc.s*actual.diameter(m,sc.c,ang)[0]+2*sc.d
    print('WHOLE TRUE PHYSICAL SPECTRAL BRIDGE',json.dumps(dict(steps=sum(len(z) for z in states),D0=D0,Dend=td,signed=mag.tolist(),req=.3*D0,
        radius=ar[:,3:6].min(),required_radius=.1*D0,radii=ar[:,3:6].min(axis=0).tolist(),worst_time=ar[np.unravel_index(ar[:,3:6].argmin(),ar[:,3:6].shape)[0],0],
        eig=[ar[:,1].min(),ar[:,2].max()],mass=np.max(abs(ar[:,-1])),max_unmarked=np.max(abs(np.log(ss/ss[0][None]))),second=ss[:,1].tolist())),flush=True)
    np.savez_compressed(out/'independent-sixty-five-times-of-the-restored-spectral-spheres.npz',rows=ar,eigenvalues=ss,material=n,weights=wt)
if __name__=='__main__':main()
