"""Continue all seventeen physical sections with independent two-sided focal and support constraints."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat
import r940_jointly_reduce_the_registered_metric_on_the_three_integral_positive_sphere_continuation as prev
from r940_change_the_gauss_mass_of_the_actual_equal_moment_spheres_and_release_the_mark_trajectories import measures
from r940_measure_the_balanced_signed_parallel_of_the_same_three_analytic_spheres import diameter
joint=prev.joint

def old_map(src,n,t):
    p,J=prev.base_map(src,n,t);C=src['centers'];a=min(2*t,2-2*t);b=max(0,2*t-1)
    p,J=joint.fixed_layers(p,J,C,src['mid'],a)
    return joint.fixed_layers(p,J,C,src['end'],b)

def guards(sec,tab,R,der=False):
    u,g,A,w,B,bi,G,Q,Z,D=sec.fields(tab,der)
    L=np.linalg.inv(np.linalg.cholesky(G));k,V=np.linalg.eigh(L@Q@L.transpose(0,2,1))
    s,d=sec.s,sec.d
    vals=np.column_stack(((s/w+d)/R-1,s+(d-R)*k[:,0],s+(d-R)*k[:,1],s+(d+R)*k[:,0],s+(d+R)*k[:,1]))
    if not der:return vals
    _,_,_,_,dw,dm,di=D;V=L.transpose(0,2,1)@V
    dk=np.einsum('nic,nkij,njc->nkc',V,di,V)-k[:,None,:]*np.einsum('nic,nkij,njc->nkc',V,dm,V)
    grad=[(sec.ds[None,:]/w[:,None]-s*dw/w[:,None]**2+sec.dd[None,:])/R]
    for e in (-R,R):
        for mode in range(2):
            grad.append(sec.ds[None,:]+sec.dd[None,:]*k[:,mode,None]+(d+e)*dk[:,:,mode])
    return vals,np.stack(grad,axis=1)@sec.tangent

def own_budget(m,sec,guard):
    k,h=joint.physical(m,sec.c,guard)[-2:];s=sec.s;d=sec.d
    return [s/k.max()+d,-s/k.min()-d,s*h.min()+d]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    src=np.load(next(root.rglob('changed-complete-registered-three-integral-movie.npz')));dat=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')))
    m=joint.Model(6);m.centers=list(np.split(dat['axes'],np.cumsum([2*i+1 for i in range(6)])))
    v,target,rawdelta=src['donor'],float(src['target']),float(src['delta'])
    ang,w=joint.quad(cfg['quadrature']);tab=m.tab(ang)
    guard=joint.sphere(cfg['guard_level'])[0];fine=joint.sphere(cfg['fine_level'])[0];gTab=m.tab(guard)
    C=joint.sphere(cfg['map_level'])[0];joint.measures=prev.marked
    cs=[prev.fit_mass(c,v,tab,w,target)[0] for c in src['coeff']]
    def make(c,d,ref=None):return prev.Section(m,c,d,tab,w,v,ref)
    base=make(cs[0],rawdelta);D0=diameter(m,cs[0],ang)[0]+2*rawdelta;rr=[own_budget(m,make(c,rawdelta,base.reference),guard) for c in cs]
    lo,hi,sp=np.min(rr,axis=0);shift=(hi-min(lo,sp))/2
    # The macro signs are priced on the identical initial and terminal material points for each common offset.
    marks=src['material'];pp,_=old_map(src,marks,1);wts=src['weights'];opts=[]
    for z in np.unique(np.r_[0.,np.linspace(0.,shift,17),np.linspace(-.06,.06,13)]):
        n0=make(cs[0],rawdelta+z);sn=make(cs[-1],rawdelta+z,n0.reference)
        mag,_=prev.marked(n0.metric(marks)[1],sn.metric(pp)[1],wts)
        need=.3*(D0+2*z);rad=min(lo+z,hi-z,sp+z)
        opts.append((max(0,need+cfg['mark_slack']-min(mag)),max(0,(D0+2*z)/10+cfg['r_slack']-rad),abs(z),z,rad,mag.tolist()))
    best=min(opts,key=lambda x:x[:3]);z=best[3];delta=rawdelta+z;D0+=2*z;R=D0/10+cfg['r_slack'];base=make(cs[0],delta)
    print('ACTUAL WHOLE MOVIE COMMON OFFSET',json.dumps(dict(original=rawdelta,unconstrained_shift=shift,three_controlling_radii=[lo,hi,sp],chosen=best,initial_diameter=D0)),flush=True)
    weights=src['weights'];ids=np.where(np.max(weights,axis=0)>1e-10)[0]
    work=joint.sphere(cfg['work_level'])[0];n=np.vstack((work,marks[ids]));x0=base.metric(n)[1];g0=base.metric(n)[0];L=np.linalg.inv(np.linalg.cholesky(g0))
    tw=np.zeros((2,len(n)));tw[:,len(work):]=weights[:,ids];tw/=np.sum(tw,axis=1)[:,None]
    tw=(1-cfg['wreg'])*tw+cfg['wreg']/len(n)
    ag=len(v)-1;K=ag+2*len(C);N=len(n);hist=[];coeff=[];layers=[];spect=[]
    penalty=cfg['geom_penalty']
    def process(ix):
        t=ix/16;p,J=old_map(src,n,t);cur=make(cs[ix],delta,base.reference);layers=[];hh=[]
        ww=tw if ix==16 else np.full((2,N),1/N)
        targetmark=.3*D0+cfg['mark_slack'] if ix==16 else 0.
        def current(ss,pp,jj,ders=False):return joint.evaluate(ss,pp,jj,L,x0,ww,C,ders)
        def debt(gg):return max(0.,-float(np.min(gg)))
        for it in range(cfg['steps'] if ix else 0):
            ct=current(cur,p,J,True);vv=guards(cur,gTab,R);G=debt(vv);md=max(0,targetmark-min(ct['mag']))
            # Independent physical addresses are picked afresh for all five signed tests.
            idx=np.unique(np.argpartition(vv,cfg['contacts'],axis=0)[:cfg['contacts']].ravel())
            vals,gj=guards(cur,m.tab(guard[idx]),R,True);M=len(vals)*5
            gj=np.pad(gj.reshape(M,ag),((0,0),(0,K-ag)));gj=csr_matrix(gj)
            Jg=csr_matrix(ct['J']);Jm=csr_matrix(ct['mJ']);nq=Jg.shape[0];Z=lambda a,b:csr_matrix((a,b))
            A=bmat([[Jg,-Jg,-np.ones((nq,1)),Z(nq,1),Z(nq,1)],[-Jg,Jg,-np.ones((nq,1)),Z(nq,1),Z(nq,1)],
                    [-gj,gj,Z(M,1),-np.ones((M,1)),Z(M,1)],[-Jm,Jm,Z(2,1),Z(2,1),-np.ones((2,1))],
                    [np.ones((1,K)),np.ones((1,K)),Z(1,1),Z(1,1),Z(1,1)]],format='csr')
            b=np.r_[-ct['res'],ct['res'],vals.ravel(),ct['mag']-targetmark,cfg['trust']]
            lim=[(0.,cfg['shape_step'])]*ag+[(0.,cfg['map_step'])]*(K-ag)
            lp=linprog(np.r_[np.full(2*K,.001),1.,penalty,penalty],A_ub=A,b_ub=b,bounds=lim+lim+[(0,None)]*3,method='highs')
            if not lp.success:break
            step=lp.x[:K]-lp.x[K:2*K];merit=ct['peak']+penalty*(G+md);accepted=False
            for alpha in 2.**(-np.arange(12)):
                cc=cur.c.copy();cc[1:]+=alpha*step[:ag]
                try:
                    cc,_=prev.fit_mass(cc,v,tab,w,target);ss=make(cc,delta,base.reference)
                except ValueError:continue
                hv=guards(ss,gTab,R);g=debt(hv)
                if g>G+2e-4:continue
                st=alpha*step[ag:];pp,jj=joint.compose(p,J,C,st);dd=current(ss,pp,jj);mm=max(0,targetmark-min(dd['mag']))
                if dd['peak']+penalty*(g+mm)>=merit-2e-6:continue
                cur,p,J=ss,pp,jj;layers.append(st);hh.append([alpha,dd['peak'],g,mm]);accepted=True;break
            if not accepted:break
        print('ALL REAL CONTACTS',ix,len(hh),own_budget(m,cur,guard),current(cur,p,J)['eig'],flush=True)
        return cur.c,np.asarray(layers).reshape(-1,2*len(C)),np.asarray(hh).reshape(-1,4)
    for i in range(17):
        c,ls,hs=process(i);coeff.append(c);layers.append(ls);hist.append(hs)
        np.savez_compressed(out/f'actual-contact-section-{i:02d}.npz',coeff=c,steps=ls,history=hs)
    # Recompute the actual roots at a finer independent quadrature, and test also every interstitial time.
    ang,w=joint.quad(cfg['fine']);tab=m.tab(ang);base=make(prev.fit_mass(coeff[0],v,tab,w,target)[0],delta)
    D0=diameter(m,base.c,ang)[0]+2*delta;g0,x0,_=base.metric(fine);L=np.linalg.inv(np.linalg.cholesky(g0));lastx=None
    for it in range(33):
        t=it/32;i=min(15,it//2);a=16*t-i;c,_=prev.fit_mass((1-a)*coeff[i]+a*coeff[i+1],v,tab,w,target)
        sec=make(c,delta,base.reference);p,J=old_map(src,fine,t)
        p,J=joint.fixed_layers(p,J,C,layers[i],1-a);p,J=joint.fixed_layers(p,J,C,layers[i+1],a)
        H,X,_=sec.metric(p);B=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1);e=np.linalg.eigvalsh(joint.gram(B,H@B))
        radii=own_budget(m,sec,fine);spect.append([t,e.min(),e.max(),*radii,sec.s,sec.d,sec.positive-target]);lastx=X
    ww,mag=measures(x0,lastx,cfg['witness_iterations']);D1=sec.s*diameter(m,c,ang)[0]+2*sec.d;a=np.array(spect)
    print('INDEPENDENT EVERY SIGN AND INTERSTITIAL SECTION',json.dumps(dict(D0=D0,D1=D1,r=D0/10,rmin=a[:,3:6].min(),mins=a[:,3:6].min(axis=0).tolist(),
        worst_time=a[np.unravel_index(a[:,3:6].argmin(),a[:,3:6].shape)[0],0],mass_error=np.abs(a[:,-1]).max(),eigen=[a[:,1].min(),a[:,2].max()],signed=mag.tolist(),required=.3*D0,points=len(fine),physical_steps=sum(len(s) for s in layers))),flush=True)
    np.savez_compressed(out/'complete-three-integral-contact-corrected-spherical-motion.npz',coeff=coeff,record=a,weights=ww,material=fine,centers=C,delta=delta,
        donor=v,target=target,**{f'layer_{i}':s for i,s in enumerate(layers)})
if __name__=='__main__':main()
