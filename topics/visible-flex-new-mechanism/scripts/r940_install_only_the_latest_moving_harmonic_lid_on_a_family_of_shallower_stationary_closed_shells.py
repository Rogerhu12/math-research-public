"""Change the complete shell, price its true cloud, and test both signs using genuine inverted disk marks."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from r940_couple_true_rolling_geometry_to_the_material_independent_harmonic_disk_on_the_latest_double_lid import state,core,disk
import r940_test_true_harmonic_orbit_centroids_and_both_rigid_motion_signs_on_the_103rd_outward_movie as marks


def shell(rho,angular):
    # Top plane at 0. The bottom plane and the entire offset side belong to the stationary part.
    b=.0004;eta=.001;sep=.01;bottom=-2*rho-sep
    t=np.linspace(0,1,257);a=.5*np.pi*core.smoothstep(t);c,s=np.cos(a),np.sin(a)
    rc=1+eta/4+np.r_[0,np.cumsum((c[1:]+c[:-1])/2)*b/256]
    yc=-rho-np.r_[0,np.cumsum((s[1:]+s[:-1])/2)*b/256]
    ii=np.arange(0,257,8);R=rc[ii]+rho*s[ii];Y=yc[ii]+rho*c[ii]
    top=np.linspace(1,rc[0],3);bot=np.linspace(rc[0],0,27)
    r=np.r_[top,R,R[-1],R[::-1],bot]
    y=np.r_[np.zeros(len(top)),Y,bottom/2,bottom-Y[::-1],np.full(len(bot),bottom)]
    nr=np.r_[np.zeros(len(top)),s[ii],1.,s[ii][::-1],np.zeros(len(bot))]
    ny=np.r_[np.ones(len(top)),c[ii],0.,-c[ii][::-1],-np.ones(len(bot))]
    u=np.arange(angular)*2*np.pi/angular
    def revolve(h,v):
        return np.stack(np.broadcast_arrays(h[:,None]*np.cos(u),v[:,None],h[:,None]*np.sin(u)),axis=2).reshape(-1,3)
    return r,y,revolve(r,y),revolve(nr,ny)


def sample_diameter(P,R,Y):
    hull=P[ConvexHull(P).vertices]
    top=max(float(cdist(hull[k:k+200],hull).max()) for k in range(0,len(hull),200))
    side=float(np.hypot(R[:,None]+R,Y[:,None]-Y).max())
    hr=np.hypot(hull[:,0],hull[:,2])
    cross=float(np.hypot(hr[:,None]+R,hull[:,1,None]-Y).max())
    return max(top,side,cross),[top,side,cross]


def main():
    cfgp,refp,wp,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cfgp.read_text());digest=hashlib.sha256(wp.read_bytes()).hexdigest()
    if digest!=cfg['world_sha']:raise ValueError('actual physical state')
    ref=disk.FastProfile(refp,cfg['reference_parameters']);raw=np.load(wp)
    p=raw['pose'];co=raw['coefficients'];base=raw['base_coefficients']
    def jets(r,t):
        items=[]
        for k in range(0,len(r),1800):
            sl=slice(k,k+1800)
            obj=state(ref,cfg,base,np.maximum(r[sl],1.e-13),t[sl])
            items.append(obj.evaluate(p,co))
        return np.concatenate(items)
    n,m=cfg['harmonic_grid'];mesh,N=disk.polar_mesh(ref,n,m);gh=jets(*mesh[:2])
    rr,tt,ww=mesh[:3]
    up=-np.cross(gh[:,1],gh[:,2])[:,1]
    mom=(ww[:,None]*gh[:,0,1,None]*gh[:,0,::2]*up[:,None]).sum(axis=0)
    # Flat central rigid disk is integrated with its actual pose, including both horizontal moments.
    z,w=np.polynomial.legendre.leggauss(8);dr=.01*(z+1);th=np.arange(36)*2*np.pi/36
    r2,t2=np.broadcast_arrays(dr[:,None],th[None,:]);innerjets=jets(r2.ravel(),t2.ravel())
    w2=np.tile((.01*w)[:,None],(1,36)).ravel()*2*np.pi/36
    up2=-np.cross(innerjets[:,1],innerjets[:,2])[:,1]
    mom+=(w2[:,None]*innerjets[:,0,1,None]*innerjets[:,0,::2]*up2[:,None]).sum(axis=0)
    zz,cor=disk.functional(mesh,N,m,disk.inner_disk(m),gh[:,1:3],False,return_solution=True)
    inv=marks.Inverse(mesh,N,m,cor)
    counts=64;u=2*np.pi*np.arange(counts)/counts
    rings=np.unique(np.r_[np.geomspace(.0004,.13,24),np.linspace(.017,.99,65)])
    z=(rings[:,None]*np.exp(1j*u)).ravel();x,err=inv(z);X=jets(abs(x),np.angle(x))[:,0]
    ii=np.arange(len(X)).reshape(-1,counts)
    r,t=ref.bank(240,256,.347);J=jets(r,t);P=J[:,0]
    met=core.evaluate(J,r,ref.dh(r))
    whole=np.r_[np.arange(0,len(X),max(1,len(X)//35))]
    results=[];winner=None
    for rs in cfg['shell_radii']:
        R,Y,S,SN=shell(rs,96);D,chords=sample_diameter(P,R,Y);rho=D/10
        radial=np.hypot(P[:,0],P[:,2]);radnor=SN.reshape(-1,96,3)[:,0]
        azimuth_worst=0.
        for sg in (-1,1):
            center=P+sg*rho*met['N']
            pr=np.hypot(center[:,0],center[:,2])
            sr=np.abs(R+sg*rho*radnor[:,0]);sy=Y+sg*rho*radnor[:,1]
            for start in range(0,len(P),1800):
                sl=slice(start,start+1800)
                d_top=np.hypot(pr[sl,None]-R,center[sl,1,None]-Y).min()
                d_bottom=np.hypot(radial[sl,None]-sr,P[sl,1,None]-sy).min()
                azimuth_worst=max(azimuth_worst,rho-min(d_top,d_bottom))
        G=dict(D=D,diameter_parts=chords,required_radius=rho,shell_radius=rs,
               cap_shell_all_azimuths_on_meridian_nodes=float(azimuth_worst),
               cap_focal=float(rho*np.max(abs(met['curv']))),shell_focal_upper=rho/rs,
               global_point_ball_penetration=float(core.ball_defect(P,met['N'],S,SN,rho)),
               cap_minimum_y=float(P[:,1].min()),field_rank=float(met['area'].min()))
        # These stationary marks include the full bottom disk, the wall and both rounded corners.
        Rm,Ym,Sm,_=shell(rs,32)
        Sm=Sm.reshape(-1,32,3)[np.unique(np.r_[0,np.arange(3,len(Rm)-1,5),len(Rm)-1])].reshape(-1,3)
        X0=np.vstack((X,Sm));seeds=np.r_[whole,len(X)+np.arange(0,len(Sm),23)]
        phase_items=[]
        for j in cfg['phase_indices']:
            order=np.roll(ii,-j,axis=1).ravel()
            angle=2*np.pi*j/counts;Y0=np.vstack((marks.compensate(X[order],angle),Sm))
            vals=[];full=[]
            for sign in (1,-1):
                vv,idx,weights=marks.lower(X0,Y0,sign,seeds)
                _,mat,tr=marks.align(X0,Y0,idx,weights,sign)
                ub=np.linalg.norm(X0@mat+tr-Y0,axis=1).max()
                vals.append([float(vv),float(ub)])
                full.append((idx,weights))
            ratio=min(v[0] for v in vals)/D
            item=dict(index=j,angle=angle,lower_and_test_pose_on_mark_set=vals,lower_ratio=ratio)
            phase_items.append(item)
            if winner is None or ratio>winner[0]:
                winner=(ratio,G.copy(),item,full)
        result=dict(geometry=G,phases=phase_items)
        results.append(result)
        print('ACTUAL_SINGLE_LID_STATIONARY_SHELL',json.dumps(G),json.dumps(max(phase_items,key=lambda a:a['lower_ratio'])),flush=True)
    ratio,G,item,which=winner
    print('COMPLETE_SINGLE_CAP_INSTALLATION',digest,'harmonic',json.dumps(zz),'marks',len(X),'inverse',err,
          'horizontal_moment',mom,'winning_numerical_ratio',ratio,'shell',G['shell_radius'],'phase',item['angle'],flush=True)
    np.savez_compressed(out/'actual-single-moving-cap-stationary-shell-and-harmonic-witnesses.npz',
            predecessor=digest,harmonic_correction=cor,grid_n=n,grid_m=m,harmonic=json.dumps(zz),
            pids=which[0][0],pweights=which[0][1],mids=which[1][0],mweights=which[1][1],
            material_radii=rings,angles=counts,all_prices=json.dumps(results),horizontal_moment=mom)
if __name__=='__main__':
    main()
