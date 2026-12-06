"""Nonradial strain response on one full nonplanar positive cap plus its actual negative-curvature attachment."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.linalg import lstsq
from geometry import mesh,tangent_phase
import belt

def operators(P,tri):
    A=P[tri[:,1]]-P[tri[:,0]];B=P[tri[:,2]]-P[tri[:,0]];n=np.cross(A,B);d=np.linalg.norm(n,axis=1);area=d/2
    if np.min(area)<1e-16:raise ArithmeticError(('degenerate sampled face',float(min(area)),np.where(area<1e-16)[0][:12].tolist()))
    e=A/np.linalg.norm(A,axis=1)[:,None];f=np.cross(n/d[:,None],e)
    aa=np.linalg.norm(A,axis=1);ba=np.sum(B*e,axis=1);bb=np.sum(B*f,axis=1)
    r1=1/aa;r2=-ba/(aa*bb);r3=1/bb
    cx=np.stack((-r1,r1,0*r1),axis=1);cy=np.stack((-r2-r3,r2,r3),axis=1)
    D=np.stack((cx[:,:,None]*e[:,None,:],cy[:,:,None]*f[:,None,:],
              (cy[:,:,None]*e[:,None,:]+cx[:,:,None]*f[:,None,:])/np.sqrt(2)),axis=1)
    cols=3*tri[:,None,:,None]+np.arange(3)[None,None,None,:];ids=3*np.arange(len(tri))[:,None,None,None]+np.arange(3)[None,:,None,None]
    O=coo_matrix((D.ravel(),(np.broadcast_to(ids,D.shape).ravel(),np.broadcast_to(cols,D.shape).ravel())),
        shape=(len(tri)*3,len(P)*3)).tocsr()
    return O,area
def envelope(row):
    a,b,m=row.T;q=(a+b)/2;d=np.hypot((a-b)/2,m/np.sqrt(2));return np.maximum(abs(q-d),abs(q+d))
def stats(reg,cost,area):
    summary={}
    for name in np.unique(reg):
        use=reg==name
        summary[name]=dict(count=int(sum(use)),rms=float(np.sqrt(np.sum(area[use]*cost[use]**2)/sum(area[use]))),
                           max=float(max(cost[use])),q99=float(np.quantile(cost[use],.99)))
    return summary
def fit(md,fields,n):
    P=md['P'];tri=md['tri'];A,ar=operators(P,tri);reg=md['reg']
    j0=md['rows'].tolist().index('return');v0=md['stations'];idx=md['idx'];fixed=np.arange((j0+2)*n)
    f=np.zeros_like(P);hard=fields[192]
    for j in range(j0+2):
        t=v0[j]
        if t<=.30:
            cnt=min(fields,key=lambda k:abs(k*.30/192-t));v=fields[cnt][0][idx]
        else:
            h=t-.30;v=hard[0][idx]+h*hard[1][idx]+h*h*hard[2][idx]/2
        f[j*n:(j+1)*n]=v
    free=np.setdiff1d(np.arange(len(P)),fixed);ix=(3*free[:,None]+np.arange(3)).ravel()
    Aw=A.multiply(np.repeat(np.sqrt(ar),3)[:,None]).tocsr();b=-Aw@f.ravel();Af=Aw[:,ix].tocsr()
    dr=np.maximum(1e-8,np.asarray(Af.power(2).sum(axis=0)).ravel());H=(Af.T@Af+diags(dr*1e-9)).tocsc()
    f.ravel()[ix]=splu(H).solve(Af.T@b);rr=(A@f.ravel()).reshape(-1,3);cost=envelope(rr)
    omega=np.array([.32,-.17,.80]);rigid=np.max(abs(A@np.cross(omega,P).ravel()))
    return f,rr,ar,stats(reg[tri[:,0]],cost,ar),float(rigid)
def recovered(md,field,check):
    tree=cKDTree(md['P']);P=check['P'];normal=check['N']
    sample=np.linspace(0,len(P)-1,min(7000,len(P)),dtype=int);P=P[sample];normal=normal[sample]
    near,ids=tree.query(P,k=40)
    alt=np.where(abs(normal[:,1,None])<.85,np.array([[0,1.,0]]),np.array([[1.,0,0]]))
    E=np.cross(normal,alt);E/=np.linalg.norm(E,axis=1)[:,None];F=np.cross(normal,E)
    strain=[];value=[];condition=[];rigid=[]
    w=np.array([.32,-.17,.80]);rig=np.cross(w,md['P'])
    for j in range(len(P)):
        use=(md['N'][ids[j]]@normal[j])>.68;ii=ids[j,use];d=md['P'][ii]-P[j];l=max(near[j,-1],1e-7)
        x=d@E[j]/l;y=d@F[j]/l;z=d@normal[j]/l
        B=np.stack((1+x*0,x,y,z,x*x,x*y,y*y),axis=1);wt=np.exp(-2*(x*x+y*y))
        coef,_,_,sv=lstsq(B*wt[:,None],np.c_[field[ii],rig[ii]]*wt[:,None],cond=1e-10)
        gu,gv=coef[1:3]/l
        def row(a,b):
            return [a@E[j],b@F[j],(a@F[j]+b@E[j])/np.sqrt(2)]
        strain.append(row(gu[:3],gv[:3]));rigid.append(row(gu[3:],gv[3:]));value.append(coef[0,:3])
        condition.append(float(sv[-1]/sv[0]) if len(sv) else 0.)
    strain=np.array(strain);costs=envelope(strain)
    return sample,strain,np.array(value),np.array(condition),stats(check['reg'][sample],costs,np.ones(len(costs))),float(np.max(np.abs(rigid)))
def run(belt_dir,closed_dir,n,out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True);n=int(n);level={96:1,128:2,192:3}[n]
    with np.load(Path(belt_dir)/'negative-whole-circle-0.npz') as f:hard={k:f[k] for k in ('jets','N')}
    with np.load(Path(closed_dir)/'closed-transverse-caps-0.npz') as f:data={k:f[k] for k in ('s','v','jets','normal_inward')}
    unique=np.r_[True,np.diff(data['v'])>1e-7]
    for k in ('v','jets','normal_inward'):data[k]=data[k][unique]
    V=tangent_phase(2048);fd=None
    if n==128:
        e=1e-5
        plus=belt.solve(e,256,192,None)[0];minus=belt.solve(-e,256,192,None)[0]
        fd=float(np.max(abs((plus[:,2:5]-minus[:,2:5])/(2*e)-V[192][0][::8])))
    model=mesh(data,hard,n,level);check=mesh(data,hard,n+9,level,True)
    f,rr,area,work,rig=fit(model,V,n)
    np.savez_compressed(out/'native-solve-checkpoint.npz',V=f,strain=rr,tri=model['tri'],P=model['P'],N=model['N'],area=area)
    ids,c,v,cond,test,hrig=recovered(model,f,check)
    report=dict(azimuths=n,vertices=len(f),faces=len(rr),analytic_dir_fd=fd,working=work,independent=test,
           facet_rigid_velocity_residual=rig,held_rigid_velocity_residual=hrig,min_area=float(min(area)),max_area=float(max(area)),
           worst_speed=float(np.linalg.norm(f,axis=1).max()),rms=float(np.sqrt(np.sum(area*np.sum(rr**2,axis=1))/sum(area))))
    print('NONRADIAL_WHOLE_CAP_VELOCITY',json.dumps(report,separators=(',',':')),flush=True)
    (out/'whole-cap-velocity-budget.json').write_text(json.dumps(report,separators=(',',':')))
    np.savez_compressed(out/'full-material-velocity-and-stress.npz',P=model['P'],N=model['N'],tri=model['tri'],reg=model['reg'],st=model['st'],s=model['s'],
        V=f,area=area,strain=rr,stress=area[:,None]*rr,heldP=check['P'][ids],heldN=check['N'][ids],heldV=v,held_strain=c,
        reg_held=check['reg'][ids],condition=cond,hard_V=V[192][0],hard_dV=V[192][1],hard_d2V=V[192][2])
if __name__=='__main__':run(*sys.argv[1:])
