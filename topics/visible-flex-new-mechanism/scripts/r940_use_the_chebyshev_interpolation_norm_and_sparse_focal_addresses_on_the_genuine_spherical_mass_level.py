"""Revisit only previously unresolved physical angle/parameter addresses, with the true tensor interpolation norm."""
import sys,json
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_check_the_full_physical_focal_radius_by_correlated_steiner_differentials_on_the_recentered_mass_corridor as stage
import r940_bound_both_signed_normal_radii_on_the_connected_596_station_spheres_with_their_two_exact_steiner_integrals as sample
mass=stage.mass
dy=mass.dy

def recalibrate(model,j):
    ps=[model[k+str(j)] for k in ('A','M')];nt,nb=ps[0].shape
    a=3+np.log(nt)+1e-8;b=3+np.log(nb)+1e-8
    prior=float(model['err'+str(j)]);e=5.001e-8*(1+a)+prior/(4*nt*nb)*a*b+2e-8
    return ps,min(e,prior)

def init_ref(model):
    ps,e=recalibrate(model,0);o,B=model['scalar_axis0'];y=-dy(o)/dy(B)
    def row(p):
        a=b=arb(0)
        for c in reversed(p[1:]):a,b=dy(c)+2*y*a-b,a
        return dy(p[0])+y*a-b
    A,M=[sum((-1)**i*row(c) for i,c in enumerate(p))+arb(0,1)*dy(e) for p in ps]
    return [M,M*M-4*arb.pi()*A]

@njit
def test(xx,tt,vv,idx,ms,ac,dt,bc,db,L,H,h):
    rem=[];minimum=1e9
    for j in range(len(idx)):
        x=np.empty((6,2))
        for f in range(6):
            lo=1e8;hi=-1e8
            for corner in idx[j]:
                a=xx[corner,f];b=tt[corner,f];c=vv[corner,f];z=a+ac*b+bc*c;w=dt*abs(b)+db*abs(c)
                lo=min(lo,z-w);hi=max(hi,z+w)
            e=9*h*h*ms[f]+2e-9;x[f,0]=lo-e;x[f,1]=hi+e
        p,m,w=stage.signed_curv(x);v=min(1/max(1e-16,-L)-max(w,p),1/max(1e-16,H)-m)-1e-8;minimum=min(minimum,v)
        if v<=0:rem.append(j)
    return np.array(rem,dtype=np.int64),minimum

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=160
    get=lambda s:np.load(next(root.rglob(s)));src=get('complete-three-integral-contact-corrected-spherical-motion.npz');axes=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    raw=get('correlated-signed-parallel-radius-with-all-remaining-angular-and-time-addresses.npz');boxes=raw['boxes'];runs=raw['failed_code_runs'];R=float(raw['radius'])
    old=get('global-two-moment-inverse-and-regular-parallel-boxes.npz');delta=float(old['delta']);model=get('area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz')
    ref=init_ref(model);inp=mass.build_samples(axes,np.vstack((src['coeff'],src['donor'])));grids={};tiny=mass.WorldGrid.axes(None,192,False,False)
    V=inp[:,:,-1];mv=mass.bounds(mass.grid(V,tiny),96);history=[];remain=[];pars=[];residual=[]
    for j in np.unique(runs[:,0]):
        sub=runs[runs[:,0]==j];ps,err=recalibrate(model,j);P=[stage.LocalMoments(p,err) for p in ps];center,B=model['scalar_axis'+str(j)]
        X=inp[:,:,j];T=inp[:,:,j+1]-X;mx=mass.bounds(mass.grid(X,tiny),96);mt=mass.bounds(mass.grid(T,tiny),96)
        todo=[];idx=[]
        for bi in np.unique(sub[:,1]):
            rs=sub[sub[:,1]==bi];codes=np.concatenate([np.arange(b,b+n) for jj,i,b,n in rs]);_,tc,tw,bc,bw,*_=boxes[bi]
            div=cfg['parameter_split']
            for a in np.linspace(tc-tw,tc+tw,div+1)[:-1]:
                for b in np.linspace(bc-bw,bc+bw,div+1)[:-1]:
                    ac=a+tw/div;cy=b+bw/div;dt=tw/div+3e-12;db=bw/div+3e-12
                    L,H,E=stage.inverse_bounds(P,2*ac-1,(cy-center)/B,2*dt+1e-10,db/B+1e-10,R,ref,delta)
                    ii=len(pars);pars.append([j,bi,ac,dt,cy,db,L,H,E]);idx.append(ii);todo.append(codes)
        for n in cfg['levels']:
            if not idx:break
            if n>768:
                finer=[]
                for cs in todo:
                    a=2*(cs//n);b=2*(cs%n);finer.append(np.stack([(a+i)*2*n+b+k for i in (0,1) for k in (0,1)],axis=1).ravel())
                todo=finer
            if n not in grids:grids[n]=mass.WorldGrid.axes(None,2*n,False,False)
            allcodes=np.unique(np.concatenate(todo));a=allcodes//(2*n);b=allcodes%(2*n)
            corners=np.stack([(a+i)*2*n+(b+k)%(2*n) for i in (0,1) for k in (0,1)],axis=1)
            vs,vi=np.unique(corners.ravel(),return_inverse=True);vi=vi.reshape(-1,4)
            xx,tt,vv=[sample.sparse_grid(grids[n],vs,c,n) for c in (X,T,V)]
            todo2=[];ii2=[];margin=1e8;visited=sum(map(len,todo))
            for ii,cs in zip(idx,todo):
                j0,b0,ac,dt,bc,db,L,H,E=pars[ii];vid=vi[np.searchsorted(allcodes,cs)]
                rem,price=test(xx,tt,vv,vid,mx+(abs(ac)+dt)*mt+(abs(bc)+db)*mv,ac,dt,bc,db,L,H,np.pi/n)
                margin=min(margin,price)
                if len(rem):ii2.append(ii);todo2.append(cs[rem])
            idx=ii2;todo=todo2;history.append([j,n,visited,len(idx),sum(map(len,todo)),margin,err])
            print('LEBESGUE-CONTROLLED TRUE SPHERICAL TUBE',history[-1],flush=True)
        for ii,cs in zip(idx,todo):
            cs=np.sort(cs);st=np.r_[0,np.flatnonzero(np.diff(cs)!=1)+1];en=np.r_[st[1:],len(cs)]
            remain.extend((j,ii,n,int(cs[a]),int(b-a)) for a,b in zip(st,en))
        residual.extend(idx);np.savez_compressed(out/'lebesgue-controlled-continuous-normal-interval-on-the-genuine-mass-root.npz',parameters=pars,history=history,open_parameters=residual,open_angular_runs=remain,radius=R)
    print('COMPLETE REPRICED SPHERICAL TUBE',R,len(pars),len(residual),sum(a[-1] for a in remain),flush=True)
if __name__=='__main__':main()
