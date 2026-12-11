"""Find constrained multipoint macroscopic motion with free spherical conformal normalization and true physical shape changes."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from scipy.optimize import linprog,minimize_scalar
from scipy.stats import qmc
from scipy.sparse import csr_matrix
import r940_change_the_true_terminal_sphere_to_lengthen_every_retained_shortcut_between_its_two_actual_macro_marks as first
import r940_change_the_physical_spheres_on_the_connected_path_using_their_hersch_centered_area_moments as chart
joint,prev,geo=first.joint,first.prev,first.geo

class Chart:
    def __init__(self,ss,n,f):
        X=ss.metric(n)[1];Y,_,_,_,self.meta=chart.chart(n,f,X,np.empty((len(n),0,3)))
        if self.meta[1]:raise ValueError('chart triangles change orientation')
        self.n=n;self.f=f;self.Y=Y
        self.inverse=np.linalg.inv(Y[f].transpose(0,2,1))
        self.tree=cKDTree(chart.unit(Y[f].mean(axis=1)));self.X=ss;self.loc=Y[f];self.raw=n[f]
        a,b,c=Y[f].transpose(1,0,2);ang=2*np.arctan2(abs(np.linalg.det(Y[f])),1+np.sum(a*b+b*c+c*a,axis=1))
        xx=X[f];phys=.5*np.linalg.norm(np.cross(xx[:,1]-xx[:,0],xx[:,2]-xx[:,0]),axis=1)
        ws=lambda x:np.bincount(f.ravel(),weights=np.repeat(x/3,3),minlength=len(n))
        self.density=np.log(ws(phys)/ws(ang))
    def raw_at(self,p):
        idx=self.tree.query(p,k=16)[1];gg=np.einsum('nkij,nj->nki',self.inverse[idx],p);mins=gg.min(axis=2);ix=np.argmax(mins,axis=1);which=idx[np.arange(len(p)),ix]
        for i in np.flatnonzero(mins.max(axis=1)<-1e-10):
            allv=self.inverse@p[i];j=allv.min(axis=1).argmax()
            if allv[j].min()<-2e-9:raise ValueError('incomplete projective chart')
            which[i]=j
        w=(self.inverse[which]@p[...,None])[...,0];w/=w.sum(axis=1)[:,None]
        return chart.unit(np.einsum('na,nai->ni',w,self.raw[which])),(self.density[self.f[which]]*w).sum(axis=1)
    def at_raw(self,n):
        y,J=chart.triangle_map(self.n,self.f,self.Y,n)
        return y,J

def motion(x,y,w,sgn):
    w=w/w.sum();a=x-w@x;b=y-w@y
    u,s,v=np.linalg.svd((a*w[:,None]).T@b);rot=u@np.diag([1,1,sgn*np.linalg.det(u@v)])@v
    e=b-a@rot;d=np.sum(e**2,axis=1)
    return np.sqrt(max(0.,w@d)),d

def weights(x,y,sgn,n):
    w=np.ones(len(x))/len(x)
    for j in range(n):
        value,d=motion(x,y,w,sgn);idx=int(np.argmax(d))
        if d[idx]<value**2+1e-6:break
        z=-w.copy();z[idx]+=1
        res=minimize_scalar(lambda t:-motion(x,y,w+t*z,sgn)[0],bounds=(0.,.7),method='bounded',options=dict(xatol=1e-6))
        if -res.fun<value+1e-7:break
        w+=res.x*z
    return w

def mob(y,a,rot):
    den=1+2*(y@a)+a@a
    p=((1-a@a)*y+2*(1+y@a)[:,None]*a)/den[:,None]
    return p@rot.T,2*np.log((1-a@a)/den)

def form(chart1,ci,source,x,ld,a,rot,w=None):
    p,con=mob(source,a,rot);n,lt=ci.raw_at(p);y=ci.X.metric(n)[1];res=lt+con-ld
    if w is None:w=[weights(x,y,sg,6) for sg in (1,-1)]
    mag=np.array([motion(x,y,g,sg)[0] for sg,g in zip((1,-1),w)])
    return res,mag,n,y

def gramcheck(sc0,ss,c0,c1,n0,boost,rotation):
    u,j=c0.at_raw(n0);p,ld=mob(u,boost,rotation)
    d=1+2*(u@boost)+boost@boost;z=p@rotation
    mat=((1-boost@boost)*np.eye(3)+2*(boost-z)[:,:,None]*boost[None,None,:])/d[:,None,None]
    ray,K=chart.triangle_map(c1.Y,c1.f,c1.n,p)
    BB=joint.gram(joint.local_frame(ray),K@(rotation@(mat@(j@joint.local_frame(n0)))))
    G=sc0.metric(n0)[0];H=ss.metric(ray)[0];inv=np.linalg.inv(np.linalg.cholesky(G))
    B=BB@inv.transpose(0,2,1)
    return np.linalg.eigvalsh(joint.gram(B,H@B)),ray

def main():
    q=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(src.rglob(name)))
    oa=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    rawdata=np.load(src/'focus'/'projected-terminal-physical-coefficients-and-independent-addresses.npz');cd=rawdata['coefficients']
    ax=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(ax,np.cumsum([2*j+1 for j in range(6)])))
    ang,w=joint.quad(q['quad']);tab=m.tab(ang);v=oa['donor'];rr=first.last.RawGeometry(ax,ang);z=rr.B@oa['coeff'][0]
    _,_,A,M,_=geo.moments(z,np.zeros_like(z),rr.B@v,w,0.,0.,True);ref=np.array([M,M*M-4*np.pi*A])
    def section(coeff):return prev.Section(m,prev.fit_mass(coeff,v,tab,w,float(oa['target']))[0],float(bal['offset']),tab,w,v,ref)
    sc0=section(oa['coeff'][0]);ss=section(cd[-1]);guard=joint.sphere(4)[0];grid=first.last.RawGeometry(ax,joint.sphere(5)[0]);gt=m.tab(guard)
    chartmesh,f=joint.sphere(q['chart'])[:2];f=np.array(f,int)
    c0=Chart(sc0,chartmesh,f);ci=Chart(ss,chartmesh,f)
    assert c0.meta[0]*ci.meta[0]>0
    ids=np.arange(len(joint.sphere(q['marks'])[0]));n0=chartmesh[ids];yy0=c0.Y[ids];l0=c0.density[ids];x=sc0.metric(n0)[1]
    # Fourteen true coefficient modes: directions observed in the last 22 shapes plus independent low harmonic coordinates.
    e=np.linalg.svd(np.diff(cd[:,1:],axis=0),full_matrices=False)[2][:7]
    bank=np.vstack((e,np.eye(len(v)-1)[[0,1,2,3,4,5,6,7,8,14]]))
    phys=np.linalg.qr(bank.T)[0][:,:q['physical']];k=phys.shape[1]
    rad=q['radius'];limit=.3*8.15285089+.0003
    rows=[];best=None
    seeds=qmc.Sobol(6,scramble=True,seed=6439).random_base2(q['power'])
    for i,s in enumerate(np.vstack((np.zeros(6),seeds))):
        rot=Rotation.from_euler('ZYZ',[2*np.pi*s[0],np.arccos(np.clip(2*s[1]-1,-1,1)),2*np.pi*s[2]]).as_matrix() if i else np.eye(3)
        z=2*s[3]-1;bc=s[5]**.8*q['maxboost']*np.array([np.sqrt(1-z*z)*np.cos(2*np.pi*s[4]),np.sqrt(1-z*z)*np.sin(2*np.pi*s[4]),z])
        res,mag,nn,y=form(c0,ci,yy0,x,l0,bc,rot)
        val=np.max(abs(res))+10*max(0.,limit-min(mag));rows.append([i,val,np.max(abs(res)),*mag,*bc,*rot.ravel()])
        if best is None or val<best[0]:best=(val,bc.copy(),rot.copy())
    rows=np.array(rows);a,rot=best[1:]
    hist=[];coeff=[];regs=[];markbank=[];direction_history=[]
    for it in range(q['steps']+1):
        res,_,nn,y=form(c0,ci,yy0,x,l0,a,rot)
        wts=[weights(x,y,sg,35) for sg in (1,-1)];base,mag,_,_=form(c0,ci,yy0,x,l0,a,rot,wts)
        rr=grid.budget(ss);score=np.max(abs(base))+12*max(0,limit-min(mag))+22*max(0,rad-min(rr))
        coeff.append(ss.c.copy());regs.append([*a,*rot.ravel()]);markbank.append(wts);hist.append([it,score,base.min(),base.max(),*mag,*rr])
        print('TRUE FREELY PLACED MATERIAL CONFIGURATION AND CHANGED PHYSICAL WORLD',hist[-1],ci.meta,flush=True)
        np.savez_compressed(out/'free-multi-mark-mobius-registration-and-changed-spherical-worlds.npz',coeff=coeff,registration=regs,material=n0,weights=markbank,history=hist,seeds=rows)
        if it==q['steps']:break
        nlat=k+6;h=q['difference_step'];drs=[];dms=[]
        def evaluate(d):
            trial=ss;cc=ci;az=a+d[k:k+3];qr=Rotation.from_rotvec(d[k+3:]).as_matrix()@rot
            if np.linalg.norm(az)>.84:raise ValueError('boost')
            if np.any(d[:k]):
                v1=ss.c.copy();v1[1:]+=phys@d[:k];trial=section(v1);cc=Chart(trial,chartmesh,f)
            re,mm,ma,yp=form(c0,cc,yy0,x,l0,az,qr,wts)
            return re,mm,trial,cc,az,qr
        for idx in range(nlat):
            d=np.zeros(nlat);d[idx]=h;zp=evaluate(d);zm=evaluate(-d)
            drs.append((zp[0]-zm[0])/(2*h));dms.append((zp[1]-zm[1])/(2*h))
        J=np.asarray(drs).T;W=np.asarray(dms).T
        raw=first.actual.guards(ss,gt,rad);ii=np.unique(np.argpartition(raw,24,axis=0)[:24].ravel())
        g,D=first.actual.guards(ss,m.tab(guard[ii]),rad,True);D=np.pad(D.reshape(-1,len(v)-1)@phys,((0,0),(0,6)))
        mat=np.vstack((np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.c_[-W,np.zeros(2)],np.c_[-D,np.zeros(len(D))]))
        rhs=np.r_[-base,base,mag-limit,g.ravel()-.00010]
        bounds=[(-q['shape_trust'],q['shape_trust'])]*k+[(-q['map_trust'],q['map_trust'])]*6+[(0,None)]
        sol=linprog(np.r_[np.zeros(nlat),1.],A_ub=csr_matrix(mat),b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:
            print('joint marked and physical constrained proposal infeasible',sol.message,flush=True);break
        ok=False;direction_history.append(sol.x)
        for fraction in .5**np.arange(12):
            try:ne,nm,ns,nc,na,nr=evaluate(fraction*sol.x[:-1]);br=grid.budget(ns)
            except (ValueError,AssertionError,np.linalg.LinAlgError):continue
            val=np.max(abs(ne))+12*max(0.,limit-min(nm))+22*max(0.,rad-min(br))
            if val<score-5e-6 and min(br)>=min(rad+.00002,min(rr)-1e-7) and min(nm)>=min(limit,min(mag)-1.e-7):
                ss,ci,a,rot=ns,nc,na,nr;ok=True;break
        if not ok:break
    for lev in q['validation']:
        u,ff=joint.sphere(lev)[:2];ff=np.array(ff,int);sa=Chart(sc0,u,ff);sb=Chart(ss,u,ff)
        bank=joint.sphere(3)[0];sample=chart.unit(bank@Rotation.from_rotvec([.113,.072,-.061]).as_matrix())
        eig,dirs=gramcheck(sc0,ss,sa,sb,sample,a,rot)
        check,marks=gramcheck(sc0,ss,sa,sb,n0,a,rot)
        y=ss.metric(marks)[1];wm=[weights(x,y,sg,60) for sg in (1,-1)];mag=[motion(x,y,tw,sg)[0] for tw,sg in zip(wm,(1,-1))]
        print('INDEPENDENT REGISTERED SURFACE SPECTRUM AND FREE MACRO',lev,eig.min(),eig.max(),mag,sa.meta,sb.meta,flush=True)
        np.savez_compressed(out/('full-freely-registered-sphere-and-physical-marks-level-'+str(lev)+'.npz'),initial=n0,terminal=marks,weights=wm,coeff=ss.c,s=ss.s,d=ss.d,initial_coeff=sc0.c,s0=sc0.s,d0=sc0.d,spectrum=eig,axes=ax,reg=regs[-1],sample=sample,terminal_samples=dirs,directions=direction_history)
if __name__=='__main__':main()
