"""Evaluate an explicitly regular changing spine at arbitrary material points and
differentiate the full temporal metric spectra at nonzero physical and material
coefficients. All derivatives and accepted updates use the physical composed map."""
import json
import numpy as np
import scipy.sparse as sparse
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import clarabel
import r940_price_the_full_twenty_phase_relative_gram_spectrum_under_actual_ambient_and_two_material_coordinates as am
from r940_price_the_full_twenty_phase_relative_gram_spectrum_under_actual_ambient_and_two_material_coordinates import bsh,sc,sph,peri,physbasis,hess_dir,TAU,R,D0MAX
class RegularOracle:
    def __init__(self,P,h,b,m):
        t,grid,s,L,ell,C,kap,dk,s0p,ell0=P
        T,N,B,speed,kg,w=sph(t,h,b,m);turn=sc.integ(speed);self.ratio=turn[-1]/C;ori=CubicSpline(ell0,grid)(np.clip(turn[:-1]/self.ratio,0,C))
        z=sph(ori,0,0,m);cap=z[3]/(bsh.S*z[-1]);pos=sc.integ(T*(speed/(self.ratio*cap))[:,None]);pos-=np.linspace(0,1,len(grid))[:,None]*pos[-1]
        # All true spines have quarter symmetry. Keep its fixed origin for every trial.
        q4=len(t)//4;center=pos[[0,q4,2*q4,3*q4]].mean(axis=0)
        self.xy=peri(grid,pos[:-1]-center);U,_=bsh.normal_transport(T,q4//2);self.uv=peri(grid,U)
        self.it=CubicSpline(s0p,grid);self.ie=CubicSpline(grid,ell0);self.ia=CubicSpline(turn/self.ratio,grid)
        self.h,self.b,self.m,self.L=h,b,m,L
    def read(self,s,u):
        o=self.it(s%self.L);e=self.ie(o);t=self.ia(e)
        T,N,B,_,kg,_=sph(t,self.h,self.b,self.m);q=sph(o,0,0,self.m)
        kap=self.ratio*q[3]/(bsh.S*q[-1]);U=self.uv(t);U-=T*np.sum(T*U,axis=1)[:,None];U/=np.linalg.norm(U,axis=1)[:,None]
        V=np.cross(T,U);co=np.cos(u)[:,None];si=np.sin(u)[:,None];C=co*U+si*V;E=-si*U+co*V
        nr=np.sum(N*C,axis=1);A=1-kap*nr;Au=-kap*np.sum(N*E,axis=1)
        # d/ds of original kappa via the same smooth initial material function.
        dh=2e-5;up=sph(o+dh,0,0,self.m);dn=sph(o-dh,0,0,self.m)
        dkap=self.ratio*(up[3]/(bsh.S*up[-1])-dn[3]/(bsh.S*dn[-1]))/(2*dh*bsh.S*q[-1])
        As=-dkap*nr-kap*kap*kg*np.sum(B*C,axis=1)
        return self.xy(t)+C,T,E,C,A,As,Au,kap,nr

def apply(M,x):
    return np.einsum('nij,nj->ni',M,x)

def pair_extrema(G):
    n=G.shape[1]
    best=np.ones(n); hi=np.zeros(n,dtype=int); lo=hi.copy()
    det=G[...,0]*G[...,2]-G[...,1]**2
    for j in range(1,len(G)):
        gj=G[j]
        for k in range(j):
            gk=G[k]
            tr=(gj[:,0]*gk[:,2]+gj[:,2]*gk[:,0]-2*gj[:,1]*gk[:,1])/det[k]
            ratio=det[j]/det[k]; top=.5*(tr+np.sqrt(np.maximum(0,tr*tr-4*ratio)))
            for val,i,l in ((top,j,k),(top/ratio,k,j)):
                take=val>best
                best[take]=val[take];hi[take]=i;lo[take]=l
    q=np.arange(n); diff=G[hi,q]-best[:,None]*G[lo,q]
    v=np.column_stack((-diff[:,1],diff[:,0]))
    v2=np.column_stack((diff[:,2],-diff[:,1]))
    use=np.sum(v2*v2,axis=1)>np.sum(v*v,axis=1);v[use]=v2[use]
    norm=np.linalg.norm(v,axis=1);v[norm<1e-12]=[1,0];v/=np.maximum(np.linalg.norm(v,axis=1)[:,None],1e-15)
    return np.log(best),v

class MovingFit(am.Fit):
    def __init__(self,states,ns,nu,L):
        super().__init__(states,ns,nu,L)
        s=L*np.arange(10)/10;u=TAU*np.array([0,2,1,3,2,0,2,1,3,2])/4
        self.anchors=[o.read(s,u)[0] for o in self.O]
    def composed(self,j,v,idx):
        o=self.O[j];P=self.anchors[j];abc=self.alpha(v,j)
        cf=abc[:self.np*3].reshape(self.np,3);aa,bb=np.split(abc[self.np*3:],2)
        b,bs,bu=[array[idx] for array in self.B]
        ss,su=1+bs@aa,bu@aa;us,uu=bs@bb,1+bu@bb
        X,T,E,N,A,As,Au,kap,nr=o.read(self.s[idx]+b@aa,self.u[idx]+b@bb)
        phi,grad=physbasis(X,P);M=np.eye(3)[None]+np.einsum('pbi,bj->pji',grad,cf)
        XS=A[:,None]*T
        D1=apply(M,ss[:,None]*XS+us[:,None]*E);D2=apply(M,su[:,None]*XS+uu[:,None]*E)
        G=np.column_stack(((D1*D1).sum(1),(D1*D2).sum(1),(D2*D2).sum(1)))
        return dict(X=X,XS=XS,Xu=E,T=T,N=N,A=A,As=As,Au=Au,kap=kap,nr=nr,M=M,cf=cf,
                    grad=grad,phi=phi,world=X+phi@cf,G=G,ss=ss,su=su,us=us,uu=uu,b=b,bs=bs,bu=bu)
    def logrow(self,j,m,vs,vu):
        P=self.anchors[j];e=m['Xu'];xs=m['XS'];ps=m['ss']*vs+m['su']*vu;pu=m['us']*vs+m['uu']*vu
        V=ps[:,None]*xs+pu[:,None]*e;d=apply(m['M'],V);den=(d*d).sum(1)
        dpsi=(m['grad']*V[:,None]).sum(2)
        ph=(2*dpsi[...,None]*d[:,None]/den[:,None,None]).reshape(len(d),-1)
        vB=vs[:,None]*m['bs']+vu[:,None]*m['bu']
        xss=m['As'][:,None]*m['T']+m['A'][:,None]*((m['kap']*m['nr'])[:,None]*m['N']-m['Au'][:,None]*e)
        xsu=m['Au'][:,None]*m['T']
        cols=[]
        for tang,acc in ((xs,ps[:,None]*xss+pu[:,None]*xsu),(e,ps[:,None]*xsu-pu[:,None]*m['N'])):
            z=apply(m['M'],acc)+hess_dir(m['X'],P,tang,V)@m['cf']
            columns=2*((z*d).sum(1)[:,None]*m['b']+(apply(m['M'],tang)*d).sum(1)[:,None]*vB)/den[:,None]
            cols.append(columns)
        return np.log(den),self.totjac(np.column_stack((ph,*cols)),j)
    def shape(self,j,v,idx,jacobian):
        X,T,E,N,A,_,__,kap,nr=[a[idx] for a in self.M[j]]
        cf=self.alpha(v,j)[:self.np*3].reshape(self.np,3);P=self.anchors[j]
        _,g=physbasis(X,P);M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,cf)
        inv=np.linalg.inv(M);nh=apply(inv.swapaxes(-1,-2),N);norm=np.linalg.norm(nh,axis=1);normal=nh/norm[:,None]
        tang=np.stack((apply(M,T),apply(M,E)),axis=1)
        ic=np.linalg.inv(np.linalg.cholesky(tang@tang.swapaxes(-1,-2)));H=[]
        for a,b,k in ((T,T,kap*nr/A),(T,E,0.),(E,E,-1.)):
            H.append(((nh*(hess_dir(X,P,a,b)@cf)).sum(1)+k)/norm)
        H=np.stack([H[0],H[1],H[1],H[2]],axis=1).reshape(-1,2,2)
        k,e=np.linalg.eigh(ic@H@ic.swapaxes(-1,-2));rows=[]
        if jacobian:
            axes=e.swapaxes(-1,-2)@ic@tang
            for a in (0,1):
                V=axes[:,a];w=apply(inv,V);dw=-apply(inv,hess_dir(X,P,w,w)@cf)+k[:,a,None]*apply(inv,normal)
                h=hess_dir(X,P,w,w)+(g*dw[:,None]).sum(2)
                l=(h[...,None]*normal[:,None]-2*(k[:,a,None]*(g*w[:,None]).sum(2))[...,None]*V[:,None]).reshape(len(X),-1)
                rows.append(self.totjac(np.column_stack((l,np.zeros((len(X),2*self.nm)))),j))
        return k,rows
    def worldrow(self,j,m,d):
        l=(m['phi'][...,None]*d[:,None]).reshape(len(d),-1)
        ss=(apply(m['M'],m['XS'])*d).sum(1);uu=(apply(m['M'],m['Xu'])*d).sum(1)
        return self.totjac(np.column_stack((l,ss[:,None]*m['b'],uu[:,None]*m['b'])),j)
    def constraints(self,v,ker):
        ids=np.arange(self.ns*self.nu);grid=ids.reshape(self.ns,self.nu);gram=[]
        for j in range(self.nt):
            gram.append(self.composed(j,v,ids)['G'])
        peak,vec=pair_extrema(np.array(gram));best=peak.max()
        idx=np.unique(np.r_[grid[::5,::4].ravel(),np.argpartition(peak,-165)[-165:],ker]); ar=np.arange(len(idx))
        mm=[self.composed(j,v,idx) for j in range(self.nt)];rows=[];bounds=[]
        def add(J,b,objective):
            rows.append(np.column_stack((J,np.full(len(b),-float(objective)))));bounds.append(np.array(b))
        for angle in (np.arctan2(vec[idx,1],vec[idx,0]),0.,.52,-.52,1.04,-1.04,np.pi/2):
            vs=np.broadcast_to(np.cos(angle),len(idx));vu=np.broadcast_to(np.sin(angle),len(idx))
            ans=[self.logrow(j,m,vs,vu) for j,m in enumerate(mm)]
            d=np.array([z[0] for z in ans]);J=np.array([z[1] for z in ans]);order=np.argsort(d,axis=0)
            for hi,lo in ((-1,0),(-2,0),(-1,1)):
                h,l=order[hi],order[lo];gap=d[h,ar]-d[l,ar];t=gap>max(.02,best-.85)
                if t.any():add((J[h,ar]-J[l,ar])[t],-gap[t],True)
        ki=np.unique(np.r_[grid[::6,::4].ravel(),idx[::2]])
        for j in range(self.nt):
            k,J=self.shape(j,v,ki,True)
            for e in (0,1):
                for sign in (-1,1):
                    sel=sign*k[:,e]>.82
                    if sel.any():add(sign*J[e][sel],1/.951-sign*k[sel,e],False)
        # A marked material pair is evaluated with both world and coordinate variations.
        mark=grid[[self.ns//8,5*self.ns//8],0];md=[];mj=[]
        for j in (0,self.nt-1):
            m=self.composed(j,v,mark);w=m['world'][0]-m['world'][1];d=np.linalg.norm(w);y=w/d
            md.append(d);mj.append(self.worldrow(j,m,np.stack((y,-y))).sum(0))
        add(np.array([mj[0]-mj[1]]),[md[1]-md[0]-2*.3*D0MAX-.003],False)
        m=self.composed(0,v,ids);h=ConvexHull(m['world']).vertices
        ds=squareform(pdist(m['world'][h]));lo,up=np.where(np.triu(ds>ds.max()-.028,1))
        a=h[lo];b=h[up];dirs=(m['world'][a]-m['world'][b])/ds[lo,up,None]
        first=self.composed(0,v,a);last=self.composed(0,v,b)
        add(self.worldrow(0,first,dirs)-self.worldrow(0,last,dirs),D0MAX-.001-ds[lo,up],False)
        return np.vstack(rows),np.concatenate(bounds),float(best),int(peak.argmax())
    def six(self,j,v,idx):
        m=self.composed(j,v,idx);cf=m['cf'];co=self.alpha(v,j);aa,bb=np.split(co[self.np*3:],2)
        frequencies=np.array([(0,0),(1,0),(1,0),(2,0),(2,0),(4,0),(4,0),(0,1),(0,1),(1,1),(1,-1),(2,1),(2,-1)])
        fs=frequencies[:,0]*TAU/self.L;fu=frequencies[:,1]
        xx=(m['XS'],m['Xu'])
        xss=m['As'][:,None]*m['T']+m['A'][:,None]*((m['kap']*m['nr'])[:,None]*m['N']-m['Au'][:,None]*m['Xu'])
        xsu=m['Au'][:,None]*m['T'];xuu=-m['N']
        q=[(m['ss'],m['us']),(m['su'],m['uu'])]
        native=[q0[:,None]*xx[0]+q1[:,None]*xx[1] for q0,q1 in q]
        derivatives=[m['world'],apply(m['M'],native[0]),apply(m['M'],native[1])]
        for a,b,df in ((0,0,fs*fs),(0,1,fs*fu),(1,1,fu*fu)):
            us,uu=q[a];vs,vu=q[b]
            mat_second=-m['b']*df
            z=(us*vs)[:,None]*xss+(us*vu+uu*vs)[:,None]*xsu+(uu*vu)[:,None]*xuu
            z+=(mat_second@aa)[:,None]*xx[0]+(mat_second@bb)[:,None]*xx[1]
            derivatives.append(apply(m['M'],z)+hess_dir(m['X'],self.anchors[j],native[a],native[b])@cf)
        return np.stack(derivatives,axis=1)
    def audit(self):
        rng=np.random.default_rng(913);v=.11*rng.normal(size=self.nvar);dv=rng.normal(size=self.nvar);dv/=np.linalg.norm(dv)
        idx=np.array([19,33,99,204,311]);j=self.nt//3;vs=np.cos(idx);vu=np.sin(idx)
        m=self.composed(j,v,idx);d,J=self.logrow(j,m,vs,vu);k,K=self.shape(j,v,idx,True)
        Jk=np.column_stack((K[0]@dv,K[1]@dv));out=[]
        for eps in (2e-4,2e-5,2e-6):
            vals=[];ks=[]
            for sign in (-1,1):
                one=v+eps*sign*dv;M=self.composed(j,one,idx)
                g=M['G'];vals.append(np.log(g[:,0]*vs**2+2*g[:,1]*vs*vu+g[:,2]*vu**2))
                ks.append(self.shape(j,one,idx,False)[0])
            out.append([eps,float(abs((vals[1]-vals[0])/(2*eps)-J@dv).max()),float(abs((ks[1]-ks[0])/(2*eps)-Jk).max())])
        return out
def admissible(row,previous):
    return (row['pair_log']<previous['pair_log']-2e-6 and row['max_kappa']<=1/R and
            min(row['target_balls'])>=-3e-8 and row['D0']<=D0MAX and row['Dend']>row['D0']+.1 and
            row['macro']>=.3*D0MAX and row['min_chart_det']>.25)
def main():
    P=bsh.prep(384,12288);hs=np.arange(57)/80
    oo=[RegularOracle(P,h,-.495*h,6) for h in hs]
    small=MovingFit(oo[::2],96,32,P[3]);hold=MovingFit(oo,192,48,P[3])
    fd=small.audit();print('DIFFERENTIAL',fd,flush=True)
    assert min(r[1] for r in fd)<4e-5 and min(r[2] for r in fd)<1e-7
    n=small.nvar;v=np.zeros(n);row=hold.trial(v,1.);start=row.copy();allrows=[];ker=[];hist=[v.copy()]
    print('INITIAL',row,flush=True)
    for step in range(6):
        M,b,peak,at=small.constraints(v,np.array(ker,dtype=int))
        M=sparse.vstack((sparse.csc_matrix(M),sparse.hstack((sparse.eye(n),sparse.csc_matrix((n,1)))),sparse.hstack((-sparse.eye(n),sparse.csc_matrix((n,1))))),format='csc')
        b=np.r_[b,np.full(2*n,.72)];cost=np.r_[np.zeros(n),1.];Q=sparse.diags(np.r_[np.full(n,.0025),0.],format='csc')
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=120
        sol=clarabel.DefaultSolver(Q,cost,M,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
        log=dict(step=step,status=str(sol.status),rows=len(b),linear_peak=peak,active=at,attempts=[]);allrows.append(log)
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        dv=np.asarray(sol.x[:n]);log['predict']=sol.x[-1];got=None
        for alpha in (1.,.66,.42,.26,.15,.08,.04,.018,.008,.003):
            trial=hold.trial(v+alpha*dv,1.);log['attempts'].append(dict(alpha=alpha,**trial))
            if admissible(trial,row):
                v+=alpha*dv;row=trial;got=alpha;hist.append(v.copy());break
        q=log['attempts'][0]['active'];si,ui=divmod(q,hold.nu);ker.extend([((si*small.ns//hold.ns+a)%small.ns)*small.nu+(ui*small.nu//hold.nu+b)%small.nu for a in (-1,0,1) for b in (-1,0,1)])
        log['accepted']=got;print('STEP',json.dumps(log,separators=(',',':')),flush=True)
        if got is None:break
    out=dict(fd=fd,initial=start,final=row,steps=allrows,phases=hs.tolist(),physical_chart='s,u both periodic',scale_caps=[D0MAX,R])
    with open('regular-clock-torus-physical-and-material-spectral-continuation.json','w') as f:json.dump(out,f)
    save=MovingFit(oo,96,32,P[3]);ids=np.arange(save.ns*save.nu)
    six=np.stack([save.six(j,v,ids).reshape(save.ns,save.nu,6,3) for j in range(save.nt)])
    np.savez_compressed('new-regular-orbit-actual-shape-and-registration-coefficients.npz',history=np.array(hist),final=v,
         phase=hs,centers=np.array(hold.anchors),held_grid=np.array([192,48]),material_s=save.s.reshape(save.ns,save.nu)[:,0],
         material_u=save.u.reshape(save.ns,save.nu)[0],six=six)
    print('RESULT '+json.dumps(dict(fd=fd,initial=start,final=row,steps=[(r['status'],r.get('predict'),r.get('accepted')) for r in allrows]),separators=(',',':')))
if __name__=='__main__':main()
