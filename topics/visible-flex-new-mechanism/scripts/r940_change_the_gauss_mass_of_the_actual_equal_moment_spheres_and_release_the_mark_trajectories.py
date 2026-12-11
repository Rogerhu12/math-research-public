"""Solve three physical integral constraints on the updated reciprocal path and choose new material trajectories."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from r940_price_the_complete_material_metric_and_steiner_moment_controls_on_the_analytic_reciprocal_sphere_movie import Model,physical,quad,sphere,unit,local_frame
from r940_measure_the_balanced_signed_parallel_of_the_same_three_analytic_spheres import diameter
from r940_jointly_change_the_three_physical_nonconvex_rolling_spheres_and_their_positive_material_charts import measures
from r940_fit_a_common_radius_budget_on_three_whole_reciprocal_spheres_by_actual_mark_and_signed_curvature_constraints import evaluated


def field(tab,c):
    u,q,A,*_=evaluated(tab,c)
    return u,q,A


def price(z,v,wt,beta,full=False):
    u,g,A=[a+beta*b for a,b in zip(z,v)];du,dg,dA=v
    if u.min()<=.08:return np.nan,np.nan
    a,b,c=A[:,0,0],A[:,0,1],A[:,1,1];x,y=g.T;det=a*c-b*b
    w2=u*u+x*x+y*y;w=np.sqrt(w2);p=wt@(u*np.maximum(0,det)/w**3)
    dk=dA[:,0,0]*c+a*dA[:,1,1]-2*b*dA[:,0,1]
    der=wt@((det>0)*((du*det+u*dk)/w**3-3*u*det*(u*du+(g*dg).sum(1))/w**5))
    if not full:return p,der
    ar=wt@(w/u**3);H=wt@((u*u*(a+c)+c*x*x+a*y*y-2*b*x*y)/(2*u*u*w2))
    B=u[:,None,None]**2*np.eye(2)+g[:,:,None]*g[:,None,:];L=np.linalg.inv(np.linalg.cholesky(B))
    k=np.linalg.eigvalsh(L@A@L.transpose(0,2,1))*(u**3/w)[:,None]
    return [p,der,ar,H,H*H-4*np.pi*ar,k.min(),k.max(),1/w.max()]


def trace(z,donor,w,target,grid,tab):
    vals=[];last=0.
    for row,scan in zip(z,tab):
        roots=[]
        for i in range(len(grid)-1):
            if np.isfinite(scan[i:i+2]).all() and (scan[i]-target)*(scan[i+1]-target)<=0:
                roots.append(brentq(lambda v:price(row,donor,w,v)[0]-target,grid[i],grid[i+1],xtol=1e-12))
        if not roots:return None
        last=min(roots,key=lambda r:abs(r-last));vals.append(last)
    return np.array(vals)


def boost(p,J,a,b):
    c,s=np.cosh(b),np.sinh(b);x=p@a;dn=c+s*x;z=p+((c-1)*x+s)[:,None]*a
    dx=np.einsum('i,nij->nj',a,J)
    jj=(J+(c-1)*a[None,:,None]*dx[:,None,:])/dn[:,None,None]-(z/dn[:,None])[:,:,None]*(s*dx/dn[:,None])[:,None,:]
    return z/dn[:,None],jj


def world(m,c,s,d,p,J):
    x,N,dx,dN,E,*_=physical(m,c,p);D=(s*dx+d*dN)@(E.transpose(0,2,1)@J)
    return s*x+d*N,D.transpose(0,2,1)@D


def optimize_clock(q,m,cf,s,d,D0):
    n=sphere(q['clock_level'])[0];E=local_frame(n);x0,G0=world(m,cf[0],s[0],d[0],n,E);L=np.linalg.inv(np.linalg.cholesky(G0))
    rng=np.random.default_rng(81244);Ms=np.concatenate(([np.eye(3)],Rotation.random(q['starts'],random_state=rng).as_matrix()))
    charts=[];rows=[]
    for R in Ms:
        axis=unit(rng.normal(size=(1,3)))[0]
        for b in (0.,.45,.9):
            p,J=boost(n,E,axis,b);x,g=world(m,cf[-1],s[-1],d[-1],p@R.T,R@J)
            lam=np.linalg.eigvalsh(L@g@L.transpose(0,2,1));peak=np.max(abs(np.log(lam)))
            A=x0-x0.mean(0);B=x-x.mean(0);sv=np.linalg.svd(A.T@B/len(n),compute_uv=False)
            rms=np.sqrt(max(0,np.mean(np.sum(A*A+B*B,axis=1))-2*sv.sum()))
            charts.append((R,b,axis));rows.append((rms,peak))
    pick=set(sorted(range(len(rows)),key=lambda i:rows[i][1])[:12])
    for a in np.arange(0,max(z[0] for z in rows)+.1,.1):
        sub=[i for i,(r,_) in enumerate(rows) if a<=r<a+.1]
        pick.update(sorted(sub,key=lambda i:rows[i][1])[:3])
    pick.update(sorted(range(len(rows)),key=lambda i:-rows[i][0])[:12])
    ranks=[]
    for i in pick:
        R,b,axis=charts[i];p,J=boost(n,E,axis,b);x,_=world(m,cf[-1],s[-1],d[-1],p@R.T,R@J)
        _,mac=measures(x0,x,q['witness_iterations']);ranks.append((max(0,.3*D0+.015-min(mac)),rows[i][1],i,mac))
    best=min(ranks,key=lambda v:v[:3]);R,b,axis=charts[best[2]];rv=Rotation.from_matrix(R).as_rotvec()
    n=sphere(q['validation_level'])[0];E=local_frame(n);x0,G0=world(m,cf[0],s[0],d[0],n,E);L=np.linalg.inv(np.linalg.cholesky(G0));log=[]
    for i,(c,scale,offset) in enumerate(zip(cf,s,d)):
        t=i/(len(cf)-1);R0=Rotation.from_rotvec(rv*t).as_matrix();p,J=boost(n,E,axis,b*t);x,g=world(m,c,scale,offset,p@R0.T,R0@J)
        ev=np.linalg.eigvalsh(L@g@L.transpose(0,2,1));log.append([ev.min(),ev.max()])
    ww,mac=measures(x0,x,2*q['witness_iterations'])
    return dict(axis=axis.tolist(),boost=b,rotation=R.tolist(),working_signed=best[-1].tolist(),signed=mac.tolist(),required=.3*D0,whole=[np.min(log,0)[0],np.max(log,0)[1]]),ww,n,log


def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{i}.npz'))) for i in range(3)]
    base=np.load(next(root.rglob('actual-registered-movie-after-joint-corrections.npz')))['controls']
    m=Model(6);m.centers=list(np.split(data[0]['axes'],np.cumsum([2*i+1 for i in range(6)])))
    ts=np.linspace(0,1,q['phases']);cf=[]
    for t in ts:
        j=min(1,int(2*t));cf.append((1-2*t+j)*base[j]+(2*t-j)*base[j+1])
    cf=np.array(cf);ang,w=quad(q['quadrature']);tb=m.tab(ang);fine,wf=quad(q['fine']);tf=m.tab(fine)
    z=[field(tb,c) for c in cf];zf=[field(tf,c) for c in cf];scan=np.linspace(*q['scan']);records=[];allr=[]
    for j,amp in enumerate(q['donors']):
        v=np.zeros_like(base[0]);v[0]=1
        v[:9]+=amp*np.linalg.lstsq(tb[0][:,:9],(3*ang[:,1]**2-1)/2,rcond=None)[0]
        donor=field(tb,v);fd=field(tf,v)
        rg=np.array([price(a,donor,w,0.)[0] for a in z])
        tab=np.array([[price(a,donor,w,b)[0] for b in scan] for a in z])
        for target in sorted(set([rg[0],rg.min()-.035,4*np.pi+.75*(rg.min()-4*np.pi)]),reverse=True):
            if target<=4*np.pi:continue
            b=trace(z,donor,w,target,scan,tab);row=dict(donor=j,target=target,raw=[rg.min(),rg.max()],roots=b is not None);allr.append(row)
            if b is None:continue
            for i,(bb,zz) in enumerate(zip(b,zf)):
                for _ in range(8):
                    val,der=price(zz,fd,wf,bb)
                    if abs(val-target)<1e-9 or abs(der)<1e-8:break
                    bb-=np.clip((val-target)/der,-.025,.025)
                b[i]=bb
            a=np.array([price(x,fd,wf,y,True) for x,y in zip(zf,b)])
            if np.min(a[:,4])<=0:row['invalid_excess']=a[:,4].min();continue
            s=np.sqrt(a[0,4]/a[:,4]);d=(a[0,3]-s*a[:,3])/(4*np.pi)
            low=np.minimum(s/a[:,6]+d,s*a[:,7]+d);high=-s/a[:,5]-d;delta=(high.min()-low.min())/2;r=low.min()+delta;d+=delta
            cs=cf+b[:,None]*v;D=[s[k]*diameter(m,cs[k],ang)[0]+2*d[k] for k in [0,-1]]
            row.update(beta=[b.min(),b.max()],der=[a[:,1].min(),a[:,1].max()],poserr=np.max(abs(a[:,0]-target)),D=D,gap=D[1]-D[0],delta=delta,r=r,relative=r/D[0])
            records.append((row,cs,s,d,a,b,v));print('THREE INTEGRAL PHYSICAL PATH',json.dumps(row),flush=True)
    (out/'actual-root-search.json').write_text(json.dumps(allr,indent=2))
    for k,(row,c,s,d,a,b,v) in enumerate(sorted(records,key=lambda y:(y[0]['poserr']>1e-5,max(0,.1-y[0]['relative']),-abs(y[0]['gap'])))[:q['keep']]):
        rr,ww,n,logs=optimize_clock(q,m,c,s,d,row['D'][0]);print('ACTUAL RELEASED MATERIAL SPHERE',json.dumps(dict(physical=row,clock=rr)),flush=True)
        np.savez_compressed(out/f'actual-three-integral-released-mark-sphere-{k}.npz',raw=base,coeff=c,s=s,d=d,beta=b,donor=v,target=row['target'],phase=ts,delta=row['delta'],integrals=a,material=n,
            weights=ww,rotation=rr['rotation'],boost=rr['boost'],axis=rr['axis'],spectrum=logs)
if __name__=='__main__':main()
