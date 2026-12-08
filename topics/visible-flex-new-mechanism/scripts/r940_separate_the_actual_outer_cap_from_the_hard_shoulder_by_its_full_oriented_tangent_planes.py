"""Distinguish tangent planes with the same normal by their signed support heights."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from actual_closed_waist import restored_gamma
from joined_material import member
from normal_world import field,maps,evaluate,select,aligned_vectors


class Seat:
    def __init__(self,inp,period,depth=.45):
        self.y=1.08+depth/2
        self.period=period
        self.gamma=restored_gamma(inp,period,dict(waist_parameters=[0.,0.]))
        self.s=np.linspace(0.,period,16385)
        _,t,_=self.gamma(self.s)
        self.angle=np.unwrap(np.arctan2(-t[:,0],t[:,2]))
        if not np.all(np.diff(self.angle)>0):raise ArithmeticError('waist Gauss lift lost order')
        self.angle[-1]=self.angle[0]+2*np.pi

    def evaluate(self,d):
        X,N=d['X'],d['N'];rho=np.hypot(N[:,0],N[:,2])
        theta=np.arctan2(N[:,2],N[:,0])
        theta=self.angle[0]+(theta-self.angle[0])%(2*np.pi)
        s=np.interp(theta,self.angle,self.s)
        for _ in range(3):
            G,T,acc=self.gamma(s);want=np.arctan2(-T[:,0],T[:,2]);diff=np.arctan2(np.sin(want-theta),np.cos(want-theta))
            k=np.linalg.norm(acc,axis=1);s=(s-diff/k)%self.period
        G,T,acc=self.gamma(s);G[:,1]=self.y
        want=np.arctan2(-T[:,0],T[:,2]);err=np.arctan2(np.sin(want-theta),np.cos(want-theta))
        if np.max(abs(err))>5e-9:raise ArithmeticError(('support inverse',abs(err).max()))
        delta=np.sum((X-G)*N,axis=1)
        v=X-G-delta[:,None]*N
        deriv=1/(np.maximum(.001,rho)*np.linalg.norm(acc,axis=1))
        return delta,v,T,deriv


def candidates(d,q,seat,hard):
    n=d['N'];delta=q[0];lat=np.arcsin(np.clip(n[:,1],-1.,1.))
    ymin=max(.003,float(n[hard,1].max())+.0015)
    low=min(-.13,float(delta[hard].min())-.006);high=max(.06,float(delta[hard].max())+.006)
    scores=.955*abs(np.linalg.eigvalsh(d['B'])).max(1)
    modes=[]
    for kind,limit in ((0,120),(1,200)):
        count=0
        for i in np.argsort(scores)[::-1][::2]:
            if scores[i]<.975:break
            if kind==0:
                width=min(.34,.82*(lat[i]-np.arcsin(ymin)));hw=1.;height=0.
            else:
                dist=max(low-delta[i],delta[i]-high)
                hw=min(.40,.78*dist);height=delta[i]
                width=min(.24,1.19-abs(lat[i]))
                if hw<.012:continue
            if width<.022:continue
            if any(k==kind and n[i]@a>np.cos(.65*min(w,width)) and
                   (not kind or abs(height-z)<.65*min(H,hw)) for a,w,k,z,H in modes):continue
            modes.append((n[i].copy(),width,kind,height,hw));count+=1
            if count==limit:break
    return modes,(ymin,low,high)


def transport_maps(d,q,modes):
    n,T,Z=d['N'],d['T'],d['Z'];delta,V,Tg,cs=q
    rr=[];cc=[];blocks=[[] for _ in range(7)]
    for j,(a,width,kind,height,hw) in enumerate(modes):
        sn=n@a;h=1-np.cos(width)
        live=sn>1-h
        if kind:live&=abs(delta-height)<hw
        i=np.flatnonzero(live)
        if not len(i):continue
        y=np.clip((sn[i]-1+h)/h,0.,1.);f=h*y**5/5;fp=y**4;fpp=4*y**3/h
        if kind:
            x=(delta[i]-height)/hw;d0=1-x*x
            g=d0**5;gp=-10*x*d0**4/hw;gpp=(-10*d0**4+80*x*x*d0**3)/hw**2
        else:g=np.ones(len(i));gp=np.zeros(len(i));gpp=gp
        x=T[i]@a;z=Z[i]@a
        vt=(T[i]*V[i]).sum(1);vz=(Z[i]*V[i]).sum(1)
        gt=(T[i]*Tg[i]).sum(1);gz=(Z[i]*Tg[i]).sum(1)
        f0=f-sn[i]*fp
        diag=f0*g-f*gp*delta[i]
        P=fp[:,None]*a+(f0[:,None]*n[i])
        D=g[:,None]*P+(f*gp)[:,None]*V[i]
        def k(x0,x1,v0,v1,g0,g1):
            return fpp*g*x0*x1-f*gp*cs[i]*g0*g1+fp*gp*(x0*v1+v0*x1)+f*gpp*v0*v1
        A=diag+k(x,x,vt,vt,gt,gt)
        B=k(x,z,vt,vz,gt,gz)
        C=diag+k(z,z,vz,vz,gz,gz)
        rr.append(i);cc.append(np.full(len(i),j))
        for dest,v in zip(blocks,(A,B,C,*D.T,f*gp)):dest.append(v)
    if not rr:return [sparse.csr_matrix((len(n),len(modes))) for _ in blocks]
    rows=np.concatenate(rr);cols=np.concatenate(cc)
    return [sparse.csr_matrix((np.concatenate(v),(rows,cols)),shape=(len(n),len(modes))) for v in blocks]


def current(d,S,c,sl,ray):
    aa,ab,bb=(s@c for s in S[:3]);C=np.stack((aa,ab,ab,bb),axis=1).reshape(-1,2,2)
    D=np.column_stack([s@c for s in S[3:6]])
    X=d['X']+D;scale=1+S[6]@c
    L=scale[:,None,None]*np.eye(2)+C@d['B'];det=np.linalg.det(L)
    if det.min()<.12 or scale.min()<.12:return None
    Linv=np.linalg.inv(L);E=L@d['E'];B=d['B']@Linv;B=(B+B.swapaxes(1,2))/2
    k,kv=np.linalg.eigh(B);G=E.swapaxes(1,2)@E;mean=np.empty_like(G)
    for h in sl:mean[h]=G[h].mean(axis=0)
    eig,gv=aligned_vectors(G,mean)
    logs=abs(np.log(eig));focus=.955*abs(k);diam=2*np.linalg.norm(X,axis=1);sp=(d['N']*(X-.955*d['N']))@ray
    vals=np.array([logs.max(),focus.max(),diam.max(),sp.min(),det.min(),scale.min()])
    return dict(X=X,B=B,E=E,kv=kv,gv=gv,eig=eig,logs=logs,focus=focus,diam=diam,support=sp,vals=vals,Linv=Linv)


def solve(d,S,b,slices,ray,c,mem,cap):
    A=[];rhs=[];n=len(c)
    def add(g,value,obj=0.):
        A.append(np.r_[g,-g,obj]);rhs.append(value)
    def grad(i,weights,ids):
        return sum(w*S[j].getrow(i).toarray().ravel() for w,j in zip(weights,ids))
    focus=b['focus'].max(1);metric=b['logs'].max(1);diam=b['diam']
    for i in set(select(focus,d,focus.max(),.10,175)+mem['focus']):
        q=b['kv'][i]
        for j in range(2):
            for angle in (0.,.4,-.4):
                x=q[:,j]*np.cos(angle)+q[:,1-j]*np.sin(angle);y=b['B'][i]@x
                g=grad(i,(x[0]*y[0],x[0]*y[1]+x[1]*y[0],x[1]*y[1],x@b['Linv'][i]@x),(0,1,2,6))
                add(-2*g,1-.955**2*(y@y),-1.)
    for i in set(select(diam,d,diam.max(),.12,55)+mem['diam']):
        X=b['X'][i];add(grad(i,2*X/np.linalg.norm(X),(3,4,5)),9.5498-diam[i])
    for i in select(-b['support'],d,-b['support'].min(),.04,28):
        add(-grad(i,d['N'][i]*ray,(3,4,5)),b['support'][i]-.025)
    ends=np.array([s.stop for s in slices]);cache={}
    for i in set(select(metric,d,metric.max(),.05,120)+mem['metric']):
        row=int(np.searchsorted(ends,i,side='right'));sl=slices[row]
        if row not in cache:
            E=b['E'][sl];B=b['B'][sl];BE=B@E;E0=d['E'][sl];av=[]
            for l,m in ((0,0),(0,1),(1,1)):
                x=E[:,:,l];y=E[:,:,m];bx=BE[:,:,l];by=BE[:,:,m]
                w0=x[:,0]*by[:,0]+y[:,0]*bx[:,0];w2=x[:,1]*by[:,1]+y[:,1]*bx[:,1]
                w1=x[:,0]*by[:,1]+x[:,1]*by[:,0]+y[:,0]*bx[:,1]+y[:,1]*bx[:,0]
                w3=np.sum(x*E0[:,:,m]+y*E0[:,:,l],axis=1)
                av.append(sum(np.asarray(v@S[j][sl]).ravel() for j,v in zip((0,1,2,6),(w0,w1,w2,w3)))/len(E))
            cache[row]=av
        k=int(np.argmax(b['logs'][i]));y=b['gv'][i,:,k];x=b['E'][i]@y;v=b['B'][i]@x;v0=d['E'][i]@y
        g=2*grad(i,(x[0]*v[0],x[0]*v[1]+x[1]*v[0],x[1]*v[1],x@v0),(0,1,2,6))
        av=cache[row];diff=y[0]**2*av[0]+2*y[0]*y[1]*av[1]+y[1]**2*av[2]
        eig=b['eig'][i,k]
        add(np.sign(np.log(eig))*(g/eig-diff),cap-metric[i])
    opt=linprog(np.r_[np.full(2*n,.00007),1.],A_ub=np.array(A),b_ub=np.array(rhs),
          bounds=[(0,.10)]*(2*n)+[(0,None)],method='highs')
    return (None,None) if not opt.success else (opt.x[:n]-opt.x[n:2*n],float(opt.x[-1]))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    d,sl,_,_,_=field(inp,cfg);ray=np.array(cfg['actual_support_diagonal'])
    with np.load(member(inp/str(cfg['normal_archive']),'actual-normal-sphere-field-and-complete-parent-provenance.npz')) as f:
        caps=list(zip(f['centers'],f['angular_width']));coef=f['coeff'];saved=f['geom']
    old=evaluate(d,maps(d,caps),coef,sl,ray)
    if max(abs(old['vals']-saved))>3e-10:raise ArithmeticError(('normal parent',old['vals'],saved))
    d.update(X=old['X'],E=old['E'],B=old['B'])
    del old
    with np.load(member(inp/str(cfg['parent_archive']),cfg['parent_member'])) as f:
        waist_period=float(f['arc_constants'][1])*2*np.pi
    seat=Seat(inp,waist_period);q=seat.evaluate(d);hard=d['depth']<=.43
    modes,guard=candidates(d,q,seat,hard)
    S=transport_maps(d,q,modes);c=np.zeros(len(modes));b=current(d,S,c,sl,ray)
    nz=np.asarray(sum(abs(v).sum(axis=1) for v in S)).ravel()
    if nz[hard].max()!=0:raise ArithmeticError('controls meet protected samples')
    unseen=nz==0
    counts=dict(full=b['vals'].tolist(),hard_signed_ny=[float(d['N'][hard,1].min()),float(d['N'][hard,1].max())],
              hard_contact_heights=[float(q[0][hard].min()),float(q[0][hard].max())],guard=guard,
              centers_by_type=[sum(m[2]==i for m in modes) for i in range(2)],
              active=int((b['focus'].max(1)>1).sum()),covered_active=int(((b['focus'].max(1)>1)&~unseen).sum()),
              unavoidable_sampled_focal=float(b['focus'][unseen].max()) if unseen.any() else 0.)
    print('SIGNED_TANGENT_PLANE_COVERAGE_AND_RESTORED_THIRTY_EIGHTH_WORLD',json.dumps(counts),flush=True)
    # Use a nonzero height-dependent mode to check the exact spatial derivative
    # against a varying point and normal. The tangent coordinate in S changes
    # through the true support-point inverse at both shifted normals.
    ids=np.flatnonzero(np.asarray(abs(S[6]).sum(axis=1)).ravel()>1e-6)
    if len(ids):
        i=ids[len(ids)//3];take=np.array([i]);sub={k:v[take].copy() for k,v in d.items()}
        rng=np.random.default_rng(909);vec=rng.normal(size=len(c));vec/=np.linalg.norm(vec)
        ds=np.array([.6,.8]);N,T,Z=d['N'][i],d['T'][i],d['Z'][i];dv=d['B'][i]@ds
        tang=ds[0]*T+ds[1]*Z;dn=dv[0]*T+dv[1]*Z;h=2e-6
        walk=[]
        for sign in (1,-1):
            z={k:v.copy() for k,v in sub.items()};z['X']+=sign*h*tang
            z['N']+=sign*h*dn;z['N']/=np.linalg.norm(z['N'],axis=1)[:,None]
            zq=seat.evaluate(z);ss=transport_maps(z,zq,modes)
            walk.append(z['X'][0]+np.array([(b0@vec)[0] for b0 in ss[3:6]]))
        H=np.array([[float((S[0].getrow(i)@vec)[0]),float((S[1].getrow(i)@vec)[0])],
                    [float((S[1].getrow(i)@vec)[0]),float((S[2].getrow(i)@vec)[0])]])
        v=(1+float((S[6].getrow(i)@vec)[0]))*ds+H@dv
        fd=(walk[0]-walk[1])/(2*h);err=np.linalg.norm(fd-v[0]*T-v[1]*Z)
        print('INDEPENDENT_WORLD_TANGENT_OF_NONZERO_PLANE_HEIGHT_CONTROL',i,err,flush=True)
        if err>1e-5:raise ArithmeticError(('plane-height derivative',err))
    hist=[];mem={k:[] for k in ('focus','metric','diam')}
    for it in range(25):
        if len(hist)>=cfg['iterations'] or b['vals'][1]<.9995:break
        old=b['vals'];cap=min(.33,old[0]+.04);step,epi=solve(d,S,b,sl,ray,c,mem,cap)
        if step is None:print('PLANE_HEIGHT_LINEAR_CONE_INFEASIBLE',it,flush=True);break
        missed={}
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=current(d,S,c+a*step,sl,ray)
            if trial is None:continue
            values=trial['vals']
            if values[1]<old[1]-1e-5 and values[2]<9.55 and values[3]>.02 and values[0]<=cap:
                c+=a*step;b=trial;item=dict(number=len(hist)+1,alpha=a,phase_one=epi,values=values.tolist());hist.append(item)
                print('ACCEPTED_REAL_ORIENTED_TANGENT_PLANE_WORLD',json.dumps(item),flush=True)
                np.savez_compressed(out/'actual-tangent-plane-support-field-on-the-thirty-eighth-world.npz',
                    coefficients=c,centers=np.array([m[0] for m in modes]),parameters=np.asarray([m[1:] for m in modes]),
                    guard=guard,values=values)
                break
            if not missed:
                missed={k:select(v,d,v.max(),.1,54) for k,v in
                    (('focus',trial['focus'].max(1)),('metric',trial['logs'].max(1)),('diam',trial['diam']))}
        else:
            changes=0
            for k in mem:
                prev=set(mem[k]);prev.update(missed.get(k,[]));changes+=len(prev)-len(mem[k]);mem[k]=sorted(prev)
            print('ACTUAL_HEIGHT_CONTACT_EXCHANGE',it,changes,flush=True)
            if not changes:break
    (out/'oriented-plane-coverage-and-actual-world-steps.json').write_text(json.dumps(dict(initial=counts,steps=hist))+'\n')


if __name__=='__main__':
    main()
