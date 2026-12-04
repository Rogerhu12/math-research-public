"""Select finite spherical maps by their actual marked periods, preferred height and normal derivatives."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.interpolate import BPoly
from r938_apply_an_exact_spherical_area_map_to_the_entire_registered_periodic_gauss_frame import SphericalMap,MappedFrame,Shear,TAU
from r938_repair_the_returning_small_core_gauss_latitude_and_register_the_actual_height_of_both_tangent_columns import file_info,differential,inspect_ends,radial_samples


def grid(S,order,nu,shift,n):
    x=np.unique(np.r_[S.C.coordinate(S.C.knots),S.base.turn,np.linspace(0,S.T,n)])
    z,w=np.polynomial.legendre.leggauss(order);dy=(np.diff(x)[:,None]*w/2).ravel()
    y=((x[1:]+x[:-1])[:,None]/2+np.diff(x)[:,None]*z/2).ravel()
    u=TAU*(np.arange(nu)+shift)/nu
    v=S.evaluate(y[:,None],u[None,:]);p=S.radial(y)[1]
    N=v['N'].reshape(-1,3);Nu=v['N_u'].reshape(-1,3);Ny=v['N_y'].reshape(-1,3)
    z=N[:,2];theta=np.arctan2(N[:,1],N[:,0]);phi=v['phi'].ravel()
    dt=np.column_stack((np.cross(N,Nu)[:,2],np.cross(N,Ny)[:,2]))/(1-z*z)[:,None];dz=np.column_stack((Nu[:,2],Ny[:,2]))
    return dict(theta=theta,z=z,phi=phi,dt=dt,dz=dz,P=np.repeat(p,nu),dy=dy,nu=nu,y=y,u=u)


def height_and_period(grid,th,z,phi,offset):
    nu=grid['nu'];P=grid['P'];b=np.sqrt(1-z*z);ct=np.cos(th);st=np.sin(th)
    sn=np.sin(phi);cs=np.cos(phi)
    # e=cos(phi)e_theta+sin(phi)e_z, T=cos(phi)e_z-sin(phi)e_theta.
    ez=np.column_stack((-z*ct,-z*st,b));et=np.column_stack((-st,ct,np.zeros_like(th)))
    T=P[:,None]*(cs[:,None]*ez-sn[:,None]*et);e=P[:,None]*(cs[:,None]*et+sn[:,None]*ez)
    c=offset+grid['dy']@T.reshape(-1,nu,3).mean(axis=1)
    period=TAU*np.linalg.norm(e.reshape(-1,nu,3).mean(axis=1),axis=1)
    return c,float(max(period))


def shape(grid,th,z,p,der):
    dth,dz=der;P=grid['P'];b=np.sqrt(1-z*z);a,c=(dth*b[:,None]).T;d,f=(dz/b[:,None]).T
    C=P*(-a*np.sin(p)+d*np.cos(p)-c*np.cos(p)-f*np.sin(p))
    uu=(a*a+d*d);yy=(c*c+f*f);mix=a*c+d*f
    B=np.sqrt((uu+yy+np.hypot(uu-yy,2*mix))/2)/P
    return float(max(abs(C))),float(max(B))


def whole(F,Y,U):
    rows=[];fields={};maximum=0.;cw=0.;dw=0.;period=0.;Nmax=0.;ga=0.;gram=0.;lo=np.inf;hi=-np.inf
    dy=np.gradient(Y);dy[[0,-1]]*=.5
    for ids in np.array_split(np.arange(len(Y)),max(1,len(Y)//10)):
        v=F.evaluate(Y[ids,None],U[None,:]);P=F.radial(Y[ids])[1]
        cc=np.linalg.norm(v['curl'],axis=-1);i,j=np.unravel_index(np.argmax(cc),cc.shape)
        if cc[i,j]>=maximum:maximum=float(cc[i,j]);site=[float(Y[ids[i]]),float(U[j])]
        dn=np.stack((v['N_u'],v['N_y']),axis=-1)/P[:,None,None,None]
        Nmax=max(Nmax,float(np.linalg.svd(dn,compute_uv=False)[...,0].max()))
        w=dy[ids]*P**2;cw+=float(w@np.mean(cc**2,axis=1));dw+=float(w.sum())
        period=max(period,float(TAU*np.linalg.norm(v['Uu'].mean(axis=1),axis=-1).max()))
        ga=max(ga,float(max(abs(v['gauss_area']-v['target_area']).ravel())))
        M=np.stack((v['e'],v['T'],v['N']),axis=-1);gram=max(gram,float(np.max(abs(M.swapaxes(-1,-2)@M-np.eye(3)))))
        lo=min(lo,float(v['new_longitude_u'].min()));hi=max(hi,float(v['new_longitude_u'].max()))
        for key in ('N','N_u','N_y','e','T','Uu','Uy','div','curl'):fields.setdefault(key,[]).append(v[key])
    return dict(maximum_curl=maximum,curl_rms=float(np.sqrt(cw/dw)),maximum_normal_derivative=Nmax,maximum_period=period,
                gauss_area_error=ga,frame_gram=gram,longitude_u_range=[lo,hi],peak_site=site),{k:np.concatenate(v) for k,v in fields.items()}


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['spherical_steps'];S=dict(status='enter',paths=[],independent=[],old_angular_LP=0,old_phase_roots=0,old_spatial_solves=0);start=time.perf_counter_ns()
    def save():
        S['inner_ns']=time.perf_counter_ns()-start;q=out/'partial.tmp';q.write_text(json.dumps(S,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save();files={}
        for k,rec in cfg['input_objects'].items():
            f=inp/rec['name']
            if file_info(f)!=rec:raise ValueError('Different input '+k)
            files[k]=f
        F=Shear.load(files['frame'],files['parent']);base=F.base
        with np.load(files['rims'],allow_pickle=False) as w:
            ends=[w['independent_left'],w['independent_right']];ang=w['independent_u']
            off=w['left'][0].mean(axis=0)-w['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        BB=BPoly.from_power_basis(base.h.f).c;hard=[]
        for seg,z in ((base.segments[0],base.segments[0].zA),(base.segments[-1],base.segments[-1].zB)):
            a=BB@z;hard.append([float(a.min()),float(a.max())])
        S.update(original=cfg['input_objects']['parent'],hard_angular_Bernstein_height_estimates=hard,centroid_offset=off.tolist());save()
        G=grid(F,*op['screen']);C=grid(F,*op['selection'])
        candidates=[];smallest=np.inf
        for i,(sigma,bands,sgn) in enumerate(op['maps']):
            if not (hard[0][1]<bands[0] and bands[-1]<hard[1][0]):raise ValueError('Support meets a hard angular height graph')
            test=SphericalMap(sigma,bands,0);n=int(np.ceil(np.pi*test.derivative_bound/op['fraction']))
            h=sgn*np.pi/n;M=SphericalMap(sigma,bands,h)
            item=dict(case=i,sigma=sigma,bands=bands,step=h,steps_to_pi=n,positive_implicit_derivative=M.monotonicity,observations=[])
            S['paths'].append(item);save()
            picks=np.unique(np.rint(np.linspace(0,n,op['measure_steps'])).astype(int)).tolist();rec=[]
            for k,(th,z,ph,_) in M.path(G['theta'],G['z'],G['phi'],None,n,set(picks)):
                c,per=height_and_period(G,th,z,ph,off)
                rec.append([int(k),float(c[2]),per]);item['observations']=rec
            idx=sorted(range(len(rec)),key=lambda j:abs(rec[j][1]-op['height']))[:2];probes=set()
            for j in idx:
                k=rec[j][0]
                probes.update(range(max(1,k-int(np.ceil(n/(op['measure_steps']-1)))),
                                    min(n,k+int(np.ceil(n/(op['measure_steps']-1))))+1))
            # A changed, finer material quadrature decides the actual candidates. No angular roots are reused.
            cands=[]
            for k,(th,z,ph,der) in M.path(C['theta'],C['z'],C['phi'],(C['dt'],C['dz']),max(probes),probes):
                c,per=height_and_period(C,th,z,ph,off);cu,no=shape(C,th,z,ph,der)
                cost=abs(c[2]-op['height']);legal=bool(op['height_window'][0]<=c[2]<=op['height_window'][1])
                row=dict(k=int(k),height=c.tolist(),period=per,curl=cu,normal=no,legal=legal)
                cands.append(row);candidates.append((not legal,cost if not legal else np.log1p(cu)+np.log1p(no)+per,i,k,M,row))
            item['verified_near_height']=cands;save()
        ranked=sorted(candidates,key=lambda q:q[:4]);lawful=[v for v in ranked if not v[0]]
        for order,pick in enumerate((lawful or ranked)[:op['retained']]):
            _,_,idx,k,M,point=pick
            X=MappedFrame(F,M.sigma,[M.lo,M.a,M.b,M.hi],M.step,k)
            f=out/('complete-spherically-mapped-gauss-frame-%d.npz'%order)
            X.archive(f,cfg['input_objects']['parent']['sha256'],cfg['input_objects']['frame']['sha256'])
            row=dict(case=idx,count=k,definition=file_info(f),selection=point)
            S['independent'].append(row);save()
            H=grid(F,*op['final_height'])
            _,(th,z,ph,_)=next(M.path(H['theta'],H['z'],H['phi'],None,k));c,period=height_and_period(H,th,z,ph,off)
            y=np.unique(np.r_[radial_samples(base.F,op['read_rows']),base.breaks,.02167627341654471]);u=TAU*(np.arange(op['read_angles'])+.427)/op['read_angles']
            sh,fields=whole(X,y,u)
            row.update(independent_centroid=c.tolist(),independent_period=period,whole=sh,rims=inspect_ends(X,ends,ang),
                differential=differential(X,F.T*(np.arange(1,18)+.313)/19,TAU*(np.arange(17)*.121+.372),8e-7))
            packed=out/('held-material-field-after-the-spherical-map-%d.npz'%order);np.savez_compressed(packed,y=y,u=u,**fields)
            row['fields']=file_info(packed);save()
        S.update(status='completed_finite_spherical_maps',scope='The degree-one area maps preserve the sphere and the registered hard neighborhoods. Derivative, period, height and curvature-column readings use finite material quadratures. Each finite composition stays usable if a world longitude folds. The position and its true normal tube remain separate.');save()
    except BaseException as e:S.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('SMALL_CORE_SPHERICAL_MAP_RESULT',json.dumps(S,allow_nan=False),flush=True)


if __name__=='__main__':main()
