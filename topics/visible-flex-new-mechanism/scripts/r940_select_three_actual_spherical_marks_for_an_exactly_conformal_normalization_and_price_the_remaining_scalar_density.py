"""Screen material triples on the actual certified sphere, rigorously price accepted displacements and measure chart scale."""
from pathlib import Path
import json,sys,itertools
import numpy as np
from scipy.spatial import cKDTree
from numba import njit
from flint import arb,ctx
import r940_enclose_the_actual_initial_diameter_and_both_registered_signs_at_the_two_exact_gauss_mass_roots as end
import r940_change_the_physical_spheres_on_the_connected_path_using_their_hersch_centered_area_moments as conformal
from numpy.polynomial.legendre import Legendre
joint=end.joint;dy=end.dy

def unit(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)

def positions(n,c,axes,s,d):
    U=np.zeros(len(n));g=np.zeros_like(n);i=0
    for l in range(7):
        ax=axes[i:i+2*l+1];cc=c[i:i+2*l+1];L=Legendre.basis(l);x=n@ax.T
        U+=L(x)@cc;g+=(L.deriv()(x)*cc)@ax;i+=2*l+1
    g-=n*np.sum(n*g,axis=-1)[:,None]
    return s*n/U[:,None]+d*unit(U[:,None]*n+g)

@njit
def value(X,Y,w):
    # Squared Procrustes RMS on three points, in two centered Gram matrices.
    mx=w@X;my=w@Y;xx=X-mx;yy=Y-my;C=xx.T@(w.reshape(3,1)*yy)
    vx=np.cross(X[1]-X[0],X[2]-X[0]);vy=np.cross(Y[1]-Y[0],Y[2]-Y[0])
    prod=w[0]*w[1]*w[2]*np.sqrt(np.sum(vx*vx)*np.sum(vy*vy))
    en=0.
    for i in range(3):en+=w[i]*(np.sum(xx[i]*xx[i])+np.sum(yy[i]*yy[i]))
    return np.sqrt(max(0.,en-2*np.sqrt(np.sum(C*C)+2*prod)))

@njit
def screen(X,Y,weights,seed,capacity):
    # First rank with uniform weights and the best pair on the three vertices. Reprice the shortlist below.
    n=len(X);score=np.zeros(capacity);bank=np.zeros((capacity,3),np.int64);lowest=0
    uniform=np.ones(3)/3
    for i in range(n-2):
        for j in range(i+1,n-1):
            for k in range(j+1,n):
                ids=np.array([i,j,k]);x=X[ids];y=Y[ids];v=value(x,y,uniform)
                if v>score[lowest]:
                    score[lowest]=v;bank[lowest]=ids;lowest=np.argmin(score)
    return bank

def homogeneous(n):
    a=np.stack([n[:,0]+1j*n[:,1],1-n[:,2]],axis=1);b=np.stack([1+n[:,2],n[:,0]-1j*n[:,1]],axis=1)
    v=np.where((n[:,2]>0)[:,None],b,a);return v/np.linalg.norm(v,axis=1)[:,None]

def canonical(z):
    ab=lambda a,b:a[0]*b[1]-a[1]*b[0]
    return np.array([[z[0,1],-z[0,0]],[z[2,1],-z[2,0]]])*np.array([ab(z[1],z[2]),ab(z[1],z[0])])[:,None]

def uniform_chart(c,axes,s,d,level):
    n,f=joint.sphere(level)[:2];f=np.array(f,int);X=positions(n,c,axes,s,d)
    y,unused,weights,blank,meta=conformal.chart(n,f,X,np.empty((len(n),0,3)))
    a,b,k=y[f].transpose(1,0,2);tor=2*np.arctan2(abs(np.linalg.det(y[f])),1+np.sum(a*b+b*k+k*a,axis=1));v=np.bincount(f.ravel(),weights=np.repeat(tor/3,3),minlength=len(n))
    tri=X[f];pa=.5*np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1);area=np.bincount(f.ravel(),weights=np.repeat(pa/3,3),minlength=len(n))
    return n,y,np.log(area/v),meta

def interpolate(mesh,val,new,normalize=False):
    d,ii=cKDTree(mesh).query(new,k=5);w=1/np.maximum(1e-14,d)**2;w/=w.sum(1)[:,None]
    z=np.einsum('ij,ij...->i...',w,val[ii])
    return unit(z) if normalize else z

def ratio(c0,c1,a,b):
    n,y,l,m=c0;nn,yy,ll,mm=c1
    old=homogeneous(interpolate(n,y,a,True));new=homogeneous(interpolate(nn,yy,b,True))
    M=np.linalg.solve(canonical(new),canonical(old));z=homogeneous(y)@M.T
    q=np.sum(abs(z)**2,axis=1);prod=z[:,0]*z[:,1].conj()
    f=np.stack([2*prod.real,2*prod.imag,abs(z[:,0])**2-abs(z[:,1])**2],axis=1)/q[:,None]
    rr=interpolate(yy,ll,f)+2*np.log(abs(np.linalg.det(M)))-2*np.log(q)-l
    return [float(rr.min()),float(rr.max()),float(np.linalg.cond(M)),float(np.max(abs(rr)))]

def certified_lower(xs,ys,weights):
    w=[dy(x) for x in weights];sw=sum(w);w=[x/sw for x in w]
    def norm(x):return sum(v*v for v in x)
    def dist(x,y):return [v-z for v,z in zip(x,y)]
    def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
    means=lambda X:[sum(t*x[j] for t,x in zip(w,X)) for j in range(3)]
    mx,my=means(xs),means(ys);xx=[dist(x,mx) for x in xs];yy=[dist(x,my) for x in ys]
    en=sum(w[i]*(norm(xx[i])+norm(yy[i])) for i in range(3))
    C=[sum(w[i]*xx[i][a]*yy[i][b] for i in range(3)) for a in range(3) for b in range(3)]
    sx=norm(cross(dist(xs[1],xs[0]),dist(xs[2],xs[0]))).sqrt()
    sy=norm(cross(dist(ys[1],ys[0]),dist(ys[2],ys[0]))).sqrt()
    z=en-2*(norm(C)+2*w[0]*w[1]*w[2]*sx*sy).sqrt()
    return 0. if not z>0 else float(z.sqrt().lower())-1e-9

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda s:np.load(next(root.rglob(s)));par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');ax=get('analytic-reciprocal-sphere-6-0.npz')['axes'];st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    v=cur['donor'];coeff=cur['coeff'];inp=end.mass.build_samples(ax,np.vstack((coeff,v)));raw=[];shapes=[];true=[];delta=dy(float(bal['offset']));axes=[[dy(z) for z in a] for a in ax]
    for j,row in ((0,st[0]),(16,st[-1])):
        beta=row[3:5];fun,ref0,_,_,_,_,_=end.endpoint(inp,j,beta,1536,48)
        if j==0:ref=ref0
        S=[];D=[];bs=np.linspace(*beta,257)
        for l,h in zip(bs,bs[1:]):
            A,M=fun(end.box(l-1e-12,h+1e-12));s=(ref[1]/(M*M-4*arb.pi()*A)).sqrt();d=(ref[0]-s*M)/(4*arb.pi())+delta
            S.append(s);D.append(d)
        bd=lambda arr:min(x.lower() for x in arr).union(max(x.upper() for x in arr))
        s,d=bd(S),bd(D);raw.append([s,d]);B=dy(beta[0]).union(dy(beta[1]))
        true.append([dy(x)+B*dy(a) for x,a in zip(coeff[j],v)])
        shapes.append([coeff[j]+np.mean(beta)*v,ax,float(s.mid()),float(d.mid())])
    ids=np.flatnonzero(bal['weights'].max(axis=0)>1e-9);orig=unit(bal['material'][ids])
    m=unit(np.vstack([orig,joint.sphere(cfg['material_grid'])[0]]));p=end.jointpath.maps(par,cur,bal,m,1.)[0];p=unit(p)
    X,Y=[positions(z,*sc) for z,sc in zip((m,p),shapes)]
    w=np.array([[i,j,12-i-j] for i in range(13) for j in range(13-i)],float)/12
    triples=screen(X,Y,w,0,cfg['keep']);rank=[]
    for iii in triples:
        values=[value(X[iii],Y[iii],wt) for wt in w];k=np.argmax(values);rank.append((values[k],iii,w[k]))
    rank.sort(key=lambda z:-z[0])
    ch=[uniform_chart(*sc,cfg['chart']) for sc in shapes]
    print('ACTUAL PREVIOUS REGISTRATION SPHERICAL TRIPLES',len(m),rank[0][0],rank[0][1],rank[0][2],'charts',[t[-1] for t in ch],flush=True)
    bank=[]
    for start,(v0,iii,wt0) in enumerate(rank[:cfg['starts']]):
        a=m[iii].copy();b=p[iii].copy();birth=b.copy();wt=wt0.copy()
        if np.count_nonzero(wt)<3:wt=.97*wt+.01
        for k in range(cfg['move']+1):
            y=positions(b,*shapes[1]);x=X[iii];val=value(x,y,wt)
            if k==0 or k%5==0 or val>=cfg['target']:
                rate=ratio(*ch,a,b);bank.append((val,rate,np.max(np.linalg.norm(b-birth,axis=1)),a.copy(),b.copy(),wt.copy(),start,k,iii.copy()))
            if val>=cfg['target']:break
            grad=np.zeros_like(b)
            for z in range(3):
                for t in range(3):
                    vv=np.zeros_like(b);vv[z,t]=1e-5
                    yp=positions(unit(b+vv),*shapes[1]);ym=positions(unit(b-vv),*shapes[1])
                    grad[z,t]=(value(x,yp,wt)-value(x,ym,wt))/2e-5
            grad-=b*np.sum(b*grad,axis=1)[:,None]
            if np.max(np.linalg.norm(grad,axis=1))<1e-8:break
            b=unit(b+cfg['step']*grad/np.max(np.linalg.norm(grad,axis=1)))
    good=[v for v in bank if v[0]>=cfg['target']];select=min(good,key=lambda q:(q[2],q[1][-1])) if good else max(bank,key=lambda q:q[0])
    def world(z,i):
        out=[];s,d=raw[i]
        for n in z:
            q=end.unit([dy(x) for x in n]);u,g=end.sphere_field(q,axes,true[i]);w0=(u*u+sum(v*v for v in g)).sqrt()
            out.append([s*q[k]/u+d*(u*q[k]+g[k])/w0 for k in range(3)])
        return out
    results=[]
    for use in (bank[0],select):
        val,r,move,a,b,w0,start,k,iii=use;lower=certified_lower(world(a,0),world(b,1),w0)
        results.append([val,lower,move,*r,start,k]);print('TRUE BOTH-SIGN THREE-POINT DISPLACEMENT AND FINITE CONFORMAL FACTOR',results[-1],iii,w0,flush=True)
    for lev in cfg['independent']:
        new=[uniform_chart(*sc,lev) for sc in shapes];print('INDEPENDENT FULL CONFORMAL AREA RATIO AT THE THICK SPHERES',lev,ratio(*new,select[3],select[4]),[v[-1] for v in new],flush=True)
    np.savez_compressed(out/'three-physical-marks-two-signed-displacements-and-conformal-area-scale.npz',initial=select[3],terminal=select[4],weights=select[5],calibration=results,original=p[select[-1]],mesh_indices=select[-1],area_intervals=np.array([[str(x) for x in z] for z in raw]))
if __name__=='__main__':main()
