"""Recover the physical point at each prescribed horizontal azimuth and height on the sixth beta cap. Two ordered one-dimensional sections supply global brackets."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from r940_register_the_actual_equal_length_convex_caps_by_one_monotone_oblique_support_projection_per_normal_meridian import Actual,start_angle,position,triangulate
from r940_differentiate_the_complete_harmonic_metric_and_twelve_boundary_energies_of_the_real_rolling_cap_in_all_physical_support_directions import setup

def level(W,phi,height,lguess):
    ub,e=W.S.rim(phi);b=e['b'][:,0];clamp=height<=e['X'][:,2];lo=b.copy();hi=np.full(len(b),np.pi/2);l=np.clip(lguess,lo,hi)
    x=e['X'].copy();normal=e['N'].copy();vs=W.S.co[0](ub,1)/e['pu'][:,None];zz=np.zeros(len(l));todo=~clamp
    for it in range(65):
        ix=np.flatnonzero(todo)
        if not len(ix):break
        for ii in np.array_split(ix,max(1,(len(ix)+191)//192)):
            f={k:v[ii] for k,v in e.items()};Y,H,N,E,V=position(W,phi[ii],l[ii],ub[ii],f)
            ca=np.cos(l[ii]);z=Y[:,2]-height[ii];dl=H[:,5]*ca
            speed=ca*(H[:,3]-H[:,4]**2/H[:,5]);assert np.min(speed)>0 and np.min(dl)>0
            x[ii],normal[ii],vs[ii],zz[ii]=Y,N,speed[:,None]*E,z
            good=abs(z)<4e-10;todo[ii[good]]=False
            pos=z>0;lo[ii[~pos]]=l[ii[~pos]];hi[ii[pos]]=l[ii[pos]]
            n=l[ii]-z/dl;safe=(n>lo[ii]+1e-14)&(n<hi[ii]-1e-14)
            if it%6==5:safe[:]=False
            l[ii]=np.where(good,l[ii],np.where(safe,n,.5*(lo[ii]+hi[ii])))
    l[clamp]=b[clamp]
    return x,normal,l,vs,clamp,float(abs(zz).max())
def register(W,n,m):
    u=np.arange(n)*2*np.pi/n;ub=start_angle(W,u);rim=W.S.co[0](ub)
    zp,hp,npole,*_=position(W,np.array([0.]),np.array([np.pi/2]),*W.S.rim(np.array([0.])))
    C=zp[0,:2];Ztop=zp[0,2];za=rim[:,0]-C[0]+1j*(rim[:,1]-C[1]);ang=u+np.angle(za*np.exp(-1j*u))
    # Use the true terminal inverse in world horizontal azimuth. Only the pole-centered azimuth is employed here.
    tt=W.th;xx=W.S.co[0](tt);zz=xx[:,0]-C[0]+1j*(xx[:,1]-C[1]);aa=np.unwrap(np.angle(zz));assert np.diff(aa).min()>0
    cov=np.array([[hp[0,5],-hp[0,4]],[-hp[0,4],hp[0,3]]]);cur=np.linalg.inv(cov)
    Y=[rim];NN=[np.cross(W.S.co[0](ub,1),W.S.co[1](ub))];NN[0]/=np.linalg.norm(NN[0],axis=1)[:,None];lastph=np.arctan2(NN[0][:,1],NN[0][:,0]);lastl=np.arcsin(NN[0][:,2]);bad=[];worst_z=worst_cross=0.;min_proj=1.;phiarr=[lastph.copy()];larr=[lastl.copy()]
    for i in range(1,m):
        q=i/m;t=1-q;mix=q**3*(10-15*q+6*q*q);psi=ang+mix*(u-ang)
        co=np.cos(psi);sn=np.sin(psi);ep=np.stack((-sn,co),1);d=np.stack((co,sn),1)
        sel=(psi-aa[0])%(2*np.pi)+aa[0];th=np.interp(sel,aa,tt)
        for _ in range(2):
            xx=W.S.co[0](th);tv=W.S.co[0](th,1);zz=xx[:,0]-C[0]+1j*(xx[:,1]-C[1])
            th-=np.angle(zz*np.exp(-1j*psi))/((tv[:,0]+1j*tv[:,1])/zz).imag
        rz=W.S.co[0](th)[:,2];pole=.5*.31**2*np.einsum('ta,ab,tb->t',d,cur,d);assert np.all(pole>0) and np.all(pole<Ztop-rz)
        v=np.clip((t-.10)/.54,0,1);sw=v**3*(10-15*v+6*v*v);height=Ztop-t*t*(pole+(Ztop-rz-pole)*sw)
        lo=psi-np.pi/2;hi=psi+np.pi/2
        ph=np.clip(psi+np.angle(np.exp(1j*(lastph-psi))),lo+.000001,hi-.000001);lat=lastl.copy();x=np.zeros_like(rim);nn=x.copy();todo=np.ones(n,bool);clipped=np.zeros(n,bool);err=np.full(n,1e99)
        for it in range(62):
            ix=np.flatnonzero(todo)
            if not len(ix):break
            P,N,ll,vs,clamp,rzerr=level(W,ph[ix],height[ix],lat[ix]);worst_z=max(worst_z,rzerr)
            vec=P[:,:2]-C;B=np.sum(vec*ep[ix],axis=1);vel=np.sum(vs[:,:2]*ep[ix],axis=1)
            err[ix]=abs(B);x[ix]=P;nn[ix]=N;lat[ix]=ll;clipped[ix]=clamp
            ok=(abs(B)<4e-10);todo[ix[ok]]=False
            pos=B>0;lo[ix[~pos]]=ph[ix[~pos]];hi[ix[pos]]=ph[ix[pos]]
            nph=ph[ix]-B/np.where(abs(vel)>1e-18,vel,1e-18);safe=(nph>lo[ix]+1e-14)&(nph<hi[ix]-1e-14)&(vel>0)
            if it%6==5:safe[:]=False
            ph[ix]=np.where(ok,ph[ix],np.where(safe,nph,.5*(lo[ix]+hi[ix])))
        Z=abs(x[:,2]-height);worst_cross=max(worst_cross,float(err.max()));worst_z=max(worst_z,float(Z.max()))
        ix=np.flatnonzero((err>2e-8)|(Z>2e-8)|clipped);bad.extend([[i,int(j),float(err[j]),float(Z[j]),bool(clipped[j])] for j in ix]);min_proj=min(min_proj,float(np.min(np.sum(nn[:,:2]*d,axis=1))))
        Y.append(x);NN.append(nn);lastl,lastph=lat,ph;larr.append(lat.copy());phiarr.append(ph.copy())
    return np.vstack(Y+[zp]),np.vstack(NN+[npole]),triangulate(n,m),np.array(phiarr),np.array(larr),dict(max_height_residual=worst_z,max_horizontal_residual=worst_cross,misses=len(bad),worst=sorted(bad,key=lambda z:-max(z[2],z[3]))[:5],minimum_horizontal_normal=min_proj)
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(sys.argv[2]).rglob('*.npz')};m=c['parent'];wc=next(f for f in fs.values() if f.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{m[:8]}-0.15.npz');W=Actual(np.load(fs[m]),np.load(wc))
    mc=next(f for f in fs.values() if f.name=='physically-changed-real-harmonic-cap-support-and-registered-mesh.npz');W.coef=np.load(mc)['coefficients'].copy();rows=[]
    for n,nr in c['grids']:
        X,N,tri,phi,l,report=register(W,n,nr)
        fn=out/f'actual-ordered-height-and-azimuth-cap-{n}-{nr}.npz';np.savez_compressed(fn,position=X,normal=N,tri=tri,gauss_azimuth=phi,latitude=l,coefficients=W.coef,parent=m)
        a=dict(grid=[n,nr],**report,member=hashlib.sha256(fn.read_bytes()).hexdigest())
        if report['misses']==0:a.update(setup(X,tri,n,nr))
        rows.append(a);print(json.dumps(a),flush=True);(out/'ordered-height-and-azimuth-whole-cap-prices.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
