"""Repair both focal signs of one complete world with a true spherical support field."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from joined_material import member
from whole_ray_connector import Ring
from new_quartic_world import OldWorld,CompleteWorld
from outer_angular_physics import PositionShoulder,RingRow,aligned_vectors,grid
from free_quartic_world import Rich
from transverse_parent import WorldRow


def field(inp,cfg):
    def read(archive,name):
        with np.load(member(inp/str(archive),name),allow_pickle=False) as f:
            return {k:f[k].copy() for k in f}
    z=read(cfg['parent_archive'],cfg['parent_member'])
    base=Ring(z,inp,4096);base.initialize_chart(inp);old=OldWorld(base)
    S=CompleteWorld(old,PositionShoulder(inp/str(cfg['quartic_archive']),base),.43,.60,0.)
    rec=read(cfg['twenty_steps'],'actual-whole-quartic-polar-world-with-free-polar-jet-and-contact-coefficients.npz')
    orig=rec['coefficients'];D=Rich(old,rec['sites'])
    scalar=np.zeros(len(orig))
    if cfg.get('transverse_archive'):
        parent=read(cfg['transverse_archive'],'actual-spd-transverse-coefficients-on-the-twentieth-whole-world.npz')
        if not np.array_equal(parent['parent_coefficients'],orig):raise ArithmeticError('wrong transverse parent')
        scalar=parent['coefficients'];expected=parent['held_values']
    else:
        expected=None
    col=dict(X=[],N=[],T=[],Z=[],B=[],E=[],depth=[],theta=[])
    slices=[]
    def keep(raw,u):
        row=WorldRow(raw,orig);row.eval(scalar)
        X,U,V,UU,UV,VV=row.W;N=row.N;T=U/np.linalg.norm(U,axis=1)[:,None];Z=np.cross(N,T)
        E=np.stack(((U*T).sum(1),(V*T).sum(1),(U*Z).sum(1),(V*Z).sum(1)),axis=1).reshape(-1,2,2)
        inv=np.linalg.inv(E);B=-inv.swapaxes(1,2)@row.II@inv
        col['X'].append(X);col['N'].append(N);col['T'].append(T);col['Z'].append(Z);col['B'].append(B);col['E'].append(E)
        col['depth'].append(np.full(len(X),row.t));col['theta'].append(u)
        start=slices[-1].stop if slices else 0;slices.append(slice(start,start+len(X)))
    for raw in grid(base,S,old,D,256,144):
        keep(raw,2*np.pi*np.arange(256)/256)
    nbase=len(slices)
    angles=2*np.pi*(np.arange(128)+.25)/128.
    depths=np.r_[np.linspace(.655,2.07,96),old.coord(np.array([.0035,.002,.001,.0005,.00025,.00008]))]
    for t in depths:
        keep(RingRow(t,S.raw(t,angles),D.evaluate(t,angles),-base.ori,.955,np.array(cfg['actual_support_diagonal'])),angles)
    return {k:np.concatenate(v) for k,v in col.items()},slices,nbase,expected,rec


def centers(N,focus,protect):
    # Each open spherical cap, including its reflected partner, has positive
    # normal-space clearance from every unit normal with |N_y|<=protect.
    N=N.copy();N[:,1]=abs(N[:,1]);lat0=np.arcsin(protect)
    ans=[]
    def include(a,width,spacing):
        lat=np.arcsin(np.clip(a[1],-1,1))
        width=min(width,.82*(lat-lat0))
        if width<.024:return
        if any(a@v>np.cos(spacing*min(w,width)) for v,w in ans):return
        ans.append((a.copy(),width))
    for i in np.argsort(focus.max(axis=1))[::-1][::3]:
        if len(ans)>=85 or focus[i].max()<.96:break
        include(N[i],.23,.67)
    for w,n in ((.42,155),(.27,270)):
        for j in range(n):
            y=(j+.5)/n;phi=j*np.pi*(3-np.sqrt(5.));rr=np.sqrt(1-y*y)
            include(np.array([rr*np.cos(phi),y,rr*np.sin(phi)]),w,.73)
    return ans


def maps(data,caps):
    N,T,Z=data['N'],data['T'],data['Z'];rr=[];cc=[];blocks=[[] for _ in range(6)]
    for j,(a,width) in enumerate(caps):
        dots=N[:,0]*a[0]+abs(N[:,1])*a[1]+N[:,2]*a[2]
        h=1-np.cos(width);ids=np.flatnonzero(dots>1-h)
        if len(ids)==0:continue
        s=dots[ids];y=np.clip((s-1+h)/h,0.,1.);f=h*y**5/5
        fp=y**4;fpp=4*y**3/h;f0=f-fp*s
        A=np.broadcast_to(a,(len(ids),3)).copy();A[:,1]*=np.sign(N[ids,1])
        v=np.sum(A*T[ids],axis=1);w=np.sum(A*Z[ids],axis=1)
        walk=fp[:,None]*A+f0[:,None]*N[ids]
        rr.append(ids);cc.append(np.full(len(ids),j))
        for dest,part in zip(blocks,(f0+fpp*v*v,fpp*v*w,f0+fpp*w*w,*walk.T)):dest.append(part)
    r=np.concatenate(rr);c=np.concatenate(cc);sh=(len(N),len(caps))
    return [sparse.csr_matrix((np.concatenate(v),(r,c)),shape=sh) for v in blocks]


def evaluate(d,S,coef,slices,ray):
    aa,ab,bb=(s@coef for s in S[:3]);C=np.stack((aa,ab,ab,bb),axis=1).reshape(-1,2,2)
    X=d['X']+np.column_stack([s@coef for s in S[3:]])
    L=np.eye(2)+C@d['B'];E=L@d['E']
    det=np.linalg.det(L)
    if np.min(det)<=.1:return None
    B=d['B']@np.linalg.inv(L);B=(B+B.swapaxes(1,2))/2
    K,kv=np.linalg.eigh(B);G=E.swapaxes(1,2)@E;mean=np.empty_like(G)
    for sl in slices:mean[sl]=G[sl].mean(axis=0)
    eig,gv=aligned_vectors(G,mean)
    logs=abs(np.log(eig));focus=.955*abs(K)
    diam=2*np.linalg.norm(X,axis=1);support=(d['N']*(X-.955*d['N']))@ray
    return dict(X=X,B=B,E=E,G=G,eig=eig,gv=gv,kv=kv,K=K,logs=logs,focus=focus,diam=diam,
                support=support,det=det,vals=np.array([logs.max(),focus.max(),diam.max(),support.min(),det.min()]))


def select(val,data,peak,gap,count):
    order=np.argsort(val)[::-1];ans=[];seen=set()
    for i in order:
        if val[i]<peak-gap:break
        key=(int(data['depth'][i]/.025),int(32*data['theta'][i]/(2*np.pi)))
        if key in seen:continue
        ans.append(int(i));seen.add(key)
        if len(ans)>=count:break
    return ans


def pilot(d,S,now,c,slices,ray,active):
    n=len(c);rows=[];rhs=[]
    def add(v,b,epi=0.):
        arr=np.asarray(v).reshape(-1)
        rows.append(np.r_[arr,-arr,epi]);rhs.append(b)
    def comb(i,weight,bank=0):
        return sum(float(c)*S[bank+k].getrow(i).toarray().ravel() for k,c in enumerate(weight))
    focus=now['focus'].max(1);metric=now['logs'].max(1);diam=now['diam']
    for i in set(select(focus,d,focus.max(),.10,170)+active['focus']):
        vals,vec=now['K'][i],now['kv'][i]
        for j in range(2):
            for ang in (0.,-.35,.35):
                v=vec[:,j]*np.cos(ang)+vec[:,1-j]*np.sin(ang);b=now['B'][i]@v
                a=-2*comb(i,(v[0]*b[0],v[0]*b[1]+v[1]*b[0],v[1]*b[1]))
                add(a,1-.955**2*(b@b),-1.)
    for i in set(select(diam,d,diam.max(),.16,45)+active['diam']):
        X=now['X'][i];add(comb(i,2*X/np.linalg.norm(X),3),9.5498-diam[i])
    for i in select(-now['support'],d,-now['support'].min(),.04,28):
        add(-comb(i,d['N'][i]*ray,3),now['support'][i]-.025)
    # Linearized comparison on each true complete material orbit. The common
    # trial tensor is the Haar mean of its true first form at this step.
    mids=set(select(metric,d,metric.max(),.045,100)+active['metric'])
    ends=np.array([z.stop for z in slices]);cache={}
    for i in mids:
        j=int(np.argmax(now['logs'][i]));slid=int(np.searchsorted(ends,i,side='right'))
        if slid not in cache:
            sl=slices[slid];E=now['E'][sl];B=now['B'][sl];BE=B@E
            avg=[]
            for l,m in ((0,0),(0,1),(1,1)):
                ll=E[:,:,l];mm=E[:,:,m];bl=BE[:,:,l];bm=BE[:,:,m]
                xx=ll[:,0]*bm[:,0]+mm[:,0]*bl[:,0];yy=ll[:,1]*bm[:,1]+mm[:,1]*bl[:,1]
                xy=ll[:,0]*bm[:,1]+ll[:,1]*bm[:,0]+mm[:,0]*bl[:,1]+mm[:,1]*bl[:,0]
                avg.append(sum(np.asarray(w@Q[sl]).ravel() for w,Q in zip((xx,xy,yy),S[:3]))/len(E))
            cache[slid]=avg
        x=now['gv'][i,:,j];a=now['E'][i]@x;b=now['B'][i]@a
        gi=2*comb(i,(a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[1]*b[1]))
        av=cache[slid];dm=x[0]**2*av[0]+2*x[0]*x[1]*av[1]+x[1]**2*av[2]
        eig=now['eig'][i,j];g=np.sign(np.log(eig))*(gi/eig-dm)
        add(g,min(.30,metric.max()+.035)-metric[i])
    obj=np.r_[np.full(2*n,.00004),1.]
    opt=linprog(obj,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=[(0,.12)]*(2*n)+[(0,None)],method='highs')
    return (None,None) if not opt.success else (opt.x[:n]-opt.x[n:2*n],float(opt.x[-1]))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    data,slices,nbase,old,rec=field(inp,cfg);ray=np.array(cfg['actual_support_diagonal'])
    focus=.955*abs(np.linalg.eigvalsh(data['B']))
    hard=data['depth']<=.43;hard_peak=abs(data['N'][hard,1]).max()
    protect=max(.15,hard_peak+.01)
    cap=centers(data['N'],focus,protect);S=maps(data,cap);c=np.zeros(len(cap))
    now=evaluate(data,S,c,slices,ray)
    # Independent sign/scale audit. With fixed normals, the first-order
    # curvature change is -B C B and the updated first form uses L=I+C B.
    probe=np.unravel_index(now['focus'].argmax(),now['focus'].shape)[0]
    j=int(np.argmax(now['focus'][probe]));k=float(now['K'][probe,j]);v=now['kv'][probe,:,j]
    rng=np.random.default_rng(714);dr=rng.normal(size=len(c));dr/=np.linalg.norm(dr)
    H=np.array([[float((S[0].getrow(probe)@dr)[0]),float((S[1].getrow(probe)@dr)[0])],
                [float((S[1].getrow(probe)@dr)[0]),float((S[2].getrow(probe)@dr)[0])]])
    deriv=-k*k*(v@H@v);h=1e-5
    bb=data['B'][probe]
    def directional(t):
        bh=bb@np.linalg.inv(np.eye(2)+t*H@bb)
        return np.linalg.eigvalsh((bh+bh.T)/2)[j]
    error=abs((directional(h)-directional(-h))/(2*h)-deriv)
    print('SIGNED_NORMAL_CORRESPONDENCE_CURVATURE_AUDIT',float(error),float(deriv),flush=True)
    if error>2e-7:raise ArithmeticError(('fixed normal curvature derivative',error))
    if old is not None and np.max(abs(now['vals'][:4]-old[:4]))>2e-9:
        raise ArithmeticError(('restoring the previously accepted physical world',now['vals'],old))
    nz=np.asarray(sum(abs(v).sum(axis=1) for v in S)).ravel()
    if nz[hard].max()!=0:raise ArithmeticError('spherical controls move sampled protected shoulder')
    unseen=(nz==0)
    print('NORMAL_SPACE_COVERAGE_ON_THE_TRUE_PARENT',json.dumps(dict(
          values=now['vals'].tolist(),centers=len(cap),hard_Ny_max=hard_peak,protected=protect,
          max_focus_outside_controls=focus[unseen].max() if unseen.any() else 0.,
          active_within_controls=int(np.sum((focus.max(1)>1)&~unseen)),all_active=int(np.sum(focus.max(1)>1)))),flush=True)
    hist=[];active={key:[] for key in ('focus','diam','metric')}
    for it in range(22):
        if len(hist)>=cfg['iterations'] or now['vals'][1]<.9995:break
        step,epi=pilot(data,S,now,c,slices,ray,active)
        if step is None:print('NORMAL_SPACE_LINEAR_CONE_INFEASIBLE_AT_CURRENT_TRUST',flush=True);break
        worst=None;a0=now['vals'].copy()
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=evaluate(data,S,c+a*step,slices,ray)
            if trial is None:continue
            t=trial['vals']
            if t[1]<a0[1]-1e-5 and t[2]<9.55 and t[3]>.02 and t[0]<min(.30,a0[0]+.035):
                c=c+a*step;now=trial
                rec1=dict(number=len(hist)+1,alpha=a,phase_one=epi,values=t.tolist())
                print('ACTUAL_NORMAL_PRESERVING_WHOLE_IMAGE_STEP',json.dumps(rec1),flush=True);hist.append(rec1)
                np.savez_compressed(out/'actual-normal-sphere-field-and-complete-parent-provenance.npz',
                       coeff=c,centers=np.array([v for v,w in cap]),angular_width=np.array([w for v,w in cap]),
                       geom=t,parent_world_archive=cfg.get('transverse_archive',cfg['twenty_steps']))
                break
            if not worst:
                worst={k:select(v,data,v.max(),.1,55) for k,v in
                       (('focus',trial['focus'].max(1)),('diam',trial['diam']),('metric',trial['logs'].max(1)))}
        else:
            additions=0
            for k in active:
                prev=set(active[k]);prev.update((worst or {}).get(k,[]));additions+=len(prev)-len(active[k]);active[k]=sorted(prev)
            print('NEW_WHOLE_NORMAL_CONTACTS_AT_FIXED_WORLD',it,additions,flush=True)
            if additions==0:break
    (out/'true-normal-sphere-physical-changes.json').write_text(json.dumps(hist)+'\n')


if __name__=='__main__':
    main()
