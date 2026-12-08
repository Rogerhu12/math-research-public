"""New whole-world fields centered around the material meridians of the
geometry-repaired torus. All focal and two-foot loads are evaluated on the
actual composed surface. Both original global and new local coefficients may
move time zero. The 113-time held pass retains the entire geometry margin."""
import json,pathlib,gc
import numpy as np
import scipy.sparse as sp
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import clarabel
import r940_repair_the_actual_sixteenth_torus_by_geometry_alone_and_locate_true_two_foot_rolling_radii as repair
m=repair.mod;pa=m.pa;TAU=pa.TAU
R=.954
class Base(m.PeriodicMovie):
    def __init__(self,*args,blend,scale,raw=False):
        super().__init__(*args);self.blend=blend;self.scale=scale;self.raw=raw
    def alpha(self,v,j):
        a=super().alpha(v,j);x=self.O[j].h/.7;l=float(repair.Hphi(x)@self.scale)
        a[:39]*=l*(1-self.blend*(1-x)**2)
        a[[0,4,8]]+=4*(l-1)
        if self.raw:a[39:]=0.
        return a
def temporal(h):
    x=h/.7;p=4*x*(1-x)
    return np.array([1,x,p,p*(2*x-1)])
def phys(X,P,S):
    d=X[:,None,:]-P[None];w2=S**2
    ga=np.exp(-np.sum(d*d,2)/(2*w2))
    phi=np.column_stack((X/4,ga))
    grad=np.concatenate((np.broadcast_to(np.eye(3)[None]/4,(len(X),3,3)),-d*(ga/w2)[...,None]),axis=1)
    return phi,grad,d,ga
def hess(d,g,S,U,V):
    p=np.sum(d*U[:,None],2);q=np.sum(d*V[:,None],2)
    h=g*(p*q/S**4-np.sum(U*V,axis=1)[:,None]/S**2)
    return np.column_stack((np.zeros((len(h),3)),h))
def eval_world(W,c,centers,S,curv):
    X=W[:,0];phi,g,d,ga=phys(X,centers,S);Y=X+phi@c
    T0=W[:,1:3];M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,c)
    T=T0@M.swapaxes(1,2);GG=T@T.swapaxes(1,2);pack=GG[:,(0,0,1),(0,1,1)]
    if not curv:return Y,pack
    N0=np.cross(T0[:,1],T0[:,0]);N0/=np.linalg.norm(N0,axis=1)[:,None]
    inv=np.linalg.inv(M);n=pa.apply(inv.swapaxes(1,2),N0);n/=np.linalg.norm(n,axis=1)[:,None]
    H=[]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        acc=pa.apply(M,W[:,3+k])+hess(d,ga,S,T0[:,i],T0[:,j])@c
        H.append(np.sum(n*acc,1))
    H=np.stack([H[0],H[1],H[1],H[2]],axis=1).reshape(-1,2,2)
    ic=np.linalg.inv(np.linalg.cholesky(GG));k,ev=np.linalg.eigh(ic@H@ic.swapaxes(1,2))
    return Y,pack,n,k,ev.swapaxes(1,2)@ic@T,inv,phi,g,d,ga
def collect_balls(y,n,keep_rows=False):
    tree=[cKDTree(y),cKDTree(y+R*n),cKDTree(y-R*n)];out=[];rads=[]
    for a,b,g in [(1,0,0),(-1,0,1),(1,-1,2)]:
        d,ii=tree[1 if b>0 else 2 if b<0 else 0].query(y+a*R*n,k=6)
        i=np.repeat(np.arange(len(y)),6);j=ii.ravel();dd=d.ravel()
        ok=(i!=j)&(dd<R*abs(a-b)+.025);i=i[ok];j=j[ok]
        dx=y[i]-y[j];length=np.linalg.norm(dx,axis=1);ok=length>.015;i=i[ok];j=j[ok];dx=dx[ok];length=length[ok]
        rr=repair.radii(dx,n[i],n[j],g);rads.append(float(rr.min(initial=100)))
        if keep_rows and len(rr):
            ix=np.argpartition(rr,min(len(rr)-1,120))[:min(len(rr),120)]
            out.append((a,b,i[ix],j[ix],length[ix]))
    return rads,out

class Snapshot:
    def __init__(self,P,times,nx,nu,book,sites,raw=False,stagger=False):
        self.times=times;self.nx=nx;self.nu=nu;self.width=sites[:,2];self.nb=len(sites)+3
        self.block=self.nb*3;self.nvar=4*self.block;self.controls=np.r_[np.full(3,.030),np.full(len(sites),.046)]
        self.W=[];self.centers=[];self.weights=np.array([temporal(h) for h in times])
        for h in times:
            o=pa.RegularOracle(P,h,-.495*h,6);obj=Base([o],nx,nu,P[3],blend=book['blend'],scale=book['scale'])
            if stagger:
                obj.s=(obj.s+.4*P[3]/nx)%P[3];obj.u=(obj.u+.3*TAU/nu)%TAU
            s,u=obj.s,obj.u
            obj.s=sites[:,0]*P[3];obj.u=sites[:,1]*TAU;obj.B=m.prev.moments(obj.s,obj.u,P[3])
            self.centers.append(obj.composed(0,book['parent'],np.arange(len(sites)))['world'])
            obj.s=s;obj.u=u;obj.B=m.prev.moments(s,u,P[3]);obj.raw=raw
            self.W.append(obj.six(0,book['parent'],np.arange(nx*nu)))
    def coef(self,v,j):
        return self.controls[:,None]*(self.weights[j]@v.reshape(4,-1)).reshape(self.nb,3)
    def expand(self,l,j):
        z=(l*self.controls[None,:,None]).reshape(len(l),self.block)
        return np.kron(self.weights[j],z)
    def state(self,v,j,ids,curv):
        return eval_world(self.W[j][ids],self.coef(v,j),self.centers[j],self.width,curv)
    def observe(self,v,geometry,metric):
        G=[];K=[];rr=[];D=[];marks=[]
        for j,h in enumerate(self.times):
            z=self.state(v,j,slice(None),geometry);Y=z[0]
            if geometry:
                K.append(float(abs(z[3]).max()));b,_=collect_balls(Y,z[2]);rr.append(b)
            if metric:G.append(z[1])
            if j in (0,len(self.times)-1):
                D.append(float(pdist(Y[ConvexHull(Y).vertices]).max()))
                marks.append(float(np.linalg.norm(Y[self.nx//8*self.nu]-Y[(5*self.nx//8)*self.nu])))
        out=dict(D0=D[0],Dend=D[1],macro=abs(marks[0]-marks[-1])/2)
        if metric:out['log']=pa.am.eigpair(np.asarray(G))[0]
        if geometry:out.update(focal=1/max(K),radii=np.min(rr,axis=0).tolist())
        return out
    def loads(self,v):
        G=np.asarray([self.state(v,j,slice(None),False)[1] for j in range(len(self.times))])
        peak,V=pa.pair_extrema(G)
        ids=np.arange(self.nx*self.nu).reshape(self.nx,self.nu)
        patches=ids.reshape(self.nx//8,8,self.nu//4,4).transpose(0,2,1,3).reshape(-1,32)
        peaked=patches[np.arange(len(patches)),np.argmax(peak[patches],1)];ids=np.unique(np.r_[peaked,np.argsort(peak)[-140:]])
        X0=self.W;M=[];b=[];bgeom=[];mgeom=[]
        def asrow(J,objective):
            return np.column_stack((J,np.full(len(J),-int(objective))))
        for angle in (0.,.17,-.17):
            vs=np.cos(np.arctan2(V[ids,1],V[ids,0])+angle);vu=np.sin(np.arctan2(V[ids,1],V[ids,0])+angle)
            vals=[];loads=[]
            for j,h in enumerate(self.times):
                w=X0[j][ids];v0=vs[:,None]*w[:,1]+vu[:,None]*w[:,2];c=self.coef(v,j)
                phi,grad,_,__=phys(w[:,0],self.centers[j],self.width);dpsi=np.sum(grad*v0[:,None],2)
                dv=v0+dpsi@c;den=np.sum(dv*dv,1);vals.append(np.log(den))
                loads.append(self.expand(2*dpsi[:,:,None]*dv[:,None]/den[:,None,None],j))
            vals=np.asarray(vals);loads=np.asarray(loads);ar=np.arange(len(ids));order=np.argsort(vals,axis=0)
            for hi,lo in ((-1,0),(-2,0),(-1,1)):
                jj=order[hi];ll=order[lo];gap=vals[jj,ar]-vals[ll,ar]
                M.append(asrow(loads[jj,ar]-loads[ll,ar],True));b.append(-gap)
        for j,h in enumerate(self.times):
            W=X0[j];c=self.coef(v,j);Y,_,n,k,axes,inv,phi,grad,d,ga=self.state(v,j,slice(None),True)
            for kidx,sg in ((0,-1.),(1,1.)):
                magnitude=sg*k[:,kidx];ii=patches[np.arange(len(patches)),np.argmax(magnitude[patches],1)]
                ii=ii[magnitude[ii]>.88]
                if not len(ii):continue
                Vt=axes[ii,kidx];wi=pa.apply(inv[ii],Vt);di=np.sum(grad[ii]*wi[:,None],2)
                Hi=hess(d[ii],ga[ii],self.width,wi,wi)
                dw=pa.apply(inv[ii],k[ii,kidx,None]*n[ii]-Hi@c)
                dc=(Hi+np.sum(grad[ii]*dw[:,None],2))[:,:,None]*n[ii,None]-2*(k[ii,kidx,None]*di)[:,:,None]*Vt[:,None]
                mgeom.append(asrow(self.expand(sg*dc,j),False));bgeom.append(1/.9545-.00015-magnitude[ii])
            _,contacts=collect_balls(Y,n,True)
            for la,lb,i,ii,dl in contacts:
                dr=Y[i]-Y[ii]+R*(la*n[i]-lb*n[ii]);den=dl**2
                def load(a,sig):
                    tang=dr-n[a]*np.sum(dr*n[a],1)[:,None]
                    q=pa.apply(inv[a],tang);dg=np.sum(grad[a]*q[:,None],2)
                    return phi[a,:,None]*dr[:,None]-sig*R*dg[:,:,None]*n[a,None]
                dL=2*(load(i,la)-load(ii,lb))/den[:,None,None]
                # Difference-of-squares uses its stable expanded form in the true secant.
                dX=Y[i]-Y[ii]
                base=(den+2*R*np.sum(dX*(la*n[i]-lb*n[ii]),1)-
                     (R**2*np.sum((n[i]-n[ii])**2,1) if la*lb==-1 else 0))/den
                mgeom.append(asrow(-self.expand(dL,j),False));bgeom.append(base-.00005)
            if j==0:
                vx=ConvexHull(Y).vertices
                from scipy.spatial.distance import squareform
                dist=squareform(pdist(Y[vx]));a0,b0=np.where(np.triu(dist>dist.max()-.036,1));a0=vx[a0];b0=vx[b0]
                ds=Y[a0]-Y[b0];norm=np.linalg.norm(ds,axis=1);D=(phi[a0]-phi[b0])[:,:,None]*ds[:,None]/norm[:,None,None]
                mgeom.append(asrow(self.expand(D,j),False));bgeom.append(9.468-norm)
        return np.vstack(M+mgeom),np.concatenate(b+bgeom),float(peak.max()),len(np.concatenate(bgeom))


class SavedPhysicalContacts:
    def __init__(self,P,book,sites):
        path=next(pathlib.Path('.').rglob('whole-torus-geometry-only-repair-and-continuous-two-foot-radii.json'))
        recs=json.load(open(path))['continuous_search'];self.rows=[];self.width=sites[:,2]
        self.controls=np.r_[np.full(3,.030),np.full(len(sites),.046)]
        for row in recs:
            h=row['h'];o=pa.RegularOracle(P,h,-.495*h,6)
            model=Base([o],24,12,P[3],blend=book['blend'],scale=book['scale'])
            model.s=sites[:,0]*P[3];model.u=sites[:,1]*TAU;model.B=m.prev.moments(model.s,model.u,P[3])
            centers=model.composed(0,book['parent'],np.arange(len(sites)))['world']
            z=np.asarray(row['z']);q=z[:2].reshape(1,2)
            if not row['focal']:
                delta=np.exp(z[3])*np.array([np.cos(z[2])/P[3],np.sin(z[2])/TAU]);q=np.vstack((q,q[0]+delta))
            model.raw=True;model.s=q[:,0]*P[3];model.u=q[:,1]*TAU;model.B=m.prev.moments(model.s,model.u,P[3])
            W=model.six(0,book['parent'],np.arange(len(q)))
            self.rows.append((W,centers,temporal(h),row['g'],row['focal']))
    def evaluate(self,v,target=.9558,loads=False):
        Jr=[];bb=[];rads=[]
        for W,P,w,g,fo in self.rows:
            c=(w@v.reshape(4,-1)).reshape(-1,3)*self.controls[:,None]
            Y,_,n,k,axes,inv,ph,gr,d,ga=eval_world(W,c,P,self.width,True)
            if fo:
                i=1 if g==0 else 0;sg=1 if g==0 else -1;rads.append(float(1/max(.01,sg*k[0,i])))
                if not loads:continue
                V=axes[:,i];wi=pa.apply(inv,V);di=np.sum(gr*wi[:,None],2);hi=hess(d,ga,self.width,wi,wi)
                dw=pa.apply(inv,k[:,i,None]*n-hi@c)
                dr=sg*((hi+np.sum(gr*dw[:,None],2))[:,:,None]*n[:,None]-2*(k[:,i,None]*di)[:,:,None]*V[:,None])
                bb.append(1/target-.00005-sg*k[0,i])
            else:
                la,lb=((1,0),(-1,0),(1,-1))[g];D=Y[0]-Y[1];den=float(D@D);rads.append(float(repair.radii(D[None],n[:1],n[1:],g)[0]))
                if not loads:continue
                cd=D+target*(la*n[0]-lb*n[1])
                def signed(i,s):
                    tangent=cd-n[i]*(cd@n[i]);dz=gr[i]@(inv[i]@tangent)
                    return ph[i,:,None]*cd[None]-s*target*dz[:,None]*n[i,None]
                dr=(-2/den)*(signed(0,la)-signed(1,lb))[None]
                gap=den+2*target*(D@(la*n[0]-lb*n[1]))
                if g==2:gap-=target**2*np.sum((n[0]-n[1])**2)
                bb.append(gap/den-.00002)
            local=(dr*self.controls[None,:,None]).reshape(-1)
            Jr.append(np.r_[np.kron(w,local),0.])
        return min(rads),np.asarray(Jr),np.asarray(bb)
def composed_six(W,c,P,S):
    ph,g,d,ga=phys(W[:,0],P,S);M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,c)
    out=[W[:,0]+ph@c,pa.apply(M,W[:,1]),pa.apply(M,W[:,2])]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2))):
        out.append(pa.apply(M,W[:,3+k])+hess(d,ga,S,W[:,i],W[:,j])@c)
    return np.stack(out,axis=1)

def global_regular_bound(v,sites,depth=5):
    """All global first/second derivative envelopes are convex functions of the
    world coefficients. The moving Gaussian centers do not enter these bounds."""
    width=sites[:,2];controls=np.r_[np.full(3,.030),np.full(len(sites),.046)]
    c=v.reshape(4,-1,3)*controls[None,:,None]
    c0,c1,c2,c3=c;p=c1+4*c2-4*c3;q=-4*c2+12*c3
    B=np.array([c0,c0+p/3,c0+2*p/3+q/3,c0+c1])[None]
    for count in range(depth):
        left,right=B[:,:-1],B[:,1:];one=(left+right)/2;two=(one[:,:-1]+one[:,1:])/2
        middle=two.mean(axis=1)
        B=np.concatenate((np.stack((B[:,0],one[:,0],two[:,0],middle),axis=1),
                          np.stack((middle,two[:,1],one[:,2],B[:,3]),axis=1)))
    Bs=B.reshape(-1,*B.shape[2:]);slope=np.linalg.norm(Bs[:,:3]/4,axis=(1,2))
    amp=np.linalg.norm(Bs[:,3:],axis=-1);slope+=np.sum(amp*(np.exp(-.5)/width),axis=1)
    hess=np.sum(amp/width**2,axis=1)
    # This numerical certificate retains an intentionally broad .01 test margin;
    # the retained final dyadic coefficients also allow an independent interval replay.
    return [float(slope.max()),float(hess.max())]

def main():
    book=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    P=pa.bsh.prep(384,12288);base=np.array([[(i+.25)/5,(j+.15*(i%2))/3,1.40+.35*((i+j)%2)] for i in range(5) for j in range(3)])
    # Each additional site comes from a different actual spatial log-error peak.
    warm=Snapshot(P,np.linspace(0,.7,15),72,32,book,base);zero=np.zeros(warm.nvar)
    G=np.array([warm.state(zero,j,slice(None),False)[1] for j in range(15)])
    pk,_=pa.pair_extrema(G);seeds=[]
    for ind in np.argsort(pk)[::-1]:
        ii,jj=divmod(int(ind),32);q=np.array([ii/72,jj/32])
        if all(np.linalg.norm(((q-a[:2]+.5)%1-.5)*[7,3])>.60 for a in seeds):
            seeds.append(np.r_[q,1.15])
            if len(seeds)>=7:break
    del warm;gc.collect();sites=np.vstack((base,seeds))
    fine=Snapshot(P,np.linspace(0,.7,57),160,48,book,sites)
    fit=Snapshot(P,np.linspace(0,.7,29),96,36,book,sites)
    image=Snapshot(P,np.linspace(0,.7,57),176,48,book,sites,raw=True,stagger=True)
    claimed=SavedPhysicalContacts(P,book,sites)
    v=np.zeros(fit.nvar);initial=fine.observe(v,False,True);current=initial;reports=[];hist=[v.copy()]
    print('INITIAL',initial,'geometry',image.observe(v,True,False),flush=True)
    for step in range(8):
        L,b,peak,ng=fit.loads(v);floor,AJ,ab=claimed.evaluate(v,loads=True);L=np.vstack((L,AJ));b=np.r_[b,ab];n=len(v);eye=sp.eye(n,format='csc')
        L=sp.vstack((sp.csc_matrix(L),sp.hstack((eye,sp.csc_matrix((n,1)))),sp.hstack((-eye,sp.csc_matrix((n,1))))),format='csc')
        b=np.r_[b,np.full(2*n,.40)]
        Q=sp.diags(np.r_[np.full(n,.005),0.],format='csc');settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=125
        sol=clarabel.DefaultSolver(Q,np.r_[np.zeros(n),1.],L,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
        row=dict(step=step,rows=len(b),geometry_rows=ng,status=str(sol.status),attempts=[],accepted=None);reports.append(row)
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        dv=np.array(sol.x[:n]);row['predicted']=float(sol.x[-1])
        for a in (1.,.72,.52,.32,.20,.12,.07,.04,.02,.008,.003):
            metric=fine.observe(v+a*dv,False,True)
            if metric['log']>=current['log']-2e-6 or metric['macro']<2.91:
                row['attempts'].append([a,metric,None]);continue
            ge=image.observe(v+a*dv,True,False);ge['global_field_bounds']=global_regular_bound(v+a*dv,sites);ge['inherited_critical_radius']=claimed.evaluate(v+a*dv)[0];row['attempts'].append([a,metric,ge])
            if ge['global_field_bounds'][0]<.99 and min(ge['focal'],ge['inherited_critical_radius'],*ge['radii'])>.9553 and ge['D0']<9.467 and ge['Dend']>10.0:
                v+=a*dv;hist.append(v.copy());current=metric;row['accepted']=a;break
        print('UPDATE',step,row['accepted'],current,flush=True)
        if row['accepted'] is None:break
    del fit,image,fine;gc.collect()
    test=Snapshot(P,np.linspace(0,.7,113),192,56,book,sites);me=test.observe(v,False,True)
    del test;gc.collect();test=Snapshot(P,np.linspace(0,.7,113),216,60,book,sites,raw=True);ge=test.observe(v,True,False)
    del test;gc.collect();hs=np.linspace(0,.7,57);saved=Snapshot(P,hs,96,32,book,sites)
    six=np.stack([composed_six(saved.W[j],saved.coef(v,j),saved.centers[j],saved.width).reshape(96,32,6,3) for j in range(len(hs))])
    ge['inherited_critical_radius']=claimed.evaluate(v)[0];ge['global_field_bounds']=global_regular_bound(v,sites)
    np.savez_compressed('repaired-whole-torus-after-strict-localized-world-fields.npz',six=six,phase=hs,material_s=P[3]*np.arange(96)/96,material_u=TAU*np.arange(32)/32,parent=book['parent'],blend=book['blend'],scale=book['scale'],
       sites=sites,history=np.asarray(hist),final=v)
    stats=dict(initial=initial,final=current,independent_metric=me,independent_geometry=ge,steps=reports)
    with open('repaired-whole-torus-strict-localized-world-metric-steps.json','w') as f:json.dump(stats,f)
    print('RESULT '+json.dumps(dict(initial=initial,final=current,independent_metric=me,independent_geometry=ge,steps=[q['accepted'] for q in reports]),separators=(',',':')))
if __name__=='__main__':main()
