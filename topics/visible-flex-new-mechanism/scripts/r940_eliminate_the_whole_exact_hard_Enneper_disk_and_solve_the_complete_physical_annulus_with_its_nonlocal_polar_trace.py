"""Eliminate the full true hard polar disk by its exact conformal Dirichlet-to-Neumann form."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import zeta
from strong_polar_source import H, A, C, flatten_material, world, angular_patch
from joined_material import member

SOURCE_RADIUS=.07


def optional(root,name):
    files=list(root.rglob(name))
    if len(files)>1:raise ValueError(('ambiguous retained member',name))
    return files[0] if files else None


def ring(start,end,n):
    a=np.arange(start,start+n);b=start+(a-start+1)%n
    d=np.arange(end,end+n);c=end+(d-end+1)%n
    return np.vstack((np.column_stack([a,b,c]),np.column_stack([a,c,d])))


def angular_interpolant(angle,values):
    a=np.unwrap(angle);sign=np.sign(np.median(np.diff(a)))
    u=sign*a
    if np.min(np.diff(u))<=0 or u[-1]>=u[0]+2*np.pi:raise ValueError('world boundary is not a strictly ordered star')
    def apply(x):
        return np.interp((sign*x-u[0])%(2*np.pi)+u[0],np.r_[u,u[0]+2*np.pi],np.r_[values,values[0]])
    return sign,a,apply


def registered(root,j,factor):
    with np.load(member(root,f'full-strong-Enneper-closed-carrier-and-all-levels-{j}.npz')) as d:
        s=d['s'];side=d['side_six'];L=float(d['L']);wall_y=d['wall_y'];strip=d['strip_six'];first=(len(wall_y)+len(strip)+len(side))*len(s)
        V=d['V'][:first].copy();fold=d['F'];F=fold[(fold<first).all(axis=1)]
    moved=optional(root,f'real-free-polar-annulus-world-deformation-and-raw-six-jets-{j}.npz')
    outer=optional(root,f'strong-pole-actual-annulus-step-{j}.npz')
    key='initial';patch=None;amp=0.
    if moved:
        with np.load(moved) as d:
            V=d['V'][:first].copy();patch=d['params'].copy();amp=float(d['amplitude']);key=moved.name
    elif outer:
        with np.load(outer) as d:V=d['V'][:first].copy();key=outer.name
    n=len(s)
    rim=V[-n:][:,[0,2]];ro=np.linalg.norm(rim,axis=1)
    sign,outer_angle,rad=angular_interpolant(np.arctan2(rim[:,1],rim[:,0]),ro)
    th=outer_angle[0]+sign*2*np.pi*np.arange(n)/n
    z=SOURCE_RADIUS*np.exp(1j*th);hard=z-C*np.conj(z)**3
    _,inner_angle,h_rad=angular_interpolant(np.angle(hard),abs(hard))
    inner_angle+=2*np.pi*round((outer_angle[0]-inner_angle[0])/(2*np.pi))
    nr=max(48,n//8)*factor
    points=[V];fac=[F];starts=first-n;least=np.inf
    for k in range(1,nr+1):
        t=k/nr
        # Use linearly interpolated angles at the same material stations and ray radii evaluated at those angles.
        phi=(1-t)*outer_angle+t*inner_angle
        radii=(1-t)*rad(phi)+t*h_rad(phi)
        p=np.column_stack((radii*np.cos(phi),radii*np.sin(phi)))
        if k==nr:p=np.column_stack((hard.real,hard.imag))
        x,y=flatten_material(p)
        w=world(x,y,H+L+.03)[:,0]
        if patch is not None:w[:,1]+=amp*angular_patch(w,*patch)
        hcheck=float(np.max(np.abs(w[:,[0,2]]-p)))
        if hcheck>9e-12:raise ArithmeticError(('true exterior projection',k,hcheck))
        pair=ring(0,n,n);tri=np.vstack([points[-1][-n:],w])[pair][:,:,[0,2]]
        aa=tri[:,1]-tri[:,0];bb=tri[:,2]-tri[:,0]
        da=sign*(aa[:,0]*bb[:,1]-aa[:,1]*bb[:,0]);least=min(least,float(da.min()))
        if least<=0:raise ArithmeticError(('ring faces cross',k,least))
        new=first+(k-1)*n;fac.append(ring(starts,new,n));points.append(w);starts=new
    verts=np.vstack(points);faces=np.vstack(fac)
    exact=np.column_stack((hard.real,np.full(n,H+L+.03+.94-.003)+A*(z*z).real,hard.imag))
    if np.max(np.abs(verts[-n:]-exact))>9e-12:raise ArithmeticError('wrong physical hard trace')
    drop=n*len(wall_y)
    verts=verts[drop:];faces=faces[(faces>=drop).all(axis=1)]-drop
    ds=np.diff(s)
    if max(abs(ds-ds[0]))>1e-11 or max(abs(verts[:n,1]-H))>1e-9:raise ArithmeticError('true full flat waist circle')
    hy=2*np.pi*H/(n*ds[0])
    return verts,faces,n,th,dict(parent=key,radial_rows=nr,strip_conformal_height=hy,minimum_polar_double_area=least,
                                 true_inner_trace_world=float(np.abs(verts[-n:]-exact).max()))


def screen(n):
    a=np.arange(n)/n;g=np.zeros(n)
    g[1:]=n*(np.sin(np.pi*a[1:])/np.pi)**4*(zeta(3,a[1:])+zeta(3,1-a[1:]))
    eig=2*np.pi/n*g
    kernel=np.fft.ifft(eig).real
    return kernel[(np.arange(n)[:,None]-np.arange(n)[None,:])%n],g


def wall_screen(n,height):
    _,base=screen(n)
    j=np.arange(n)
    m=base.copy()
    for alias in range(-4,5):
        k=j+alias*n;ii=k!=0;kk=np.abs(k[ii]);a=np.exp(-2*height*kk)
        m[ii]+=kk*(2*a/(1-a))*np.sinc(k[ii]/n)**4
    m[0]=1/height
    eig=2*np.pi/n*m
    col=np.fft.ifft(eig).real
    return col[(j[:,None]-j[None,:])%n],m


def solve(V,F,n,height,full=True):
    tri=V[F];v=tri[:,1]-tri[:,0];w=tri[:,2]-tri[:,0];cr=np.cross(v,w);d=np.linalg.norm(cr,axis=1)
    if np.min(d)<=0:raise ValueError('degenerate annulus triangle')
    b=np.stack((np.cross(v-w,cr),np.cross(w,cr),np.cross(cr,v)),axis=1)/d[:,None,None]**2
    area=d/2
    A=area[:,None,None]*(b@b.swapaxes(1,2))
    edge=np.arange(len(V)-n,len(V));T,m=screen(n);belt=np.arange(n);S,ms=wall_screen(n,height)
    vals=np.r_[A.ravel(),T.ravel(),S.ravel()]
    row=np.r_[np.repeat(F,3,axis=1).ravel(),np.repeat(edge,n),np.repeat(belt,n)]
    col=np.r_[np.tile(F,(1,3)).ravel(),np.tile(edge,n),np.tile(belt,n)]
    K=coo_matrix((vals,(row,col)),shape=(len(V),len(V))).tocsc()
    del vals,row,col,A
    fb=np.zeros(len(V));fb[edge]=2*np.pi/n
    lu=splu(K);u=lu.solve(fb)
    t=u[edge];z=np.fft.fft(t)/n
    wall=u[belt];zs=np.fft.fft(wall)/n
    jp=float(np.pi*np.sum(m*abs(z)**2));jw=float(np.pi*np.sum(ms[1:]*abs(zs[1:])**2));J=jp+jw
    area_energy=float(u@(K@u))
    data=dict(J=J,polar_half_energy=jp,waist_nonconstant_half_energy=jw,distortion_screen_ratio=J/(np.pi*(float(t.mean())-height)),wall_m2_abs=float(abs(zs[2])),wall_trace_mean=float(wall.mean()),half_trace_energy=float(.5*t@T@t+.5*(wall-wall.mean())@S@(wall-wall.mean())),true_nodes=len(V),faces=len(F),inner_angular_nodes=n,
              trace_mean=float(t.mean()),m2_abs=float(abs(z[2])),m4_abs=float(abs(z[4])),
              m6_abs=float(abs(z[6])),m8_abs=float(abs(z[8])),total_inward_flux=float(fb.sum()),
              outer_flux=float((S@wall).sum()),forward_residual=float(np.max(abs(K@u-fb))),
              total_finite_renormalized_energy=area_energy)
    if abs(J-data['half_trace_energy'])>1e-10 or abs(data['outer_flux']-2*np.pi)>2e-8 or abs(wall.mean()-height)>1e-8:raise ArithmeticError(data)
    if not full:return J,data,None,None,None
    ra=np.zeros(len(V));ra[edge]=T@t;ra[belt]=S@(wall-wall.mean())
    adj=lu.solve(ra);data['adjoint_residual']=float(np.max(abs(K@adj-ra)))
    du=np.einsum('fij,fi->fj',b,u[F]-u[F][:,:1])
    dp=np.einsum('fij,fi->fj',b,adj[F]-adj[F][:,:1])
    dot=np.einsum('fi,fi->f',du,dp)
    G=np.zeros_like(V)
    for i in range(3):
        q=b[:,i]
        val=-area[:,None]*(dot[:,None]*q-(q*du).sum(axis=1)[:,None]*dp-(q*dp).sum(axis=1)[:,None]*du)
        np.add.at(G,F[:,i],val)
    return J,data,u,adj,G


def principal_world_wave(V,F,u,adj):
    tri=V[F]
    a=tri[:,1]-tri[:,0];b=tri[:,2]-tri[:,0]
    C=np.cross(a,b);d=np.linalg.norm(C,axis=1);N=C/d[:,None]
    grad=np.stack((np.cross(a-b,C),np.cross(b,C),np.cross(C,a)),axis=1)/d[:,None,None]**2
    du=np.einsum('fij,fi->fj',grad,u[F]-u[F][:,:1])
    dp=np.einsum('fij,fi->fj',grad,adj[F]-adj[F][:,:1])
    x=tri.mean(axis=1)
    nu=np.linalg.norm(du,axis=1);npv=np.linalg.norm(dp,axis=1)
    # Full mirror orbit; distance from both meridian planes, both hard ends and the opposite patch is strictly positive.
    allowed=(x[:,0]>.265)&(x[:,2]>.265)&(x[:,1]>1.60)&(x[:,1]<2.70)&(nu>0)&(npv>0)
    eig=nu*npv/2
    i=int(np.argmax(np.where(allowed,eig,-np.inf)))
    if not allowed[i]:raise ArithmeticError('no real interior trace stress triangle')
    # For J=-a'(u,p), the smaller stress direction is proportional to the difference of the two unit gradients.
    U=du[i]/nu[i];P=dp[i]/npv[i]
    k=U-P
    if np.linalg.norm(k)<1e-8:k=np.cross(N[i],U)
    k/=np.linalg.norm(k)
    return dict(center=x[i],normal=N[i],covector=k,face=i,eigen=float(eig[i]))


def wave(V,info):
    width=.24;omega=22.;out=np.zeros_like(V)
    for sx,sy,sz in [(i,j,k) for i in (-1,1) for j in (-1,1) for k in (-1,1)]:
        D=np.array([sx,sy,sz]);p=V-info['center']*D
        h=1-np.einsum('ij,ij->i',p,p)/width**2
        ids=h>0
        rr=h[ids]**4*np.sin(omega*(p[ids]@(info['covector']*D)))
        out[ids]+=rr[:,None]*(info['normal']*D)
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    tests=[(rr,np.deg2rad(ang),.08) for rr in (.19,.21,.23) for ang in (35,45,55)]
    for j in range(2):
        V,F,n,theta,geo=registered(root,j,1)
        hy=geo['strip_conformal_height'];J,r,u,adj,G=solve(V,F,n,hy)
        raw=np.array([G[:,1]@angular_patch(V,*b) for b in tests])
        if j==0:
            k=int(np.argmax(np.abs(raw)));sign=-np.sign(raw[k])
        b=tests[k];f=angular_patch(V,*b)
        ep=3e-6;fd=[]
        for t in [-ep,ep]:
            vp=V.copy();vp[:,1]+=t*f
            fd.append(solve(vp,F,n,hy,False)[0])
        derivative=(fd[1]-fd[0])/(2*ep);err=abs(derivative-raw[k])/max(1e-8,abs(derivative),abs(raw[k]))
        result=dict(**geo,**r,selected=k,all_works=raw.tolist(),fd=derivative,fd_relative=err)
        np.savez_compressed(out/f'exact-hard-disk-operator-and-entire-outer-annulus-{j}.npz',V=V,F=F,
                           n=n,theta=theta,screen_eigen_multiplier=screen(n)[1],u=u,adjoint=adj,G=G,all_works=raw)
        if err>.025:raise ArithmeticError(('whole-world polar-mode adjoint',result))
        if j==0:wave_info=principal_world_wave(V,F,u,adj)
        real_wave=wave(V,wave_info)
        wave_values=[]
        for signed_amplitude in (-1.28e-6,1.28e-6):
            deformed=V+signed_amplitude*real_wave
            jj=solve(deformed,F,n,hy,False)[0]
            wave_values.append(jj)
            if jj<J:
                np.savez_compressed(out/f'actual-mixed-annular-stress-eigenvector-wave-{j}-{int(np.sign(signed_amplitude))}.npz',
                    V=deformed,F=F,theta=theta,amplitude=signed_amplitude,**wave_info)
        result.update(wave_center=wave_info['center'].tolist(),wave_normal=wave_info['normal'].tolist(),
                    wave_direction=wave_info['covector'].tolist(),wave_coarse_eigen=wave_info['eigen'],
                    wave_linear=float(np.sum(G*real_wave)),wave_objectives=wave_values)

        vp=V.copy();vp[:,1]+=sign*1.5e-6*f
        JJ,trial=solve(vp,F,n,hy,False)[:2]
        result.update(trial_objective=JJ,true_direction=float(sign*raw[k]),finite_improvement=J-JJ)
        if JJ<J:
            np.savez_compressed(out/f'actual-extra-polar-annulus-step-of-the-global-disk-mismatch-{j}.npz',
                                V=vp,F=F,theta=theta,direction=b,amplitude=sign*1.5e-6)
        (out/f'whole-outer-annulus-and-exact-disk-{j}.json').write_text(json.dumps(result,indent=2))
        print('TRUE_ELIMINATION_OF_THE_COMPLETE_HARD_POLAR_DISK',json.dumps(result),flush=True)


if __name__=='__main__':main()
