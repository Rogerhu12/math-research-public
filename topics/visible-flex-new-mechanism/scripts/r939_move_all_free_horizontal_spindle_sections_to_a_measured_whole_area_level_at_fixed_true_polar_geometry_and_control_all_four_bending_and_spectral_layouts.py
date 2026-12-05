"""Move actual free horizontal sections to a measured whole-area level, keeping both hard patches intact."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import simpson
from scipy.optimize import brentq,linprog
import r939_change_the_same_marked_and_relabelled_spindle_at_newly_exposed_negative_curvature_peaks_and_all_four_closed_spectra as earlier


def read(src,name):
    with np.load(src/name) as z:return {k:z[k] for k in z.files}


def basis(values,grid):
    s=np.asarray(values);q=np.abs(s)
    t=np.r_[[grid[0]]*5,grid,[grid[-1]]*5];m=len(t)-6
    spline=BSpline(t,np.eye(m)[:,3:-3],5,extrapolate=False)
    a=np.clip(q,grid[0],grid[-1]);out=[]
    for d in range(3):
        result=spline(a,d)
        result[(q<=grid[0])|(q>=grid[-1])]=0
        if d==1:result*=np.sign(s)[:,None]
        out.append(result)
    return out


def weights(x,u):
    """Two quadrature rules for the same material integral, including the narrow missing end intervals."""
    r,ix=np.unique(x,return_inverse=True);out=np.zeros((2,len(x)))
    rad=np.diff(r);q=np.r_[rad[0],rad[:-1]+rad[1:],rad[-1]]/2
    a=simpson(np.eye(len(r)),x=r,axis=0)
    for v in (q,a):v[0]+=r[0];v[-1]+=1-r[-1]
    for i in range(len(r)):
        ids=np.flatnonzero(ix==i);angle=u[ids]%(2*np.pi);ii=np.argsort(angle)
        phi=angle[ii];h=np.diff(np.r_[phi,phi[0]+2*np.pi]);angular=(h+np.roll(h,1))/2
        if np.min(h)<=0:raise ValueError('Duplicate angular nodes in integration grid')
        out[:,ids[ii]]=np.array([q[i],a[i]])[:,None]*angular
    return out


def pl(X,faces,gradient=False):
    a,b,c=np.moveaxis(X[faces],1,0);A=np.cross(b-a,c-a);v=np.linalg.norm(A,axis=1)
    if np.min(v)<=0:raise ValueError('A closed triangle has zero area')
    if not gradient:return v.sum()/2
    n=A/v[:,None];w=np.zeros_like(X)
    for j,d in enumerate((b-c,c-a,a-b)):
        np.add.at(w,faces[:,j],np.cross(d,n)/2)
    return v.sum()/2,w


def change(W,b,c):
    h,p,k=[v@c for v in b]
    w=W.copy();x=W[0,:,:2];zs,zu=W[1,:,2],W[2,:,2]
    w[:,:,:2]*=(1+h)[None,:,None]
    w[1,:,:2]+=(p*zs)[:,None]*x;w[2,:,:2]+=(p*zu)[:,None]*x
    for j,i,l,zi,zl in ((3,1,1,zs,zs),(4,1,2,zs,zu),(5,2,2,zu,zu)):
        w[j,:,:2]+=p[:,None]*(zi[:,None]*W[l,:,:2]+zl[:,None]*W[i,:,:2])+(p*W[j,:,2]+k*zi*zl)[:,None]*x
    return w


def mesh_points(X,b,c):
    v=X.copy();v[:,:2]*=1+(b[0]@c)[:,None];return v


def forms(W,old_N):
    T=W[1:3].transpose(1,0,2);acc=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(len(T),2,2,3)
    area_n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(area_n,axis=1);N=area_n/area[:,None]
    sign=np.einsum('nd,nd->n',N,old_N)
    if np.any(abs(sign)<.75):raise ArithmeticError('Trial normal moved too far for orientation recovery')
    N*=np.sign(sign)[:,None]
    G=T@T.transpose(0,2,1);II=-np.einsum('nd,nijd->nij',N,acc);L=np.linalg.inv(np.linalg.cholesky(G))
    k,A=np.linalg.eigh(L@II@L.transpose(0,2,1));ray=L.transpose(0,2,1)@A
    return dict(X=W[0],T=T,acc=acc,N=N,G=G,II=II,K=k),ray,area


class Layout:
    def __init__(self,d,mesh,reference,grid,hard_area):
        self.d=d;self.W=d['W'];self.mesh=mesh;self.M=mesh['X']
        self.b=basis(self.W[0,:,2],grid);self.bm=basis(self.M[:,2],grid)
        self.w=weights(d['x'],d['u']);self.Aref=self.w@np.sqrt(np.linalg.det(d['reference_G']))+hard_area
        self.hard=hard_area;self.pl_ref=pl(reference['X'],reference['F'])
        self.fixed=dict(lower=reference['CR'],upper=reference['P1'])
        self.f,self.ray,self.a=forms(self.W,d['N'])
        self.pl,self.dv=pl(self.M,mesh['F'],True)
        self.L=np.linalg.inv(np.linalg.cholesky(d['reference_G']))
        y,V=np.linalg.eigh(self.L@d['G']@self.L.transpose(0,2,1))
        self.g=y-1;self.Gv=self.L.transpose(0,2,1)@V
        self.check=np.max(abs(self.f['G']-d['G']))
        if self.check>2e-8:raise ValueError('The material two-jet does not give its retained Gram')
    def state(self,C):
        W=change(self.W,self.b,C);X=mesh_points(self.M,self.bm,C)
        fields,_,a=forms(W,self.d['N'])
        vals=(self.w@a+self.hard)/self.Aref-1
        pg=pl(X,self.mesh['F'])/self.pl_ref-1
        return dict(W=W,F=fields,X=X,area=np.r_[vals,pg])
    def area_only(self,C):
        h=self.b[0]@C;p=self.b[1]@C
        t=self.f['T'].copy()
        t[:,:,:2]*=(1+h)[:,None,None]
        t[:,:,:2]+=(p[:,None]*t[:,:,2])[:,:,None]*self.W[0,:,None,:2]
        area=np.linalg.norm(np.cross(t[:,0],t[:,1]),axis=1)
        X=mesh_points(self.M,self.bm,C)
        return np.r_[(self.w@area+self.hard)/self.Aref-1,pl(X,self.mesh['F'])/self.pl_ref-1]
    def columns(self):
        n=self.b[0].shape[1];eye=np.eye(n)
        ar=[];bend=[];gram=[];eigen=[]
        F=self.f;inv=np.linalg.inv(F['G']);nr=F['N']
        for axis in eye:
            dW=change(self.W,self.b,axis)-self.W
            T=dW[1:3].transpose(1,0,2);dA=np.stack((dW[3],dW[4],dW[4],dW[5]),axis=1).reshape(-1,2,2,3)
            normal=-np.einsum('nid,nij,nj->nd',F['T'],inv,np.einsum('nid,nd->ni',T,nr))
            di=-np.einsum('nd,nijd->nij',nr,dA)-np.einsum('nd,nijd->nij',normal,F['acc'])
            dg=T@F['T'].transpose(0,2,1);dg+=dg.transpose(0,2,1).copy()
            dK=np.einsum('nib,nij,njb->nb',self.ray,di,self.ray)-F['K']*np.einsum('nib,nij,njb->nb',self.ray,dg,self.ray)
            dG=np.einsum('nib,nij,njb->nb',self.Gv,dg,self.Gv)
            darea=self.a*np.einsum('nij,nij->n',inv,dg)/2
            dx=mesh_points(self.M,self.bm,axis)-self.M
            ar.append(np.r_[self.w@darea/self.Aref,np.sum(self.dv*dx)/self.pl_ref])
            bend.append(dK);gram.append(dG);eigen.append(np.einsum('rnd,nd->r',self.mesh['loads'],dx))
        return [np.moveaxis(np.array(x),0,-1) for x in (ar,bend,gram,eigen)]

def ball_rows(frames,hard,grid,r,count):
    groups=frames+earlier.combined(frames,[v['G'] for v in frames])[0]
    out=[];stats=[]
    for F in groups:
        x,n,pairs=earlier.pairs(F,hard,r,count)
        mirror=np.array([1.,1.,-1.]);X=np.vstack((x,x*mirror));N=np.vstack((n,n*mirror))
        stats.append([np.max(v[0]) for v in pairs])
        for loss,i,j,sign,ray in pairs:
            bi=basis(X[i,2],grid);bj=basis(X[j,2],grid)[0]
            d=np.zeros((len(i),bi[0].shape[1],3));d[:,:,:2]=X[i,None,:2]*bi[0][:,:,None]-X[j,None,:2]*bj[:,:,None]
            z=np.zeros_like(d);z[:,:,:2]=-N[i,None,:2]*bi[0][:,:,None]
            z[:,:,2]=-np.sum(N[i,:2]*X[i,:2],axis=1)[:,None]*bi[1]
            z-=N[i,None,:]*np.einsum('nkd,nd->nk',z,N[i])[:,:,None]
            row=-np.einsum('nd,nkd->nk',ray,d+sign*r*z)
            out.append((loss,row))
    return out,np.array(stats)


def mesh_normal(X,N,b,C):
    lam=1+b[0]@C;lp=b[1]@C
    val=N.copy();val[:,:2]/=lam[:,None];val[:,2]-=lp/lam*np.sum(N[:,:2]*X[:,:2],axis=1)
    return val/np.linalg.norm(val,axis=1)[:,None]


def primary(vals):
    return (np.mean(vals[1],axis=0)+np.mean(vals[3],axis=0))/2


def optimize(layouts,old,cols,ball,scale,op):
    n=len(cols[0][0][0]);rows=[];rhs=[]
    def append(D,b,epi=0):
        D=np.atleast_2d(D);rows.append(np.column_stack((D,np.full(len(D),epi))));rhs.extend(np.broadcast_to(b,len(D)))
    for i,(lay,(a,K,G,S)) in enumerate(zip(layouts,cols)):
        k=lay.f['K'];target=np.abs(k).max();ii,jj=np.where(abs(k)>target-.12)
        append(np.sign(k[ii,jj,None])*K[ii,jj],target-abs(k[ii,jj]),-1)
        g=lay.g;lim=abs(g).max();ii,jj=np.where(abs(g)>lim-.085)
        append(np.sign(g[ii,jj,None])*G[ii,jj],lim-abs(g[ii,jj])+.00025)
        ratios=lay.mesh['ratios'];append(S,ratios.max()-ratios+.00011)
        perturb=np.maximum(abs(old[i])+.000035,.00020)
        append(a,perturb-old[i]);append(-a,perturb+old[i])
    for gap,grad in ball:
        keep=gap>=max(gap)-.0018
        append(grad[keep],max(max(gap)-.0000001,.00000015)-gap[keep])
    A=np.vstack(rows);b=np.array(rhs)
    d=primary([v[0] for v in cols]);err=float(primary(old))
    box=op['bound']
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,A_eq=np.r_[d,0.][None],b_eq=[-scale*err],
                bounds=[(-box,box)]*n+[(-.12,.003)],method='highs-ds')
    return sol,A,b,d,err


def align_measured_area(layouts,C,origin,target,bound):
    def val(a):
        return float(primary([v.area_only(a*C) for v in layouts])-target)
    a0=val(0);hi=min(1.4,bound/max(1e-30,np.max(abs(C))))
    if a0*val(hi)>0:return None
    return brentq(val,0.,hi,xtol=5e-12,rtol=5e-13)


def main(cfg,src,out):
    clock=time.perf_counter();op=cfg['physical_area'];grid=np.array(op['grid']);r=op['r'];record=[];accepted=[]
    hard_area=.330810794+2*np.pi*1.49**2*(1-np.cos(.723))
    def emit(kind,**kw):
        data=dict(kind=kind,seconds=time.perf_counter()-clock,**kw);record.append(data)
        with (out/'area-physical-progress.jsonl').open('a') as h:h.write(json.dumps(data,allow_nan=False)+'\n')
        print('REGISTERED_PHYSICAL_AREA',kind,json.dumps(data,allow_nan=False),flush=True)
    for j in op['times']:
        desc=op['inputs'][str(j)];hard=read(src,desc['hard']);hard=(hard['X'],hard['N'])
        n=192*29;cover=1.49*.723/(2*29)+1.49*np.sin(.723)*np.pi/192
        if hard[0][:n,2].max()>=grid[0] or hard[0][n:,2].min()-cover<=grid[-1]+op['cap_pad']:
            raise ArithmeticError('The chosen height band enters a true hard collar')
        layouts=[]
        for row in desc['layouts']:
            d=read(src,row['fields']);m=read(src,row['mesh']);init=read(src,row['initial_mesh'])
            layouts.append(Layout(d,m,init,grid,hard_area))
        zero=np.zeros(layouts[0].b[0].shape[1]);old=np.array([lay.area_only(zero) for lay in layouts])
        peak=np.array([abs(lay.f['K']).max() for lay in layouts]);metric=np.array([abs(lay.g).max() for lay in layouts])
        ratios=np.array([lay.mesh['ratios'].max() for lay in layouts])
        ball,initial_ball=ball_rows([lay.f for lay in layouts],hard,grid,r,op['contacts'])
        cols=[v.columns() for v in layouts]
        fd=zero.copy();fd[len(fd)//2]=1;errors=[]
        for lay,columns in zip(layouts,cols):
            e=2e-5;d=(lay.area_only(e*fd)-lay.area_only(-e*fd))/(2*e)
            errors.append(float(abs(d-columns[0]@fd).max()))
        if max(errors)>2e-7:raise ValueError(('Area derivative mismatch',errors))
        emit('baseline',index=j,area=old.tolist(),peak=peak.tolist(),spectral=ratios.tolist(),metric=metric.tolist(),ball=initial_ball.tolist(),FD=errors)
        for stage,frac in enumerate(op['fractions']):
            sol,A,b,dA,err=optimize(layouts,old,cols,ball,frac,op)
            np.savez_compressed(out/f'physical-area-level-model-{j}-{stage}.npz',A=A,b=b,area_row=dA,initial_area=old,
                target_fraction=frac,co=sol.x if sol.success else np.array([]),status=sol.status,message=sol.message)
            if not sol.success:
                emit('model',index=j,fraction=frac,status=sol.message);continue
            C=sol.x[:-1];target=(1-frac)*err
            a=align_measured_area(layouts,C,err,target,op['bound']*1.20)
            if a is None:
                emit('root',index=j,fraction=frac,bracket=False);continue
            C=a*C;states=[lay.state(C) for lay in layouts];ar=np.array([v['area'] for v in states])
            pp=np.array([abs(v['F']['K']).max() for v in states])
            gg=np.array([abs(np.linalg.eigvalsh(lay.L@v['F']['G']@lay.L.transpose(0,2,1))-1).max() for lay,v in zip(layouts,states)])
            bb=ball_rows([s['F'] for s in states],hard,grid,r,1)[1]
            ok=bool(np.all(pp<=np.maximum(peak,1/r)+op['curvature_room']) and
                    np.all(gg<=metric+op['metric_room']) and np.all(bb<=np.maximum(initial_ball+op['ball_room'],op['ball_floor'])) and
                    np.max(abs(ar))<np.max(abs(old)) and abs(primary(ar)-target)<1e-9)
            sr=None
            if ok:
                points=[(v['X'],mesh_normal(lay.M,lay.mesh['N'],lay.bm,C),lay.mesh['F']) for lay,v in zip(layouts,states)]
                mm=earlier.middle.systems(points,[lay.fixed for lay in layouts],op['load_count'])
                sr=np.array([m['ratios'].max() for m in mm])
                ok=bool(np.all(sr<=ratios+op['spectral_room']))
            emit('trial',index=j,fraction=frac,root=a,area=ar.tolist(),metric=gg.tolist(),peak=pp.tolist(),ball=bb.tolist(),spectral=None if sr is None else sr.tolist(),accepted=ok)
            if not ok:continue
            name=f'accepted-whole-area-level-spindle-{j}.npz';accepted.append(name)
            np.savez_compressed(out/name,coeff=C,grid=grid,time=cfg['shared_read']['times'][j],index=j,cap_pad=op['cap_pad'])
            for k,(lay,v,m) in enumerate(zip(layouts,states,mm)):
                data={key:lay.d[key] for key in ('x','u','source_x','source_u','material_J','material_H','reference_G') if key in lay.d}
                F=v['F'];np.savez_compressed(out/f'whole-area-physical-world-{j}-{k}.npz',**data,W=v['W'],N=F['N'],G=F['G'],II=F['II'],K=F['K'])
                np.savez_compressed(out/f'whole-area-physical-mesh-{j}-{k}.npz',**m)
            break
    result=dict(seconds=time.perf_counter()-clock,accepted=accepted,trials=record)
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False));emit('complete',accepted=accepted)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
