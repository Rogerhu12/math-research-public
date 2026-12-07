"""Adaptive geometric reference followed by two separate linear full-cap bending solves."""
from pathlib import Path
import importlib.util
import json
import sys
import numpy as np
from scipy.spatial import cKDTree, distance
from scipy.special import eval_jacobi
from scipy.linalg import lstsq
from scipy.optimize import least_squares

p=Path(__file__).with_name('r940_choose_a_closed_initial_cap_and_two_physical_temporal_jets_on_the_positive_outlet_with_fixed_contact_pairs.py')
sp=importlib.util.spec_from_file_location('tj',p);h=importlib.util.module_from_spec(sp);sp.loader.exec_module(h)
m=h.m;R=.300;m.RADIUS=R;h.R=R

def testbasis(r,u,order,depth):
    allp=[];x=r*r;t=1-x
    for n in range(order+1):
        for j in range(depth+2):
            if j>depth:
                e=.060
                a=(t/(t+e))**3
                b=-3*e*t**2/(t+e)**4;c=6*e*t*(e-t)/(t+e)**5
            else:
                a0=eval_jacobi(j,3,n,2*x-1)
                a1=(j+4+n)*eval_jacobi(j-1,4,n+1,2*x-1) if j else 0.
                a2=(j+4+n)*(j+5+n)*eval_jacobi(j-2,5,n+2,2*x-1) if j>1 else 0.
                a=t**3*a0;b=-3*t**2*a0+t**3*a1;c=6*t*a0-6*t**2*a1+t**3*a2
            v0=r**n*a
            v1=(n*r**(n-1)*a if n else 0)+2*r**(n+1)*b
            v2=(n*(n-1)*r**(n-2)*a if n>1 else 0)+2*(2*n+1)*r**n*b+4*r**(n+2)*c
            je=m.polar_jet(n,np.column_stack([v0,v1,v2]),r,u)
            allp.append(je.real)
            if n:allp.append(je.imag)
    return np.stack(allp,axis=2)
def true_price(y,data):
    d=m.evaluate(data,y,True);return d
def geomres(y):
    N,a,g,k=m.geometry(y)
    z=np.maximum(R*np.abs(k)-.983,0.)
    value=np.where(z<.5,z,np.sqrt(np.maximum(z-.25,0.)))
    return np.column_stack([np.sign(k)*value,3*np.maximum(.17-a,0.)])
def geomjac(y,Q):
    D=np.empty((len(y),3,5,3))
    for i in range(5):
        for j in range(3):
            t=2e-6*(1+abs(y[:,i+1,j]))
            v=y.copy();v[:,i+1,j]+=t;a=geomres(v);v[:,i+1,j]-=2*t;b=geomres(v)
            D[:,:,i,j]=(a-b)/(2*t[:,None])
    return np.einsum('nljc,njb->nlbc',D,Q[:,1:]).reshape(len(y),3,-1)

def universe(y,hard,hn):
    N=m.geometry(y)[0]
    return np.r_[y[:,0],hard],np.r_[N,hn]
def witnesses(y,hard,hn):
    x,n=universe(y,hard,hn);nc=len(y)
    a=x+R*n;b=x-R*n
    ds,k=cKDTree(b).query(a,k=7);i=np.repeat(np.arange(len(x)),7);j=k.ravel()
    v=((i<nc)|(j<nc))&(ds.ravel()<2*R+.003)&(np.linalg.norm(x[i]-x[j],axis=1)>.055)
    i=i[v];j=j[v];d=ds.ravel()[v]
    if len(i)>1600:
        ind=np.r_[np.argsort(d)[:1000],np.linspace(0,len(i)-1,600,dtype=int)];i=i[ind];j=j[ind]
    dirs=[]
    for p in range(800):
        zz=1-2*(p+.5)/800;aa=p*np.pi*(3-np.sqrt(5.))
        dirs.append([np.sqrt(1-zz*zz)*np.cos(aa),np.sqrt(1-zz*zz)*np.sin(aa),zz])
    proj=b@np.array(dirs).T
    ei=np.unique(np.r_[proj.argmax(axis=0),proj.argmin(axis=0)])
    dd=distance.cdist(b[ei],b);ej=dd.argmax(axis=1)
    kk=(ei<nc)|(ej<nc);ei=ei[kk];ej=ej[kk]
    err=abs(geomres(y)[:,:2]).max(axis=1)
    fids=np.unique(np.r_[np.linspace(0,nc-1,300,dtype=int),np.argsort(err)[-360:]])
    return i,j,ei,ej,fids

def projected(data,c,y,r,u,Y0,V0,A0,order,depth,sel):
    # Y is a genuinely fixed reference in these two linear equations.
    # All 3 components of the true clamped boundary velocity/acceleration
    # are imposed through V0,A0; all trial columns have two zero rim jets.
    Q=testbasis(r,u,order,depth)
    W=h.whites(h.bil(y,y))
    def w(v):return np.einsum('nij,nj...->ni...',W,v)
    T=w(h.biljac(y,Q))
    def solve(rhs):
        D=T[sel].reshape(-1,T.shape[-1]);b=-rhs[sel].ravel()
        scale=np.sqrt((D*D).sum(axis=0));scale=np.maximum(scale,1e-12);D=D/scale
        factors=np.ones(len(sel));best=None
        for it in range(4):
            ww=np.repeat(np.sqrt(factors),3)
            cc,res,rank,sing=lstsq(ww[:,None]*D,ww*b,cond=2e-9,lapack_driver='gelsd')
            coeff=(cc/scale).reshape(Q.shape[-1],3)
            residual=rhs+np.einsum('nij,j->ni',T,coeff.ravel())
            rmax=float(abs(residual).max());rms=float(np.sqrt(np.mean(residual*residual)))
            if best is None or rmax<best[0]:best=(rmax,rms,coeff.copy(),int(rank),float(sing[-1]),float(np.linalg.norm(D.T@(ww*ww*(D@cc-b)))/max(1.,np.linalg.norm(D)*np.linalg.norm(b))))
            wei=np.linalg.norm(residual[sel],axis=1);factors=np.minimum(250.,np.maximum(.15,(wei/max(1e-8,np.quantile(wei,.70)))**1.25))
        return best
    first=solve(w(h.bil(y,V0)))
    v=V0+np.einsum('njb,bc->njc',Q,first[2])
    second=solve(w(h.bil(y,A0)+h.bil(v,v)))
    a=A0+np.einsum('njb,bc->njc',Q,second[2])
    stats=lambda b:dict(max_all=b[0],rms_all=b[1],rank=b[3],sigma_min=b[4],projected_normal_equation=b[5])
    return dict(order=order,depth=depth,unknown=Q.shape[-1]*3,first_half=stats(first),second=stats(second)),v,a,first[2],second[2]

def main(inp,out):
    data=m.records(inp);c=np.load(next(Path(inp).rglob('all-three-entire-cap-states.npz')))
    dest=Path(out);dest.mkdir(parents=True,exist_ok=True)
    r,u=m.grid(36,96);n=len(r)
    Y,V0,A0=(h.seed(data,c,r,u,j) for j in range(3))
    Q=testbasis(r,u,6,3);nb=Q.shape[-1];z=np.zeros((nb,3))
    hard=data['six'][::6,::5,0].reshape(-1,3);hn=-data['normal'][::6,::5].reshape(-1,3)
    states=[];best=None;trace=[]
    for t in range(9):
        y=Y+np.einsum('njb,bc->njc',Q,z)
        i,j,ei,ej,fc=witnesses(y,hard,hn)
        # Only evaluate normal derivatives at registered contact witnesses.
        pts=np.unique(np.r_[i,j,ei,ej]);cap=pts[pts<n]
        remap={int(a):k for k,a in enumerate(pts)}
        idmap=lambda a:np.array([remap[int(v)] for v in a])
        ii,jj,ee,ff=map(idmap,(i,j,ei,ej))
        chain=np.unique(np.r_[fc,cap]);ind={int(a):k for k,a in enumerate(chain)};ca=np.array([ind[int(k)] for k in cap]);fa=np.array([ind[int(k)] for k in fc])
        left=pts[pts>=n]-n
        def rows(x,jac=False):
            yy=Y[chain]+np.einsum('njb,bc->njc',Q[chain],x.reshape(nb,3));yc=yy[ca]
            xx=np.r_[yc[:,0],hard[left]];nn=np.r_[m.geometry(yc)[0],hn[left]]
            a=xx+R*nn;b=xx-R*nn;v=a[ii]-b[jj];d=np.maximum(np.linalg.norm(v,axis=1),1e-10)
            vd=b[ee]-b[ff];dd=np.maximum(np.linalg.norm(vd,axis=1),1e-10)
            # Aim for a strict working margin while accounting for near
            # contacts on the identical smooth surface.
            fl=2*R-d;di=dd-(8*R-.003)
            if not jac:return np.r_[geomres(yy[fa]).ravel(),12*np.maximum(0.,fl)/R,6*np.maximum(0.,di)/R,.004*x]
            dg=geomjac(yy[fa],Q[fc]);dx,dn=h.coords_jet(yc,Q[cap])
            dp=np.pad(dx+R*dn,((0,len(left)),(0,0),(0,0)));dm=np.pad(dx-R*dn,((0,len(left)),(0,0),(0,0)))
            Jf=-12/R*np.einsum('ni,nbi->nb',v/d[:,None],dp[ii]-dm[jj]);Jf[fl<=0]=0
            Jd=6/R*np.einsum('ni,nbi->nb',vd/dd[:,None],dm[ee]-dm[ff]);Jd[di<=0]=0
            return np.vstack([dg.reshape(-1,nb*3),Jf,Jd,.004*np.eye(nb*3)])
        # Fix all contacts during a step; the independent full grid admits
        # only steps that reduce a geometric max violation or its mean.
        rr=least_squares(rows,z.ravel(),jac=lambda x:rows(x,True),method='trf',tr_solver='lsmr',tr_options={'maxiter':170},x_scale='jac',max_nfev=12)
        trial=rr.x.reshape(nb,3)-z
        def cost(x):
            yy=Y+np.einsum('njb,bc->njc',Q,x);err=geomres(yy)
            xx,nn=universe(yy,hard,hn);mi=cKDTree(xx-R*nn).query(xx+R*nn)[0].min()
            cc=xx-R*nn;sel=np.linspace(0,len(cc)-1,380,dtype=int);dmax=distance.cdist(cc[sel],cc).max()+2*R
            # Max balancing with a tail mean for equal constraints.
            v=np.array([abs(err[:,:2]).max(),12*max(0.,2*R-mi)/R,6*max(0.,dmax-10*R)/R,abs(err[:,2]).max()])
            return float(np.linalg.norm(v)+.25*np.linalg.norm(err)/np.sqrt(len(err))),v
        checked=[(cost(z+w*trial)[0],w) for w in (0.,.125,.25,.5,.75,1.)];_,w=min(checked);z+=w*trial
        yy=Y+np.einsum('njb,bc->njc',Q,z);score,vec=cost(z)
        obj=dict(step=t,accepted_fraction=w,contacts=len(i),focal=len(fc),score=score,scaled_gate_errors=vec.tolist(),true=m.evaluate(data,yy,True))
        trace.append(obj);print('REFERENCE',json.dumps(obj),flush=True)
        if best is None or score<best[0]:best=(score,z.copy(),t)
        if w==0 and t>1:break
    z=best[1];y=Y+np.einsum('njb,bc->njc',Q,z)
    sel=np.arange(0,n,2);result=[];fields={}
    for order,depth in [(5,3),(9,4),(13,5)]:
        # Evaluate the fit on the full material grid and keep all 96 angles;
        # rotate the training parity on alternate radial rows.
        ids=np.arange(n);train=ids[(ids%96+ids//96)%2==0]
        report,v,a,cv,ca=projected(data,c,y,r,u,Y,V0,A0,order,depth,train)
        result.append(report);fields['velocity_'+str(order)]=cv;fields['acceleration_'+str(order)]=ca
        print('TRUE_PROJECTION',json.dumps(report),flush=True)
    # Independently refine both angle and radial coordinates for the selected
    # geometry and largest linear spaces.
    rr,uu=m.grid(51,144);QQ=testbasis(rr,uu,6,3)
    ref=h.seed(data,c,rr,uu,0)+np.einsum('njb,bc->njc',QQ,z)
    V=h.seed(data,c,rr,uu,1);A=h.seed(data,c,rr,uu,2);QV=testbasis(rr,uu,13,5)
    V+=np.einsum('njb,bc->njc',QV,fields['velocity_13']);A+=np.einsum('njb,bc->njc',QV,fields['acceleration_13'])
    g=h.bil(ref,ref);W=h.whites(g)
    e1=np.einsum('nij,nj->ni',W,2*h.bil(ref,V));e2=np.einsum('nij,nj->ni',W,h.bil(ref,A)+h.bil(V,V))
    rec=dict(training_geometry=trace,selected_step=best[2],linear_projections=result,
        held_geometry=m.evaluate(data,ref,True),held_first=float(abs(e1).max()),held_first_rms=float(np.sqrt(np.mean(e1**2))),
        held_second=float(abs(e2).max()),held_second_rms=float(np.sqrt(np.mean(e2**2))),
        r=R,held_material_count=len(rr),phase_start=float(h.ANGLE))
    print('PROJECTED_CAP',json.dumps(rec),flush=True)
    (dest/'entire-reference-and-linear-projection.json').write_text(json.dumps(rec,indent=2))
    np.savez_compressed(dest/'actual-selected-reference-and-both-projected-physical-jets.npz',
        r=rr,u=uu,reference=ref,first=V,second=A,g=g,first_strain=e1,second_strain_coefficient=e2,shape_coeff=z,**fields)
if __name__=='__main__':main(*sys.argv[1:])
