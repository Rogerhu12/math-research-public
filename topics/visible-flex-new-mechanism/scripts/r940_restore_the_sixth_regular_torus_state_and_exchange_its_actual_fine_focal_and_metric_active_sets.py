"""Start at the saved sixth physical field. Enlarge the periodic material
basis and price the actual 57-time fine focal, metric and initial diameter rows."""
import json,pathlib
import numpy as np
import scipy.sparse as sparse
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import clarabel
import r940_continue_the_whole_regular_unwinding_torus_by_relative_spectral_exchange_in_world_and_material_coordinates as pa
from r940_continue_the_whole_regular_unwinding_torus_by_relative_spectral_exchange_in_world_and_material_coordinates import apply,hess_dir,physbasis,TAU,R,D0MAX
BASE=[(0,0,0),(1,0,0),(1,0,1),(2,0,0),(2,0,1),(4,0,0),(4,0,1),(0,1,0),(0,1,1),
      (1,1,0),(1,-1,0),(2,1,1),(2,-1,1)]
MODES=BASE.copy()
for m,n in ((0,2),(1,2),(1,-2),(2,0),(2,1),(2,-1),(2,2),(2,-2),(4,1),(4,-1),(4,2),(4,-2),
            (6,0),(6,1),(6,-1),(8,0),(8,1),(8,-1),(10,0),(12,0)):
    for phase in (0,1):
        if (m,n,phase) not in MODES:MODES.append((m,n,phase))
def moments(s,u,L):
    m,n,phase=np.array(MODES).T;fs=m*TAU/L;argument=s[:,None]*fs+u[:,None]*n
    co=np.cos(argument);si=np.sin(argument);b=np.where(phase,si,co);d=np.where(phase,co,-si)
    return b,d*fs,d*n
pa.am.matbasis=moments
class Exchange(pa.MovingFit):
    def __init__(self,states,ns,nu,L):
        super().__init__(states,ns,nu,L)
        size=np.array([1. if i<len(BASE) else 1/(1+.12*abs(m)+.20*abs(n)) for i,(m,n,_) in enumerate(MODES)])
        self.sc[39:39+self.nm]*=size;self.sc[39+self.nm:]*=size
    def six(self,j,v,idx):
        m=self.composed(j,v,idx);cf=m['cf'];co=self.alpha(v,j);aa,bb=np.split(co[self.np*3:],2)
        frequencies=np.array([(m,n) for m,n,_ in MODES])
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
    def extra(self,v):
        ids=np.arange(self.ns*self.nu);grid=ids.reshape(self.ns,self.nu);G=[];ca=[];cb=[];ka=[];kb=[]
        for j in range(self.nt):
            G.append(self.composed(j,v,ids)['G']);k,_=self.shape(j,v,ids,False)
            # The most curved foot of every angular patch, including t=0.
            patches=grid.reshape(self.ns//8,8,self.nu//6,6).transpose(0,2,1,3).reshape(-1,48)
            for sign,lam in ((-1,0),(1,1)):
                local=sign*k[patches,lam];ix=patches[np.arange(len(patches)),local.argmax(axis=1)]
                ix=ix[sign*k[ix,lam]>.955]
                if not len(ix):continue
                kf,J=self.shape(j,v,ix,True)
                ka.append(np.column_stack((sign*J[lam],np.zeros(len(ix)))));kb.append(1/R-.00035-sign*kf[:,lam])
        peak,vec=pa.pair_extrema(np.asarray(G))
        patches=grid.reshape(self.ns//8,8,self.nu//6,6).transpose(0,2,1,3).reshape(-1,48)
        peakids=patches[np.arange(len(patches)),peak[patches].argmax(axis=1)]
        idx=np.unique(np.r_[peakids[peak[peakids]>peak.max()-.55],np.argpartition(peak,-96)[-96:]])
        ar=np.arange(len(idx));mm=[self.composed(j,v,idx) for j in range(self.nt)]
        for turn in (0.,.18,-.18):
            angle=np.arctan2(vec[idx,1],vec[idx,0])+turn;vs=np.cos(angle);vu=np.sin(angle)
            ls=[self.logrow(j,m,vs,vu) for j,m in enumerate(mm)];d=np.array([a[0] for a in ls]);J=np.array([a[1] for a in ls]);order=np.argsort(d,axis=0)
            for hi,lo in ((-1,0),(-2,0),(-1,1)):
                a,b=order[hi],order[lo];gap=d[a,ar]-d[b,ar]
                ca.append(np.column_stack((J[a,ar]-J[b,ar],-np.ones(len(ar)))));cb.append(-gap)
        X=self.M[0][0];P=self.anchors[0];phi,_=physbasis(X,P);cf=self.alpha(v,0)[:39].reshape(13,3);Y=X+phi@cf
        h=ConvexHull(Y).vertices;D=squareform(pdist(Y[h]));a,b=np.where(np.triu(D>D.max()-.015,1));nm=D[a,b]
        a=h[a];b=h[b];dire=(Y[a]-Y[b])/nm[:,None]
        q=((phi[a]-phi[b])[...,None]*dire[:,None]).reshape(len(a),39)
        J=self.totjac(np.column_stack((q,np.zeros((len(a),2*self.nm)))),0)
        ka.append(np.column_stack((J,np.zeros(len(a)))));kb.append(D0MAX-.0005-nm)
        return np.vstack(ca+ka),np.concatenate(cb+kb),dict(peak=float(peak.max()),metric_rows=sum(map(len,ca)),geometry_rows=sum(map(len,ka)))
def lift(original,M):
    q=original.reshape(3,65);v=np.zeros((3,M.block));v[:,:39]=q[:,:39]
    v[:,39:39+13]=q[:,39:52];v[:,39+M.nm:39+M.nm+13]=q[:,52:65]
    return v.ravel()
def uniform_scale(v,M,l):
    q=v.reshape(3,M.block).copy();q[:,:39]*=l
    for i in range(3):q[0,3*i+i]+=4*(l-1)/M.sc[3*i+i]
    return q.ravel()
def main():
    source=np.load(next(pathlib.Path('.').rglob('new-regular-orbit-actual-shape-and-registration-coefficients.npz')))
    P=pa.bsh.prep(384,12288);hs=source['phase'];oo=[pa.RegularOracle(P,h,-.495*h,6) for h in hs]
    small=Exchange(oo[::2],96,32,P[3]);full=Exchange(oo,192,48,P[3]);v=lift(source['final'],full)
    restored=full.trial(v,1.);assert abs(restored['pair_log']-.8386850437977091)<2e-8
    l=min(1.0028,9.4875/restored['D0']);v=uniform_scale(v,full,l);row=full.trial(v,1.)
    assert abs(row['pair_log']-restored['pair_log'])<2e-9 and abs(row['D0']-l*restored['D0'])<2e-9
    scaled=row.copy();hist=[v.copy()];reports=[];ker=[];n=full.nvar
    print('RESTORED',restored,'scale',l,'actual',row,flush=True)
    for step in range(5):
        M,b,peak,ix=small.constraints(v,np.array(ker,dtype=int));E,e,ex=full.extra(v)
        M=sparse.vstack((sparse.csc_matrix(M),sparse.csc_matrix(E),sparse.hstack((sparse.eye(n),sparse.csc_matrix((n,1)))),
                         sparse.hstack((-sparse.eye(n),sparse.csc_matrix((n,1))))),format='csc')
        b=np.r_[b,e,np.full(2*n,.48)]
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=110
        Q=sparse.diags(np.r_[np.full(n,.002),0.],format='csc')
        sol=clarabel.DefaultSolver(Q,np.r_[np.zeros(n),1.],M,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
        rec=dict(step=step,status=str(sol.status),rows=len(b),extra=ex,attempts=[],accepted=None);reports.append(rec)
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        dv=np.asarray(sol.x[:n]);rec['predicted']=sol.x[-1]
        for alpha in (1.,.72,.5,.32,.2,.125,.075,.04,.02,.01,.004,.001):
            trial=full.trial(v+alpha*dv,1.);rec['attempts'].append(dict(alpha=alpha,**trial))
            if pa.admissible(trial,row):
                v+=alpha*dv;row=trial;rec['accepted']=alpha;hist.append(v.copy());break
        print('STEP',json.dumps(rec,separators=(',',':')),flush=True)
        if rec['accepted'] is None:break
        si,ui=divmod(row['active'],full.nu);ker.append((si*small.ns//full.ns)*small.nu+ui*small.nu//full.nu)
    save=Exchange(oo,96,32,P[3]);ids=np.arange(save.ns*save.nu)
    six=np.stack([save.six(j,v,ids).reshape(save.ns,save.nu,6,3) for j in range(save.nt)])
    np.savez_compressed('continued-regular-torus-after-fine-focal-exchange.npz',final=v,history=np.array(hist),phase=hs,
          modes=np.array(MODES),centers=np.asarray(full.anchors),six=six,material_s=save.s.reshape(save.ns,save.nu)[:,0],
          material_u=save.u.reshape(save.ns,save.nu)[0])
    with open('fine-focal-and-material-spectral-exchange-on-the-sixth-world-state.json','w') as f:
        json.dump(dict(restored=restored,scale=l,scaled=scaled,final=row,steps=reports),f)
    print('RESULT '+json.dumps(dict(restored=restored,scale=l,scaled=scaled,final=row,
          steps=[(r['status'],r.get('predicted'),r['accepted'],r['extra']) for r in reports]),separators=(',',':')))
if __name__=='__main__':main()
