"""Build physical whole-sphere charts from Green dipoles and measure their registered Gram tensors."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
from r940_use_four_of_the_actual_hard_material_marks_as_branch_values_for_a_closed_torus_period_test import make_mesh,sphere,unit,Boundary,ClosedCarrier,bank_material,load_single
from r940_select_signed_material_measures_inside_the_exposed_part_of_the_two_moment_rolling_closure import witnesses


def rowdot(x,y):
    return np.einsum('...i,...i->...',x,y)


def boost(n,a):
    aa=a@a
    return ((1-aa)*n+2*(1+n@a)[:,None]*a)/(1+2*(n@a)+aa)[:,None]


def chart(mesh):
    x,u,f=mesh.x,mesh.u,mesh.f
    tri=x[f]
    normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    area=np.linalg.norm(normal,axis=1)/2
    normal/=2*area[:,None]
    grad=np.cross(normal[:,None],tri[:,[2,0,1]]-tri[:,[1,2,0]])/(2*area[:,None,None])
    mat=area[:,None,None]*(grad@grad.transpose(0,2,1))
    K=coo_matrix((mat.ravel(),(np.broadcast_to(f[:,:,None],mat.shape).ravel(),
                                  np.broadcast_to(f[:,None,:],mat.shape).ravel())),shape=(len(u),)*2).tocsc()
    solver=splu(K[1:,1:]);centers=unit(u[f].sum(axis=1))
    poles=unit(np.array([[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]],float))
    face_ids=cKDTree(centers).query(poles)[1]
    anchors=cKDTree(u).query(unit(np.array([[.2,1,.1],[-1,-.3,.5],[.7,-.5,-.2]])))[1]
    rhs=np.zeros((len(u),8))
    for j,k in enumerate(face_ids):
        tang=tri[k,1]-tri[k,0];tang/=np.linalg.norm(tang)
        rhs[f[k],2*j]=grad[k]@tang
        rhs[f[k],2*j+1]=grad[k]@np.cross(normal[k],tang)
    sol=np.vstack((np.zeros((1,8)),solver.solve(rhs[1:])))
    # Three regular common anchor values fix the independent Möbius gauges.
    charts=[]
    for j in range(4):
        w=sol[:,2*j]+1j*sol[:,2*j+1];a,b,c=w[anchors]
        h=(w-a)*(b-c);k=(w-c)*(b-a)
        v=np.column_stack((2*(h*k.conjugate()).real,2*(h*k.conjugate()).imag,abs(h)**2-abs(k)**2))
        charts.append(unit(v))
    cs=np.array(charts);weights=(1-u@centers[face_ids].T)**3
    ns=unit(np.einsum('ij,jik->ik',weights,cs))
    point_area=np.bincount(f.ravel(),weights=np.repeat(area/3,3),minlength=len(u))
    weights_area=point_area/point_area.sum()
    ball=lambda z:z/np.sqrt(1+z@z)
    fit=least_squares(lambda z:weights_area@boost(ns,ball(z)),np.zeros(3),gtol=1e-13,xtol=1e-13,ftol=1e-13,max_nfev=120)
    aa=ball(fit.x);ns=boost(ns,aa);sgn=np.sign(np.median(np.linalg.det(ns[f])))
    ns[:,1]*=sgn
    # Orientation and spherical angles on every literal triangle of this chart.
    a,b,c=ns[f].transpose(1,0,2);den=1+rowdot(a,b)+rowdot(b,c)+rowdot(c,a)
    omega=2*np.arctan2(rowdot(a,np.cross(b,c)),den)
    ratio=area/np.maximum(abs(omega),1e-150)
    avg=np.einsum('ij,jik->ik',weights/(weights.sum(axis=1)[:,None]),cs)
    var=1-rowdot(avg,avg)
    report=dict(faces=len(f),wrong=int(np.sum(omega<=0)),degree=float(omega.sum()/(4*np.pi)),weight_error=float(np.linalg.norm(weights_area@ns)),
                area=float(area.sum()),smallest=float(omega.min()),chart_spread=float(np.percentile(var,99)),density=np.percentile(ratio,[0,2,50,98,100]).tolist())
    return ns,report


class Pullback:
    def __init__(self,n,x,f):
        self.n=n;self.x=x;self.f=f
        self.tree=cKDTree(unit(n[f].sum(axis=1)))
        self.inv=np.linalg.inv(n[f].transpose(0,2,1))
    def locate(self,dirs):
        idx=self.tree.query(dirs,k=min(36,len(self.f)))[1]
        c=np.einsum('nkij,nj->nki',self.inv[idx],dirs);den=c.sum(axis=2)
        val=np.divide(c,den[:,:,None],out=np.full_like(c,-1e9),where=den[:,:,None]>0)
        minval=val.min(axis=2);best=minval.argmax(axis=1);ix=idx[np.arange(len(idx)),best]
        hit=minval[np.arange(len(idx)),best]
        if hit.min() < -1e-6:
            for i in np.flatnonzero(hit< -1e-6):
                c0=self.inv@dirs[i];d=c0.sum(axis=1);v=c0/np.where(d>0,d,np.nan)[:,None];good=np.nanmin(v,axis=1)
                m=np.nanargmax(good);ix[i]=m;hit[i]=good[m]
        return ix,hit

    def eval(self,dirs,ds):
        ix,hit=self.locate(dirs)
        j=self.inv[ix];v=np.einsum('nij,nj->ni',j,dirs);w=v/v.sum(axis=1)[:,None];tri=self.x[self.f[ix]]
        X=np.einsum('ni,nij->nj',w,tri)
        deriv=np.einsum('nij,njk,nkl->nil',(tri-X[:,None]).transpose(0,2,1),j,ds)/v.sum(axis=1)[:,None,None]
        return X,deriv.transpose(0,2,1)@deriv,float(hit.min())


def local_frame(dirs):
    a=np.eye(3)[np.argmin(abs(dirs),axis=1)];a=unit(a-rowdot(a,dirs)[:,None]*dirs)
    return np.stack((a,np.cross(dirs,a)),axis=2)


def screens(charts,meshes,q,out,stage):
    dirs=sphere(2)[0];ds=local_frame(dirs);P=[Pullback(n,m.x,m.f) for n,m in zip(charts,meshes)]
    x,g,hit=P[0].eval(dirs,ds);l=np.linalg.inv(np.linalg.cholesky(g));tr=[]
    candidates=np.concatenate((np.eye(3)[None],Rotation.random(q['rotation_count'],random_state=317).as_matrix()))
    for j in (1,2):
        ranked=[]
        for k,R in enumerate(candidates):
            X,G,h=P[j].eval(dirs@R.T,np.einsum('ij,njk->nik',R,ds))
            lam=np.linalg.eigvalsh(l@G@l.transpose(0,2,1));err=abs(np.log(lam)).max(axis=1)
            xa=x-x.mean(axis=0);xb=X-X.mean(axis=0);D=np.linalg.svd(xa.T@xb/len(x),compute_uv=False)
            macro=np.sqrt(max(0.,(xa**2+xb**2).sum()/len(x)-2*D.sum()))
            ranked.append((float(np.quantile(err,.95)),float(err.max()),float(macro),k,h))
        picks=sorted(set([0,min(ranked)[3],min(ranked,key=lambda v:v[1])[3],max(ranked,key=lambda v:v[2])[3]]))
        rows=[]
        for k in picks:
            R=candidates[k];d=sphere(q['validation_level'])[0];ds2=local_frame(d)
            x0,g0,h0=P[0].eval(d,ds2);x1,g1,h1=P[j].eval(d@R.T,np.einsum('ij,njk->nik',R,ds2))
            li=np.linalg.inv(np.linalg.cholesky(g0));lam=np.linalg.eigvalsh(li@g1@li.transpose(0,2,1))
            signed=[];measure=[]
            for si in (1,-1):
                w,t=witnesses(x0,x1,si,q['witness_iterations']);measure.append(w);signed.append(t[-1][0])
            rows.append(dict(choice=k,rotation=R.tolist(),log_peak=float(abs(np.log(lam)).max()),spectral_interval=[float(lam.min()),float(lam.max())],
                             lower_macro=signed,hit=min(h0,h1)))
            np.savez_compressed(out/f'new-registration-{stage}-{j}-{k}.npz',directions=d,rotation=R,x0=x0,x1=x1,weights=measure,spectrum=lam)
        tr.append(rows)
    return tr


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    raw,sp,prev=map(Path,sys.argv[6:9]);rr=sorted(raw.rglob('phase-*-complete-material-rays.npz'));pa=sorted(raw.rglob('physical-nonconvex-*.npz'));sc=sorted(sp.rglob('physical-spectral-step-*.npz'));st=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));assert len(rr)==len(pa)==3 and len(sc)==len(st)==2
    curve=q['curve'];orig=np.array(Boundary(ws[pg['waist']],pg).waist['k']);pg['zero_based_curvature_changes']={str(i):float(v*curve[0]) for i,v in enumerate(orig)}
    pg.update(r=.955,rolling_background=dict(left=[curve[1]]*2,right=[curve[2]]*2,corner=[.00008,.00008]));B=ClosedCarrier(ws[pg['waist']],pg,0.);q['poly']=bank_material(geo)[0]
    for stage,(nd,lev) in enumerate(q['chart_levels']):
        meshes=[make_mesh(B,q,np.load(rr[j]),pa,np.load(sc[j-1]) if j else None,np.load(st[j-1]) if j else None,j,nd,lev) for j in range(3)]
        charts=[];reports=[]
        for phase,m in enumerate(meshes):
            n,rep=chart(m);charts.append(n);reports.append(rep)
            np.savez_compressed(out/f'physical-green-chart-{stage}-{phase}.npz',directions=n,x=m.x,faces=m.f,raw_directions=m.u)
        print('WHOLE CHARTS',stage,json.dumps(reports),flush=True)
        result=screens(charts,meshes,q,out,stage)
        (out/f'registrations-{stage}.json').write_text(json.dumps(dict(charts=reports,registrations=result)))
        print('INDEPENDENT REGISTERED PRICES',stage,json.dumps([[{k:v for k,v in rr.items() if k!='rotation'} for rr in rows] for rows in result]),flush=True)


if __name__=='__main__':main()
