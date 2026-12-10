"""Fit the initial vertical metric and every attained cap phase in one pair of finite Loewner windows."""
from pathlib import Path
import sys,json
import numpy as np
import clarabel
from scipy import sparse
from r940_transport_the_actual_recovered_initial_world_field_through_two_nonuniform_support_segments_under_its_own_true_metric import Model as Shared,mix,rot,rotation,ID,mesh,report
from r940_correct_the_complete_repaired_cap_with_positive_vertical_stretches_in_exact_gram_and_convex_finite_focal_pencils import Profile,Slice,Guard as HeightGuard,inverse_frame,inverse_frame_from_gram,err,pk,price,scan

class Whole:
    def __init__(self,root,aux):
        self.sh=Shared(root,aux);self.S=self.sh.S;self.end=self.sh.end;self.D=self.sh.D;self.r=self.D/10
        self.data=report(aux,'one-recovered-initial-sphere-through-the-two-actual-macro-support-segments.json')
        if abs(self.data['new_initial_D']-self.D)>2e-13 or not self.data['steps']:raise ValueError('missing acquired initial world or its macro extension')
        self.hot=self.sh.hot+[q['hot'] for s in self.data['trials'] for q in s['rows']]
        self.terminal=self.data['physical_end']
    def phase(self,t):
        for r in self.data['steps']:
            if t<=r['attained']+5e-15:
                a=np.clip((t-r['start'])/(r['goal']-r['start']),0,1)
                return r['c0']+a*(r['c']-r['c0']),mix(np.asarray(r['q0']),np.array(r['rotation']),a)
        return self.data['terminal_scale'],np.array(self.data['terminal_rotation'])
    def pole(self,G,t):
        M=self.sh;ep=G.seg.P.parent.source.patch.ep
        if t<M.start:
            C=sum((v@rot(t,M.start,k).T for k,v in zip(M.kinds,M.fields)))
            return M.W.poles(t,ep)+G.ep@C
        a,q=self.phase(t);return G.pole(t)+a*(G.ep@M.final)@rotation(q).T
    def evaluate(self,t,y,u):
        p=self.sh.group(y,u);a,q=self.phase(t);return p.field(t,a,q)

class Profiles(Profile):
    def time(self,t):
        q=super().time(t);return np.r_[1-sum(q),q]

class Set:
    def __init__(self,M,P,n,m,ts,shift,hot):
        self.M=M;self.P=P;self.ts=ts;self.y,self.u=mesh(M.sh.I.old,n,m,shift,hot)
        z=[[] for t in ts];pole=None
        for i in range(0,len(self.y),110):
            p=M.sh.group(self.y[i:i+110],self.u[i:i+110])
            if pole is None:pole=[M.pole(p,t) for t in ts]
            for k,t in enumerate(ts):
                a,q=M.phase(t);z[k].append(p.field(t,a,q))
        self.X=[np.concatenate(x) for x in z];L=inverse_frame(self.X[0][:,1:3]);self.rows=[Slice(x,L) for x in self.X]
        Lp=inverse_frame(pole[0]);self.poles=[]
        for a in pole:
            T=Lp@a;h=T[:,2];self.poles.append((T@T.T,np.outer(h,h)))
    def vals(self,C):
        c0=C[0];b0,d=self.P.basis(self.rows[0].z);H=self.rows[0].A+(b0@c0)[:,None,None]*self.rows[0].P
        Li=inverse_frame_from_gram(H);E=[];F=[];po=[]
        for j,(t,v) in enumerate(zip(self.ts,self.rows)):
            c=self.P.time(t)@C;B,D=self.P.basis(v.z);G=v.A+(B@c)[:,None,None]*v.P
            E.append(err(Li@G@Li.swapaxes(1,2)));_,focus=v.evaluate(self.P,c,self.M.r);F.append(focus)
            if j==0:po.append(0.);continue
            v0=np.r_[0.,c0];v1=np.r_[0.,c]
            A0,B0=self.poles[0];A1,B1=self.poles[j];pmax=0.
            for l in (v0.min(),v0.max()):
                U=inverse_frame_from_gram(A0+l*B0)
                for h in (v1.min(),v1.max()):pmax=max(pmax,err(U@(A1+h*B1)@U.T))
            po.append(float(pmax))
        return np.array(E),np.array(F),np.array(po)
    def vec(self,C):
        E,F,p=self.vals(C);return [max(float(E.max()),float(p.max())),float(F.max())]

def rolling_rows(bank,j,ids,P,C,trust):
    from scipy.spatial import cKDTree
    X=bank.X[j];r=bank.M.r;t=bank.ts[j];tm=P.time(t);c=tm@C
    Y=P.position(X,c,8);Y0=Y[:,0];N=np.cross(Y[:,1],Y[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    J=X[:,0];n=np.cross(X[:,1],X[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    tree=cKDTree(Y0);chosen=set()
    for sg in (-1,1):
        _,near=tree.query(Y0[ids]+sg*r*N[ids],k=11)
        for i,nearby in zip(ids,near):
            A=Y0[nearby]-Y0[i];d=(A*A).sum(axis=1);v=np.where(d>1e-8,2*r*sg*(A@N[i])/np.maximum(d,1e-25),-np.inf)
            k=int(np.argmax(v))
            if v[k]>.77:chosen.add((int(i),int(nearby[k])))
    low=max(.55,1+min(0.,c.min())-trust);hi=min(1.5,1+max(0.,c.max())+trust)
    l,m=np.sqrt(low),np.sqrt(hi);slope=1/(l+m);xi=(1/l+1/m)/4;delta=(1/l-1/m)/4
    for i,k in chosen:
        od=J[k]-J[i];dz=od[2];p=float(J[i,2]);q=float(J[k,2])
        b,_=P.basis(np.array([p]));bp=b[0];vp=1+bp@c;hr=np.sqrt(vp)
        sl=max(.55,vp-trust);su=min(1.5,vp+trust);sr=np.sqrt(sl);sb=np.sqrt(su)
        dlow=np.sqrt((1-n[i,2]**2)*sl+n[i,2]**2)
        den=float(od@od);k0=float(n[i]@od);weight=float(n[i,2]*dz*dz)
        cuts=[0.,1.]
        if abs(dz)>1e-15:
            cuts+=sorted(set(float((h-p)/dz) for h in P.knots if 0<(h-p)/dz<1))
            cuts=sorted(cuts)
        mean=np.zeros(P.n);davg=np.zeros(P.n)
        for aa,bb in zip(cuts,cuts[1:]):
            h=(bb-aa)/2;mid=(aa+bb)/2;u=mid+h*np.array([-1.,1.])/np.sqrt(3)
            B,D=P.basis(p+u*dz);mean+=h*B.sum(axis=0);davg+=h*((1-u[:,None])*D).sum(axis=0)
        # Each piece has cubic mean or cubic weighted derivative, so the two-node rule is exact in real arithmetic.
        # Express the chord relative to its squared length before installing the linear solver rows.
        meanh=np.sqrt(max(.55,1+mean@c));Jch=2*meanh*slope*dz*dz*mean
        chord=od[:2]@od[:2]+dz*dz*(2*meanh*(l+slope*(1+mean@c-low))-meanh**2)
        td=P.Bd.t;dc=P.Bd.c;deg=P.Bd.k;indices=[s for s in range(len(td)-deg-1) if td[s]<=max(p,q) and td[s+deg+1]>=min(p,q)]
        if not indices:indices=[0]
        for sign in (-1.,1.):
            coef=sign*2*r*k0
            if coef>=0:hbase=sr+(vp-sl)/(sb+sr);hs=1/(sb+sr)
            else:hbase=hr;hs=.5/hr
            val=dlow*chord+coef*hbase+sign*2*r*weight*xi*(davg@c)
            grad=dlow*Jch+coef*hs*bp+sign*2*r*weight*xi*davg
            for a in indices:
                for side in (-1.,1.):
                    D=dc[a];e=r*abs(weight)*delta*side
                    yield (val-e*(D@c))/den,tm[:,None]*(grad-e*D)/den

def cone_step(P,C,sets,eps,trust,r):
    n=C.size;dim=n+2;bl=[];rhs=[];cones=[]
    def put(a,b,cone):
        bl.append(sparse.csc_matrix(-a));rhs.extend(np.ravel(b));cones.append(cone)
    def soc(m,p,d,slot):
        z=np.zeros((3,dim))
        for v,w in zip(p,d):z[:,:n]+=pk(v)[:,None]*w.ravel()[None,:]
        z[0,n+slot]=1.;put(z,pk(m),clarabel.SecondOrderConeT(3))
    for bank,active in sets:
        z0=bank.rows[0];w0=P.time(0.)
        for j,(t,ss) in enumerate(zip(bank.ts,active)):
            ids=np.array(sorted(ss),int);o=bank.rows[j];w=P.time(t);c=w@C
            for value,jac in rolling_rows(bank,j,ids,P,C,trust):
                a=np.zeros((1,dim));a[0,:n]=jac.ravel();a[0,n+1]=1.
                put(a,[value],clarabel.NonnegativeConeT(1))
            b,d=P.basis(o.z[ids]);a0,_=P.basis(z0.z[ids]);v=1+b@c;dv=d@c
            for h,i in enumerate(ids):
                x=v[h];nz=o.nz[i];Z=o.P[i];G=o.A[i]+(x-1)*Z
                va=1+a0[h]@C[0];H=z0.A[i]+(va-1)*z0.P[i]
                J=w[:,None]*b[h];D=w[:,None]*d[h];J0=w0[:,None]*a0[h]
                if j:
                    soc((1+eps)*H-G,[(1+eps)*z0.P[i],-Z],[J0,J],0)
                    soc(G-(1-eps)*H,[Z,-(1-eps)*z0.P[i]],[J,J0],0)
                a=nz*nz;lo=max(.55,x-trust);hi=min(1.5,x+trust)
                def fun(y):return np.sqrt((1-a)*y*y+a*y)
                sx=fun(x);sp=(2*(1-a)*x+a)/(2*sx);sl=(fun(hi)-fun(lo))/(hi-lo);ell=fun(lo)+sl*(x-lo)
                for sign in (-1,1):
                    rr=sign*r;cur=ell*(o.A[i]-Z)+x*sx*Z+rr*(x*o.B[i]+.5*dv[h]*nz*Z)
                    slope=sl*(o.A[i]-Z)+(sx+x*sp)*Z+rr*o.B[i]
                    soc(cur,[slope,.5*rr*nz*Z],[J,D],1)
    lo=np.full(C.shape,-.43);hi=np.full(C.shape,.45);hi[0]=0.
    for sign,B in ((1,C-lo),(-1,hi-C)):
        A=sparse.hstack((sign*sparse.eye(n),sparse.csc_matrix((n,2))));put(A,np.minimum(trust,B.ravel()),clarabel.NonnegativeConeT(n))
    A=np.zeros((2,dim));A[:,n:]=np.eye(2);put(A,[0.,0.],clarabel.NonnegativeConeT(2))
    s=clarabel.DefaultSettings();s.verbose=False;s.max_iter=110
    ans=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.002),0.,0.],format='csc'),np.r_[np.zeros(n),1.,12.],
           sparse.vstack(bl,format='csc'),np.array(rhs),cones,s).solve()
    return np.array(ans.x[:n]).reshape(C.shape) if str(ans.status) in ('Solved','AlmostSolved') else None

def active(B,C,num):
    E,F,p=B.vals(C);return [set(np.argsort(e)[-num:])|set(np.argsort(f)[-num:]) for e,f in zip(E,F)]
def track(M,P,C,seed,lo,hi):
    _,t,y,u=seed;best=-1.;t=float(np.clip(t,lo,hi))
    for k in range(4):
        s=.51**k;aa=np.unique(np.clip(np.r_[y+s*.009*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7))
        bb=u+s*.055*np.arange(-1,2);a,b=np.meshgrid(aa,bb,indexing='ij');p=M.sh.group(a.ravel(),b.ravel())
        z0=P.position(p.left,C[0],14)
        for tt in np.unique(np.clip(t+s*(hi-lo)/3*np.arange(-1,2),lo,hi)):
            sc,q=M.phase(tt);Y=P.position(p.field(tt,sc,q),P.time(tt)@C,14)
            _,_,F=price(np.stack((z0,Y)),M.r);i=int(F[-1].argmax())
            if F[-1,i]>best:best,t,y,u=float(F[-1,i]),float(tt),float(a.ravel()[i]),float(b.ravel()[i])
    return [best,t,y,u]

def audit(M,P,B,C,oldseeds):
    Y0=P.position(B.X[0],C[0],14);guard=HeightGuard(M,P,C);init=None;rows=[];accepted=[];g0=0.;error=0.
    e,f,pole=B.vals(C)
    for j,t in enumerate(B.ts):
        p=P.time(t)@C;Y=P.position(B.X[j],p,14);Yhi=P.position(B.X[j][::max(1,len(Y0)//31)],p,22)
        error=max(error,float(abs(Yhi[:,0]-Y[::max(1,len(Y0)//31),0]).max()))
        row,v,k=price(np.stack((Y0,Y)),M.r,True)
        measured=max(float(abs(v-e[j]).max()),float(abs(k[-1]-f[j]).max()))
        if measured>5e-8 or error>1e-9:raise ArithmeticError(('actual physical height versus both pencils',measured,error))
        ordinary=max(x[0] for x in row['held_ordinary_and_opposite']);opp=min(x[1] for x in row['held_ordinary_and_opposite'])
        if ordinary>=1.000003:
            if init is None:init=scan(guard,0.,Y0,B.y,B.u,guard.seam(0.),True)
            now=scan(guard,t,Y,B.y,B.u,guard.seam(t),True);ordinary=max(init['stable'],now['stable'])*M.r/(M.S.world.D/10)
        N=np.cross(Y[:,1],Y[:,2]);mirror=float(min(Y[:,0,2]-M.r*abs(N[:,2])/np.linalg.norm(N,axis=1)))
        i=int(k[-1].argmax());hit=[float(k[-1,i]),float(t),float(B.y[i]),float(B.u[i])]
        lo=B.ts[max(0,j-1)];q=track(M,P,C,hit,float(lo),float(t))
        if t>=M.sh.start:
            for x in oldseeds[:2]:q=max(q,track(M,P,C,[0.,t,x[2],x[3]],float(lo),float(t)))
        focus=max(max(row['focal']),q[0]);g=max(row['peak'],pole[j]);sp=min(row['support'])
        z=dict(t=float(t),macro=float(M.sh.coord(t)) if t>=M.sh.start else float(t),g=float(g),f=float(focus),ordinary=float(ordinary),opposite=float(opp),mirror=mirror,support=float(sp),hit=q)
        rows.append(z)
        if focus>=1 or ordinary>=1.000003 or opp<.999997 or sp<=M.r or mirror<0:break
        g0=max(g0,g);accepted.append(z)
    return dict(rows=rows,accepted_end=(accepted[-1]['t'] if accepted else None),macro=(accepted[-1]['macro'] if accepted else None),
                prefix_g=float(g0),quad_error=error)

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Whole(root,aux);k=np.unique(np.r_[0,.031,.067,.101,.132,.15,.1575,.1635,.1655,M.terminal,M.sh.breakpoint,M.end])
    P=Profiles(k);C=np.zeros((len(k),P.n));S=sorted(M.hot,reverse=True)[:14];ts=np.unique(np.r_[k,(k[:-1]+k[1:])/2,.160194809375,.1673,.171,.174,.177])
    W=Set(M,P,20,32,k,.307,S[:8]);H=Set(M,P,28,43,ts,.619,S);s1=active(W,C,7);s2=active(H,C,3)
    def summary(C):
        a=W.vec(C);b=H.vec(C);return np.maximum(a,b)
    start=summary(C);current=start;trust=.035;series=[C.copy()];log=[]
    def merit(v):return v[0]+12*max(0.,v[1]-.998)
    print('TRUE SHARED INITIAL PROFILE INCLUDING ZERO PHASE',start,'REFERENCE D BOUND',M.D,'OLD CHECKED Q',M.data['axis_coordinate'],flush=True)
    for it in range(15):
        ep=max(.004,current[0]*(.90 if it%2==0 else .97));dx=cone_step(P,C,[(W,s1),(H,s2)],ep,trust,M.r)
        if dx is None:trust*=.62;continue
        best=None
        for l in range(7):
            a=C+2.**-l*dx;a[0]=np.minimum(a[0],0.);v=summary(a)
            for B,ids in ((W,s1),(H,s2)):
                extra=active(B,a,2)
                for h,hh in zip(ids,extra):h.update(hh)
            if merit(v)>=merit(current)-3e-8:continue
            if best is None or merit(v)<merit(best[0]):best=v,a,l
        if best is None:
            trust*=.52
            if trust<.00028:break
            continue
        current,C,l=best;series.append(C.copy());trust=min(.071,trust*1.21)
        np.savez_compressed(out/('actual-shared-initial-height-step-%02d.npz'%(len(series)-1)),coeff=C,time=k,knots=P.knots,source_diameter_bound=M.D)
        log.append([it,l,*current,float(C[0].min()),float(C.min()),float(C.max())]);print('TRUE INITIAL AND EVERY PHASE METRIC STEP',log[-1],flush=True)
    ft=np.unique(np.r_[ts,np.linspace(0.,M.end,26),np.linspace(M.sh.start,M.end,19),.15831,.16008,.16168,.16248,.1631])
    F=Set(M,P,49,73,ft,.471,S);vals=[F.vec(a) for a in series];order=sorted(range(1,len(series)),key=lambda i:merit(vals[i]))
    records=[];choice=None;rank=None
    for i in [0]+order[:5]:
        D=audit(M,P,F,series[i],S);records.append([i,D]);end=D['accepted_end']
        print('INDEPENDENT CONTRACTED INITIAL METRIC AND MACRO PREFIX',i,end,D['macro'],D['prefix_g'],D['rows'][-1],flush=True)
        if end is None or not i:continue
        base=records[0][1];base_end=base['accepted_end'] if base['accepted_end'] is not None else -1
        if end<M.terminal-1e-13 or (end<=base_end+1e-12 and D['prefix_g']>=base['prefix_g']-2e-8):continue
        value=(end,-D['prefix_g'])
        if rank is None or value>rank:
            rank=value;choice=i;np.savez_compressed(out/'selected-one-shared-initial-and-all-phase-positive-height-profiles.npz',coeff=series[i],time=k,knots=P.knots,source_diameter_bound=M.D,end=end)
    (out/'single-physical-initial-profile-and-real-macro-time-sections.json').write_text(json.dumps(dict(D_upper=M.D,
          radius=M.r,work=log,selected=choice,records=records,fine=vals,times=ft.tolist(),sites=len(F.y))))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
