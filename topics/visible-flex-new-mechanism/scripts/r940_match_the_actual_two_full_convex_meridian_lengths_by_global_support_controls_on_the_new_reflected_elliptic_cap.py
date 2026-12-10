"""Physical support variables give exact finite changes to both full mirror-meridian lengths. Constrain every sampled tangent radius in the same solve."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
from r940_project_the_true_elliptic_meridian_generators_behind_the_entire_exposed_rim_and_join_two_convex_supports_by_a_regularized_maximum import Projected
class Controls:
    def __init__(self,nr,nh):
        self.k=5;self.nr=nr;self.nh=nh
        t=np.r_[[0]*self.k,np.linspace(0,1,nr-self.k+1),[1]*self.k]
        self.B=BSpline(t,np.eye(nr),self.k,extrapolate=False);self.interior=np.arange(4,nr-4)
        self.n=(nr-8)*(nh+1)
    def data(self,u,l,edge):
        b,b1,b2=edge['b'].T;D=np.pi/2-b;s=(l-b)/D;s=np.clip(s,0,1)
        s1=-b1*(1-s)/D;s2=-(1-s)*(b2/D+2*(b1/D)**2);sl=1/D;slu=b1/D**2
        B,B1,B2=[self.B(s,i)[:,self.interior] for i in range(3)];c=np.cos(l);T=np.tan(l)
        harmonic=[]
        for j in range(self.nh+1):
            n=2*j;v=np.cos(n*u)[:,None];v1=-n*np.sin(n*u)[:,None];v2=-n*n*v
            h=B*v;hu=B1*s1[:,None]*v+B*v1
            hl=B1*sl[:,None]*v;hll=B2*sl[:,None]**2*v
            hul=(B2*(s1*sl)[:,None]+B1*slu[:,None])*v+B1*sl[:,None]*v1
            huu=(B2*s1[:,None]**2+B1*s2[:,None])*v+2*B1*s1[:,None]*v1+B*v2
            harmonic.append(np.stack([h,hu/c[:,None],hl,h+huu/c[:,None]**2-T[:,None]*hl,(hul+T[:,None]*hu)/c[:,None],h+hll],axis=1))
        return np.concatenate(harmonic,axis=2)
def length(S,C,order):
    gl,gw=leggauss(order);length=[];col=[]
    for angle in [0,np.pi/2]:
        ub,edge=S.rim(np.array([angle]));b=edge['b'][0,0]
        cuts=np.unique(np.r_[np.linspace(b,np.pi/2,65),b+np.array([S.delta,S.width,.15,.45])])
        cuts=cuts[(cuts>=b)&(cuts<=np.pi/2)]
        l=(cuts[:-1,None]+cuts[1:,None])/2+np.diff(cuts)[:,None]*gl[None,:]/2;wt=(np.diff(cuts)[:,None]*gw[None,:]/2).ravel();l=l.ravel();u=np.full(len(l),angle)
        re={k:np.repeat(v,len(l),axis=0) for k,v in edge.items()};X,h,*_=S.normal_map(u,l,np.repeat(ub,len(l)),re)
        el=np.array([-np.cos(angle)*np.sin(b),-np.sin(angle)*np.sin(b),np.cos(b)])
        arc=float(wt@h[:,0]-edge['X'][0]@el);dc=wt@C.data(u,l,re)[:,0,:]
        length.append(arc);col.append(dc)
    return np.array(length),np.array(col)
def mesh(S,C,n,nz,off=0):
    u=(np.arange(n)+off)*2*np.pi/n;ub,edge=S.rim(u);b=edge['b'][:,0]
    vv=np.unique(np.r_[np.linspace(.0001,.9997,nz),.0000002,.000002,.00004,.0006,.004,.01,.025,.04,.065,.08,.11,.15,.18,.22,.32])
    rows=[];dirs=[]
    for v in vv:
        l=b+(np.pi/2-b)*v
        _,h,*_=S.normal_map(u,l,ub,edge);rows.append(h);dirs.append(C.data(u,l,edge))
    return np.vstack(rows),np.vstack(dirs)
def table(h):
    return np.stack((h[:,3],h[:,4],h[:,4],h[:,5]),axis=-1).reshape(-1,2,2)
def fit(h,d,lc,lp,r,B,trust):
    old=lp[0]-lp[1];row=lc[0]-lc[1];n=len(row)
    # Maximize the exact fraction of the whole-length correction, preserving both radius signs and positive radial support.
    A=np.r_[row,old][None,:];target=np.array([0.]);obj=np.r_[np.zeros(n),-1.]
    rs=[];ys=[]
    def append(J,b):
        rs.append(np.pad(J,((0,0),(0,1))));ys.append(np.asarray(b))
    append(d[:,0,:],B-.001-h[:,0]);append(-d[:,0,:],h[:,0]-r-.002)
    angles=np.arange(12)*np.pi/12
    def curv(cs,sn,ids):
        T=d[ids,3]*cs[:,None]**2+2*d[ids,4]*(cs*sn)[:,None]+d[ids,5]*sn[:,None]**2
        Q=h[ids,3]*cs**2+2*h[ids,4]*cs*sn+h[ids,5]*sn**2
        append(-T,Q-r-.005)
    ids=np.arange(len(h))
    for theta in angles:curv(np.full(len(h),np.cos(theta)),np.full(len(h),np.sin(theta)),ids)
    for it in range(12):
        o=linprog(obj,A_ub=np.vstack(rs),b_ub=np.concatenate(ys),A_eq=A,b_eq=target,bounds=[(-trust,trust)]*n+[(0,1)],method='highs')
        if not o.success:return None,dict(status=o.message)
        c=o.x[:-1];hh=h+np.einsum('ijk,k->ij',d,c);ev,vec=np.linalg.eigh(table(hh));ids=np.argsort(ev[:,0])[:256];ids=ids[ev[ids,0]<r+.004995]
        if not len(ids):break
        curv(vec[ids,0,0],vec[ids,1,0],ids)
    return c,dict(closed_fraction=float(o.x[-1]),result_length=(lp+lc@c).tolist(),minR=float(ev[:,0].min()),maxh=float(hh[:,0].max()),minh=float(hh[:,0].min()),iterations=it+1,max_direction=float(abs(c).max()))
def main():
    c=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);rows=[];saved=[]
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')}
    for m in c['members']:
        S=Projected(np.load(files[m]),*c['profile'][:4],1,*c['profile'][4:]);C=Controls(c['radial'],c['modes'])
        l0,dl=length(S,C,8);l1,dl1=length(S,C,16);h,d=mesh(S,C,*c['grid']);hh,dd=mesh(S,C,*c['audit'],off=.5)
        a,fitrow=fit(h,d,dl1,l1,.286,1.43,c['trust'])
        if a is not None:
            cand=hh+np.einsum('ijk,k->ij',dd,a);signed=np.linalg.eigvalsh(table(cand));fitrow.update(independent_minR=float(signed[:,0].min()),independent_min_h=float(cand[:,0].min()),independent_max_h=float(cand[:,0].max()))
            fn=out/f'physical-support-controls-for-the-complete-elliptic-meridians-{m[:8]}.npz';np.savez_compressed(fn,coefficients=a,member=m,profile=c['profile'],radial=c['radial'],modes=c['modes'])
            saved.append((fn.name,hashlib.sha256(fn.read_bytes()).hexdigest()))
        ans=dict(member=m,base_actual_lengths=l1.tolist(),quadrature_change=(l1-l0).tolist(),max_column_quadrature_discrepancy=float(abs(dl1-dl).max()),fit=fitrow)
        rows.append(ans);print(json.dumps(ans),flush=True)
    (out/'true-meridian-arclengths-and-curvature-constrained-physical-support-controls.json').write_text(json.dumps(dict(rows=rows,saved=saved)))
if __name__=='__main__':main()
